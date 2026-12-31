from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from typing import Any

from forgel.coding_tools import TOOL_NAMES as CODING_TOOLS
from forgel.config import Settings
from forgel.controller import (
    CONTEXT_PAGE_ACTION,
    DECISION_ACTIONS,
    INSPECTION_ACTIONS,
    OPERATIONS,
    STAGE_DECISION_OPERATIONS,
    ControllerError,
    controller_declaration,
    decide,
    decision_operations,
    release_action,
    task_action,
)
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import (
    ModelError,
    ModelMessage,
    ModelReply,
    ModelUnavailable,
    ScriptedModelClient,
    ToolCall,
)
from forgel.projects import create_project

REPO_ROOT = Path(__file__).resolve().parents[1]

INSPECTION_NAMES = {"list_files", "read_file", "search_files", "run"}


class _ToolClient:
    supports_tools = True
    answers_local = True

    def __init__(self, replies: list[ModelReply]) -> None:
        self.replies = list(replies)
        self.requests: list[tuple[list[ModelMessage], list[dict[str, Any]]]] = []
        self.complete_calls = 0
        self.last_usage: dict[str, Any] | None = None

    def complete(
        self, messages: list[ModelMessage], model: str | None = None
    ) -> str:
        self.complete_calls += 1
        raise AssertionError("a capable client must not take the text path")

    def complete_with_tools(
        self,
        messages: list[ModelMessage],
        tools: list[dict[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        self.requests.append((list(messages), list(tools)))
        if not self.replies:
            raise AssertionError("no native reply left")
        return self.replies.pop(0)


class _TextOnlyClient:
    supports_tools = False
    answers_local = True

    def __init__(self, responses: list[str]) -> None:
        self.responses = list(responses)
        self.requests: list[list[ModelMessage]] = []
        self.complete_calls = 0
        self.tool_calls = 0
        self.last_usage: dict[str, Any] | None = None

    def complete(
        self, messages: list[ModelMessage], model: str | None = None
    ) -> str:
        self.complete_calls += 1
        self.requests.append(list(messages))
        if not self.responses:
            raise AssertionError("no response left")
        return self.responses.pop(0)

    def complete_with_tools(
        self,
        messages: list[ModelMessage],
        tools: list[dict[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        self.tool_calls += 1
        raise AssertionError(
            "a client without tool support cannot call tools"
        )


class _Runner:
    def __init__(self) -> None:
        self.commands: list[list[str]] = []

    def run(self, command: list[str]) -> tuple[int, str]:
        self.commands.append(list(command))
        return 0, "RUN-EVIDENCE"


def _decision_call(
    call_id: str, operation: str, payload: dict[str, Any] | None = None
) -> ToolCall:
    return ToolCall(
        call_id,
        operation,
        json.dumps(payload or {}, ensure_ascii=False),
    )


class ControllerNativeTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.settings = Settings(
            home=Path(self._tmp.name),
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        project_id = create_project(
            self.settings, self.ledger, "controller native", "A brief."
        )
        self.project = self.ledger.get_project(project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])

    def _decide(
        self,
        client: Any,
        stage: str = "task_failure",
        context: dict[str, Any] | None = None,
        runner: Any | None = None,
    ):
        return decide(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            stage,
            context
            or {"failure": {"kind": "code", "message": "the test failed"}},
            client,
            log=lambda _m: None,
            runner=runner,
        )

    # --------------------------------------------------------- declarations

    def test_each_decision_action_at_a_stop_produces_that_decision(
        self,
    ) -> None:
        cases = [
            (
                "task_failure",
                "rework",
                {
                    "reason": "the test is missing",
                    "feedback": ["Add the test for the new branch"],
                    "args": {"task_id": "task-1"},
                },
            ),
            (
                "task_progress",
                "finish",
                {"reason": "the work meets the task", "summary": "done"},
            ),
            (
                "release_audit",
                "release_audit",
                {"reason": "audit now", "release_id": "rel-1"},
            ),
            (
                "dependency_blocked",
                "respec",
                {"issue": "the dependency is not external"},
            ),
            (
                "task_failure",
                "ask_user",
                {"question": "Which repository holds the service?"},
            ),
        ]
        for stage, operation, payload in cases:
            with self.subTest(stage=stage, operation=operation):
                client = _ToolClient(
                    [
                        ModelReply(
                            "",
                            (_decision_call("c1", operation, payload),),
                        )
                    ]
                )
                decision = self._decide(client, stage=stage)
                self.assertEqual(decision.operation, operation)
                self.assertEqual(
                    decision.reason, payload.get("reason", "")
                )
                self.assertEqual(
                    decision.feedback, payload.get("feedback", [])
                )
                self.assertEqual(
                    decision.issue, payload.get("issue", "")
                )
                self.assertEqual(
                    decision.question, payload.get("question", "")
                )
                self.assertEqual(
                    decision.release_id, payload.get("release_id", "")
                )
                self.assertEqual(
                    decision.args, payload.get("args", {})
                )
                self.assertEqual(len(client.requests), 1)
                self.assertEqual(client.complete_calls, 0)
                sent_tools = client.requests[0][1]
                self.assertEqual(
                    sent_tools, controller_declaration(stage).tool_specs()
                )
                offered = {
                    tool["function"]["name"] for tool in sent_tools
                }
                self.assertIn(operation, offered)

    def test_declared_sets_hold_only_controller_actions(self) -> None:
        chat_only = {"drive", "release_stop"}
        for stage in STAGE_DECISION_OPERATIONS:
            with self.subTest(stage=stage):
                declaration = controller_declaration(stage)
                names = set(declaration.names)
                decisions = set(decision_operations(stage))
                self.assertEqual(
                    decisions,
                    names - INSPECTION_NAMES - {"context_page"},
                )
                self.assertEqual(
                    decisions,
                    {
                        name
                        for name in names
                        if name in DECISION_ACTIONS
                    },
                )
                self.assertTrue(decisions <= set(OPERATIONS))
                self.assertEqual(
                    names & INSPECTION_NAMES, INSPECTION_NAMES
                )
                self.assertIn("context_page", names)
                self.assertTrue(
                    names.isdisjoint(
                        CODING_TOOLS - INSPECTION_NAMES - {"context_page"}
                    )
                )
                self.assertTrue(decisions.isdisjoint(CODING_TOOLS))
                self.assertTrue(decisions.isdisjoint(chat_only))
                self.assertEqual(
                    {action.name for action in INSPECTION_ACTIONS},
                    INSPECTION_NAMES,
                )
                self.assertEqual(
                    CONTEXT_PAGE_ACTION.name, "context_page"
                )
                for action in declaration.actions:
                    self.assertTrue(action.description.strip())
                    self.assertTrue(
                        set(action.required) <= set(action.properties),
                        action.name,
                    )

    def test_no_stage_offers_accept_and_rework_stays_offered(self) -> None:
        self.assertNotIn("accept", OPERATIONS)
        for stage in STAGE_DECISION_OPERATIONS:
            with self.subTest(stage=stage):
                self.assertNotIn("accept", decision_operations(stage))
                self.assertNotIn(
                    "accept", controller_declaration(stage).names
                )
        for stage in (
            "task_progress",
            "task_failure",
            "release_failed_task",
        ):
            with self.subTest(stage=stage):
                self.assertIn("rework", decision_operations(stage))

    def test_native_prompt_asks_for_declared_actions_not_json(self) -> None:
        native_client = _ToolClient(
            [
                ModelReply(
                    "",
                    (_decision_call("c1", "stop", {"reason": "done"}),),
                )
            ]
        )
        self._decide(native_client)
        system = native_client.requests[0][0][0]
        self.assertEqual(system.role, "system")
        self.assertIn("provided tools", system.content)
        self.assertNotIn("Return JSON only", system.content)
        self.assertNotIn("Return exactly one JSON object", system.content)
        user = native_client.requests[0][0][1]
        self.assertIn("declared natively", user.content)

        text_client = _TextOnlyClient(
            [json.dumps({"operation": "stop", "reason": "done"})]
        )
        self._decide(text_client)
        self.assertIn(
            "Return exactly one JSON object",
            text_client.requests[0][0].content,
        )

    def test_declared_sets_never_offer_another_stage_action(self) -> None:
        failure = set(decision_operations("task_failure"))
        progress = set(decision_operations("task_progress"))
        for decisions in (failure, progress):
            self.assertFalse(
                any(name.startswith("release_") for name in decisions)
            )
        self.assertFalse({"continue", "finish"} & failure)
        self.assertTrue({"continue", "finish"} <= progress)
        release = set(decision_operations("release_failed_task"))
        self.assertFalse(
            {"continue", "finish", "task_qa", "task_process", "run_task"}
            & release
        )
        self.assertTrue(
            all(not name.startswith("release_") for name in release)
        )
        self.assertIn(
            "release_audit", set(decision_operations("release_audit"))
        )
        self.assertEqual(
            set(decision_operations("dependency_blocked")),
            {"respec", "ask_user", "block", "stop"},
        )

    def test_inspection_actions_declare_the_information_they_need(
        self,
    ) -> None:
        declaration = controller_declaration("task_failure")
        specs = {
            tool["function"]["name"]: tool["function"]
            for tool in declaration.tool_specs()
        }
        expected = {
            "list_files": {"repo_id", "path", "reason"},
            "read_file": {
                "repo_id",
                "path",
                "offset",
                "limit",
                "page",
                "reason",
            },
            "search_files": {
                "repo_id",
                "pattern",
                "path",
                "glob",
                "reason",
            },
            "run": {"repo_id", "command", "reason"},
            "context_page": {"key", "page", "reason"},
        }
        for name, fields in expected.items():
            with self.subTest(action=name):
                function = specs[name]
                self.assertTrue(function["description"].strip())
                self.assertEqual(
                    set(function["parameters"]["properties"]), fields
                )
        self.assertEqual(
            specs["read_file"]["parameters"]["required"], ["path"]
        )
        self.assertEqual(
            specs["search_files"]["parameters"]["required"], ["pattern"]
        )
        self.assertEqual(
            specs["run"]["parameters"]["required"], ["command"]
        )
        self.assertEqual(
            specs["context_page"]["parameters"]["required"],
            ["key", "page"],
        )

    # --------------------------------------------------- execution/evidence

    def test_structured_inspection_calls_return_real_evidence_in_order(
        self,
    ) -> None:
        repository = self.layout.repo_path("api")
        repository.mkdir(parents=True, exist_ok=True)
        (repository / "sample.py").write_text(
            "EVIDENCE-MARKER = 42\n", encoding="utf-8"
        )
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "c1",
                            "list_files",
                            json.dumps({"repo_id": "api", "path": "."}),
                        ),
                        ToolCall(
                            "c2",
                            "search_files",
                            json.dumps(
                                {
                                    "repo_id": "api",
                                    "pattern": "EVIDENCE-MARKER",
                                }
                            ),
                        ),
                        ToolCall(
                            "c3",
                            "read_file",
                            json.dumps(
                                {
                                    "repo_id": "api",
                                    "path": "sample.py",
                                }
                            ),
                        ),
                        ToolCall(
                            "c4",
                            "run",
                            json.dumps(
                                {"repo_id": "api", "command": ["ls"]}
                            ),
                        ),
                    ),
                ),
                ModelReply(
                    "",
                    (
                        _decision_call(
                            "d1",
                            "stop",
                            {"reason": "read the evidence"},
                        ),
                    ),
                ),
            ]
        )
        runner = _Runner()
        decision = self._decide(client, runner=runner)
        self.assertEqual(decision.operation, "stop")
        self.assertEqual(runner.commands, [["ls"]])
        second = client.requests[1][0]
        tool_messages = {
            message.tool_call_id: message.content
            for message in second
            if message.role == "tool"
        }
        self.assertIn("sample.py", tool_messages["c1"])
        self.assertIn(
            "sample.py:1: EVIDENCE-MARKER = 42", tool_messages["c2"]
        )
        self.assertIn("EVIDENCE-MARKER = 42", tool_messages["c3"])
        self.assertIn("exit code 0", tool_messages["c4"])
        self.assertIn("RUN-EVIDENCE", tool_messages["c4"])
        self.assertEqual(
            [
                message.tool_call_id
                for message in second
                if message.role == "tool"
            ],
            ["c1", "c2", "c3", "c4"],
        )
        self.assertTrue(
            any(
                message.role == "assistant" and message.tool_calls
                for message in second
            )
        )

    def test_structured_context_page_returns_the_page_and_continues(
        self,
    ) -> None:
        context = {
            "failure": {
                "kind": "code",
                "message": "A" * 9_000 + "TAIL-PAGE-MARKER",
            }
        }
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "c1",
                            "context_page",
                            json.dumps({"key": "failure", "page": 2}),
                        ),
                    ),
                ),
                ModelReply(
                    "",
                    (
                        _decision_call(
                            "d1",
                            "stop",
                            {"reason": "saw the tail"},
                        ),
                    ),
                ),
            ]
        )
        decision = self._decide(client, context=context)
        self.assertEqual(decision.operation, "stop")
        self.assertEqual(len(client.requests), 2)
        second = client.requests[1][0]
        page_message = next(
            message
            for message in second
            if message.role == "tool"
            and message.tool_call_id == "c1"
        )
        self.assertIn("TAIL-PAGE-MARKER", page_message.content)
        self.assertIn("page 2/", page_message.content)
        self.assertIn(
            "request a page by calling the declared context_page tool",
            client.requests[0][0][1].content,
        )

    def test_a_failed_structured_call_is_reported_and_work_continues(
        self,
    ) -> None:
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall("c1", "edit_file", "{}"),
                        ToolCall("c2", "read_file", "{not json"),
                    ),
                ),
                ModelReply(
                    "",
                    (
                        _decision_call(
                            "d1", "task_retry", {"reason": "retry"}
                        ),
                    ),
                ),
            ]
        )
        decision = self._decide(client)
        self.assertEqual(decision.operation, "task_retry")
        second = client.requests[1][0]
        failures = {
            message.tool_call_id: message.content
            for message in second
            if message.role == "tool"
        }
        self.assertIn("call failed", failures["c1"])
        self.assertIn("call failed", failures["c2"])
        self.assertIn("not valid JSON", failures["c2"])

    def test_a_structured_decision_ignores_free_text_decision(self) -> None:
        client = _ToolClient(
            [
                ModelReply(
                    '{"operation": "cancel", "reason": "text says cancel"}',
                    (
                        _decision_call(
                            "c1",
                            "continue",
                            {"reason": "the call says continue"},
                        ),
                    ),
                )
            ]
        )
        decision = self._decide(client, stage="task_progress")
        self.assertEqual(decision.operation, "continue")
        self.assertEqual(decision.reason, "the call says continue")
        self.assertEqual(len(client.requests), 1)
        self.assertEqual(client.complete_calls, 0)

    # ------------------------------------------------- no cycling/no limits

    def test_markup_answer_with_native_call_is_not_asked_again(self) -> None:
        markup = (
            "<｜｜DSML｜｜tool_calls><｜｜DSML｜｜invoke "
            'name="task_retry"/></｜｜DSML｜｜tool_calls>'
        )
        client = _ToolClient(
            [
                ModelReply(
                    markup,
                    (
                        _decision_call(
                            "c1", "task_retry", {"reason": "from call"}
                        ),
                    ),
                )
            ]
        )
        decision = self._decide(client)
        self.assertEqual(decision.operation, "task_retry")
        self.assertEqual(decision.reason, "from call")
        self.assertEqual(len(client.requests), 1)
        self.assertEqual(client.complete_calls, 0)

    def test_markup_answer_without_native_call_is_not_asked_again(self) -> None:
        markup = (
            "<｜｜DSML｜｜tool_calls><｜｜DSML｜｜invoke "
            'name="task_retry"/></｜｜DSML｜｜tool_calls>'
        )
        client = _ToolClient([ModelReply(markup, ())])
        with self.assertRaises(ControllerError):
            self._decide(client)
        self.assertEqual(len(client.requests), 1)
        self.assertEqual(client.complete_calls, 0)

    def test_repeated_inspection_and_context_calls_are_not_capped(self) -> None:
        turns = 40
        replies = [
            ModelReply(
                "",
                (
                    ToolCall(
                        f"c{index}",
                        "context_page",
                        json.dumps({"key": "failure", "page": 1}),
                    ),
                ),
            )
            for index in range(turns)
        ]
        replies.append(
            ModelReply(
                "",
                (_decision_call("d", "stop", {"reason": "enough"}),),
            )
        )
        client = _ToolClient(replies)
        decision = self._decide(client)
        self.assertEqual(decision.operation, "stop")
        self.assertEqual(len(client.requests), turns + 1)

    def test_native_transport_errors_keep_the_existing_retry(self) -> None:
        class Flaky(_ToolClient):
            def __init__(self) -> None:
                super().__init__(
                    [
                        ModelReply(
                            "",
                            (
                                _decision_call(
                                    "d", "continue", {"reason": "ok"}
                                ),
                            ),
                        )
                    ]
                )
                self.failures = 2

            def complete_with_tools(self, messages, tools, model=None):
                if self.failures:
                    self.failures -= 1
                    raise ModelError("the connection timed out")
                return super().complete_with_tools(messages, tools, model)

        decision = self._decide(Flaky(), stage="task_progress")
        self.assertEqual(decision.operation, "continue")

        class AlwaysDown(Flaky):
            def __init__(self) -> None:
                super().__init__()
                self.failures = 3

        with self.assertRaises(ModelUnavailable):
            self._decide(AlwaysDown(), stage="task_progress")

    # --------------------------------------------------- fallback/equivalence

    def test_fallback_still_reasks_markup_without_tool_support(self) -> None:
        client = _TextOnlyClient(
            [
                "<｜｜DSML｜｜tool_calls><｜｜DSML｜｜invoke/></｜｜DSML｜｜tool_calls>",
                json.dumps(
                    {"operation": "continue", "reason": "ok"}
                ),
            ]
        )
        decision = self._decide(client, stage="task_progress")
        self.assertEqual(decision.operation, "continue")
        self.assertEqual(len(client.requests), 2)
        self.assertEqual(client.complete_calls, 2)
        self.assertEqual(client.tool_calls, 0)

    def test_structured_and_text_decisions_reach_the_same_outcome(
        self,
    ) -> None:
        cases = [
            (
                "task_failure",
                "rework",
                {"reason": "fix", "feedback": ["add the test"]},
            ),
            (
                "task_failure",
                "respec",
                {"issue": "the dependency is not external"},
            ),
            (
                "task_failure",
                "ask_user",
                {"question": "Which access is missing?"},
            ),
            (
                "task_failure",
                "task_handover",
                {
                    "reason": "unrelated defect",
                    "summary": "hand it over",
                    "args": {
                        "title": "Fix the unrelated defect",
                        "request": "The defect no longer occurs.",
                        "repo_id": "api",
                        "paths": ["x.py"],
                        "pause": True,
                    },
                },
            ),
            (
                "release_audit",
                "release_audit",
                {"reason": "audit", "release_id": "rel-1"},
            ),
        ]
        for stage, operation, payload in cases:
            with self.subTest(stage=stage, operation=operation):
                native = _ToolClient(
                    [
                        ModelReply(
                            "",
                            (
                                _decision_call(
                                    "c1", operation, payload
                                ),
                            ),
                        )
                    ]
                )
                native_decision = self._decide(
                    native, stage=stage
                )
                text = ScriptedModelClient(
                    [
                        json.dumps(
                            {"operation": operation, **payload}
                        )
                    ]
                )
                text_decision = self._decide(text, stage=stage)
                self.assertEqual(native_decision, text_decision)
                self.assertEqual(
                    task_action(native_decision.operation),
                    task_action(text_decision.operation),
                )
                self.assertEqual(
                    release_action(native_decision.operation),
                    release_action(text_decision.operation),
                )

    def test_text_path_keeps_inspection_and_context_pages(self) -> None:
        context = {
            "failure": {
                "kind": "code",
                "message": "B" * 9_000 + "FALLBACK-TAIL",
            }
        }
        client = _TextOnlyClient(
            [
                json.dumps(
                    {"action": "context_page", "key": "failure", "page": 2}
                ),
                json.dumps(
                    {
                        "action": "read_file",
                        "repo_id": "api",
                        "path": "sample.py",
                    }
                ),
                json.dumps(
                    {
                        "operation": "rework",
                        "reason": "seen",
                        "feedback": ["Fix it"],
                    }
                ),
            ]
        )
        repository = self.layout.repo_path("api")
        repository.mkdir(parents=True, exist_ok=True)
        (repository / "sample.py").write_text(
            "TEXT-EVIDENCE\n", encoding="utf-8"
        )
        decision = self._decide(client, context=context)
        self.assertEqual(decision.operation, "rework")
        self.assertEqual(decision.feedback, ["Fix it"])
        self.assertEqual(len(client.requests), 3)
        self.assertIn(
            "FALLBACK-TAIL", client.requests[1][-1].content
        )
        self.assertIn(
            "TEXT-EVIDENCE", client.requests[2][-1].content
        )
        self.assertEqual(client.tool_calls, 0)


if __name__ == "__main__":
    unittest.main()
