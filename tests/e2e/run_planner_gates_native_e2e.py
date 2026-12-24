#!/usr/bin/env python3
"""Real-engine end-to-end check of the planner gates on native tool calling.

The release requirements gate, the planner's correction decision and the
audit verdict gate are driven through the real engine paths: the real
planner, the real release audit and the real model client over HTTP. Only
the external model service is a local deterministic stand-in; it speaks the
provider's native structured-call protocol and declares what it received.

Each gate role is exercised with three checks that must hold at once:

- the role declares exactly its stage-allowed actions through the native
  tool capability;
- a reply carrying action syntax in prose or a fixed JSON action is not
  accepted as the role's judgment while native calls are available, and the
  role asks again;
- returned calls run in order with their results fed back, an unknown or
  disallowed call receives a failed result and the gate continues to its
  final judgment.

The selection-agent scenario drives the next-release selection stage through
the real engine with the same stand-in: the agent declares only its stage
action, re-asks after tool markup or a fixed-form choice written in free text,
refuses an action outside its stage and a candidate that was never offered, and
records the same chosen candidate and criterion as the free-text fallback.

A product regression that stops a role from declaring its native tools or
from executing structured calls makes the run red, even when the old
text path would still reach the same outcome. Every scenario starts from a
fresh engine home, project and stand-in model service, and the whole
selection is repeated in another order to prove the reset is complete.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import threading
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from forgel import (  # noqa: E402
    adopt_layout,
    dependencies,
    prerelease,
    questions,
    release_train,
    repo_init,
    selection,
    specs,
    task_review,
    watchdog,
)
from forgel.config import Settings  # noqa: E402
from forgel.context_window import ContextWindow, Item  # noqa: E402
from forgel.environment import Environment, render_environment  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from forgel.ledger import Ledger  # noqa: E402
from forgel.model import build_model_client  # noqa: E402
from forgel.planner import (  # noqa: E402
    plan_project,
    planner_correction_declaration,
    planner_declaration,
)
from forgel.program_manifest import (  # noqa: E402
    set_entries,
    write_program,
)
from forgel.projects import create_project  # noqa: E402
from forgel.release_train import (  # noqa: E402
    AUDIT_DECLARATION,
    AUDIT_PROMPT,
    AUDIT_VERDICT_GATE_DECLARATION,
    AUDIT_VERDICT_GATE_PROMPT,
    audit_release,
    load_release,
    plan_release,
    release_tasks,
)
from forgel.tasks import create_task, get_task, update_task  # noqa: E402
import scenario_progress  # noqa: E402

REQUIREMENTS_GATE_SCENARIO = "release_requirements_gate"
CORRECTION_SCENARIO = "planner_correction_decision"
VERDICT_GATE_SCENARIO = "audit_verdict_gate"
QUALITY_CHECK_SCENARIO = "quality_check_verdict"
COMPLETENESS_SCENARIO = "completeness_decision"
SELECTION_SCENARIO = "selection_declared_action"
CONVERTED_ROLES_SCENARIO = "converted_roles_native_tools"
NO_LIMIT_ROUNDS = 12
SCENARIOS = (
    REQUIREMENTS_GATE_SCENARIO,
    CORRECTION_SCENARIO,
    VERDICT_GATE_SCENARIO,
    QUALITY_CHECK_SCENARIO,
    COMPLETENESS_SCENARIO,
    SELECTION_SCENARIO,
    CONVERTED_ROLES_SCENARIO,
)

RELEASE_REVIEW_OK = {
    "sufficient": True,
    "findings": [],
    "coverage": [
        {
            "requirement": "Expose a health check",
            "tasks": [0],
            "acceptance": ["The health check reports readiness"],
            "evidence": "the task specification names the endpoint",
        }
    ],
}

PLAN = {
    "notes": "One small task.",
    "tasks": [
        {
            "title": "Add a health endpoint",
            "summary": "Expose GET /health",
            "repo_id": "main",
        }
    ],
}

SPEC = {
    "problem": "No health endpoint",
    "outcome": "GET /health returns 200",
    "product_intent": "Operations can probe the service.",
    "user_experience": "The service reports readiness.",
    "scope": ["the health endpoint"],
    "non_goals": [],
    "requirements": ["Expose a health check"],
    "acceptance": ["The health check reports readiness"],
    "constraints": ["No external service is required"],
    "e2e": [],
    "assumptions": [],
    "external_dependencies": [],
    "risks": [],
    "goals": ["Readiness is observable"],
    "user_decisions": [],
    "user_stories": [],
    "open_questions": [],
    "related_documents": [],
    "revision_history": ["1.0.0 — initial"],
}

REVISED_SPEC = dict(
    SPEC,
    requirements=["Expose a health check and report its status"],
)

REVIEW_FINDING_ISSUE = "The acceptance criterion does not state the status."

PASS_AUDIT = {
    "verdict": "pass",
    "summary": "The change set is coherent and tested.",
    "findings": [],
    "coverage": [],
}

FAIL_AUDIT = {
    "verdict": "fail",
    "summary": "The widget has no test.",
    "findings": [
        {
            "kind": "requirement_gap",
            "severity": "critical",
            "repo_id": "main",
            "issue": "The widget has no test",
            "suggestion": "Add a test that renders the widget",
            "action": "new_task",
            "task": {
                "title": "Prove the widget renders",
                "request": "The widget renders the saved value.",
                "acceptance": ["The rendered widget shows the value."],
                "repo_id": "main",
            },
        }
    ],
}

GATE_REASON = "The finding is outside the bounded scope."
GATE_ERROR = "Deliver it in the later release."


class ScenarioSelectionError(ValueError):
    """The run was asked for a scenario the gate does not declare."""


def scenario_selection(raw: str) -> list[str]:
    names = [item.strip() for item in raw.split(",") if item.strip()]
    if not names:
        return list(SCENARIOS)
    unknown = sorted(set(names) - set(SCENARIOS))
    if unknown:
        raise ScenarioSelectionError(
            "unknown e2e scenario(s): " + ", ".join(unknown)
        )
    selected: list[str] = []
    for name in names:
        if name not in selected:
            selected.append(name)
    return selected


def tool_reply(
    calls: Sequence[tuple[str, str, Any]],
) -> dict[str, Any]:
    payload_calls = []
    for call_id, name, arguments in calls:
        raw = (
            arguments
            if isinstance(arguments, str)
            else json.dumps(arguments, ensure_ascii=False)
        )
        payload_calls.append(
            {
                "id": call_id,
                "type": "function",
                "function": {"name": name, "arguments": raw},
            }
        )
    return {
        "choices": [
            {
                "finish_reason": "tool_calls",
                "message": {
                    "role": "assistant",
                    "content": None,
                    "tool_calls": payload_calls,
                },
            }
        ],
        "usage": {"prompt_tokens": 12, "completion_tokens": 4},
    }


def text_reply(content: str) -> dict[str, Any]:
    return {
        "choices": [
            {
                "finish_reason": "stop",
                "message": {"role": "assistant", "content": content},
            }
        ],
        "usage": {"prompt_tokens": 12, "completion_tokens": 4},
    }


def body_messages(body: Mapping[str, Any]) -> list[dict[str, Any]]:
    return [
        dict(item)
        for item in (body.get("messages") or [])
        if isinstance(item, Mapping)
    ]


def body_tools(body: Mapping[str, Any]) -> list[dict[str, Any]]:
    return [
        dict(item)
        for item in (body.get("tools") or [])
        if isinstance(item, Mapping)
    ]


def body_tool_names(body: Mapping[str, Any]) -> list[str]:
    return [
        str((item.get("function") or {}).get("name") or "")
        for item in body_tools(body)
    ]


def system_text(body: Mapping[str, Any]) -> str:
    messages = body_messages(body)
    if messages and messages[0].get("role") == "system":
        return str(messages[0].get("content") or "")
    return ""


def user_texts(body: Mapping[str, Any]) -> list[str]:
    return [
        str(item.get("content") or "")
        for item in body_messages(body)
        if item.get("role") == "user"
    ]


def last_user_text(body: Mapping[str, Any]) -> str:
    users = user_texts(body)
    return users[-1] if users else ""


def tool_results(body: Mapping[str, Any]) -> list[tuple[str, str]]:
    return [
        (
            str(item.get("tool_call_id") or ""),
            str(item.get("content") or ""),
        )
        for item in body_messages(body)
        if item.get("role") == "tool"
    ]


def assistant_tool_call_ids(body: Mapping[str, Any]) -> list[str]:
    ids: list[str] = []
    for item in body_messages(body):
        if item.get("role") != "assistant":
            continue
        for call in item.get("tool_calls") or []:
            if isinstance(call, Mapping):
                ids.append(str(call.get("id") or ""))
    return ids


def assistant_texts(body: Mapping[str, Any]) -> list[str]:
    return [
        str(item.get("content") or "")
        for item in body_messages(body)
        if item.get("role") == "assistant"
    ]


def declaration_tools(declaration: Any) -> list[dict[str, Any]]:
    return json.loads(json.dumps(declaration.tool_specs()))


def request_role(body: Mapping[str, Any]) -> str:
    system = system_text(body)
    names = body_tool_names(body)
    if system.startswith("You are Forgel's release requirements gate."):
        return REQUIREMENTS_GATE_SCENARIO
    if system == AUDIT_VERDICT_GATE_PROMPT:
        return VERDICT_GATE_SCENARIO
    if system == task_review.REVIEW_VERDICT_GATE_PROMPT:
        return QUALITY_CHECK_SCENARIO
    if system == AUDIT_PROMPT:
        return "auditor"
    users = user_texts(body)
    if any(
        "The release requirements review found these defects" in text
        for text in users
    ):
        return CORRECTION_SCENARIO
    if "produce_plan" in names:
        return "planner"
    if "submit_audit" in names:
        return "auditor"
    if "agree" in names and "return" in names:
        return VERDICT_GATE_SCENARIO
    if "submit_release_review" in names:
        return REQUIREMENTS_GATE_SCENARIO
    if "respec" in names:
        return CORRECTION_SCENARIO
    if "list_files" in names:
        return "requirements_writer"
    if system.startswith("You are Forgel's planner for exactly one project."):
        return "planner"
    return "other"


class StubModelService:
    """External model service stand-in over the native tool protocol."""

    def __init__(
        self,
        responder: Callable[[Mapping[str, Any]], Mapping[str, Any]],
    ) -> None:
        self.responder = responder
        self.requests: list[dict[str, Any]] = []
        self.errors: list[str] = []
        self._lock = threading.Lock()
        service = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, _format: str, *_args: Any) -> None:
                return

            def _send(self, code: int, payload: bytes) -> None:
                self.send_response(code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            def do_POST(self) -> None:  # noqa: N802 - HTTP method name
                length = int(self.headers.get("Content-Length") or 0)
                raw = self.rfile.read(length)
                try:
                    body = json.loads(raw.decode("utf-8"))
                    if not isinstance(body, dict):
                        raise ValueError("the request body is not an object")
                except Exception as exc:  # noqa: BLE001 - report the failure
                    with service._lock:
                        service.errors.append(
                            f"unreadable model request: {exc}"
                        )
                    self._send(
                        400,
                        json.dumps({"error": "unreadable request"}).encode(
                            "utf-8"
                        ),
                    )
                    return
                with service._lock:
                    service.requests.append(body)
                    try:
                        response = dict(service.responder(body))
                    except Exception as exc:  # noqa: BLE001 - reported
                        service.errors.append(
                            f"model service could not answer: "
                            f"{type(exc).__name__}: {exc}"
                        )
                        response = None
                if response is None:
                    self._send(
                        500,
                        json.dumps({"error": "stand-in failure"}).encode(
                            "utf-8"
                        ),
                    )
                    return
                self._send(
                    200, json.dumps(response, ensure_ascii=False).encode("utf-8")
                )

        self._server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self._server.daemon_threads = True
        self._thread = threading.Thread(
            target=self._server.serve_forever, daemon=True
        )

    @property
    def base_url(self) -> str:
        host, port = self._server.server_address[:2]
        return f"http://{host}:{port}/v1"

    def __enter__(self) -> "StubModelService":
        self._thread.start()
        return self

    def __exit__(self, *_exc: object) -> None:
        self._server.shutdown()
        self._server.server_close()
        self._thread.join(timeout=5)

    def fail(self, message: str) -> None:
        self.errors.append(message)

    def verify_declaration(
        self,
        body: Mapping[str, Any],
        role: str,
        declaration: Any,
    ) -> None:
        expected = declaration_tools(declaration)
        actual = body_tools(body)
        if actual != expected:
            names = body_tool_names(body)
            self.fail(
                f"{role} did not declare its stage actions natively: "
                f"declared tools were {names!r}"
            )
        elif body.get("tool_choice") != "auto":
            self.fail(
                f"{role} declared native tools without tool_choice auto"
            )

    def requests_for(self, role: str) -> list[dict[str, Any]]:
        return [
            body
            for body in self.requests
            if request_role(body) == role
        ]


def base_settings(tmp: Path) -> Settings:
    home = tmp / "home"
    home.mkdir(parents=True, exist_ok=True)
    return Settings(
        home=home,
        registry_path=ROOT / "registry" / "recipes.json",
        templates_path=ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=ROOT / "jurisdiction",
        qa_runtime="local",
        sandbox="local",
    )


def attach_single_repo(
    settings: Settings, ledger: Ledger, name: str
) -> tuple[dict[str, Any], ProjectLayout, Path]:
    project_id = create_project(
        settings, ledger, name, "A small local fixture.", mode="brownfield"
    )
    project = ledger.get_project(project_id)
    assert project is not None
    layout = ProjectLayout.detect(project["workspace"])
    set_entries(
        layout,
        [
            {
                "id": "main",
                "role": "application",
                "provider": "local",
                "url": "",
                "depends_on": [],
            }
        ],
    )
    repo = layout.repo_path("main")
    repo.mkdir(parents=True, exist_ok=True)
    (repo / "module.py").write_text("VALUE = 1\n", encoding="utf-8")
    return project, layout, repo


def model_client(settings: Settings, service: StubModelService) -> Any:
    environ = {
        "FORGEL_MODEL_MODE": "auto",
        "FORGEL_MODEL_BASE_URL": service.base_url,
        "FORGEL_MODEL_API_KEY": "planner-gates-e2e-key",
        "FORGEL_MODEL_RETRIES": "0",
        "FORGEL_MODEL_RETRY_BACKOFF": "0",
    }
    client = build_model_client(
        settings.home, environ=environ, log=lambda _message: None
    )
    assert client is not None
    assert bool(
        getattr(client, "supports_tools", False)
    ), "the configured model client does not report native tool support"
    return client


def record_owner_answer(layout: ProjectLayout) -> questions.Question:
    asked = questions.ask(
        layout,
        questions.PRODUCT,
        "Where does the data live?",
        [
            {"label": "Local file", "description": "One file next to the app"},
            {"label": "Server database", "description": "A server owns it"},
        ],
    )
    questions.answer(
        layout,
        asked.id,
        [],
        "Keep it in a local file beside the app.",
    )
    return asked


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        ["git", *args],
        cwd=str(repo),
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"git {' '.join(args)} failed: {result.stderr or result.stdout}"
        )
    return result


def _text_contains(body: Mapping[str, Any], marker: str) -> bool:
    return any(
        marker in str(item.get("content") or "")
        for item in body_messages(body)
    )


def run_release_requirements_gate(
    tmp: Path,
) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    settings = base_settings(tmp)
    ledger = Ledger(settings.db_path)
    try:
        _project, layout, _repo = attach_single_repo(
            settings, ledger, "Release gate native"
        )
        asked = record_owner_answer(layout)
        spec = dict(REVIEW_TASK_SPEC)
        declaration = specs.release_review_declaration()
        gate_calls: list[dict[str, Any]] = []
        probe = (
            "I will submit the review with "
            + json.dumps(
                {
                    "action": specs.RELEASE_REVIEW_CAPABILITY,
                    "sufficient": True,
                    "findings": [],
                    "coverage": [],
                }
            )
            + ".\n"
            + json.dumps(RELEASE_REVIEW_OK)
        )

        def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            role = request_role(body)
            if role != REQUIREMENTS_GATE_SCENARIO:
                service.fail(
                    f"the release gate scenario saw an unexpected model "
                    f"request for {role!r}"
                )
                return text_reply("unexpected request")
            gate_calls.append(body)
            service.verify_declaration(body, role, declaration)
            if len(gate_calls) == 1:
                return text_reply(probe)
            if len(gate_calls) == 2:
                if not _text_contains(
                    body, "Call one of the declared decision actions now."
                ):
                    service.fail(
                        "the native release gate did not re-ask after a "
                        "reply carrying action syntax and fixed JSON"
                    )
                return tool_reply(
                    [
                        (
                            "gate-bad",
                            "write_file",
                            {"path": "x.py", "content": "no"},
                        ),
                        (
                            "gate-page",
                            "context_page",
                            {"key": "spec:0", "page": 1},
                        ),
                    ]
                )
            if len(gate_calls) == 3:
                results = tool_results(body)
                if [call_id for call_id, _text in results] != [
                    "gate-bad",
                    "gate-page",
                ]:
                    service.fail(
                        "the release gate did not run the returned calls in "
                        f"order: {[call_id for call_id, _ in results]!r}"
                    )
                if results and not (
                    "call failed" in results[0][1]
                    and "write_file" in results[0][1]
                ):
                    service.fail(
                        "the release gate did not return a failed result "
                        f"for a disallowed call: {results[0][1]!r}"
                    )
                if results and "No health endpoint" not in results[1][1]:
                    service.fail(
                        "the release gate did not feed the context page "
                        f"back to the model: {results[1][1]!r}"
                    )
                return tool_reply(
                    [
                        (
                            "gate-final",
                            specs.RELEASE_REVIEW_CAPABILITY,
                            RELEASE_REVIEW_OK,
                        )
                    ]
                )
            service.fail(
                "the release gate asked for another turn after its final "
                "decision"
            )
            return text_reply("unexpected extra release gate turn")

        with StubModelService(responder) as service:
            client = model_client(settings, service)
            review = specs.review_release(
                layout,
                "Bring the project to M1",
                "One small step.",
                [spec],
                client,
                log=lambda _message: None,
            )
            checks.append(
                (
                    "the release requirements gate reaches the same review "
                    "through native structured calls",
                    review.sufficient
                    and review.findings == []
                    and review.coverage == RELEASE_REVIEW_OK["coverage"],
                    f"sufficient={review.sufficient} "
                    f"findings={len(review.findings)} "
                    f"coverage={len(review.coverage)}",
                )
            )
            checks.append(
                (
                    "the release requirements gate declares only its stage "
                    "actions natively and runs the returned calls in order",
                    not service.errors and len(gate_calls) == 3,
                    f"errors={service.errors} gate_turns={len(gate_calls)}",
                )
            )
            first = gate_calls[0] if gate_calls else {}
            prompt = "\n".join(user_texts(first))
            question_seen = (
                asked.id in prompt
                and "Where does the data live?" in prompt
                and "Keep it in a local file beside the app." in prompt
            )
            checks.append(
                (
                    "the release requirements gate sees every recorded owner "
                    "question and answer",
                    question_seen,
                    f"question_and_answer_in_prompt={question_seen}",
                )
            )
            if gate_calls:
                checks.append(
                    (
                        "the release requirements gate does not accept action "
                        "syntax in prose or fixed JSON while native calls "
                        "are available",
                        _text_contains(
                            gate_calls[1]
                            if len(gate_calls) > 1
                            else {},
                            "Call one of the declared decision actions now.",
                        )
                        and probe in "\n".join(
                            assistant_texts(
                                gate_calls[1]
                                if len(gate_calls) > 1
                                else {}
                            )
                        ),
                        "the gate asked again for a declared decision call",
                    )
                )
            checks.append(
                (
                    "the release requirements gate declared no foreign action",
                    sorted(body_tool_names(first))
                    == sorted(declaration.names)
                    and first.get("tools") == declaration_tools(declaration),
                    f"tools={body_tool_names(first)!r}",
                )
            )
    finally:
        ledger.close()
    return checks


REVIEW_TASK_SPEC = {
    "title": "Add a health endpoint",
    "summary": "Expose GET /health",
    "repo_id": "main",
    "problem": "No health endpoint",
    "outcome": "GET /health returns 200",
    "scope": ["the health endpoint"],
    "non_goals": [],
    "requirements": ["Expose a health check"],
    "acceptance": ["The health check reports readiness"],
    "constraints": [],
    "assumptions": [],
    "risks": [],
}


def run_planner_correction(tmp: Path) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    settings = base_settings(tmp)
    ledger = Ledger(settings.db_path)
    try:
        project, layout, _repo = attach_single_repo(
            settings, ledger, "Planner correction native"
        )
        asked = record_owner_answer(layout)
        correction_declaration = planner_correction_declaration()
        main_declaration = planner_declaration()
        writer_declaration = specs.requirements_writer_declaration()
        review_declaration = specs.release_review_declaration()
        correction_calls: list[dict[str, Any]] = []
        writer_calls = 0
        review_calls = 0
        probe = (
            "I will correct the plan with "
            + json.dumps(
                {
                    "action": "respec",
                    "respec": [
                        {"task": 0, "issue": REVIEW_FINDING_ISSUE}
                    ],
                }
            )
            + ".\n"
            + json.dumps(
                {
                    "plan_decision": "respec",
                    "respec": [{"task": 0, "issue": REVIEW_FINDING_ISSUE}],
                }
            )
        )

        def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            nonlocal writer_calls, review_calls
            role = request_role(body)
            if role == "planner":
                service.verify_declaration(body, role, main_declaration)
                return tool_reply([("plan-1", "produce_plan", PLAN)])
            if role == "requirements_writer":
                service.verify_declaration(body, role, writer_declaration)
                writer_calls += 1
                if writer_calls == 1:
                    return text_reply(json.dumps(SPEC))
                if writer_calls == 2:
                    return text_reply(json.dumps(REVISED_SPEC))
                service.fail(
                    "the requirements writer was called more often than "
                    "the respec correction needs"
                )
                return text_reply(json.dumps(REVISED_SPEC))
            if role == REQUIREMENTS_GATE_SCENARIO:
                service.verify_declaration(
                    body, role, review_declaration
                )
                review_calls += 1
                if review_calls == 1:
                    return tool_reply(
                        [
                            (
                                "review-1",
                                specs.RELEASE_REVIEW_CAPABILITY,
                                {
                                    "sufficient": False,
                                    "findings": [
                                        {
                                            "task": 0,
                                            "kind": "contradiction",
                                            "issue": REVIEW_FINDING_ISSUE,
                                        }
                                    ],
                                    "coverage": [],
                                },
                            )
                        ]
                    )
                if review_calls == 2:
                    return tool_reply(
                        [
                            (
                                "review-2",
                                specs.RELEASE_REVIEW_CAPABILITY,
                                {
                                    "sufficient": True,
                                    "findings": [],
                                    "coverage": [],
                                },
                            )
                        ]
                    )
                service.fail("the release review ran more than twice")
                return tool_reply(
                    [
                        (
                            "review-extra",
                            specs.RELEASE_REVIEW_CAPABILITY,
                            {
                                "sufficient": True,
                                "findings": [],
                                "coverage": [],
                            },
                        )
                    ]
                )
            if role == CORRECTION_SCENARIO:
                correction_calls.append(body)
                service.verify_declaration(
                    body, role, correction_declaration
                )
                if len(correction_calls) == 1:
                    return text_reply(probe)
                if len(correction_calls) == 2:
                    if not _text_contains(
                        body,
                        "Call one of the declared decision actions now.",
                    ):
                        service.fail(
                            "the native planner correction did not re-ask "
                            "after a reply carrying action syntax and fixed "
                            "JSON"
                        )
                    return tool_reply(
                        [
                            (
                                "correction-bad",
                                "write_file",
                                {"path": "x.py", "content": "no"},
                            )
                        ]
                    )
                if len(correction_calls) == 3:
                    results = tool_results(body)
                    if not results or "call failed" not in results[-1][1]:
                        service.fail(
                            "the planner correction did not receive a failed "
                            "result for a disallowed call"
                        )
                    return tool_reply(
                        [
                            (
                                "correction-final",
                                "respec",
                                {
                                    "respec": [
                                        {
                                            "task": 0,
                                            "issue": REVIEW_FINDING_ISSUE,
                                        }
                                    ]
                                },
                            )
                        ]
                    )
                service.fail(
                    "the planner correction asked for another turn after "
                    "its decision"
                )
                return text_reply("unexpected extra correction turn")
            service.fail(
                "the planner correction scenario saw an unexpected model "
                f"request for {role!r}"
            )
            return text_reply("unexpected request")

        with StubModelService(responder) as service:
            client = model_client(settings, service)
            result = plan_project(
                settings,
                ledger,
                project,
                "Bring the project to M1",
                client=client,
                log=lambda _message: None,
            )
            checks.append(
                (
                    "the planner correction reaches the same respec outcome "
                    "through native structured calls",
                    not result.paused
                    and not result.blocked
                    and len(result.tasks) == 1
                    and result.tasks[0].get("requirements")
                    == REVISED_SPEC["requirements"],
                    f"paused={result.paused} blocked={result.blocked} "
                    f"tasks={len(result.tasks)} "
                    f"requirements="
                    f"{result.tasks[0].get('requirements') if result.tasks else ''}",
                )
            )
            checks.append(
                (
                    "the planner correction declares only its stage actions "
                    "natively and runs the returned calls in order",
                    not service.errors and len(correction_calls) == 3,
                    f"errors={service.errors} "
                    f"correction_turns={len(correction_calls)}",
                )
            )
            first = correction_calls[0] if correction_calls else {}
            prompt = "\n".join(user_texts(first))
            question_seen = (
                asked.id in prompt
                and "Where does the data live?" in prompt
                and "Keep it in a local file beside the app." in prompt
            )
            checks.append(
                (
                    "the planner correction sees the recorded owner questions "
                    "and answers",
                    question_seen,
                    f"question_and_answer_in_prompt={question_seen}",
                )
            )
            checks.append(
                (
                    "the planner correction does not accept action syntax in "
                    "prose or fixed JSON while native calls are available",
                    _text_contains(
                        correction_calls[1]
                        if len(correction_calls) > 1
                        else {},
                        "Call one of the declared decision actions now.",
                    )
                    and probe
                    in "\n".join(
                        assistant_texts(
                            correction_calls[1]
                            if len(correction_calls) > 1
                            else {}
                        )
                    ),
                    "the correction asked again for a declared decision call",
                )
            )
            checks.append(
                (
                    "the planner correction declared no foreign action",
                    sorted(body_tool_names(first))
                    == sorted(correction_declaration.names)
                    and first.get("tools")
                    == declaration_tools(correction_declaration),
                    f"tools={body_tool_names(first)!r}",
                )
            )
    finally:
        ledger.close()
    return checks


def run_audit_verdict_gate(tmp: Path) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    settings = base_settings(tmp)
    ledger = Ledger(settings.db_path)
    try:
        project, layout, repo = attach_single_repo(
            settings, ledger, "Audit verdict gate native"
        )
        write_program(layout, "audit-verdict-gate", "")
        _git(repo, "init", "-q")
        _git(repo, "symbolic-ref", "HEAD", "refs/heads/main")
        (repo / "README.md").write_text("main\n", encoding="utf-8")
        _git(repo, "add", "-A")
        _git(
            repo,
            "-c",
            "user.name=Test",
            "-c",
            "user.email=test@example.com",
            "commit",
            "-q",
            "-m",
            "initial",
        )
        sha = _git(repo, "rev-parse", "HEAD").stdout.strip()
        release_id = "20261120120000_widget"
        task = create_task(
            layout,
            "Add a widget",
            ["Add a widget"],
            ["The widget is rendered"],
            repo_id="main",
            release_id=release_id,
            release_class="minor",
            summary="Adds a widget to the page",
        )
        update_task(
            layout,
            str(task["id"]),
            status="done",
            result={
                "acceptance": {
                    "status": "accepted",
                    "actor": "auto",
                    "at": "2026-11-20T00:00:00+00:00",
                    "notes": "",
                },
                "files_changed": [],
                "git": {"base": sha, "head": sha},
                "qa": {"status": "pass"},
                "review": {"status": "pass"},
            },
        )
        stored = get_task(layout, str(task["id"]))
        assert stored is not None
        release = plan_release(
            layout,
            project,
            release_id,
            title="Add a widget",
            request="Add a widget",
            release_class="minor",
            task_items=[stored],
            ledger=ledger,
            settings=settings,
        )
        gate_declaration = AUDIT_VERDICT_GATE_DECLARATION
        gate_calls: list[dict[str, Any]] = []
        auditor_bodies: list[dict[str, Any]] = []
        auditor_calls = 0
        probe = (
            "I will answer with "
            + json.dumps(
                {
                    "action": "return",
                    "reason": GATE_REASON,
                    "errors": [GATE_ERROR],
                }
            )
            + ".\n"
            + json.dumps(
                {
                    "decision": "agree",
                    "reason": "The audit result is correct.",
                    "errors": [],
                }
            )
        )
        audit_probe = (
            "I will answer with "
            + json.dumps(
                {
                    "action": "context_page",
                    "key": "observation",
                    "page": 1,
                }
            )
            + ".\n"
            + json.dumps(FAIL_AUDIT)
        )

        def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            nonlocal auditor_calls
            role = request_role(body)
            if role == "auditor":
                service.verify_declaration(body, role, AUDIT_DECLARATION)
                auditor_bodies.append(dict(body))
                auditor_calls += 1
                if auditor_calls == 1:
                    return text_reply(audit_probe)
                if auditor_calls == 2:
                    if not _text_contains(
                        body,
                        "not accepted while native tools are available",
                    ) or audit_probe not in "\n".join(
                        assistant_texts(body)
                    ):
                        service.fail(
                            "the release auditor did not re-ask after a "
                            "reply carrying action syntax and a fixed "
                            "structured answer in text"
                        )
                    return tool_reply(
                        [
                            (
                                "audit-bad",
                                "write_file",
                                {"path": "x.py", "content": "no"},
                            ),
                            (
                                "audit-page",
                                "context_page",
                                {"key": "observation", "page": 1},
                            ),
                        ]
                    )
                if auditor_calls == 3:
                    results = tool_results(body)
                    if [call_id for call_id, _text in results] != [
                        "audit-bad",
                        "audit-page",
                    ]:
                        service.fail(
                            "the release auditor did not run the returned "
                            f"calls in order: "
                            f"{[call_id for call_id, _ in results]!r}"
                        )
                    if results and not (
                        "call failed" in results[0][1]
                        and "write_file" in results[0][1]
                    ):
                        service.fail(
                            "the release auditor did not return a failed "
                            f"result for a disallowed call: {results[0][1]!r}"
                        )
                    if results and release_id not in results[1][1]:
                        service.fail(
                            "the release auditor did not feed the context "
                            f"page back to the model: {results[1][1]!r}"
                        )
                    return tool_reply(
                        [("audit-fail", "submit_audit", FAIL_AUDIT)]
                    )
                if auditor_calls == 4:
                    if not _text_contains(
                        body, "The audit verdict gate reviewed your audit"
                    ) or GATE_ERROR not in "\n".join(user_texts(body)):
                        service.fail(
                            "the auditor did not receive the gate's concrete "
                            "errors before re-submitting the audit result"
                        )
                    return tool_reply(
                        [("audit-pass", "submit_audit", PASS_AUDIT)]
                    )
                service.fail(
                    "the auditor was asked for more results than the gate "
                    "conversation needs"
                )
                return tool_reply(
                    [("audit-extra", "submit_audit", PASS_AUDIT)]
                )
            if role == VERDICT_GATE_SCENARIO:
                gate_calls.append(body)
                service.verify_declaration(body, role, gate_declaration)
                if system_text(body) != AUDIT_VERDICT_GATE_PROMPT:
                    service.fail(
                        "the verdict gate did not send its declared prompt"
                    )
                if len(gate_calls) == 1:
                    if "The widget has no test" not in last_user_text(body):
                        service.fail(
                            "the verdict gate did not receive the audit "
                            "result it judged"
                        )
                    return text_reply(probe)
                if len(gate_calls) == 2:
                    if not _text_contains(
                        body, "Call the agree or return tool now"
                    ):
                        service.fail(
                            "the native verdict gate did not re-ask after a "
                            "reply carrying action syntax and fixed JSON"
                        )
                    return tool_reply(
                        [
                            (
                                "gate-bad",
                                "write_file",
                                {"path": "x.py", "content": "no"},
                            ),
                            (
                                "gate-page",
                                "context_page",
                                {"key": "observation", "page": 1},
                            ),
                        ]
                    )
                if len(gate_calls) == 3:
                    results = tool_results(body)
                    if [call_id for call_id, _text in results] != [
                        "gate-bad",
                        "gate-page",
                    ]:
                        service.fail(
                            "the verdict gate did not run the returned calls "
                            f"in order: "
                            f"{[call_id for call_id, _ in results]!r}"
                        )
                    if results and not (
                        "call failed" in results[0][1]
                        and "write_file" in results[0][1]
                    ):
                        service.fail(
                            "the verdict gate did not return a failed result "
                            f"for a disallowed call: {results[0][1]!r}"
                        )
                    if results and release_id not in results[1][1]:
                        service.fail(
                            "the verdict gate did not feed the context page "
                            f"back to the model: {results[1][1]!r}"
                        )
                    return tool_reply(
                        [
                            (
                                "gate-return",
                                "return",
                                {
                                    "reason": GATE_REASON,
                                    "errors": [GATE_ERROR],
                                },
                            )
                        ]
                    )
                if len(gate_calls) == 4:
                    if "The widget has no test" in last_user_text(body):
                        service.fail(
                            "the returned audit result was asked again "
                            "without the corrected result"
                        )
                    return tool_reply(
                        [
                            (
                                "gate-agree",
                                "agree",
                                {
                                    "reason": "The audit result is correct.",
                                },
                            )
                        ]
                    )
                service.fail(
                    "the verdict gate asked for another turn after its "
                    "decision"
                )
                return text_reply("unexpected extra verdict gate turn")
            service.fail(
                "the audit verdict gate scenario saw an unexpected model "
                f"request for {role!r}"
            )
            return text_reply("unexpected request")

        with StubModelService(responder) as service:
            client = model_client(settings, service)
            passed = audit_release(
                settings,
                layout,
                project,
                dict(release),
                [stored],
                client,
                log=lambda _message: None,
                ledger=ledger,
            )
            recorded = load_release(layout, release_id) or {}
            audit = recorded.get("audit") or {}
            history = audit.get("verdict_gate_history") or []
            decisions = [entry.get("decision") for entry in history]
            checks.append(
                (
                    "the audit verdict gate accepts and returns audit results "
                    "through native structured calls with the same outcomes",
                    passed is True
                    and decisions == ["return", "agree"]
                    and history[0].get("errors") == [GATE_ERROR],
                    f"passed={passed} decisions={decisions!r} "
                    f"errors={history[0].get('errors') if history else None!r}",
                )
            )
            checks.append(
                (
                    "the audit verdict gate declares only its stage actions "
                    "natively and keeps its recorded-evidence rules",
                    not service.errors and len(gate_calls) == 4,
                    f"errors={service.errors} gate_turns={len(gate_calls)} "
                    f"auditor_turns={auditor_calls}",
                )
            )
            checks.append(
                (
                    "the audit verdict gate does not accept action syntax in "
                    "prose or fixed JSON while native calls are available",
                    _text_contains(
                        gate_calls[1] if len(gate_calls) > 1 else {},
                        "Call the agree or return tool now",
                    )
                    and probe
                    in "\n".join(
                        assistant_texts(
                            gate_calls[1] if len(gate_calls) > 1 else {}
                        )
                    ),
                    "the verdict gate asked again for a declared decision call",
                )
            )
            first = gate_calls[0] if gate_calls else {}
            checks.append(
                (
                    "the audit verdict gate declared no foreign action",
                    sorted(body_tool_names(first))
                    == sorted(gate_declaration.names)
                    and first.get("tools")
                    == declaration_tools(gate_declaration),
                    f"tools={body_tool_names(first)!r}",
                )
            )
            checks.append(
                (
                    "the audit verdict gate adds no findings and replaces "
                    "neither the audit nor the review",
                    audit.get("findings") == []
                    and len(release_tasks(layout, release_id)) == 1,
                    f"findings={audit.get('findings')!r} "
                    f"tasks={len(release_tasks(layout, release_id))}",
                )
            )
            first_auditor = auditor_bodies[0] if auditor_bodies else {}
            checks.append(
                (
                    "the release auditor declares only its stage actions "
                    "natively",
                    sorted(body_tool_names(first_auditor))
                    == sorted(AUDIT_DECLARATION.names)
                    and first_auditor.get("tools")
                    == declaration_tools(AUDIT_DECLARATION)
                    and first_auditor.get("tool_choice") == "auto",
                    f"tools={body_tool_names(first_auditor)!r}",
                )
            )
            second_auditor = (
                auditor_bodies[1] if len(auditor_bodies) > 1 else {}
            )
            checks.append(
                (
                    "the release auditor does not accept action syntax in "
                    "prose or a fixed structured answer in text while native "
                    "calls are available",
                    _text_contains(
                        second_auditor,
                        "not accepted while native tools are available",
                    )
                    and audit_probe
                    in "\n".join(assistant_texts(second_auditor)),
                    "the release auditor asked again for a declared "
                    "structured call",
                )
            )
            third_auditor = (
                auditor_bodies[2] if len(auditor_bodies) > 2 else {}
            )
            auditor_results = tool_results(third_auditor)
            checks.append(
                (
                    "the release auditor executes structured calls in order, "
                    "returns a failed result for an unknown call and feeds "
                    "the page back",
                    [call_id for call_id, _text in auditor_results]
                    == ["audit-bad", "audit-page"]
                    and "call failed" in auditor_results[0][1]
                    and "write_file" in auditor_results[0][1]
                    and release_id in auditor_results[1][1],
                    f"results={[call_id for call_id, _ in auditor_results]!r}",
                )
            )
            checks.append(
                (
                    "the release auditor reaches its verdict from the "
                    "submit_audit structured call",
                    audit.get("verdict") == "pass"
                    and audit.get("calls") == 4
                    and len(auditor_bodies) == 4,
                    f"verdict={audit.get('verdict')!r} "
                    f"calls={audit.get('calls')!r} "
                    f"turns={len(auditor_bodies)}",
                )
            )
    finally:
        ledger.close()
    return checks


class TextOnlyModelClient:
    """The real model client with native tool support unavailable."""

    supports_tools = False
    answers_local = True

    def __init__(self, inner: Any) -> None:
        self.inner = inner

    def complete(
        self,
        messages: Sequence[Any],
        model: str | None = None,
    ) -> str:
        return self.inner.complete(messages, model=model)


def _gate_verdict_view(decision: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "decision": decision.get("decision"),
        "reason": decision.get("reason"),
        "errors": list(decision.get("errors") or []),
        "retained_findings": list(decision.get("retained_findings") or []),
        "rejected_findings": list(decision.get("rejected_findings") or []),
        "evidence": decision.get("evidence"),
    }


def run_quality_check_verdict(tmp: Path) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    settings = base_settings(tmp)
    ledger = Ledger(settings.db_path)
    try:
        project, layout, _repo = attach_single_repo(
            settings, ledger, "Quality check verdict native"
        )
        task = create_task(
            layout,
            "Add a widget",
            ["Add a widget", "Save the widget"],
            ["The widget is rendered", "The widget is saved"],
            repo_id="main",
            release_id="20261120120000_widget",
            release_class="minor",
            summary="Adds a widget to the page",
        )
        stored = get_task(layout, str(task["id"])) or task
        parsed = {
            "verdict": "fail",
            "summary": "Saving the widget does not work.",
            "requirements": [
                {
                    "requirement": "The widget is rendered",
                    "verdict": "pass",
                    "note": "",
                },
                {
                    "requirement": "The widget is saved",
                    "verdict": "fail",
                    "note": "not saved",
                },
            ],
            "blocking": ["The change breaks the widget save"],
        }
        evidence = {
            "criteria": ["The widget is rendered", "The widget is saved"],
            "qa_status": "pass",
            "checks": [
                {
                    "criterion": "unit suite",
                    "command": "python3 -m unittest",
                    "verdict": "pass",
                    "exit_code": 0,
                }
            ],
        }
        declaration = task_review.REVIEW_VERDICT_GATE_DECLARATION
        findings = [
            {
                "index": 1,
                "supported": True,
                "reason": "The recorded failing criterion supports the finding.",
                "evidence": "recorded QA outcome pass and failing criterion",
            }
        ]
        gate_calls: list[dict[str, Any]] = []
        probe = (
            "I will answer with "
            + json.dumps(
                {
                    "action": "agree",
                    "reason": "The verdict is supported.",
                    "findings": findings,
                }
            )
            + ".\n"
            + json.dumps(
                {
                    "decision": "agree",
                    "reason": "The verdict is supported.",
                    "findings": findings,
                    "errors": [],
                }
            )
        )

        def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            if system_text(body) != task_review.REVIEW_VERDICT_GATE_PROMPT:
                service.fail(
                    "the quality check scenario saw an unexpected model "
                    f"request: {system_text(body)[:80]!r}"
                )
                return text_reply("unexpected request")
            gate_calls.append(body)
            service.verify_declaration(
                body, QUALITY_CHECK_SCENARIO, declaration
            )
            if len(gate_calls) == 1:
                return text_reply(probe)
            if len(gate_calls) == 2:
                if not _text_contains(
                    body, "Call the agree or return tool now."
                ):
                    service.fail(
                        "the native quality check gate did not re-ask after "
                        "a reply carrying action syntax and fixed JSON"
                    )
                return tool_reply(
                    [
                        (
                            "gate-bad",
                            "write_file",
                            {"path": "x.py", "content": "no"},
                        )
                    ]
                )
            if len(gate_calls) == 3:
                results = tool_results(body)
                if [call_id for call_id, _text in results] != ["gate-bad"]:
                    service.fail(
                        "the quality check gate did not return the failed "
                        f"call result: {results!r}"
                    )
                elif not (
                    "call failed" in results[0][1]
                    and "write_file" in results[0][1]
                ):
                    service.fail(
                        "the quality check gate did not refuse a disallowed "
                        f"call: {results[0][1]!r}"
                    )
                return tool_reply(
                    [
                        (
                            "gate-final",
                            "agree",
                            {
                                "reason": (
                                    "The recorded QA check passed and the "
                                    "blocking finding is supported."
                                ),
                                "findings": findings,
                            },
                        )
                    ]
                )
            service.fail(
                "the quality check gate asked for another turn after its "
                "final decision"
            )
            return text_reply("unexpected extra quality check turn")

        with StubModelService(responder) as service:
            client = model_client(settings, service)
            decision = task_review._review_verdict_gate(
                layout,
                stored,
                parsed,
                evidence,
                client,
                None,
                lambda _message: None,
            )
            checks.append(
                (
                    "the quality check gate reaches its verdict through "
                    "native structured calls with the same outcome",
                    decision.get("decision") == "agree"
                    and decision.get("calls") == 3
                    and [
                        entry.get("index")
                        for entry in (decision.get("retained_findings") or [])
                    ]
                    == [1],
                    f"decision={decision.get('decision')!r} "
                    f"calls={decision.get('calls')!r} "
                    f"retained="
                    f"{len(decision.get('retained_findings') or [])}",
                )
            )
            checks.append(
                (
                    "the quality check gate declares only its stage actions "
                    "natively and runs the returned calls in order",
                    not service.errors and len(gate_calls) == 3,
                    f"errors={service.errors} "
                    f"gate_turns={len(gate_calls)}",
                )
            )
            checks.append(
                (
                    "the quality check gate does not accept action syntax in "
                    "prose or fixed JSON while native calls are available",
                    _text_contains(
                        gate_calls[1] if len(gate_calls) > 1 else {},
                        "Call the agree or return tool now.",
                    )
                    and probe
                    in "\n".join(
                        assistant_texts(
                            gate_calls[1] if len(gate_calls) > 1 else {}
                        )
                    ),
                    "the gate asked again for a declared decision call",
                )
            )
            first = gate_calls[0] if gate_calls else {}
            checks.append(
                (
                    "the quality check gate declared no foreign action",
                    sorted(body_tool_names(first))
                    == sorted(declaration.names)
                    and first.get("tools")
                    == declaration_tools(declaration),
                    f"tools={body_tool_names(first)!r}",
                )
            )
        text_requests: list[dict[str, Any]] = []

        def text_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            text_requests.append(body)
            if body.get("tools"):
                service.fail(
                    "the text-only quality check gate was offered native tools"
                )
            return text_reply(
                json.dumps(
                    {
                        "decision": "agree",
                        "reason": (
                            "The recorded QA check passed and the blocking "
                            "finding is supported."
                        ),
                        "findings": findings,
                        "errors": [],
                    }
                )
            )

        with StubModelService(text_responder) as service:
            inner = model_client(settings, service)
            fallback = task_review._review_verdict_gate(
                layout,
                stored,
                parsed,
                evidence,
                TextOnlyModelClient(inner),
                None,
                lambda _message: None,
            )
        checks.append(
            (
                "the quality check gate reports the same verdict on the "
                "native and text paths",
                _gate_verdict_view(decision)
                == _gate_verdict_view(fallback),
                f"native={_gate_verdict_view(decision)} "
                f"text={_gate_verdict_view(fallback)}",
            )
        )
    finally:
        ledger.close()
    return checks


def run_completeness_decision(tmp: Path) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    settings = base_settings(tmp)
    ledger = Ledger(settings.db_path)
    try:
        project, layout, _repo = attach_single_repo(
            settings, ledger, "Completeness decision native"
        )
        release = {
            "id": "20261120120000_widget",
            "title": "Add a widget",
            "request": "Add a widget",
            "release_class": "minor",
        }
        window = ContextWindow(
            [
                Item(
                    "observation",
                    "the release record",
                    "Release 20261120120000_widget: Add a widget. "
                    "The required unit suite passed.",
                )
            ]
        )
        parsed = {
            "verdict": "fail",
            "summary": "The widget has no test.",
            "findings": [
                {
                    "kind": "requirement_gap",
                    "severity": "major",
                    "repo_id": "main",
                    "issue": "The widget has no test",
                    "suggestion": "Add a test that renders the widget",
                    "action": "new_task",
                    "task": {
                        "title": "Prove the widget renders",
                        "request": "The widget renders the saved value.",
                        "acceptance": [
                            "The rendered widget shows the value."
                        ],
                        "repo_id": "main",
                    },
                }
            ],
            "coverage": [],
        }
        evidence = {
            "required_checks": [
                {
                    "kind": "unit",
                    "command": "python3 -m unittest",
                    "exit_code": 0,
                }
            ],
            "tasks": [
                {
                    "id": "task-1",
                    "status": "done",
                    "acceptance": ["The widget is rendered"],
                    "qa_status": "pass",
                    "review_status": "pass",
                }
            ],
            "known_repos": ["main"],
        }
        declaration = release_train.AUDIT_VERDICT_GATE_DECLARATION
        findings = [
            {
                "index": 1,
                "supported": True,
                "reason": "The recorded evidence supports the finding.",
                "evidence": (
                    "recorded unit check and task acceptance evidence"
                ),
            }
        ]
        gate_calls: list[dict[str, Any]] = []
        probe = (
            "I will answer with "
            + json.dumps(
                {
                    "action": "return",
                    "reason": "The audit result is incorrect.",
                    "errors": ["The finding is unsupported."],
                }
            )
            + ".\n"
            + json.dumps(
                {
                    "decision": "agree",
                    "reason": "The audit result is correct.",
                    "findings": findings,
                    "errors": [],
                }
            )
        )

        def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            if system_text(body) != release_train.AUDIT_VERDICT_GATE_PROMPT:
                service.fail(
                    "the completeness decision scenario saw an unexpected "
                    f"model request: {system_text(body)[:80]!r}"
                )
                return text_reply("unexpected request")
            gate_calls.append(body)
            service.verify_declaration(
                body, COMPLETENESS_SCENARIO, declaration
            )
            if len(gate_calls) == 1:
                return text_reply(probe)
            if len(gate_calls) == 2:
                if not _text_contains(
                    body, "Call the agree or return tool now"
                ):
                    service.fail(
                        "the native completeness decision did not re-ask "
                        "after a reply carrying action syntax and fixed JSON"
                    )
                return tool_reply(
                    [
                        (
                            "gate-bad",
                            "write_file",
                            {"path": "x.py", "content": "no"},
                        ),
                        (
                            "gate-page",
                            "context_page",
                            {"key": "observation", "page": 1},
                        ),
                    ]
                )
            if len(gate_calls) == 3:
                results = tool_results(body)
                if [call_id for call_id, _text in results] != [
                    "gate-bad",
                    "gate-page",
                ]:
                    service.fail(
                        "the completeness decision did not run the returned "
                        f"calls in order: "
                        f"{[call_id for call_id, _ in results]!r}"
                    )
                elif not (
                    "call failed" in results[0][1]
                    and "write_file" in results[0][1]
                ):
                    service.fail(
                        "the completeness decision did not refuse a "
                        f"disallowed call: {results[0][1]!r}"
                    )
                elif release["id"] not in results[1][1]:
                    service.fail(
                        "the completeness decision did not feed the context "
                        f"page back to the model: {results[1][1]!r}"
                    )
                return tool_reply(
                    [
                        (
                            "gate-final",
                            "agree",
                            {
                                "reason": (
                                    "The audit finding is supported by the "
                                    "recorded evidence."
                                ),
                                "findings": findings,
                            },
                        )
                    ]
                )
            service.fail(
                "the completeness decision asked for another turn after "
                "its final decision"
            )
            return text_reply("unexpected extra completeness turn")

        with StubModelService(responder) as service:
            client = model_client(settings, service)
            decision = release_train._audit_verdict_gate(
                layout,
                project,
                release,
                window,
                "",
                parsed,
                evidence,
                client,
                None,
                lambda _message: None,
            )
            checks.append(
                (
                    "the completeness decision reaches the same decision "
                    "through native structured calls",
                    decision.get("decision") == "agree"
                    and decision.get("calls") == 3
                    and [
                        entry.get("index")
                        for entry in (decision.get("retained_findings") or [])
                    ]
                    == [1],
                    f"decision={decision.get('decision')!r} "
                    f"calls={decision.get('calls')!r} "
                    f"retained="
                    f"{len(decision.get('retained_findings') or [])}",
                )
            )
            checks.append(
                (
                    "the completeness decision declares only its stage "
                    "actions natively and runs the returned calls in order",
                    not service.errors and len(gate_calls) == 3,
                    f"errors={service.errors} "
                    f"gate_turns={len(gate_calls)}",
                )
            )
            checks.append(
                (
                    "the completeness decision does not accept action "
                    "syntax in prose or fixed JSON while native calls are "
                    "available",
                    _text_contains(
                        gate_calls[1] if len(gate_calls) > 1 else {},
                        "Call the agree or return tool now",
                    )
                    and probe
                    in "\n".join(
                        assistant_texts(
                            gate_calls[1] if len(gate_calls) > 1 else {}
                        )
                    ),
                    "the decision asked again for a declared action call",
                )
            )
            first = gate_calls[0] if gate_calls else {}
            checks.append(
                (
                    "the completeness decision declared no foreign action",
                    sorted(body_tool_names(first))
                    == sorted(declaration.names)
                    and first.get("tools")
                    == declaration_tools(declaration),
                    f"tools={body_tool_names(first)!r}",
                )
            )
        text_requests: list[dict[str, Any]] = []

        def text_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            text_requests.append(body)
            if body.get("tools"):
                service.fail(
                    "the text-only completeness decision was offered native "
                    "tools"
                )
            return text_reply(
                json.dumps(
                    {
                        "decision": "agree",
                        "reason": (
                            "The audit finding is supported by the recorded "
                            "evidence."
                        ),
                        "findings": findings,
                        "errors": [],
                    }
                )
            )

        with StubModelService(text_responder) as service:
            inner = model_client(settings, service)
            fallback = release_train._audit_verdict_gate(
                layout,
                project,
                release,
                window,
                "",
                parsed,
                evidence,
                TextOnlyModelClient(inner),
                None,
                lambda _message: None,
            )
        checks.append(
            (
                "the completeness decision reports the same decision on the "
                "native and text paths",
                _gate_verdict_view(decision)
                == _gate_verdict_view(fallback),
                f"native={_gate_verdict_view(decision)} "
                f"text={_gate_verdict_view(fallback)}",
            )
        )
    finally:
        ledger.close()
    return checks


def _selection_fixture(
    root: Path, name: str
) -> tuple[Settings, Ledger, dict[str, Any], ProjectLayout]:
    settings = base_settings(root)
    ledger = Ledger(settings.db_path)
    project, layout, _repo = attach_single_repo(settings, ledger, name)
    releases = (
        (
            "20260101000000_first_planned",
            "First pending release",
            {"depends_on": ["20260101000001_second_planned"]},
        ),
        (
            "20260101000001_second_planned",
            "Second pending release",
            {"continues": "Earlier work", "importance": "low"},
        ),
        (
            "20260101000002_third_planned",
            "Third pending release",
            {"importance": "high"},
        ),
    )
    for release_id, title, extra in releases:
        release = {
            "id": release_id,
            "project": project["id"],
            "title": title,
            "request": f"Request for {title}",
            "release_class": "minor",
            "plan_id": f"plan-{release_id}",
            "scope": {},
            "created_at": "2026-01-01T00:00:00+00:00",
            "status": "planned",
            "tasks": [],
            "repos": {},
            "audit": {
                "rounds": 0,
                "verdict": "",
                "summary": "",
                "report": "",
                "task_ids": [],
            },
            "control_push": {},
            "finalized_at": "",
            "detail": "",
        }
        release.update(extra)
        release_train.save_release(layout, release)
    return settings, ledger, project, layout


def _selection_record_view(record: Mapping[str, Any]) -> dict[str, Any]:
    chosen = record.get("chosen") or {}
    return {
        "status": record.get("status"),
        "source": record.get("source"),
        "criterion": record.get("criterion"),
        "reason": record.get("reason"),
        "applied": record.get("applied"),
        "chosen_id": chosen.get("id"),
        "chosen_title": chosen.get("title"),
        "offered": [
            (item.get("id"), item.get("title"), item.get("queue_position"))
            for item in record.get("offered") or []
        ],
    }


def run_selection_declared_action(
    tmp: Path,
) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    target_id = "20260101000001_second_planned"
    expected_criterion = "direct continuation"
    expected_reason = "Second pending release continues the preceding work."
    wrong_candidate = "release:20260101000002_third_planned"
    expected_offered = [
        "release:20260101000000_first_planned",
        "release:20260101000001_second_planned",
        "release:20260101000002_third_planned",
    ]
    declaration = selection.selection_declaration()
    native_requests: list[dict[str, Any]] = []
    text_requests: list[dict[str, Any]] = []
    native_errors: list[str] = []
    text_errors: list[str] = []
    record: dict[str, Any] = {}
    text_record: dict[str, Any] = {}

    settings, ledger, project, layout = _selection_fixture(
        tmp / "native", "Selection native"
    )
    try:
        probe_markup = (
            "<tool_call>"
            + json.dumps(
                {
                    "action": selection.SELECTION_DECISION,
                    "candidate": wrong_candidate,
                    "criterion": "queue order",
                }
            )
            + "</tool_call>"
        )
        probe_fixed = "I choose " + json.dumps(
            {
                "candidate": wrong_candidate,
                "criterion": "queue order",
                "reason": "A choice written in free text.",
            }
        ) + "."

        def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            native_requests.append(dict(body))
            if not system_text(body).startswith(
                "You are the selection agent."
            ):
                service.fail(
                    "the selection scenario saw an unexpected model request: "
                    f"{system_text(body)[:80]!r}"
                )
                return text_reply("unexpected request")
            service.verify_declaration(
                body, SELECTION_SCENARIO, declaration
            )
            turn = len(native_requests)
            if turn == 1:
                return text_reply(probe_markup)
            if turn == 2:
                if not _text_contains(body, "markup"):
                    service.fail(
                        "the native selection agent did not re-ask after a "
                        "reply carrying tool-call markup"
                    )
                return text_reply(probe_fixed)
            if turn == 3:
                if not _text_contains(
                    body, "Call one of the declared decision actions now."
                ):
                    service.fail(
                        "the native selection agent did not re-ask after a "
                        "fixed-form choice written in free text"
                    )
                if not any(
                    probe_fixed in text for text in assistant_texts(body)
                ):
                    service.fail(
                        "the fixed-form choice was not kept as an assistant "
                        "turn to be asked again"
                    )
                return tool_reply(
                    [
                        (
                            "selection-bad",
                            "write_file",
                            {"path": "x.py", "content": "no"},
                        ),
                        (
                            "selection-unoffered",
                            selection.SELECTION_DECISION,
                            {
                                "candidate": (
                                    "release:20260101000009_unknown"
                                ),
                                "criterion": "queue order",
                            },
                        ),
                    ]
                )
            if turn == 4:
                failures = dict(tool_results(body))
                if "call failed" not in failures.get("selection-bad", ""):
                    service.fail(
                        "the native selection agent did not refuse an action "
                        "outside its stage"
                    )
                if "call failed" not in failures.get(
                    "selection-unoffered", ""
                ):
                    service.fail(
                        "the native selection agent did not refuse a "
                        "candidate that was never offered"
                    )
                return tool_reply(
                    [
                        (
                            "selection-final",
                            selection.SELECTION_DECISION,
                            {
                                "candidate": target_id,
                                "criterion": expected_criterion,
                                "reason": expected_reason,
                            },
                        )
                    ]
                )
            service.fail(
                "the selection agent asked for another turn after its "
                "final decision"
            )
            return text_reply("unexpected extra selection turn")

        with StubModelService(responder) as service:
            client = model_client(settings, service)
            record = selection.run_selection(
                layout,
                client=client,
                log=lambda _message: None,
                ledger=ledger,
                project=project,
                settings=settings,
            )
            native_errors = list(service.errors)
    finally:
        ledger.close()

    chosen = record.get("chosen") or {}
    chosen_release = release_train.load_release(layout, target_id) or {}
    checks.append(
        (
            "the selection agent chooses by the recorded criteria through "
            "its declared action",
            record.get("status") == "selected"
            and chosen.get("id") == f"release:{target_id}"
            and record.get("criterion") == expected_criterion
            and record.get("reason") == expected_reason
            and record.get("source") == "model"
            and chosen_release.get("status") == "running",
            f"status={record.get('status')!r} "
            f"chosen={chosen.get('id')!r} "
            f"criterion={record.get('criterion')!r} "
            f"source={record.get('source')!r} "
            f"release_status={chosen_release.get('status')!r}",
        )
    )
    checks.append(
        (
            "the selection agent declares only its stage actions natively "
            "and its offered candidates keep the queue order",
            not native_errors
            and len(native_requests) == 4
            and body_tool_names(
                native_requests[0] if native_requests else {}
            )
            == [selection.SELECTION_DECISION]
            and [
                item.get("id") for item in record.get("offered") or []
            ]
            == expected_offered
            and [
                item.get("queue_position")
                for item in record.get("offered") or []
            ]
            == [1, 2, 3],
            f"errors={native_errors} "
            f"selection_turns={len(native_requests)} "
            f"tools="
            f"{body_tool_names(native_requests[0] if native_requests else {})!r} "
            f"offered={[item.get('id') for item in record.get('offered') or []]!r}",
        )
    )
    checks.append(
        (
            "the selection agent does not accept tool markup or a "
            "fixed-form choice while native calls are available",
            len(native_requests) >= 3
            and _text_contains(native_requests[1], "markup")
            and _text_contains(
                native_requests[2],
                "Call one of the declared decision actions now.",
            )
            and any(
                probe_fixed in text
                for text in assistant_texts(native_requests[2])
            ),
            "the fixed-form and markup replies were asked again",
        )
    )

    text_settings, text_ledger, text_project, text_layout = (
        _selection_fixture(tmp / "text", "Selection text")
    )
    try:
        def text_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            text_requests.append(dict(body))
            if body_tools(body):
                service.fail(
                    "the text-only selection agent was offered native tools"
                )
            if "Return exactly one JSON object and nothing else" not in (
                system_text(body)
            ):
                service.fail(
                    "the text-only selection agent did not receive the "
                    "free-text instruction"
                )
            return text_reply(
                json.dumps(
                    {
                        "candidate": target_id,
                        "criterion": expected_criterion,
                        "reason": expected_reason,
                    }
                )
            )

        with StubModelService(text_responder) as service:
            client = TextOnlyModelClient(
                model_client(text_settings, service)
            )
            text_record = selection.run_selection(
                text_layout,
                client=client,
                log=lambda _message: None,
                ledger=text_ledger,
                project=text_project,
                settings=text_settings,
            )
            text_errors = list(service.errors)
    finally:
        text_ledger.close()

    checks.append(
        (
            "the declared-action path and the free-text fallback record the "
            "same selection",
            not text_errors
            and len(text_requests) == 1
            and _selection_record_view(record)
            == _selection_record_view(text_record),
            f"errors={text_errors} text_turns={len(text_requests)} "
            f"native={_selection_record_view(record)} "
            f"text={_selection_record_view(text_record)}",
        )
    )
    return checks


CONVERTED_DEPENDENCY_INTENT = {"title": "Use weather", "summary": "Forecast"}
CONVERTED_DEPENDENCY_SPEC = {
    "title": "Use the weather service",
    "repo_id": "main",
    "external_dependencies": [
        {
            "name": "weather",
            "interface": "HTTP forecast",
            "docs": "docs/weather.md",
        }
    ],
}
CONVERTED_DEPENDENCY_REPORT = {
    "name": "weather",
    "mode": "direct",
    "interface": "local forecast fixture",
    "docs": "docs/weather.md",
    "evidence": "docs/weather.md declares the forecast contract",
    "stub": "",
}
CONVERTED_FINDINGS = [
    {
        "kind": "code_defect",
        "severity": "minor",
        "repo_id": "main",
        "issue": "the widget is never rendered",
        "suggestion": "render the widget",
    }
]
CONVERTED_REPLACEMENTS = [
    {
        "repo": "main",
        "path": "__init__.py",
        "from": "0.2.0-alpha.1",
        "to": "0.2.0",
    },
    {
        "repo": "main",
        "path": "pyproject.toml",
        "from": "0.2.0-alpha.1",
        "to": "0.2.0",
    },
]
CONVERTED_REVIEW_PASS = {
    "summary": "The change implements the requirements.",
    "requirements": [
        {"requirement": "It is done", "verdict": "pass", "note": ""}
    ],
    "blocking": [],
}
CONVERTED_REVIEW_PASS_TEXT = json.dumps(
    {
        "verdict": "pass",
        "summary": "The change implements the requirements.",
        "requirements": [
            {"requirement": "It is done", "verdict": "pass", "note": ""}
        ],
        "blocking": [],
    }
)


def _markup_probe(name: str, arguments: Mapping[str, Any]) -> str:
    return (
        "<tool_call>"
        + json.dumps({"action": name, **dict(arguments)})
        + "</tool_call>"
    )


def _converted_settings(base: Path) -> Settings:
    return base_settings(base / "settings")


def _converted_adoption_root(base: Path) -> Path:
    root = base / "repo"
    (root / "docs" / "program").mkdir(parents=True, exist_ok=True)
    (root / "docs" / "program" / "notes.md").write_text(
        "existing\n", encoding="utf-8"
    )
    (root / "e2e").mkdir(parents=True, exist_ok=True)
    (root / "e2e" / "check.py").write_text(
        "print('existing')\n", encoding="utf-8"
    )
    (root / "README.md").write_text("# demo\n", encoding="utf-8")
    return root


def _converted_adoption(base: Path) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    declaration = adopt_layout.adoption_declaration()
    expected = {"control": ".forgel/control", "e2e": "e2e-suite"}
    markup = _markup_probe(
        adopt_layout.ADOPTION_DECISION,
        {"control": ".forgel/from-markup", "e2e": "from-markup"},
    )
    fixed = json.dumps(
        {"control": ".forgel/from-fixed", "e2e": "from-fixed"}
    )
    native_root = _converted_adoption_root(base / "native")
    native_requests: list[dict[str, Any]] = []

    def native_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
        native_requests.append(dict(body))
        service.verify_declaration(
            body, CONVERTED_ROLES_SCENARIO + ":adoption", declaration
        )
        turn = len(native_requests)
        if turn == 1:
            return text_reply(markup)
        if turn == 2:
            if not _text_contains(body, "markup"):
                service.fail(
                    "the adoption role did not re-ask after a reply carrying "
                    "tool-call markup"
                )
            if markup not in "\n".join(assistant_texts(body)):
                service.fail(
                    "the adoption role did not keep the markup reply as an "
                    "assistant turn"
                )
            return text_reply(fixed)
        if turn == 3:
            if not _text_contains(body, "declared decision actions"):
                service.fail(
                    "the adoption role did not re-ask after a fixed JSON "
                    "action sentence"
                )
            if fixed not in "\n".join(assistant_texts(body)):
                service.fail(
                    "the adoption role did not keep the fixed JSON reply as "
                    "an assistant turn"
                )
            return tool_reply(
                [
                    (
                        "adopt-bad",
                        "write_file",
                        {"path": "x.py", "content": "no"},
                    )
                ]
            )
        if turn == 4:
            results = tool_results(body)
            if [call_id for call_id, _text in results] != ["adopt-bad"]:
                service.fail(
                    "the adoption role did not run the returned call and "
                    f"feed its result back: {results!r}"
                )
            elif not (
                "call failed" in results[0][1]
                and "write_file" in results[0][1]
            ):
                service.fail(
                    "the adoption role did not return a failed result for a "
                    f"disallowed call: {results[0][1]!r}"
                )
            return tool_reply(
                [("adopt-ok", adopt_layout.ADOPTION_DECISION, expected)]
            )
        service.fail("the adoption role asked for another turn after deciding")
        return text_reply("unexpected extra adoption turn")

    settings = _converted_settings(base / "native")
    with StubModelService(native_responder) as service:
        client = model_client(settings, service)
        chosen = adopt_layout.choose_paths(
            native_root, "model", client, log=lambda _message: None
        )
        native_errors = list(service.errors)
    checks.append(
        (
            "the adoption role declares only its stage action natively and "
            "reaches its path choice from structured calls",
            chosen == expected
            and not native_errors
            and len(native_requests) == 4
            and body_tool_names(
                native_requests[0] if native_requests else {}
            )
            in (
                [adopt_layout.ADOPTION_DECISION],
                ["context_page", adopt_layout.ADOPTION_DECISION],
            )
            and (native_requests[0] if native_requests else {}).get("tools")
            == declaration_tools(declaration),
            f"chosen={chosen!r} errors={native_errors} "
            f"turns={len(native_requests)} "
            f"tools={body_tool_names(native_requests[0] if native_requests else {})!r}",
        )
    )
    checks.append(
        (
            "the adoption role rejects tool markup, fixed JSON and a "
            "disallowed call while native calls are available",
            not native_errors
            and _text_contains(
                native_requests[1] if len(native_requests) > 1 else {},
                "markup",
            )
            and _text_contains(
                native_requests[2] if len(native_requests) > 2 else {},
                "declared decision actions",
            )
            and any(
                "call failed" in text
                and "write_file" in text
                for _call_id, text in tool_results(
                    native_requests[3] if len(native_requests) > 3 else {}
                )
            ),
            "the adoption role asked again and returned a failed result",
        )
    )

    limit_root = _converted_adoption_root(base / "limit")
    limit_requests: list[dict[str, Any]] = []

    def limit_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
        limit_requests.append(dict(body))
        service.verify_declaration(
            body, CONVERTED_ROLES_SCENARIO + ":adoption", declaration
        )
        if len(limit_requests) <= NO_LIMIT_ROUNDS:
            return text_reply(fixed)
        return tool_reply(
            [("adopt-final", adopt_layout.ADOPTION_DECISION, expected)]
        )

    with StubModelService(limit_responder) as service:
        client = model_client(settings, service)
        limit_choice = adopt_layout.choose_paths(
            limit_root, "model", client, log=lambda _message: None
        )
        limit_errors = list(service.errors)
    checks.append(
        (
            "the adoption role asks again for a structured answer without a "
            "counter or hard limit",
            limit_choice == expected
            and not limit_errors
            and len(limit_requests) == NO_LIMIT_ROUNDS + 1
            and all(
                _text_contains(request, "declared decision actions")
                for request in limit_requests[1:]
            ),
            f"chosen={limit_choice!r} errors={limit_errors} "
            f"turns={len(limit_requests)}",
        )
    )

    text_root = _converted_adoption_root(base / "text")
    text_requests: list[dict[str, Any]] = []

    def text_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
        text_requests.append(dict(body))
        if body_tools(body):
            service.fail("the text-only adoption role was offered native tools")
        if "Return exactly:" not in system_text(body):
            service.fail(
                "the text-only adoption role did not receive its free-text "
                "instruction"
            )
        return text_reply(json.dumps(expected))

    with StubModelService(text_responder) as service:
        inner = model_client(settings, service)
        fallback = adopt_layout.choose_paths(
            text_root,
            "model",
            TextOnlyModelClient(inner),
            log=lambda _message: None,
        )
        text_errors = list(service.errors)
    checks.append(
        (
            "the adoption role still reaches its choice through the textual "
            "path without native tools",
            fallback == expected
            and not text_errors
            and len(text_requests) == 1,
            f"chosen={fallback!r} errors={text_errors} "
            f"turns={len(text_requests)}",
        )
    )
    return checks


def _converted_dependency_fixture(
    base: Path, name: str
) -> tuple[Settings, Ledger, ProjectLayout]:
    settings = base_settings(base)
    ledger = Ledger(settings.db_path)
    project, layout, repo = attach_single_repo(settings, ledger, name)
    (repo / "docs").mkdir(exist_ok=True)
    (repo / "docs" / "weather.md").write_text(
        "Weather contract: GET /forecast\n", encoding="utf-8"
    )
    return settings, ledger, layout


def _converted_dependency(base: Path) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    declaration = dependencies.dependency_declaration()
    report = dict(CONVERTED_DEPENDENCY_REPORT)
    markup = _markup_probe(
        dependencies.DEPENDENCY_DECISION,
        {"dependencies": [report]},
    )
    fixed = json.dumps(
        {"action": dependencies.DEPENDENCY_DECISION, "dependencies": [report]}
    )

    def run_native(
        fixture_base: Path, name: str
    ) -> tuple[list[dict[str, str]], list[dict[str, Any]], list[str]]:
        settings, ledger, layout = _converted_dependency_fixture(
            fixture_base, name
        )
        try:
            requests: list[dict[str, Any]] = []

            def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
                requests.append(dict(body))
                service.verify_declaration(
                    body,
                    CONVERTED_ROLES_SCENARIO + ":dependency",
                    declaration,
                )
                turn = len(requests)
                if turn == 1:
                    return text_reply(markup)
                if turn == 2:
                    if not _text_contains(body, "markup"):
                        service.fail(
                            "the dependency role did not re-ask after a "
                            "reply carrying tool-call markup"
                        )
                    return text_reply(fixed)
                if turn == 3:
                    if not _text_contains(body, "declared decision actions"):
                        service.fail(
                            "the dependency role did not re-ask after a "
                            "fixed JSON action sentence"
                        )
                    return tool_reply(
                        [
                            (
                                "dep-bad",
                                "write_file",
                                {"path": "x.py", "content": "no"},
                            ),
                            (
                                "dep-read",
                                "read_file",
                                {"repo_id": "main", "path": "docs/weather.md"},
                            ),
                        ]
                    )
                if turn == 4:
                    results = tool_results(body)
                    if [call_id for call_id, _text in results] != [
                        "dep-bad",
                        "dep-read",
                    ]:
                        service.fail(
                            "the dependency role did not run the returned "
                            f"calls in order: {results!r}"
                        )
                    elif not (
                        "call failed" in results[0][1]
                        and "write_file" in results[0][1]
                    ):
                        service.fail(
                            "the dependency role did not return a failed "
                            f"result for a disallowed call: {results[0][1]!r}"
                        )
                    elif "Weather contract" not in results[1][1]:
                        service.fail(
                            "the dependency role did not feed the read "
                            f"result back: {results[1][1]!r}"
                        )
                    return tool_reply(
                        [
                            (
                                "dep-final",
                                dependencies.DEPENDENCY_DECISION,
                                {"dependencies": [report]},
                            )
                        ]
                    )
                service.fail(
                    "the dependency role asked for another turn after its "
                    "report"
                )
                return text_reply("unexpected extra dependency turn")

            with StubModelService(responder) as service:
                client = model_client(settings, service)
                result = dependencies.investigate(
                    layout,
                    CONVERTED_DEPENDENCY_INTENT,
                    CONVERTED_DEPENDENCY_SPEC,
                    client,
                    log=lambda _message: None,
                )
                errors = list(service.errors)
            return result, requests, errors
        finally:
            ledger.close()

    result, native_requests, native_errors = run_native(
        base / "native", "Converted dependency native"
    )
    checks.append(
        (
            "the dependency role declares only its stage actions natively "
            "and reaches its report from structured calls",
            len(result) == 1
            and result[0]["mode"] == report["mode"]
            and result[0]["evidence"] == report["evidence"]
            and not native_errors
            and len(native_requests) == 4
            and body_tool_names(
                native_requests[0] if native_requests else {}
            )
            == list(declaration.names),
            f"result={result!r} errors={native_errors} "
            f"turns={len(native_requests)}",
        )
    )
    checks.append(
        (
            "the dependency role rejects markup, fixed JSON and executes "
            "returned calls in order while native calls are available",
            not native_errors
            and _text_contains(
                native_requests[1] if len(native_requests) > 1 else {},
                "markup",
            )
            and _text_contains(
                native_requests[2] if len(native_requests) > 2 else {},
                "declared decision actions",
            )
            and [
                call_id
                for call_id, _text in tool_results(
                    native_requests[3] if len(native_requests) > 3 else {}
                )
            ]
            == ["dep-bad", "dep-read"],
            "the dependency role asked again and ran the calls in order",
        )
    )

    limit_settings, limit_ledger, limit_layout = (
        _converted_dependency_fixture(
            base / "limit", "Converted dependency limit"
        )
    )
    limit_requests: list[dict[str, Any]] = []
    try:

        def limit_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            limit_requests.append(dict(body))
            service.verify_declaration(
                body, CONVERTED_ROLES_SCENARIO + ":dependency", declaration
            )
            if len(limit_requests) <= NO_LIMIT_ROUNDS:
                return text_reply(fixed)
            return tool_reply(
                [
                    (
                        "dep-final",
                        dependencies.DEPENDENCY_DECISION,
                        {"dependencies": [report]},
                    )
                ]
            )

        with StubModelService(limit_responder) as service:
            client = model_client(limit_settings, service)
            limit_result = dependencies.investigate(
                limit_layout,
                CONVERTED_DEPENDENCY_INTENT,
                CONVERTED_DEPENDENCY_SPEC,
                client,
                log=lambda _message: None,
            )
            limit_errors = list(service.errors)
    finally:
        limit_ledger.close()
    checks.append(
        (
            "the dependency role asks again for a structured report without "
            "a counter or hard limit",
            len(limit_result) == 1
            and limit_result[0]["mode"] == report["mode"]
            and not limit_errors
            and len(limit_requests) == NO_LIMIT_ROUNDS + 1
            and all(
                _text_contains(request, "declared decision actions")
                for request in limit_requests[1:]
            ),
            f"result={limit_result!r} errors={limit_errors} "
            f"turns={len(limit_requests)}",
        )
    )

    text_settings, text_ledger, text_layout = _converted_dependency_fixture(
        base / "text", "Converted dependency text"
    )
    text_requests: list[dict[str, Any]] = []
    try:

        def text_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            text_requests.append(dict(body))
            if body_tools(body):
                service.fail(
                    "the text-only dependency role was offered native tools"
                )
            if "Inspect the repository, then return the dependency JSON." not in (
                last_user_text(body)
            ):
                service.fail(
                    "the text-only dependency role did not receive its "
                    "free-text instruction"
                )
            return text_reply(
                json.dumps({"dependencies": [report]})
            )

        with StubModelService(text_responder) as service:
            inner = model_client(text_settings, service)
            fallback = dependencies.investigate(
                text_layout,
                CONVERTED_DEPENDENCY_INTENT,
                CONVERTED_DEPENDENCY_SPEC,
                TextOnlyModelClient(inner),
                log=lambda _message: None,
            )
            text_errors = list(service.errors)
    finally:
        text_ledger.close()
    checks.append(
        (
            "the dependency role still reaches its report through the "
            "textual path without native tools",
            len(fallback) == 1
            and fallback[0]["mode"] == report["mode"]
            and fallback[0]["evidence"] == report["evidence"]
            and not text_errors
            and len(text_requests) == 1,
            f"result={fallback!r} errors={text_errors} "
            f"turns={len(text_requests)}",
        )
    )
    return checks


def _converted_repo_init_root(base: Path) -> Path:
    root = base / "repo"
    root.mkdir(parents=True, exist_ok=True)
    (root / "README.md").write_text("# demo\n", encoding="utf-8")
    return root


def _converted_repo_init(base: Path) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    declaration = repo_init.repo_init_declaration()
    fixed = json.dumps({"action": "done", "test": []})
    markup = _markup_probe("done", {"test": []})
    settings = _converted_settings(base / "native")
    root = _converted_repo_init_root(base / "native")
    requests: list[dict[str, Any]] = []

    def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
        requests.append(dict(body))
        service.verify_declaration(
            body, CONVERTED_ROLES_SCENARIO + ":repository init", declaration
        )
        turn = len(requests)
        if turn == 1:
            return text_reply(markup)
        if turn == 2:
            if not _text_contains(body, "markup"):
                service.fail(
                    "the repository-init role did not re-ask after a reply "
                    "carrying tool-call markup"
                )
            return text_reply(fixed)
        if turn == 3:
            if not _text_contains(body, "declared decision actions"):
                service.fail(
                    "the repository-init role did not re-ask after a fixed "
                    "JSON action sentence"
                )
            return tool_reply(
                [
                    (
                        "init-bad",
                        "edit_file",
                        {"path": "x.py", "content": "no"},
                    ),
                    ("init-list", "list_files", {}),
                ]
            )
        if turn == 4:
            results = tool_results(body)
            if [call_id for call_id, _text in results] != [
                "init-bad",
                "init-list",
            ]:
                service.fail(
                    "the repository-init role did not run the returned calls "
                    f"in order: {results!r}"
                )
            elif not (
                "call failed" in results[0][1]
                and "edit_file" in results[0][1]
            ):
                service.fail(
                    "the repository-init role did not return a failed result "
                    f"for a disallowed call: {results[0][1]!r}"
                )
            elif "README.md" not in results[1][1]:
                service.fail(
                    "the repository-init role did not feed the listing back: "
                    f"{results[1][1]!r}"
                )
            return tool_reply(
                [
                    (
                        "init-run",
                        "run",
                        {"command": ["python3", "-c", "pass"]},
                    )
                ]
            )
        if turn == 5:
            results = tool_results(body)
            if not any(
                call_id == "init-run" and "python3 -c pass" in text
                for call_id, text in results
            ):
                service.fail(
                    "the repository-init role did not run the command and "
                    f"feed its output back: {results!r}"
                )
            return tool_reply(
                [("init-done", "done", {"test": ["python3 -c pass"]})]
            )
        service.fail(
            "the repository-init role asked for another turn after its "
            "decision"
        )
        return text_reply("unexpected extra repository-init turn")

    with StubModelService(responder) as service:
        client = model_client(settings, service)
        accepted = repo_init.RepoInitAgent(
            client, "model", log=lambda _message: None
        ).commands(root, "main", allow_write=True)
        native_errors = list(service.errors)
    checks.append(
        (
            "the repository-init role declares only its stage actions "
            "natively and reaches its test gate from structured calls",
            accepted == ["python3 -c pass"]
            and not native_errors
            and len(requests) == 5
            and body_tool_names(requests[0] if requests else {})
            == list(declaration.names),
            f"accepted={accepted!r} errors={native_errors} "
            f"turns={len(requests)}",
        )
    )
    checks.append(
        (
            "the repository-init role rejects markup, fixed JSON and a "
            "disallowed call while native calls are available",
            not native_errors
            and _text_contains(
                requests[1] if len(requests) > 1 else {}, "markup"
            )
            and _text_contains(
                requests[2] if len(requests) > 2 else {},
                "declared decision actions",
            )
            and any(
                "call failed" in text and "edit_file" in text
                for _call_id, text in tool_results(
                    requests[3] if len(requests) > 3 else {}
                )
            ),
            "the repository-init role asked again and returned a failed result",
        )
    )

    limit_root = _converted_repo_init_root(base / "limit")
    limit_requests: list[dict[str, Any]] = []

    def limit_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
        limit_requests.append(dict(body))
        service.verify_declaration(
            body, CONVERTED_ROLES_SCENARIO + ":repository init", declaration
        )
        if len(limit_requests) <= NO_LIMIT_ROUNDS:
            return text_reply(fixed)
        return tool_reply(
            [
                (
                    "init-run",
                    "run",
                    {"command": ["python3", "-c", "pass"]},
                ),
                ("init-final", "done", {"test": ["python3 -c pass"]}),
            ]
        )

    with StubModelService(limit_responder) as service:
        client = model_client(settings, service)
        limit_accepted = repo_init.RepoInitAgent(
            client, "model", log=lambda _message: None
        ).commands(limit_root, "main", allow_write=True)
        limit_errors = list(service.errors)
    checks.append(
        (
            "the repository-init role asks again for a structured answer "
            "without a counter or hard limit",
            limit_accepted == ["python3 -c pass"]
            and not limit_errors
            and len(limit_requests) == NO_LIMIT_ROUNDS + 1
            and all(
                _text_contains(request, "declared decision actions")
                for request in limit_requests[1:]
            ),
            f"accepted={limit_accepted!r} errors={limit_errors} "
            f"turns={len(limit_requests)}",
        )
    )

    text_root = _converted_repo_init_root(base / "text")
    text_requests: list[dict[str, Any]] = []

    def text_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
        text_requests.append(dict(body))
        if body_tools(body):
            service.fail(
                "the text-only repository-init role was offered native tools"
            )
        if len(text_requests) == 1:
            return text_reply(
                json.dumps(
                    {
                        "action": "run",
                        "command": ["python3", "-c", "pass"],
                    }
                )
            )
        return text_reply(
            json.dumps(
                {"action": "done", "test": ["python3 -c pass"]}
            )
        )

    with StubModelService(text_responder) as service:
        inner = model_client(settings, service)
        fallback = repo_init.RepoInitAgent(
            TextOnlyModelClient(inner), "model", log=lambda _message: None
        ).commands(text_root, "main", allow_write=True)
        text_errors = list(service.errors)
    checks.append(
        (
            "the repository-init role still reaches its test gate through "
            "the textual path without native tools",
            fallback == ["python3 -c pass"]
            and not text_errors
            and len(text_requests) == 2,
            f"accepted={fallback!r} errors={text_errors} "
            f"turns={len(text_requests)}",
        )
    )
    return checks


def _converted_task_review_fixture(
    base: Path, name: str
) -> tuple[
    Settings,
    Ledger,
    dict[str, Any],
    ProjectLayout,
    dict[str, Any],
]:
    home = base / "home"
    home.mkdir(parents=True, exist_ok=True)
    settings = Settings(
        home=home,
        registry_path=ROOT / "registry" / "recipes.json",
        templates_path=ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=ROOT / "jurisdiction",
        qa_runtime="local",
        task_qa=True,
        task_review=True,
    )
    ledger = Ledger(settings.db_path)
    project_id = create_project(
        settings, ledger, name, "A demo project.", mode="brownfield"
    )
    project = ledger.get_project(project_id)
    assert project is not None
    layout = ProjectLayout.detect(project["workspace"])
    set_entries(
        layout,
        [
            {
                "id": "main",
                "role": "application",
                "provider": "local",
                "url": "",
                "depends_on": [],
            }
        ],
    )
    repo = layout.repo_path("main")
    repo.mkdir(parents=True, exist_ok=True)
    (repo / "app.py").write_text("value = 1\n", encoding="utf-8")
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "add", "-A")
    _git(
        repo,
        "-c",
        "user.name=Test",
        "-c",
        "user.email=test@example.com",
        "commit",
        "-q",
        "-m",
        "initial",
    )
    sha = _git(repo, "rev-parse", "HEAD").stdout.strip()
    layout.control.mkdir(parents=True, exist_ok=True)
    (layout.control / "environment.yaml").write_text(
        render_environment(Environment(image="python:3.12-slim")),
        encoding="utf-8",
    )
    task = create_task(
        layout,
        "Do it",
        ["Do it"],
        ["It is done"],
        repo_id="main",
        test_command=["python", "-c", "print('task')"],
    )
    update_task(
        layout,
        str(task["id"]),
        status="done",
        result={
            "summary": "implemented",
            "files_changed": ["app.py"],
            "git": {"base": sha, "head": sha},
        },
    )
    stored = get_task(layout, str(task["id"]))
    assert stored is not None
    return settings, ledger, project, layout, stored


def _converted_task_review_runs(
    base: Path,
) -> tuple[
    list[tuple[str, bool, str]],
    list[dict[str, Any]],
    list[dict[str, Any]],
]:
    checks: list[tuple[str, bool, str]] = []
    settings, ledger, project, layout, task = _converted_task_review_fixture(
        base / "native", "Converted task review native"
    )
    declaration = task_review.REVIEW_DECLARATION
    gate_declaration = task_review.REVIEW_VERDICT_GATE_DECLARATION
    fixed_verdict = CONVERTED_REVIEW_PASS_TEXT
    markup = _markup_probe("pass", CONVERTED_REVIEW_PASS)
    gate_fixed = json.dumps(
        {
            "decision": "agree",
            "reason": "The review verdict is correct.",
            "findings": [],
            "errors": [],
        }
    )
    reviewer_requests: list[dict[str, Any]] = []
    gate_requests: list[dict[str, Any]] = []

    def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
        system = system_text(body)
        if system == task_review.SYSTEM_PROMPT:
            reviewer_requests.append(dict(body))
            service.verify_declaration(
                body,
                CONVERTED_ROLES_SCENARIO + ":task reviewer",
                declaration,
            )
            turn = len(reviewer_requests)
            if turn <= NO_LIMIT_ROUNDS:
                if turn > 1 and not _text_contains(
                    body, "no review verdict"
                ):
                    service.fail(
                        "the task reviewer did not re-ask after an "
                        "unstructured verdict reply"
                    )
                return text_reply(fixed_verdict)
            if turn == NO_LIMIT_ROUNDS + 1:
                if not _text_contains(body, "no review verdict"):
                    service.fail(
                        "the task reviewer did not re-ask after a fixed JSON "
                        "verdict sentence"
                    )
                return text_reply(markup)
            if turn == NO_LIMIT_ROUNDS + 2:
                if not _text_contains(body, "tool-call markup"):
                    service.fail(
                        "the task reviewer did not re-ask after a reply "
                        "carrying tool-call markup"
                    )
                return tool_reply(
                    [
                        (
                            "review-bad",
                            "write_file",
                            {"path": "other.py", "content": "x = 1\n"},
                        )
                    ]
                )
            if turn == NO_LIMIT_ROUNDS + 3:
                results = tool_results(body)
                if not any(
                    "call failed" in text and "write_file" in text
                    for _call_id, text in results
                ):
                    service.fail(
                        "the task reviewer did not return a failed result "
                        f"for a disallowed call: {results!r}"
                    )
                return tool_reply(
                    [("review-pass", "pass", CONVERTED_REVIEW_PASS)]
                )
            service.fail(
                "the task reviewer asked for another turn after its verdict"
            )
            return text_reply("unexpected extra reviewer turn")
        if system == task_review.REVIEW_VERDICT_GATE_PROMPT:
            gate_requests.append(dict(body))
            service.verify_declaration(
                body,
                CONVERTED_ROLES_SCENARIO + ":quality check",
                gate_declaration,
            )
            turn = len(gate_requests)
            if turn <= NO_LIMIT_ROUNDS:
                if turn > 1 and not _text_contains(
                    body, "no gate decision"
                ):
                    service.fail(
                        "the quality check gate did not re-ask after an "
                        "unstructured decision reply"
                    )
                return text_reply(gate_fixed)
            if turn == NO_LIMIT_ROUNDS + 1:
                if not _text_contains(body, "no gate decision"):
                    service.fail(
                        "the quality check gate did not re-ask after a fixed "
                        "JSON decision sentence"
                    )
                return text_reply(
                    _markup_probe(
                        "agree",
                        {"reason": "The review verdict is correct."},
                    )
                )
            if turn == NO_LIMIT_ROUNDS + 2:
                if not _text_contains(body, "no gate decision"):
                    service.fail(
                        "the quality check gate did not re-ask after a reply "
                        "carrying tool-call markup"
                    )
                return tool_reply(
                    [
                        (
                            "gate-bad",
                            "write_file",
                            {"path": "x.py", "content": "no"},
                        )
                    ]
                )
            if turn == NO_LIMIT_ROUNDS + 3:
                results = tool_results(body)
                if not any(
                    "call failed" in text and "write_file" in text
                    for _call_id, text in results
                ):
                    service.fail(
                        "the quality check gate did not return a failed "
                        f"result for a disallowed call: {results!r}"
                    )
                return tool_reply(
                    [
                        (
                            "gate-agree",
                            "agree",
                            {"reason": "The review verdict is correct."},
                        )
                    ]
                )
            service.fail(
                "the quality check gate asked for another turn after its "
                "decision"
            )
            return text_reply("unexpected extra quality check turn")
        service.fail(
            "the task review scenario saw an unexpected model request: "
            f"{system[:80]!r}"
        )
        return text_reply("unexpected request")

    try:
        with StubModelService(responder) as service:
            client = model_client(settings, service)
            result = task_review.run_task_review(
                settings,
                ledger,
                project,
                task,
                client,
                log=lambda _message: None,
            )
            native_errors = list(service.errors)
    finally:
        ledger.close()
    stored = get_task(layout, str(task["id"])) or {}
    review = (stored.get("result") or {}).get("review") or {}
    expected_turns = NO_LIMIT_ROUNDS + 3
    checks.append(
        (
            "the task reviewer declares only its stage actions natively and "
            "reaches its verdict from structured calls",
            result.status == "pass"
            and not native_errors
            and len(reviewer_requests) == expected_turns
            and body_tool_names(reviewer_requests[0] if reviewer_requests else {})
            == list(declaration.names),
            f"status={result.status!r} errors={native_errors} "
            f"turns={len(reviewer_requests)} "
            f"tools="
            f"{body_tool_names(reviewer_requests[0] if reviewer_requests else {})!r}",
        )
    )
    checks.append(
        (
            "the task reviewer rejects markup and fixed JSON, refuses a "
            "disallowed call and asks again without a limit",
            not native_errors
            and len(reviewer_requests) == expected_turns
            and all(
                _text_contains(request, "no review verdict")
                for request in reviewer_requests[1:NO_LIMIT_ROUNDS]
            )
            and _text_contains(
                reviewer_requests[NO_LIMIT_ROUNDS],
                "no review verdict",
            )
            and _text_contains(
                reviewer_requests[NO_LIMIT_ROUNDS + 1],
                "tool-call markup",
            )
            and any(
                "call failed" in text and "write_file" in text
                for _call_id, text in tool_results(
                    reviewer_requests[NO_LIMIT_ROUNDS + 2]
                )
            ),
            f"turns={len(reviewer_requests)} "
            f"review={review.get('summary')!r}",
        )
    )
    checks.append(
        (
            "the quality check gate declares only its stage actions natively "
            "and reaches its decision from structured calls",
            review.get("status") == "pass"
            and (review.get("verdict_gate") or {}).get("decision") == "agree"
            and not native_errors
            and len(gate_requests) == expected_turns
            and body_tool_names(gate_requests[0] if gate_requests else {})
            == list(gate_declaration.names),
            f"decision="
            f"{(review.get('verdict_gate') or {}).get('decision')!r} "
            f"errors={native_errors} gate_turns={len(gate_requests)}",
        )
    )
    checks.append(
        (
            "the quality check gate rejects markup and fixed JSON, refuses a "
            "disallowed call and asks again without a limit",
            not native_errors
            and len(gate_requests) == expected_turns
            and all(
                _text_contains(request, "no gate decision")
                for request in gate_requests[1:NO_LIMIT_ROUNDS]
            )
            and _text_contains(
                gate_requests[NO_LIMIT_ROUNDS],
                "no gate decision",
            )
            and _text_contains(
                gate_requests[NO_LIMIT_ROUNDS + 1],
                "no gate decision",
            )
            and any(
                "call failed" in text and "write_file" in text
                for _call_id, text in tool_results(
                    gate_requests[NO_LIMIT_ROUNDS + 2]
                )
            ),
            f"gate_turns={len(gate_requests)}",
        )
    )
    return checks, reviewer_requests, gate_requests


def _converted_task_review(base: Path) -> list[tuple[str, bool, str]]:
    checks, native_reviewer, native_gate = _converted_task_review_runs(base)
    text_settings, text_ledger, text_project, _layout, text_task = (
        _converted_task_review_fixture(
            base / "text", "Converted task review text"
        )
    )
    text_requests: list[dict[str, Any]] = []
    gate_text_requests: list[dict[str, Any]] = []
    gate_agree = json.dumps(
        {
            "decision": "agree",
            "reason": "The review verdict is correct.",
            "findings": [],
            "errors": [],
        }
    )
    try:

        def text_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            if body_tools(body):
                service.fail(
                    "a text-only converted role was offered native tools"
                )
            system = system_text(body)
            if system == task_review.SYSTEM_PROMPT:
                text_requests.append(dict(body))
                if "Use the declared native tools" in last_user_text(body):
                    service.fail(
                        "the text-only reviewer received the native tool "
                        "instruction"
                    )
                return text_reply(CONVERTED_REVIEW_PASS_TEXT)
            if system == task_review.REVIEW_VERDICT_GATE_PROMPT:
                gate_text_requests.append(dict(body))
                if "Return the gate JSON now" not in last_user_text(body):
                    service.fail(
                        "the text-only quality check gate did not receive "
                        "its free-text instruction"
                    )
                return text_reply(gate_agree)
            service.fail(
                "the text-only task review saw an unexpected request: "
                f"{system[:80]!r}"
            )
            return text_reply("unexpected request")

        with StubModelService(text_responder) as service:
            inner = model_client(text_settings, service)
            fallback = task_review.run_task_review(
                text_settings,
                text_ledger,
                text_project,
                text_task,
                TextOnlyModelClient(inner),
                log=lambda _message: None,
            )
            text_errors = list(service.errors)
    finally:
        text_ledger.close()
    stored = get_task(_layout, str(text_task["id"])) or {}
    review = (stored.get("result") or {}).get("review") or {}
    checks.append(
        (
            "the task reviewer and the quality check gate still reach their "
            "results through the textual path without native tools",
            fallback.status == "pass"
            and review.get("status") == "pass"
            and (review.get("verdict_gate") or {}).get("decision") == "agree"
            and not text_errors
            and len(text_requests) == 1
            and len(gate_text_requests) == 1,
            f"status={fallback.status!r} errors={text_errors} "
            f"reviewer_turns={len(text_requests)} "
            f"gate_turns={len(gate_text_requests)}",
        )
    )
    checks.append(
        (
            "the task reviewer and the quality check gate declare only "
            "their stage actions natively",
            body_tool_names(native_reviewer[0] if native_reviewer else {})
            == list(task_review.REVIEW_DECLARATION.names)
            and body_tool_names(native_gate[0] if native_gate else {})
            == list(task_review.REVIEW_VERDICT_GATE_DECLARATION.names),
            f"reviewer_tools="
            f"{body_tool_names(native_reviewer[0] if native_reviewer else {})!r} "
            f"gate_tools="
            f"{body_tool_names(native_gate[0] if native_gate else {})!r}",
        )
    )
    return checks


def _converted_release_train(base: Path) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    declaration = release_train.AUDIT_REVIEW_DECLARATION
    findings = [dict(item) for item in CONVERTED_FINDINGS]
    fixed = json.dumps({"findings": findings})
    markup = _markup_probe("report_findings", {"findings": findings})
    settings = _converted_settings(base / "native")
    ledger = Ledger(settings.db_path)
    try:
        project, layout, _repo = attach_single_repo(
            settings, ledger, "Converted release train native"
        )
        requests: list[dict[str, Any]] = []

        def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            requests.append(dict(body))
            service.verify_declaration(
                body,
                CONVERTED_ROLES_SCENARIO + ":release train",
                declaration,
            )
            if system_text(body) != release_train.AUDIT_PROMPT:
                service.fail(
                    "the release train subagent did not receive its role "
                    "prompt"
                )
            turn = len(requests)
            if turn <= NO_LIMIT_ROUNDS:
                if turn > 1 and not _text_contains(
                    body, "not accepted while native tools are available"
                ):
                    service.fail(
                        "the release train subagent did not re-ask after a "
                        "fixed JSON answer"
                    )
                return text_reply(fixed)
            if turn == NO_LIMIT_ROUNDS + 1:
                if not _text_contains(
                    body, "not accepted while native tools are available"
                ):
                    service.fail(
                        "the release train subagent did not re-ask after a "
                        "fixed JSON answer"
                    )
                return text_reply(markup)
            if turn == NO_LIMIT_ROUNDS + 2:
                if not _text_contains(body, "tool-call markup"):
                    service.fail(
                        "the release train subagent did not re-ask after a "
                        "reply carrying tool-call markup"
                    )
                return tool_reply(
                    [
                        (
                            "train-bad",
                            "write_file",
                            {"path": "x.py", "content": "no"},
                        )
                    ]
                )
            if turn == NO_LIMIT_ROUNDS + 3:
                results = tool_results(body)
                if not any(
                    "call failed" in text and "unknown action" in text
                    for _call_id, text in results
                ):
                    service.fail(
                        "the release train subagent did not return a failed "
                        f"result for a disallowed call: {results!r}"
                    )
                return tool_reply(
                    [("train-ok", "report_findings", {"findings": findings})]
                )
            service.fail(
                "the release train subagent asked for another turn after "
                "its findings"
            )
            return text_reply("unexpected extra release train turn")

        messages = release_train._subagent_messages(
            "repository main; files: module.py", "diff text", native=True
        )
        with StubModelService(responder) as service:
            client = model_client(settings, service)
            raw = release_train._complete_review_subagent(
                layout,
                {"id": "release", "title": "Release"},
                messages,
                client,
            )
            native_errors = list(service.errors)
    finally:
        ledger.close()
    try:
        parsed = json.loads(raw)
    except (TypeError, json.JSONDecodeError):
        parsed = None
    checks.append(
        (
            "the release train subagent declares only its stage action "
            "natively and reaches its findings from structured calls",
            parsed == {"findings": findings}
            and not native_errors
            and len(requests) == NO_LIMIT_ROUNDS + 3
            and body_tool_names(requests[0] if requests else {})
            == list(declaration.names),
            f"parsed={parsed!r} errors={native_errors} "
            f"turns={len(requests)}",
        )
    )
    checks.append(
        (
            "the release train subagent rejects markup and fixed JSON, "
            "refuses a disallowed call and asks again without a limit",
            not native_errors
            and len(requests) == NO_LIMIT_ROUNDS + 3
            and all(
                _text_contains(
                    request, "not accepted while native tools are available"
                )
                for request in requests[1:NO_LIMIT_ROUNDS]
            )
            and _text_contains(
                requests[NO_LIMIT_ROUNDS],
                "not accepted while native tools are available",
            )
            and _text_contains(
                requests[NO_LIMIT_ROUNDS + 1], "tool-call markup"
            )
            and any(
                "call failed" in text and "unknown action" in text
                for _call_id, text in tool_results(
                    requests[NO_LIMIT_ROUNDS + 2]
                )
            ),
            f"turns={len(requests)}",
        )
    )

    text_settings = _converted_settings(base / "text")
    text_ledger = Ledger(text_settings.db_path)
    try:
        _project, text_layout, _repo = attach_single_repo(
            text_settings, text_ledger, "Converted release train text"
        )
        text_requests: list[dict[str, Any]] = []

        def text_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            text_requests.append(dict(body))
            if body_tools(body):
                service.fail(
                    "the text-only release train subagent was offered native "
                    "tools"
                )
            if "report_findings" in last_user_text(body):
                service.fail(
                    "the text-only release train subagent received the native "
                    "tool instruction"
                )
            return text_reply(fixed)

        text_messages = release_train._subagent_messages(
            "repository main; files: module.py", "diff text", native=False
        )
        with StubModelService(text_responder) as service:
            inner = model_client(text_settings, service)
            text_raw = release_train._complete_review_subagent(
                text_layout,
                {"id": "release", "title": "Release"},
                text_messages,
                TextOnlyModelClient(inner),
            )
            text_errors = list(service.errors)
    finally:
        text_ledger.close()
    try:
        text_parsed = json.loads(text_raw)
    except (TypeError, json.JSONDecodeError):
        text_parsed = None
    checks.append(
        (
            "the release train subagent still reaches its findings through "
            "the textual path without native tools",
            text_parsed == {"findings": findings}
            and not text_errors
            and len(text_requests) == 1,
            f"parsed={text_parsed!r} errors={text_errors} "
            f"turns={len(text_requests)}",
        )
    )
    return checks


def _converted_prerelease_fixture(
    base: Path, name: str
) -> tuple[Settings, ProjectLayout, dict[str, Any], Path]:
    settings = base_settings(base)
    repo = base / "fixture"
    repo.mkdir(parents=True, exist_ok=True)
    (repo / "pyproject.toml").write_text(
        '[project]\nname = "fixture"\nversion = "0.1.0"\n',
        encoding="utf-8",
    )
    (repo / "__init__.py").write_text(
        'MIN_ENGINE_VERSION = "0.2.0-alpha.1"\n', encoding="utf-8"
    )
    (repo / ".forgel").mkdir()
    (repo / ".forgel" / "project.json").write_text(
        json.dumps({"repos": []}), encoding="utf-8"
    )
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "add", "-A")
    _git(
        repo,
        "-c",
        "user.name=Test",
        "-c",
        "user.email=test@example.com",
        "commit",
        "-q",
        "-m",
        "initial",
    )
    origin = base / "origin.git"
    _git(base, "init", "--bare", "-q", "-b", "main", str(origin))
    _git(repo, "remote", "add", "origin", str(origin))
    _git(repo, "push", "-q", "origin", "main")
    layout = ProjectLayout.detect(repo)
    set_entries(
        layout,
        [
            {
                "id": "main",
                "role": "application",
                "provider": "local",
                "url": str(origin),
                "depends_on": [],
            }
        ],
    )
    write_program(layout, "fixture", "")
    release: dict[str, Any] = {
        "id": "release",
        "title": name,
        "repos": {"main": {"planned_version": "0.2.0"}},
    }
    prerelease.assign(
        settings,
        layout,
        release,
        {"repo_id": "main", "release_id": "release"},
        log=lambda _message: None,
    )
    return settings, layout, release, repo


def _converted_prerelease_files(repo: Path) -> tuple[str, str]:
    return (
        (repo / "pyproject.toml").read_text(encoding="utf-8"),
        (repo / "__init__.py").read_text(encoding="utf-8"),
    )


def _converted_prerelease(base: Path) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    declaration = prerelease.PRERELEASE_DECLARATION
    fixed = json.dumps({"replacements": CONVERTED_REPLACEMENTS})
    markup = _markup_probe(
        prerelease.PRERELEASE_DECISION,
        {"replacements": CONVERTED_REPLACEMENTS},
    )
    settings, layout, release, repo = _converted_prerelease_fixture(
        base / "native", "Converted prerelease native"
    )
    requests: list[dict[str, Any]] = []

    def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
        requests.append(dict(body))
        service.verify_declaration(
            body, CONVERTED_ROLES_SCENARIO + ":prerelease", declaration
        )
        if system_text(body) != prerelease.FINALIZER_NATIVE_PROMPT:
            service.fail(
                "the prerelease role did not receive its native role prompt"
            )
        turn = len(requests)
        if turn <= NO_LIMIT_ROUNDS:
            if turn > 1 and not _text_contains(
                body, "declared decision actions"
            ):
                service.fail(
                    "the prerelease role did not re-ask after a fixed JSON "
                    "answer"
                )
            return text_reply(fixed)
        if turn == NO_LIMIT_ROUNDS + 1:
            if not _text_contains(body, "declared decision actions"):
                service.fail(
                    "the prerelease role did not re-ask after a fixed JSON "
                    "answer"
                )
            return text_reply(markup)
        if turn == NO_LIMIT_ROUNDS + 2:
            if not _text_contains(body, "markup"):
                service.fail(
                    "the prerelease role did not re-ask after a reply "
                    "carrying tool-call markup"
                )
            return tool_reply(
                [
                    (
                        "pre-bad",
                        "write_file",
                        {"path": "pyproject.toml"},
                    )
                ]
            )
        if turn == NO_LIMIT_ROUNDS + 3:
            results = tool_results(body)
            if not any(
                "call failed" in text and "unknown action" in text
                for _call_id, text in results
            ):
                service.fail(
                    "the prerelease role did not return a failed result for "
                    f"a disallowed call: {results!r}"
                )
            return tool_reply(
                [
                    (
                        "pre-ok",
                        prerelease.PRERELEASE_DECISION,
                        {"replacements": CONVERTED_REPLACEMENTS},
                    )
                ]
            )
        service.fail(
            "the prerelease role asked for another turn after its decision"
        )
        return text_reply("unexpected extra prerelease turn")

    with StubModelService(responder) as service:
        client = model_client(settings, service)
        prerelease.finalize_versions(
            settings,
            layout,
            {"id": "p", "name": "fixture"},
            release,
            client,
            log=lambda _message: None,
        )
        native_errors = list(service.errors)
    pyproject_text, init_text = _converted_prerelease_files(repo)
    checks.append(
        (
            "the prerelease role declares only its stage action natively "
            "and reaches its replacements from structured calls",
            'version = "0.2.0"' in pyproject_text
            and 'MIN_ENGINE_VERSION = "0.2.0"' in init_text
            and release.get("versions_finalized") is True
            and release.get("version_replacements")
            == CONVERTED_REPLACEMENTS
            and not native_errors
            and len(requests) == NO_LIMIT_ROUNDS + 3
            and body_tool_names(requests[0] if requests else {})
            == list(declaration.names),
            f"errors={native_errors} turns={len(requests)} "
            f"replacements={release.get('version_replacements')!r}",
        )
    )
    checks.append(
        (
            "the prerelease role rejects markup and fixed JSON, refuses a "
            "disallowed call and asks again without a limit",
            not native_errors
            and len(requests) == NO_LIMIT_ROUNDS + 3
            and all(
                _text_contains(request, "declared decision actions")
                for request in requests[1:NO_LIMIT_ROUNDS]
            )
            and _text_contains(
                requests[NO_LIMIT_ROUNDS], "declared decision actions"
            )
            and _text_contains(requests[NO_LIMIT_ROUNDS + 1], "markup")
            and any(
                "call failed" in text and "unknown action" in text
                for _call_id, text in tool_results(
                    requests[NO_LIMIT_ROUNDS + 2]
                )
            ),
            f"turns={len(requests)}",
        )
    )

    text_settings, text_layout, text_release, text_repo = (
        _converted_prerelease_fixture(
            base / "text", "Converted prerelease text"
        )
    )
    text_requests: list[dict[str, Any]] = []

    def text_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
        text_requests.append(dict(body))
        if body_tools(body):
            service.fail("the text-only prerelease role was offered native tools")
        if "Return exactly one JSON object" not in system_text(body):
            service.fail(
                "the text-only prerelease role did not receive its free-text "
                "instruction"
            )
        return text_reply(json.dumps({"replacements": CONVERTED_REPLACEMENTS}))

    with StubModelService(text_responder) as service:
        inner = model_client(text_settings, service)
        prerelease.finalize_versions(
            text_settings,
            text_layout,
            {"id": "p", "name": "fixture"},
            text_release,
            TextOnlyModelClient(inner),
            log=lambda _message: None,
        )
        text_errors = list(service.errors)
    text_pyproject, text_init = _converted_prerelease_files(text_repo)
    checks.append(
        (
            "the prerelease role still reaches its replacements through the "
            "textual path without native tools",
            'version = "0.2.0"' in text_pyproject
            and 'MIN_ENGINE_VERSION = "0.2.0"' in text_init
            and text_release.get("versions_finalized") is True
            and text_release.get("version_replacements")
            == CONVERTED_REPLACEMENTS
            and not text_errors
            and len(text_requests) == 1,
            f"errors={text_errors} turns={len(text_requests)}",
        )
    )
    return checks


def _converted_watchdog(base: Path) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    declaration = watchdog.judge_declaration()
    context = watchdog.CallContext(
        kind="command", caller="converted roles", detail="sleep"
    )
    evidence = {
        "elapsed_seconds": 600,
        "pid": 1,
        "pids": [1],
        "process_tree": "pid 1 S 0:01 sleep",
        "log_path": "",
    }
    fixed = json.dumps(
        {"verdict": "hung", "reason": "written as a fixed JSON answer"}
    )
    markup = _markup_probe(
        watchdog.JUDGE_VERDICT,
        {"verdict": "hung", "reason": "written as markup"},
    )
    settings = _converted_settings(base / "native")
    requests: list[dict[str, Any]] = []

    def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
        requests.append(dict(body))
        service.verify_declaration(
            body, CONVERTED_ROLES_SCENARIO + ":watchdog judge", declaration
        )
        if system_text(body) != watchdog.JUDGE_NATIVE_PROMPT:
            service.fail(
                "the watchdog judge did not receive its native role prompt"
            )
        turn = len(requests)
        if turn <= NO_LIMIT_ROUNDS:
            return text_reply(fixed)
        if turn == NO_LIMIT_ROUNDS + 1:
            return text_reply(markup)
        if turn == NO_LIMIT_ROUNDS + 2:
            return tool_reply(
                [
                    (
                        "judge-bad",
                        "write_file",
                        {"path": "x", "content": "no"},
                    )
                ]
            )
        if turn == NO_LIMIT_ROUNDS + 3:
            results = tool_results(body)
            if not any(
                "call failed" in text and "unknown action" in text
                for _call_id, text in results
            ):
                service.fail(
                    "the watchdog judge did not return a failed result for "
                    f"a disallowed call: {results!r}"
                )
            return tool_reply(
                [
                    (
                        "judge-ok",
                        watchdog.JUDGE_VERDICT,
                        {"verdict": "alive", "reason": "still making progress"},
                    )
                ]
            )
        service.fail(
            "the watchdog judge asked for another turn after its verdict"
        )
        return text_reply("unexpected extra watchdog turn")

    with StubModelService(responder) as service:
        client = model_client(settings, service)
        diagnoser = watchdog.Diagnoser(
            client, model="model", log=lambda _message: None
        )
        rejected = [
            diagnoser(context, evidence)
            for _ in range(NO_LIMIT_ROUNDS + 1)
        ]
        verdict = diagnoser(context, evidence)
        native_errors = list(service.errors)
    checks.append(
        (
            "the watchdog judge declares only its stage actions natively and "
            "reaches its verdict from structured calls",
            isinstance(verdict, watchdog.Verdict)
            and not verdict.hung
            and verdict.reason == "still making progress"
            and not native_errors
            and len(requests) == NO_LIMIT_ROUNDS + 3
            and body_tool_names(requests[0] if requests else {})
            == list(declaration.names),
            f"verdict={verdict!r} errors={native_errors} "
            f"turns={len(requests)}",
        )
    )
    checks.append(
        (
            "the watchdog judge rejects markup and fixed JSON and asks again "
            "without a limit; a disallowed call receives a failed result",
            not native_errors
            and all(
                isinstance(item, watchdog.UnusableVerdict)
                for item in rejected
            )
            and len(rejected) == NO_LIMIT_ROUNDS + 1
            and any(
                "call failed" in text and "unknown action" in text
                for _call_id, text in tool_results(
                    requests[NO_LIMIT_ROUNDS + 2]
                )
            ),
            f"rejected={len(rejected)} "
            f"turns={len(requests)}",
        )
    )

    text_settings = _converted_settings(base / "text")
    text_requests: list[dict[str, Any]] = []

    def text_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
        text_requests.append(dict(body))
        if body_tools(body):
            service.fail(
                "the text-only watchdog judge was offered native tools"
            )
        if "Answer with one JSON object" not in system_text(body):
            service.fail(
                "the text-only watchdog judge did not receive its free-text "
                "instruction"
            )
        return text_reply(
            json.dumps({"verdict": "alive", "reason": "output is growing"})
        )

    with StubModelService(text_responder) as service:
        inner = model_client(text_settings, service)
        fallback = watchdog.Diagnoser(
            TextOnlyModelClient(inner),
            model="model",
            log=lambda _message: None,
        )(context, evidence)
        text_errors = list(service.errors)
    checks.append(
        (
            "the watchdog judge still reaches its verdict through the "
            "textual path without native tools",
            isinstance(fallback, watchdog.Verdict)
            and not fallback.hung
            and fallback.reason == "output is growing"
            and not text_errors
            and len(text_requests) == 1,
            f"verdict={fallback!r} errors={text_errors} "
            f"turns={len(text_requests)}",
        )
    )
    return checks


def _converted_candidate_fixture(
    base: Path,
    name: str,
    releases: Sequence[tuple[str, str, Mapping[str, Any]]],
) -> tuple[Settings, Ledger, dict[str, Any], ProjectLayout]:
    settings = base_settings(base)
    ledger = Ledger(settings.db_path)
    project, layout, _repo = attach_single_repo(settings, ledger, name)
    for release_id, title, extra in releases:
        release = {
            "id": release_id,
            "project": project["id"],
            "title": title,
            "request": f"Request for {title}",
            "release_class": "minor",
            "plan_id": f"plan-{release_id}",
            "scope": {},
            "created_at": "2026-01-01T00:00:00+00:00",
            "status": "planned",
            "tasks": [],
            "repos": {},
            "audit": {
                "rounds": 0,
                "verdict": "",
                "summary": "",
                "report": "",
                "task_ids": [],
            },
            "control_push": {},
            "finalized_at": "",
            "detail": "",
        }
        release.update(dict(extra))
        release_train.save_release(layout, release)
    return settings, ledger, project, layout


def _converted_selection_case(
    base: Path,
    name: str,
    releases: Sequence[tuple[str, str, Mapping[str, Any]]],
    chosen_release_id: str,
    criterion: str,
    expected_markers: Sequence[str],
    absent_markers: Sequence[str],
) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    declaration = selection.selection_declaration()
    settings, ledger, project, layout = _converted_candidate_fixture(
        base, name, releases
    )
    requests: list[dict[str, Any]] = []
    offered_expected = [
        f"release:{release_id}" for release_id, _title, _extra in releases
    ]
    try:

        def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            requests.append(dict(body))
            service.verify_declaration(
                body, CONVERTED_ROLES_SCENARIO + ":selection", declaration
            )
            if not system_text(body).startswith("You are the selection agent."):
                service.fail(
                    "the selection agent did not receive its role prompt"
                )
            prompt = "\n".join(user_texts(body))
            if "The offered candidates, in queue order" not in prompt:
                service.fail(
                    "the selection agent did not receive the offered "
                    "candidates in queue order"
                )
            for marker in expected_markers:
                if marker not in prompt:
                    service.fail(
                        "the selection agent did not receive the recorded "
                        f"information {marker!r}"
                    )
            for marker in absent_markers:
                if marker in prompt:
                    service.fail(
                        "the selection agent received information that must "
                        f"not be recorded: {marker!r}"
                    )
            return tool_reply(
                [
                    (
                        "select-ok",
                        selection.SELECTION_DECISION,
                        {
                            "candidate": f"release:{chosen_release_id}",
                            "criterion": criterion,
                            "reason": "The recorded information decides this.",
                        },
                    )
                ]
            )

        with StubModelService(responder) as service:
            client = model_client(settings, service)
            record = selection.run_selection(
                layout,
                client=client,
                log=lambda _message: None,
                ledger=ledger,
                project=project,
                settings=settings,
            )
            errors = list(service.errors)
    finally:
        ledger.close()
    chosen = record.get("chosen") or {}
    chosen_release = release_train.load_release(layout, chosen_release_id) or {}
    checks.append(
        (
            f"the selection agent chooses by the recorded info ({name})",
            record.get("status") == "selected"
            and chosen.get("id") == f"release:{chosen_release_id}"
            and record.get("criterion") == criterion
            and record.get("source") == "model"
            and chosen_release.get("status") == "running"
            and [
                item.get("id") for item in record.get("offered") or []
            ]
            == offered_expected
            and not errors
            and len(requests) == 1
            and body_tool_names(requests[0] if requests else {})
            == [selection.SELECTION_DECISION],
            f"status={record.get('status')!r} chosen={chosen.get('id')!r} "
            f"criterion={record.get('criterion')!r} errors={errors} "
            f"offered={[item.get('id') for item in record.get('offered') or []]!r}",
        )
    )
    return checks


def _converted_selection(base: Path) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    checks.extend(
        _converted_selection_case(
            base / "dependency",
            "Converted selection dependency",
            (
                (
                    "20260101000000_alpha",
                    "Alpha work",
                    {"depends_on": ["20260101000001_beta"]},
                ),
                ("20260101000001_beta", "Beta work", {}),
            ),
            chosen_release_id="20260101000001_beta",
            criterion="dependency-free",
            expected_markers=(
                "depends_on",
                "20260101000001_beta",
            ),
            absent_markers=(),
        )
    )
    checks.extend(
        _converted_selection_case(
            base / "continuation",
            "Converted selection continuation",
            (
                ("20260101000000_alpha", "Alpha work", {}),
                (
                    "20260101000001_beta",
                    "Beta work",
                    {"continues": "Earlier work"},
                ),
            ),
            chosen_release_id="20260101000001_beta",
            criterion="direct continuation",
            expected_markers=("continues", "Earlier work"),
            absent_markers=("depends_on",),
        )
    )
    checks.extend(
        _converted_selection_case(
            base / "importance",
            "Converted selection importance",
            (
                (
                    "20260101000000_alpha",
                    "Alpha work",
                    {"importance": "low"},
                ),
                (
                    "20260101000001_beta",
                    "Beta work",
                    {"importance": "high"},
                ),
            ),
            chosen_release_id="20260101000001_beta",
            criterion="importance",
            expected_markers=("importance", "high"),
            absent_markers=("depends_on", "continues"),
        )
    )
    checks.extend(
        _converted_selection_case(
            base / "queue",
            "Converted selection queue",
            (
                ("20260101000000_alpha", "Alpha work", {}),
                ("20260101000001_beta", "Beta work", {}),
            ),
            chosen_release_id="20260101000000_alpha",
            criterion="queue order",
            expected_markers=("Alpha work", "Beta work"),
            absent_markers=("depends_on", "continues", "importance"),
        )
    )

    declaration = selection.selection_declaration()
    target_id = "20260101000001_second_planned"
    criterion = "direct continuation"
    reason = "Second pending release continues the preceding work."
    fixed = json.dumps(
        {"candidate": target_id, "criterion": criterion, "reason": reason}
    )
    markup = _markup_probe(
        selection.SELECTION_DECISION,
        {"candidate": target_id, "criterion": criterion},
    )
    settings, ledger, project, layout = _selection_fixture(
        base / "native", "Converted selection native"
    )
    requests: list[dict[str, Any]] = []

    def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
        requests.append(dict(body))
        service.verify_declaration(
            body, CONVERTED_ROLES_SCENARIO + ":selection", declaration
        )
        turn = len(requests)
        if turn <= NO_LIMIT_ROUNDS:
            if turn > 1 and not _text_contains(
                body, "declared decision actions"
            ):
                service.fail(
                    "the selection agent did not re-ask after a fixed JSON "
                    "choice"
                )
            return text_reply(fixed)
        if turn == NO_LIMIT_ROUNDS + 1:
            if not _text_contains(body, "declared decision actions"):
                service.fail(
                    "the selection agent did not re-ask after a fixed JSON "
                    "choice"
                )
            return text_reply(markup)
        if turn == NO_LIMIT_ROUNDS + 2:
            if not _text_contains(body, "markup"):
                service.fail(
                    "the selection agent did not re-ask after a reply "
                    "carrying tool-call markup"
                )
            return tool_reply(
                [
                    (
                        "selection-bad",
                        "write_file",
                        {"path": "x.py", "content": "no"},
                    )
                ]
            )
        if turn == NO_LIMIT_ROUNDS + 3:
            results = tool_results(body)
            if not any(
                "call failed" in text and "write_file" in text
                for _call_id, text in results
            ):
                service.fail(
                    "the selection agent did not return a failed result for "
                    f"a disallowed call: {results!r}"
                )
            return tool_reply(
                [
                    (
                        "selection-final",
                        selection.SELECTION_DECISION,
                        {
                            "candidate": target_id,
                            "criterion": criterion,
                            "reason": reason,
                        },
                    )
                ]
            )
        service.fail(
            "the selection agent asked for another turn after its decision"
        )
        return text_reply("unexpected extra selection turn")

    try:
        with StubModelService(responder) as service:
            client = model_client(settings, service)
            record = selection.run_selection(
                layout,
                client=client,
                log=lambda _message: None,
                ledger=ledger,
                project=project,
                settings=settings,
            )
            native_errors = list(service.errors)
    finally:
        ledger.close()
    checks.append(
        (
            "the selection agent declares only its stage action natively "
            "and rejects markup and fixed JSON while asking again without a "
            "limit",
            record.get("status") == "selected"
            and (record.get("chosen") or {}).get("id")
            == f"release:{target_id}"
            and record.get("criterion") == criterion
            and not native_errors
            and len(requests) == NO_LIMIT_ROUNDS + 3
            and all(
                _text_contains(request, "declared decision actions")
                for request in requests[1:NO_LIMIT_ROUNDS + 2]
            )
            and any(
                "call failed" in text and "write_file" in text
                for _call_id, text in tool_results(
                    requests[NO_LIMIT_ROUNDS + 2]
                )
            ),
            f"status={record.get('status')!r} errors={native_errors} "
            f"turns={len(requests)}",
        )
    )

    text_settings, text_ledger, text_project, text_layout = _selection_fixture(
        base / "text", "Converted selection text"
    )
    text_requests: list[dict[str, Any]] = []
    try:

        def text_responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
            text_requests.append(dict(body))
            if body_tools(body):
                service.fail(
                    "the text-only selection agent was offered native tools"
                )
            if "Return exactly one JSON object and nothing else" not in (
                system_text(body)
            ):
                service.fail(
                    "the text-only selection agent did not receive its "
                    "free-text instruction"
                )
            return text_reply(fixed)

        with StubModelService(text_responder) as service:
            inner = model_client(text_settings, service)
            text_record = selection.run_selection(
                text_layout,
                client=TextOnlyModelClient(inner),
                log=lambda _message: None,
                ledger=text_ledger,
                project=text_project,
                settings=text_settings,
            )
            text_errors = list(service.errors)
    finally:
        text_ledger.close()
    checks.append(
        (
            "the selection agent still reaches its choice through the "
            "textual path without native tools",
            not text_errors
            and len(text_requests) == 1
            and _selection_record_view(record)
            == _selection_record_view(text_record),
            f"errors={text_errors} turns={len(text_requests)} "
            f"native={_selection_record_view(record)} "
            f"text={_selection_record_view(text_record)}",
        )
    )
    return checks


def _converted_audit_fixture(
    base: Path, name: str
) -> tuple[
    Settings,
    Ledger,
    dict[str, Any],
    ProjectLayout,
    dict[str, Any],
    dict[str, Any],
]:
    settings = base_settings(base)
    ledger = Ledger(settings.db_path)
    project, layout, repo = attach_single_repo(settings, ledger, name)
    write_program(layout, "converted-audit", "")
    _git(repo, "init", "-q")
    _git(repo, "symbolic-ref", "HEAD", "refs/heads/main")
    (repo / "README.md").write_text("main\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(
        repo,
        "-c",
        "user.name=Test",
        "-c",
        "user.email=test@example.com",
        "commit",
        "-q",
        "-m",
        "initial",
    )
    sha = _git(repo, "rev-parse", "HEAD").stdout.strip()
    release_id = "20261120120000_widget"
    task = create_task(
        layout,
        "Add a widget",
        ["Add a widget"],
        ["The widget is rendered"],
        repo_id="main",
        release_id=release_id,
        release_class="minor",
        summary="Adds a widget to the page",
    )
    update_task(
        layout,
        str(task["id"]),
        status="done",
        result={
            "acceptance": {
                "status": "accepted",
                "actor": "auto",
                "at": "2026-11-20T00:00:00+00:00",
                "notes": "",
            },
            "files_changed": [],
            "git": {"base": sha, "head": sha},
            "qa": {"status": "pass"},
            "review": {"status": "pass"},
        },
    )
    stored = get_task(layout, str(task["id"]))
    assert stored is not None
    release = plan_release(
        layout,
        project,
        release_id,
        title="Add a widget",
        request="Add a widget",
        release_class="minor",
        task_items=[stored],
        ledger=ledger,
        settings=settings,
    )
    return settings, ledger, project, layout, stored, release


def _converted_release_auditor_and_completeness(
    base: Path,
) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    declaration = release_train.AUDIT_DECLARATION
    gate_declaration = release_train.AUDIT_VERDICT_GATE_DECLARATION
    settings, ledger, project, layout, stored, release = (
        _converted_audit_fixture(base / "native", "Converted audit native")
    )
    release_id = str(release["id"])
    auditor_requests: list[dict[str, Any]] = []
    gate_requests: list[dict[str, Any]] = []
    gate_error = "Cover the rendered widget in the coverage matrix."
    gate_reason = "The audit result does not cover one acceptance criterion."
    pass_audit = dict(PASS_AUDIT)

    def responder(body: Mapping[str, Any]) -> Mapping[str, Any]:
        system = system_text(body)
        if system == AUDIT_PROMPT:
            auditor_requests.append(dict(body))
            service.verify_declaration(
                body, CONVERTED_ROLES_SCENARIO + ":release auditor", declaration
            )
            if len(auditor_requests) == 1:
                fixed = "I will answer with " + json.dumps(PASS_AUDIT)
                return text_reply(fixed)
            if len(auditor_requests) == 2:
                if not _text_contains(
                    body, "not accepted while native tools are available"
                ):
                    service.fail(
                        "the release auditor did not re-ask after a fixed "
                        "JSON audit sentence"
                    )
                return tool_reply(
                    [
                        (
                            "audit-bad",
                            "write_file",
                            {"path": "x.py", "content": "no"},
                        )
                    ]
                )
            if len(auditor_requests) == 3:
                results = tool_results(body)
                if not any(
                    "call failed" in text and "write_file" in text
                    for _call_id, text in results
                ):
                    service.fail(
                        "the release auditor did not return a failed result "
                        f"for a disallowed call: {results!r}"
                    )
                return tool_reply(
                    [("audit-pass", "submit_audit", pass_audit)]
                )
            service.fail(
                "the release auditor asked for another turn after its verdict"
            )
            return text_reply("unexpected extra auditor turn")
        if system == AUDIT_VERDICT_GATE_PROMPT:
            gate_requests.append(dict(body))
            service.verify_declaration(
                body,
                CONVERTED_ROLES_SCENARIO + ":completeness decision",
                gate_declaration,
            )
            if len(gate_requests) == 1:
                return text_reply(
                    "I will answer with "
                    + json.dumps(
                        {
                            "decision": "return",
                            "reason": gate_reason,
                            "errors": [gate_error],
                        }
                    )
                )
            if len(gate_requests) == 2:
                if not _text_contains(body, "Call the agree or return tool now"):
                    service.fail(
                        "the completeness decision did not re-ask after a "
                        "fixed JSON decision sentence"
                    )
                return tool_reply(
                    [
                        (
                            "gate-agree",
                            "agree",
                            {"reason": "The audit result is correct."},
                        )
                    ]
                )
            service.fail(
                "the completeness decision asked for another turn after its "
                "decision"
            )
            return text_reply("unexpected extra completeness turn")
        service.fail(
            "the converted audit scenario saw an unexpected model request: "
            f"{system[:80]!r}"
        )
        return text_reply("unexpected request")

    try:
        with StubModelService(responder) as service:
            client = model_client(settings, service)
            passed = release_train.audit_release(
                settings,
                layout,
                project,
                dict(release),
                [stored],
                client,
                log=lambda _message: None,
                ledger=ledger,
            )
            native_errors = list(service.errors)
    finally:
        ledger.close()
    recorded = release_train.load_release(layout, release_id) or {}
    audit = recorded.get("audit") or {}
    history = audit.get("verdict_gate_history") or []
    decisions = [entry.get("decision") for entry in history]
    checks.append(
        (
            "the release auditor declares only its stage actions natively, "
            "reaches its verdict from structured calls and refuses markup "
            "and fixed JSON",
            passed is True
            and audit.get("verdict") == "pass"
            and audit.get("calls") == 3
            and not native_errors
            and len(auditor_requests) == 3
            and body_tool_names(auditor_requests[0] if auditor_requests else {})
            == list(declaration.names)
            and _text_contains(
                auditor_requests[1] if len(auditor_requests) > 1 else {},
                "not accepted while native tools are available",
            )
            and any(
                "call failed" in text and "write_file" in text
                for _call_id, text in tool_results(
                    auditor_requests[2] if len(auditor_requests) > 2 else {}
                )
            ),
            f"passed={passed} verdict={audit.get('verdict')!r} "
            f"calls={audit.get('calls')!r} errors={native_errors} "
            f"turns={len(auditor_requests)}",
        )
    )
    checks.append(
        (
            "the completeness decision declares only its stage actions "
            "natively and reaches its decision from structured calls",
            decisions == ["agree"]
            and not native_errors
            and len(gate_requests) == 2
            and body_tool_names(gate_requests[0] if gate_requests else {})
            == list(gate_declaration.names)
            and _text_contains(
                gate_requests[1] if len(gate_requests) > 1 else {},
                "Call the agree or return tool now",
            ),
            f"decisions={decisions!r} errors={native_errors} "
            f"gate_turns={len(gate_requests)}",
        )
    )
    return checks


def run_converted_roles_native_tools(
    tmp: Path,
) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    checks.extend(_converted_adoption(tmp / "adoption"))
    checks.extend(_converted_dependency(tmp / "dependency"))
    checks.extend(_converted_repo_init(tmp / "repo_init"))
    checks.extend(_converted_task_review(tmp / "task_review"))
    checks.extend(_converted_release_train(tmp / "release_train"))
    checks.extend(_converted_prerelease(tmp / "prerelease"))
    checks.extend(_converted_watchdog(tmp / "watchdog"))
    checks.extend(_converted_selection(tmp / "selection"))
    checks.extend(
        _converted_release_auditor_and_completeness(tmp / "audit")
    )
    return checks


SCENARIO_RUNNERS: dict[
    str, Callable[[Path], list[tuple[str, bool, str]]]
] = {
    REQUIREMENTS_GATE_SCENARIO: run_release_requirements_gate,
    CORRECTION_SCENARIO: run_planner_correction,
    VERDICT_GATE_SCENARIO: run_audit_verdict_gate,
    QUALITY_CHECK_SCENARIO: run_quality_check_verdict,
    COMPLETENESS_SCENARIO: run_completeness_decision,
    SELECTION_SCENARIO: run_selection_declared_action,
    CONVERTED_ROLES_SCENARIO: run_converted_roles_native_tools,
}


def _scenario_passed(checks: list[tuple[str, bool, str]]) -> bool:
    return bool(checks) and all(ok for _name, ok, _detail in checks)


def _run_scenario(name: str) -> list[tuple[str, bool, str]]:
    runner = SCENARIO_RUNNERS[name]
    with tempfile.TemporaryDirectory(
        prefix=f"forgel-planner-gates-native-{name}-"
    ) as directory:
        return runner(Path(directory))


def _run_scenarios(
    selected: list[str],
) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    first: dict[str, list[tuple[str, bool, str]]] = {}
    for name in selected:
        test = f"{Path(__file__).name}::{name}"
        scenario_progress.start(test)
        try:
            result = _run_scenario(name)
        except Exception:  # noqa: BLE001 - reported as a failure
            result = [
                (
                    f"{name}: the scenario could be exercised",
                    False,
                    "the scenario could not be exercised: "
                    + traceback.format_exc(limit=5),
                )
            ]
        scenario_progress.finish(test, _scenario_passed(result))
        checks.extend(result)
        first[name] = result
    if selected:
        replay: dict[str, list[tuple[str, bool, str]]] = {}
        for name in reversed(selected):
            test = f"{Path(__file__).name}::{name}"
            scenario_progress.start(test)
            try:
                result = _run_scenario(name)
            except Exception:  # noqa: BLE001 - reported as a failure
                result = [
                    (
                        f"{name}: the scenario could be exercised",
                        False,
                        "the scenario could not be exercised: "
                        + traceback.format_exc(limit=5),
                    )
                ]
            scenario_progress.finish(test, _scenario_passed(result))
            replay[name] = result
        for name in selected:
            same = first[name] == replay[name]
            checks.append(
                (
                    f"{name}: repeated in another order gives the same outcome",
                    same,
                    f"first run: {first[name]}; repeated run: {replay[name]}",
                )
            )
    return checks


def report(checks: list[tuple[str, bool, str]]) -> int:
    print("=== PLANNER GATES NATIVE E2E ===")
    for name, ok, detail in checks:
        suffix = f" [{detail}]" if detail else ""
        print(f"{'PASS' if ok else 'FAIL'} {name}{suffix}")
    failed = [name for name, ok, _detail in checks if not ok]
    if not checks:
        print("FAIL no step was evaluated")
        return 1
    if failed:
        print("FAIL " + ", ".join(failed))
        return 1
    print("PASS planner gates native e2e is green")
    return 0


def main() -> int:
    checks: list[tuple[str, bool, str]] = []
    try:
        selected = scenario_selection(
            os.environ.get("FORGEL_E2E_SCENARIOS", "")
        )
        checks = _run_scenarios(selected)
    except Exception:  # noqa: BLE001 - report the failure, never crash
        checks.append(
            (
                "the planner gates native e2e run could be carried out",
                False,
                traceback.format_exc(limit=5),
            )
        )
    return report(checks)


if __name__ == "__main__":
    raise SystemExit(main())
