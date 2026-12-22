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
    questions,
    release_train,
    selection,
    specs,
    task_review,
)
from forgel.config import Settings  # noqa: E402
from forgel.context_window import ContextWindow, Item  # noqa: E402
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
SCENARIOS = (
    REQUIREMENTS_GATE_SCENARIO,
    CORRECTION_SCENARIO,
    VERDICT_GATE_SCENARIO,
    QUALITY_CHECK_SCENARIO,
    COMPLETENESS_SCENARIO,
    SELECTION_SCENARIO,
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


SCENARIO_RUNNERS: dict[
    str, Callable[[Path], list[tuple[str, bool, str]]]
] = {
    REQUIREMENTS_GATE_SCENARIO: run_release_requirements_gate,
    CORRECTION_SCENARIO: run_planner_correction,
    VERDICT_GATE_SCENARIO: run_audit_verdict_gate,
    QUALITY_CHECK_SCENARIO: run_quality_check_verdict,
    COMPLETENESS_SCENARIO: run_completeness_decision,
    SELECTION_SCENARIO: run_selection_declared_action,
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
