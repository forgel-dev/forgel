#!/usr/bin/env python3
"""Drive the converted roles against the live model service.

Every converted role is driven through its real engine entry with native
tool calling offered by the configured live model service. The script records,
per role, which structured calls were observed and whether any reply carried
tool markup or fixed JSON instead of a structured call. It spends provider
budget and runs only on explicit request; the deterministic offline check is
the converted_roles_native_tools scenario of run_planner_gates_native_e2e.py.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
import traceback
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from forgel import (  # noqa: E402
    adopt_layout,
    dependencies,
    prerelease,
    release_train,
    selection,
    task_review,
    watchdog,
)
from forgel.ledger import Ledger  # noqa: E402
from forgel.local_env import load_local_env  # noqa: E402
from forgel.model import (  # noqa: E402
    DEFAULT_MODEL,
    ModelMessage,
    build_model_client,
)
from forgel.model_output import json_objects, looks_like_tool_markup  # noqa: E402
from forgel.repo_init import RepoInitAgent  # noqa: E402
import run_planner_gates_native_e2e as scenario  # noqa: E402


def _model_name() -> str:
    return os.environ.get("FORGEL_MODEL_NAME", "").strip() or DEFAULT_MODEL


def _role_from_messages(messages: Sequence[Any]) -> str:
    system = str(getattr(messages[0], "content", "") or "") if messages else ""
    if system == task_review.SYSTEM_PROMPT:
        return "task reviewer"
    if system == task_review.REVIEW_VERDICT_GATE_PROMPT:
        return "quality check"
    if system == release_train.AUDIT_PROMPT:
        return "release auditor"
    if system == release_train.AUDIT_VERDICT_GATE_PROMPT:
        return "completeness decision"
    return "unknown"


class RecordingClient:
    """Records every live model reply per role while staying native-capable."""

    supports_tools = True

    def __init__(self, inner: Any) -> None:
        self.inner = inner
        self.current = ""
        self.records: dict[str, dict[str, Any]] = {}
        self.text_path_calls = 0

    def _entry(self, role: str) -> dict[str, Any]:
        return self.records.setdefault(
            role,
            {
                "requests": 0,
                "calls": [],
                "markup_replies": 0,
                "fixed_json_replies": 0,
                "unstructured_replies": 0,
                "offered": [],
            },
        )

    def _role_for(self, messages: Sequence[Any]) -> str:
        if self.current:
            return self.current
        return _role_from_messages(messages)

    @contextmanager
    def role(self, name: str) -> Iterator[None]:
        previous = self.current
        self.current = name
        self._entry(name)
        try:
            yield
        finally:
            self.current = previous

    def complete(
        self,
        messages: Sequence[ModelMessage],
        model: str | None = None,
    ) -> str:
        self.text_path_calls += 1
        role = self._role_for(messages)
        self._entry(role)["requests"] += 1
        return self.inner.complete(messages, model=model)

    def complete_with_tools(
        self,
        messages: Sequence[ModelMessage],
        tools: Sequence[Mapping[str, Any]],
        model: str | None = None,
    ) -> Any:
        role = self._role_for(messages)
        entry = self._entry(role)
        entry["requests"] += 1
        entry["offered"] = [
            str((tool.get("function") or {}).get("name") or "")
            for tool in tools
            if isinstance(tool, Mapping)
        ]
        reply = self.inner.complete_with_tools(messages, tools, model=model)
        calls = tuple(getattr(reply, "tool_calls", ()) or ())
        text = str(getattr(reply, "text", "") or "")
        if calls:
            entry["calls"].extend(
                str(getattr(call, "name", "") or "") for call in calls
            )
        if not calls:
            if looks_like_tool_markup(text):
                entry["markup_replies"] += 1
            elif json_objects(text):
                entry["fixed_json_replies"] += 1
            else:
                entry["unstructured_replies"] += 1
        return reply

    def __getattr__(self, name: str) -> Any:
        return getattr(self.inner, name)


EXPECTED_DECISIONS = {
    "adoption": {"choose_paths"},
    "dependency": {"report_dependencies"},
    "repository init": {"done", "fail"},
    "task reviewer": {"pass", "fail"},
    "quality check": {"agree", "return"},
    "release train": {"report_findings"},
    "prerelease": {"propose_replacements"},
    "watchdog judge": {"verdict"},
    "selection": {"select"},
    "release auditor": {"submit_audit"},
    "completeness decision": {"agree", "return"},
}


def _build_live_client() -> Any:
    home = Path(os.environ.get("FORGEL_HOME", Path.home() / ".forgel"))
    load_local_env(ROOT, home)
    client = build_model_client(home, log=lambda _message: None, watch=False)
    if client is None:
        raise SystemExit(
            "no live model is configured; set the model service configuration"
        )
    if not bool(getattr(client, "supports_tools", False)):
        raise SystemExit("the configured model client does not support tools")
    return client


def _run_roles(
    live: RecordingClient,
    tmp: Path,
    results: dict[str, Any],
) -> None:
    model_name = _model_name()

    root = scenario._converted_adoption_root(tmp / "adoption")
    with live.role("adoption"):
        chosen = adopt_layout.choose_paths(
            root, model_name, live, log=lambda _message: None
        )
    if not (
        isinstance(chosen, Mapping)
        and chosen.get("control")
        and chosen.get("e2e")
    ):
        raise AssertionError(f"the adoption role returned {chosen!r}")
    results["adoption"] = dict(chosen)

    settings, ledger, layout = scenario._converted_dependency_fixture(
        tmp / "dependency", "Converted live dependency"
    )
    try:
        with live.role("dependency"):
            report = dependencies.investigate(
                layout,
                scenario.CONVERTED_DEPENDENCY_INTENT,
                scenario.CONVERTED_DEPENDENCY_SPEC,
                live,
                log=lambda _message: None,
            )
    finally:
        ledger.close()
    if not report or any(item.get("mode") not in dependencies.MODES for item in report):
        raise AssertionError(f"the dependency role returned {report!r}")
    results["dependency"] = report

    root = scenario._converted_repo_init_root(tmp / "repo_init")
    with live.role("repository init"):
        commands = RepoInitAgent(
            live, model_name, log=lambda _message: None
        ).commands(root, "main", allow_write=True)
    results["repository init"] = {"commands": list(commands)}

    settings, ledger, project, layout, task = (
        scenario._converted_task_review_fixture(
            tmp / "task_review", "Converted live task review"
        )
    )
    try:
        review = task_review.run_task_review(
            settings,
            ledger,
            project,
            task,
            live,
            log=lambda _message: None,
        )
    finally:
        ledger.close()
    if review.status not in {"pass", "fail"}:
        raise AssertionError(f"the task reviewer returned {review.status!r}")
    gate = getattr(review, "verdict_gate", {}) or {}
    if gate.get("decision") not in {"agree", "return"}:
        raise AssertionError(f"the quality check returned {gate!r}")
    results["task reviewer"] = {
        "status": review.status,
        "summary": review.summary,
    }
    results["quality check"] = {
        "decision": gate.get("decision"),
        "reason": gate.get("reason", ""),
    }

    settings = scenario._converted_settings(tmp / "release_train")
    ledger = Ledger(settings.db_path)
    try:
        _project, layout, _repo = scenario.attach_single_repo(
            settings, ledger, "Converted live release train"
        )
        messages = release_train._subagent_messages(
            "repository main; files: module.py",
            "diff --git a/module.py b/module.py\n+VALUE = 2\n",
            native=True,
        )
        with live.role("release train"):
            raw = release_train._complete_review_subagent(
                layout,
                {"id": "live-release", "title": "Live release"},
                messages,
                live,
            )
    finally:
        ledger.close()
    parsed = json.loads(raw)
    if not isinstance(parsed.get("findings"), list):
        raise AssertionError(f"the release train returned {raw!r}")
    results["release train"] = {"findings": len(parsed["findings"])}

    settings, layout, release, repo = scenario._converted_prerelease_fixture(
        tmp / "prerelease", "Converted live prerelease"
    )
    with live.role("prerelease"):
        prerelease.finalize_versions(
            settings,
            layout,
            {"id": "p", "name": "fixture"},
            release,
            live,
            log=lambda _message: None,
        )
    if release.get("versions_finalized") is not True:
        raise AssertionError("the prerelease role finalized no versions")
    results["prerelease"] = {
        "replacements": release.get("version_replacements") or []
    }

    context = watchdog.CallContext(
        kind="command", caller="live converted roles", detail="sleep"
    )
    evidence = {
        "elapsed_seconds": 600,
        "pid": 1,
        "pids": [1],
        "process_tree": "pid 1 S 0:01 sleep",
        "log_path": "",
    }
    with live.role("watchdog judge"):
        verdict = watchdog.Diagnoser(
            live, model=model_name, log=lambda _message: None
        )(context, evidence)
    if not isinstance(verdict, watchdog.Verdict):
        raise AssertionError(f"the watchdog judge returned {verdict!r}")
    results["watchdog judge"] = {
        "hung": verdict.hung,
        "reason": verdict.reason,
    }

    settings, ledger, project, layout = scenario._converted_candidate_fixture(
        tmp / "selection",
        "Converted live selection",
        (
            (
                "20260101000000_alpha",
                "Alpha work",
                {"depends_on": ["20260101000001_beta"]},
            ),
            ("20260101000001_beta", "Beta work", {}),
        ),
    )
    try:
        with live.role("selection"):
            selected = selection.run_selection(
                layout,
                client=live,
                log=lambda _message: None,
                ledger=ledger,
                project=project,
                settings=settings,
            )
    finally:
        ledger.close()
    chosen = selected.get("chosen") or {}
    if (
        selected.get("status") != "selected"
        or chosen.get("id") != "release:20260101000001_beta"
        or selected.get("criterion") != "dependency-free"
    ):
        raise AssertionError(f"the selection agent returned {selected!r}")
    results["selection"] = {
        "chosen": chosen.get("id"),
        "criterion": selected.get("criterion"),
    }

    settings, ledger, project, layout, stored, release = (
        scenario._converted_audit_fixture(
            tmp / "audit", "Converted live audit"
        )
    )
    try:
        release_train.audit_release(
            settings,
            layout,
            project,
            dict(release),
            [stored],
            live,
            log=lambda _message: None,
            ledger=ledger,
        )
    finally:
        ledger.close()
    recorded = release_train.load_release(layout, str(release["id"])) or {}
    audit = recorded.get("audit") or {}
    if audit.get("verdict") not in {"pass", "fail"}:
        raise AssertionError(f"the release auditor returned {audit!r}")
    history = audit.get("verdict_gate_history") or []
    if not history or history[-1].get("decision") not in {"agree", "return"}:
        raise AssertionError(f"the completeness decision returned {history!r}")
    results["release auditor"] = {
        "verdict": audit.get("verdict"),
        "findings": len(audit.get("findings") or []),
    }
    results["completeness decision"] = {
        "decision": history[-1].get("decision"),
    }


def _summary(
    live: RecordingClient, results: Mapping[str, Any]
) -> tuple[dict[str, Any], list[str]]:
    problems: list[str] = []
    roles: dict[str, Any] = {}
    for role, expected in EXPECTED_DECISIONS.items():
        record = live.records.get(role)
        if record is None:
            problems.append(f"{role}: the role was not driven")
            continue
        calls = list(record.get("calls") or [])
        decisions = sorted(set(calls) & expected)
        if not decisions:
            problems.append(
                f"{role}: no expected structured decision call was observed "
                f"(observed calls: {calls!r})"
            )
        if record.get("markup_replies"):
            problems.append(f"{role}: tool-call markup was observed")
        if record.get("fixed_json_replies"):
            problems.append(f"{role}: a fixed-JSON answer was observed")
        roles[role] = {
            "structured_decision_calls": decisions,
            "observed_calls": calls,
            "offered_tools": list(record.get("offered") or []),
            "requests": int(record.get("requests") or 0),
            "markup_replies": int(record.get("markup_replies") or 0),
            "fixed_json_replies": int(record.get("fixed_json_replies") or 0),
            "unstructured_replies": int(
                record.get("unstructured_replies") or 0
            ),
            "result": results.get(role),
        }
    if live.text_path_calls:
        problems.append(
            f"the text path was used {live.text_path_calls} time(s) while "
            "native tools were available"
        )
    return roles, problems


def main() -> int:
    try:
        live = RecordingClient(_build_live_client())
    except BaseException as exc:  # noqa: BLE001 - reported as a failure
        print(
            json.dumps(
                {
                    "ok": False,
                    "problems": [f"the live model service is unavailable: {exc}"],
                },
                indent=2,
                ensure_ascii=False,
            )
        )
        return 1
    tmp = Path(tempfile.mkdtemp(prefix="forgel-converted-live-"))
    results: dict[str, Any] = {}
    error = ""
    try:
        _run_roles(live, tmp, results)
    except BaseException as exc:  # noqa: BLE001 - reported as a failure
        error = f"{type(exc).__name__}: {exc}"
        traceback.print_exc()
    roles, problems = _summary(live, results)
    if error:
        problems.insert(0, error)
    report = {
        "ok": not problems,
        "model": _model_name(),
        "text_path_calls": live.text_path_calls,
        "roles": roles,
        "problems": problems,
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
