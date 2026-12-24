from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from typing import Any, Sequence
from unittest import mock

from forgel import (
    activity,
    adopt_layout,
    dependencies,
    product,
    repo_init,
    specs,
)
from forgel.agent import chat_declaration
from forgel.config import Settings
from forgel.controller import controller_declaration
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import (
    ModelMessage,
    ModelReply,
    ScriptedModelClient,
    ToolCall,
)
from forgel.native_tools import NATIVE_DECISION_INSTRUCTION
from forgel.planner import planner_declaration
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.repo_init import RepoInitAgent

REPO_ROOT = Path(__file__).resolve().parents[1]

SPEC = {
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

INTENT = {"title": "Use weather", "summary": "Forecast"}

DIRECT_REPORT = {
    "name": "weather",
    "mode": "direct",
    "interface": "local fixture",
    "docs": "docs/weather.md",
    "evidence": "docs/weather.md declares the local forecast fixture",
    "stub": "",
}


class _ToolClient:
    """A model service that supports declared native actions."""

    supports_tools = True

    def __init__(self, replies: Sequence[ModelReply] = ()) -> None:
        self.replies = list(replies)
        self.requests: list[tuple[list[ModelMessage], list[dict[str, Any]]]] = []
        self.text_requests: list[list[ModelMessage]] = []

    def complete(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ) -> str:
        self.text_requests.append(list(messages))
        raise AssertionError("a native-capable client must not use the text path")

    def complete_with_tools(
        self,
        messages: Sequence[ModelMessage],
        tools: Sequence[dict[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        self.requests.append((list(messages), list(tools)))
        if not self.replies:
            raise AssertionError("no native reply left")
        return self.replies.pop(0)


def _call(call_id: str, name: str, arguments: Any) -> ModelReply:
    raw = arguments if isinstance(arguments, str) else json.dumps(arguments)
    return ModelReply("", tool_calls=(ToolCall(call_id, name, raw),))


def _assert_declaration(test: unittest.TestCase, declaration: Any) -> None:
    test.assertTrue(declaration.names)
    test.assertEqual(
        [tool["function"]["name"] for tool in declaration.tool_specs()],
        list(declaration.names),
    )
    for action in declaration.actions:
        test.assertTrue(action.description.strip(), action.name)
        if action.required:
            test.assertTrue(action.properties, action.name)
        for required in action.required:
            test.assertIn(required, action.properties, action.name)
    for tool in declaration.tool_specs():
        function = tool["function"]
        test.assertTrue(function["description"].strip())
        parameters = function["parameters"]
        test.assertLessEqual(
            set(parameters["required"]), set(parameters["properties"])
        )


def _assert_no_foreign_actions(
    test: unittest.TestCase, names: Sequence[str]
) -> None:
    for foreign in (
        product.UPDATE_PRODUCT,
        product.SIZE_REQUEST,
        "produce_plan",
        "write_spec",
        specs.RELEASE_REVIEW_CAPABILITY,
        "submit_audit",
        "accept_task",
        "edit_file",
        "git",
        "docker",
        "update_product",
    ):
        test.assertNotIn(foreign, names)


class AdoptionNativeTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        (self.root / "README.md").write_text("# demo\n", encoding="utf-8")

    def _occupy_standard_folders(self) -> None:
        (self.root / "docs" / "program").mkdir(parents=True)
        (self.root / "docs" / "program" / "notes.md").write_text(
            "existing\n", encoding="utf-8"
        )
        (self.root / "e2e").mkdir()
        (self.root / "e2e" / "check.py").write_text(
            "print('existing')\n", encoding="utf-8"
        )

    def _choose(self, client: Any) -> dict[str, str]:
        return adopt_layout.choose_paths(
            self.root, "model", client, log=lambda _m: None
        )

    def test_declaration_offers_only_adoption_stage_actions(self) -> None:
        declaration = adopt_layout.adoption_declaration()
        self.assertEqual(
            list(declaration.names),
            ["context_page", adopt_layout.ADOPTION_DECISION],
        )
        self.assertEqual(
            declaration.decision_names, (adopt_layout.ADOPTION_DECISION,)
        )
        _assert_declaration(self, declaration)
        _assert_no_foreign_actions(self, declaration.names)
        for foreign in (
            "list_files",
            "read_file",
            "write_file",
            "run",
            "done",
        ):
            self.assertNotIn(foreign, declaration.names)

    def test_native_call_is_executed_and_free_text_is_ignored(self) -> None:
        self._occupy_standard_folders()
        misleading = json.dumps(
            {"control": ".forgel/from-text", "e2e": "from-text"}
        )
        client = _ToolClient(
            [
                ModelReply(
                    misleading,
                    (
                        ToolCall(
                            "c1",
                            adopt_layout.ADOPTION_DECISION,
                            json.dumps(
                                {
                                    "control": ".forgel/control",
                                    "e2e": "e2e-suite",
                                }
                            ),
                        ),
                    ),
                )
            ]
        )
        chosen = self._choose(client)
        self.assertEqual(
            chosen, {"control": ".forgel/control", "e2e": "e2e-suite"}
        )
        self.assertEqual(client.text_requests, [])
        self.assertEqual(
            client.requests[0][1],
            adopt_layout.adoption_declaration().tool_specs(),
        )
        prompt = "\n".join(
            message.content for message in client.requests[0][0]
        )
        self.assertIn(NATIVE_DECISION_INSTRUCTION, prompt)
        self.assertNotIn('"control": "relative/folder"', prompt)

    def test_out_of_stage_and_invalid_calls_are_rejected_then_corrected(
        self,
    ) -> None:
        self._occupy_standard_folders()
        client = _ToolClient(
            [
                _call(
                    "c1",
                    product.UPDATE_PRODUCT,
                    {"goal": "hijacked", "decisions": []},
                ),
                _call(
                    "c2",
                    adopt_layout.ADOPTION_DECISION,
                    json.dumps({"control": "docs/program", "e2e": "e2e"}),
                ),
                _call("c3", adopt_layout.ADOPTION_DECISION, "{not json"),
                _call(
                    "c4",
                    adopt_layout.ADOPTION_DECISION,
                    json.dumps({"control": ".forgel/control"}),
                ),
                _call(
                    "c5",
                    adopt_layout.ADOPTION_DECISION,
                    json.dumps(
                        {
                            "control": ".forgel/control",
                            "e2e": "e2e-suite",
                        }
                    ),
                ),
            ]
        )
        chosen = self._choose(client)
        self.assertEqual(
            chosen, {"control": ".forgel/control", "e2e": "e2e-suite"}
        )
        self.assertEqual(len(client.requests), 5)
        self.assertEqual(client.text_requests, [])
        failures = {
            message.tool_call_id: message.content
            for message in client.requests[-1][0]
            if message.role == "tool"
        }
        self.assertIn("unknown action", failures["c1"])
        self.assertIn("not free", failures["c2"])
        self.assertIn("not valid JSON", failures["c3"])
        self.assertIn("call failed", failures["c4"])

    def test_text_path_for_a_service_without_native_support(self) -> None:
        self._occupy_standard_folders()
        client = ScriptedModelClient(
            [
                json.dumps(
                    {"control": ".forgel/control", "e2e": "e2e-suite"}
                )
            ]
        )
        self.assertFalse(getattr(client, "supports_tools", False))
        chosen = self._choose(client)
        self.assertEqual(
            chosen, {"control": ".forgel/control", "e2e": "e2e-suite"}
        )
        self.assertEqual(len(client.requests), 1)
        prompt = "\n".join(
            message.content for message in client.requests[0]
        )
        self.assertIn("Return exactly:", prompt)

    def test_native_and_text_paths_reach_the_same_choice(self) -> None:
        self._occupy_standard_folders()
        native = _ToolClient(
            [
                _call(
                    "c1",
                    adopt_layout.ADOPTION_DECISION,
                    {
                        "control": ".forgel/control",
                        "e2e": "e2e-suite",
                    },
                )
            ]
        )
        native_choice = self._choose(native)
        text = ScriptedModelClient(
            [
                json.dumps(
                    {"control": ".forgel/control", "e2e": "e2e-suite"}
                )
            ]
        )
        text_choice = self._choose(text)
        self.assertEqual(native_choice, text_choice)
        self.assertEqual(text_choice["control"], ".forgel/control")
        self.assertEqual(text_choice["e2e"], "e2e-suite")

    def test_native_service_markup_and_fixed_text_are_asked_again(self) -> None:
        self._occupy_standard_folders()
        client = _ToolClient(
            [
                ModelReply(
                    "<tool_call>"
                    + json.dumps(
                        {
                            "action": adopt_layout.ADOPTION_DECISION,
                            "control": ".forgel/from-markup",
                            "e2e": "from-markup",
                        }
                    )
                    + "</tool_call>"
                ),
                ModelReply(
                    json.dumps(
                        {
                            "control": ".forgel/from-fixed",
                            "e2e": "from-fixed",
                        }
                    )
                ),
                ModelReply("plain prose without a call"),
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "c1",
                            adopt_layout.ADOPTION_DECISION,
                            json.dumps(
                                {
                                    "control": ".forgel/control",
                                    "e2e": "e2e-suite",
                                }
                            ),
                        ),
                    ),
                ),
            ]
        )
        chosen = self._choose(client)
        self.assertEqual(
            chosen, {"control": ".forgel/control", "e2e": "e2e-suite"}
        )
        self.assertEqual(len(client.requests), 4)
        self.assertEqual(client.text_requests, [])
        first_reask = client.requests[1][0][-1].content
        self.assertIn("markup", first_reask)
        second_reask = client.requests[2][0][-1].content
        self.assertIn("declared decision actions", second_reask)
        third_reask = client.requests[3][0][-1].content
        self.assertIn("declared decision actions", third_reask)
        self.assertTrue(
            any(
                message.role == "assistant"
                and "from-fixed" in message.content
                for message in client.requests[2][0]
            )
        )

    def test_no_counter_stops_repeated_unusable_native_answers(self) -> None:
        self._occupy_standard_folders()
        turns = 25
        replies = [
            ModelReply(
                json.dumps(
                    {"control": "docs/program", "e2e": "e2e"}
                )
            )
            for _ in range(turns)
        ]
        replies.append(
            _call(
                "good",
                adopt_layout.ADOPTION_DECISION,
                {"control": ".forgel/control", "e2e": "e2e-suite"},
            )
        )
        client = _ToolClient(replies)
        chosen = self._choose(client)
        self.assertEqual(
            chosen, {"control": ".forgel/control", "e2e": "e2e-suite"}
        )
        self.assertEqual(len(client.requests), turns + 1)
        self.assertEqual(client.text_requests, [])


class DependencyNativeTest(unittest.TestCase):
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
            self.settings, self.ledger, "deps native", "A demo.", mode="brownfield"
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        self.layout = ProjectLayout.detect(project["workspace"])
        set_entries(
            self.layout,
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
        repo = self.layout.repo_path("main")
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "docs").mkdir(exist_ok=True)
        (repo / "docs" / "weather.md").write_text(
            "Weather contract: GET /forecast\n", encoding="utf-8"
        )

    def _investigate(self, client: Any) -> list[dict[str, str]]:
        return dependencies.investigate(
            self.layout,
            INTENT,
            SPEC,
            client,
            log=lambda _m: None,
        )

    def test_declaration_offers_only_dependency_stage_actions(self) -> None:
        declaration = dependencies.dependency_declaration()
        self.assertEqual(
            list(declaration.names),
            [
                "list_files",
                "read_file",
                "context_page",
                dependencies.DEPENDENCY_DECISION,
            ],
        )
        self.assertEqual(
            declaration.decision_names,
            (dependencies.DEPENDENCY_DECISION,),
        )
        _assert_declaration(self, declaration)
        _assert_no_foreign_actions(self, declaration.names)
        for foreign in (
            "write_file",
            "run",
            "done",
            "fail",
            "search_files",
            "web_search",
            "web_fetch",
        ):
            self.assertNotIn(foreign, declaration.names)

    def test_native_calls_run_in_order_and_report_the_decision(self) -> None:
        report = dict(DIRECT_REPORT)
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "c1",
                            "list_files",
                            json.dumps({"repo_id": "main", "path": "."}),
                        ),
                        ToolCall(
                            "c2",
                            "read_file",
                            json.dumps(
                                {
                                    "repo_id": "main",
                                    "path": "docs/weather.md",
                                }
                            ),
                        ),
                    ),
                ),
                ModelReply(
                    "text proposing a stub: "
                    + json.dumps(
                        {
                            "dependencies": [
                                {
                                    "name": "weather",
                                    "mode": "stub",
                                    "evidence": "",
                                    "stub": "",
                                }
                            ]
                        }
                    ),
                    (
                        ToolCall(
                            "c3",
                            dependencies.DEPENDENCY_DECISION,
                            json.dumps({"dependencies": [report]}),
                        ),
                    ),
                ),
            ]
        )
        result = self._investigate(client)
        self.assertEqual(result[0]["mode"], "direct")
        self.assertEqual(result[0]["evidence"], report["evidence"])
        self.assertEqual(client.text_requests, [])
        self.assertEqual(
            client.requests[0][1],
            dependencies.dependency_declaration().tool_specs(),
        )
        tool_results = [
            message
            for message in client.requests[1][0]
            if message.role == "tool"
        ]
        self.assertEqual(
            [message.tool_call_id for message in tool_results],
            ["c1", "c2"],
        )
        self.assertIn("docs/weather.md", tool_results[0].content)
        self.assertIn("Weather contract", tool_results[1].content)
        self.assertIn(
            NATIVE_DECISION_INSTRUCTION,
            "\n".join(
                message.content for message in client.requests[0][0]
            ),
        )

    def test_out_of_stage_and_invalid_calls_are_not_executed(self) -> None:
        client = _ToolClient(
            [
                _call(
                    "bad1",
                    "write_file",
                    {"path": "x.py", "content": "no"},
                ),
                _call("bad2", "read_file", "{not json"),
                _call("bad3", "read_file", {"repo_id": "main"}),
                _call(
                    "bad4",
                    dependencies.DEPENDENCY_DECISION,
                    {
                        "dependencies": [
                            {
                                "name": "weather",
                                "mode": "stub",
                                "evidence": "",
                                "stub": "",
                            }
                        ]
                    },
                ),
                _call(
                    "good",
                    dependencies.DEPENDENCY_DECISION,
                    {"dependencies": [DIRECT_REPORT]},
                ),
            ]
        )
        with mock.patch.object(
            dependencies,
            "execute_repo_action",
            side_effect=AssertionError("an invalid call was executed"),
        ):
            result = self._investigate(client)
        self.assertEqual(result[0]["mode"], "direct")
        self.assertEqual(len(client.requests), 5)
        self.assertEqual(client.text_requests, [])
        failures = {
            message.tool_call_id: message.content
            for message in client.requests[-1][0]
            if message.role == "tool"
        }
        self.assertIn("unknown action", failures["bad1"])
        self.assertIn("not valid JSON", failures["bad2"])
        self.assertIn("missing required input", failures["bad3"])
        self.assertIn("no evidence", failures["bad4"])
        self.assertEqual(result[0]["mode"], "direct")

    def test_text_path_for_a_service_without_native_support(self) -> None:
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "list_files",
                        "repo_id": "main",
                        "path": ".",
                    }
                ),
                json.dumps({"dependencies": [DIRECT_REPORT]}),
            ]
        )
        self.assertFalse(getattr(client, "supports_tools", False))
        result = self._investigate(client)
        self.assertEqual(result[0]["mode"], "direct")
        self.assertEqual(len(client.requests), 2)
        observations = "\n".join(
            message.content for message in client.requests[1]
        )
        self.assertIn("docs/weather.md", observations)

    def test_native_and_text_paths_execute_the_same_stage_action(self) -> None:
        original = dependencies.execute_repo_action
        native_calls: list[dict[str, Any]] = []

        def native_dispatch(*args: Any, **kwargs: Any) -> str:
            native_calls.append(dict(args[2]))
            return original(*args, **kwargs)

        native = _ToolClient(
            [
                _call(
                    "c1",
                    "list_files",
                    {"repo_id": "main", "path": "."},
                ),
                _call(
                    "c2",
                    dependencies.DEPENDENCY_DECISION,
                    {"dependencies": [DIRECT_REPORT]},
                ),
            ]
        )
        text_calls: list[dict[str, Any]] = []

        def text_dispatch(*args: Any, **kwargs: Any) -> str:
            text_calls.append(dict(args[2]))
            return original(*args, **kwargs)

        text = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "list_files",
                        "repo_id": "main",
                        "path": ".",
                    }
                ),
                json.dumps({"dependencies": [DIRECT_REPORT]}),
            ]
        )
        with mock.patch.object(
            dependencies, "execute_repo_action", side_effect=native_dispatch
        ):
            native_result = self._investigate(native)
        with mock.patch.object(
            dependencies, "execute_repo_action", side_effect=text_dispatch
        ):
            text_result = self._investigate(text)
        self.assertEqual(native_result, text_result)
        self.assertEqual(native_calls, text_calls)
        self.assertEqual(
            native_calls,
            [
                {
                    "action": "list_files",
                    "repo_id": "main",
                    "path": ".",
                }
            ],
        )

    def test_native_service_markup_and_fixed_text_are_asked_again(self) -> None:
        client = _ToolClient(
            [
                ModelReply(
                    "<tool_call>"
                    + json.dumps(
                        {
                            "action": dependencies.DEPENDENCY_DECISION,
                            "dependencies": [
                                {
                                    "name": "weather",
                                    "mode": "unavailable",
                                }
                            ],
                        }
                    )
                    + "</tool_call>"
                ),
                ModelReply(
                    json.dumps(
                        {
                            "dependencies": [
                                {
                                    "name": "weather",
                                    "mode": "unavailable",
                                }
                            ]
                        }
                    )
                ),
                ModelReply("prose without a declared call"),
                _call(
                    "good",
                    dependencies.DEPENDENCY_DECISION,
                    {"dependencies": [DIRECT_REPORT]},
                ),
            ]
        )
        with mock.patch.object(
            dependencies,
            "execute_repo_action",
            side_effect=AssertionError("no research action was called"),
        ):
            result = self._investigate(client)
        self.assertEqual(result[0]["mode"], "direct")
        self.assertEqual(len(client.requests), 4)
        self.assertEqual(client.text_requests, [])
        self.assertIn("markup", client.requests[1][0][-1].content)
        self.assertIn(
            "declared decision actions",
            client.requests[2][0][-1].content,
        )
        self.assertIn(
            "declared decision actions",
            client.requests[3][0][-1].content,
        )

    def test_scout_decision_is_recorded_on_both_paths(self) -> None:
        def scout_records() -> list[dict[str, Any]]:
            path = activity.journal_path(self.layout)
            if not path.exists():
                return []
            return [
                record
                for record in (
                    json.loads(line)
                    for line in path.read_text(encoding="utf-8").splitlines()
                    if line.strip()
                )
                if record.get("state") == activity.STATE_COMPLETED
            ]

        native = _ToolClient(
            [
                _call(
                    "c1",
                    dependencies.DEPENDENCY_DECISION,
                    {"dependencies": [DIRECT_REPORT]},
                )
            ]
        )
        self._investigate(native)
        records = scout_records()
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["actor"], "dependency scout")
        self.assertEqual(records[0]["stage"], "planning")
        self.assertEqual(
            records[0]["action"], "decide the external dependencies"
        )
        self.assertEqual(records[0]["target"], "Use weather")
        text = ScriptedModelClient(
            [json.dumps({"dependencies": [DIRECT_REPORT]})]
        )
        self._investigate(text)
        records = scout_records()
        self.assertEqual(len(records), 2)
        self.assertEqual(records[1]["actor"], "dependency scout")
        self.assertEqual(records[1]["stage"], "planning")
        self.assertEqual(
            records[1]["action"], "decide the external dependencies"
        )
        self.assertEqual(records[1]["target"], "Use weather")

    def test_no_counter_stops_repeated_unusable_native_answers(self) -> None:
        turns = 25
        replies = [
            _call(
                f"bad-{index}",
                dependencies.DEPENDENCY_DECISION,
                {
                    "dependencies": [
                        {
                            "name": "weather",
                            "mode": "stub",
                            "evidence": "",
                            "stub": "",
                        }
                    ]
                },
            )
            for index in range(turns)
        ]
        replies.append(
            _call(
                "good",
                dependencies.DEPENDENCY_DECISION,
                {"dependencies": [DIRECT_REPORT]},
            )
        )
        client = _ToolClient(replies)
        result = self._investigate(client)
        self.assertEqual(result[0]["mode"], "direct")
        self.assertEqual(len(client.requests), turns + 1)
        self.assertEqual(client.text_requests, [])


class RepoInitNativeTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Path(self._tmp.name)
        (self.repo / "README.md").write_text("# demo\n", encoding="utf-8")

    def _run(self, client: Any, *, allow_write: bool = False) -> list[str]:
        return RepoInitAgent(client, "model", log=lambda _m: None).commands(
            self.repo, "main", allow_write=allow_write
        )

    def test_declaration_offers_only_repository_init_stage_actions(self) -> None:
        declaration = repo_init.repo_init_declaration()
        self.assertEqual(
            list(declaration.names),
            [
                "list_files",
                "read_file",
                "write_file",
                "run",
                "context_page",
                "done",
                "fail",
            ],
        )
        self.assertEqual(declaration.decision_names, ("done", "fail"))
        _assert_declaration(self, declaration)
        _assert_no_foreign_actions(self, declaration.names)
        for foreign in (
            "create_file",
            "delete_file",
            "git",
            "docker",
            "publish",
        ):
            self.assertNotIn(foreign, declaration.names)

    def test_native_calls_run_in_order_and_report_the_test_gate(self) -> None:
        client = _ToolClient(
            [
                ModelReply(
                    "text without a tool call",
                ),
                ModelReply(
                    "",
                    (
                        ToolCall("c1", "list_files", "{}"),
                        ToolCall(
                            "c2",
                            "read_file",
                            json.dumps({"path": "README.md"}),
                        ),
                        ToolCall(
                            "c3",
                            "write_file",
                            json.dumps(
                                {
                                    "path": "tests/__init__.py",
                                    "content": "",
                                }
                            ),
                        ),
                        ToolCall(
                            "c4",
                            "run",
                            json.dumps(
                                {
                                    "command": ["python3", "-c", "pass"],
                                }
                            ),
                        ),
                    ),
                ),
                _call(
                    "c5",
                    "done",
                    {"test": ["python3 -c pass"]},
                ),
            ]
        )
        accepted = self._run(client, allow_write=True)
        self.assertEqual(accepted, ["python3 -c pass"])
        self.assertTrue((self.repo / "tests" / "__init__.py").exists())
        self.assertEqual(client.text_requests, [])
        self.assertEqual(
            client.requests[1][1],
            repo_init.repo_init_declaration().tool_specs(),
        )
        tool_results = [
            message
            for message in client.requests[2][0]
            if message.role == "tool"
        ]
        self.assertEqual(
            [message.tool_call_id for message in tool_results],
            ["c1", "c2", "c3", "c4"],
        )
        self.assertIn("README.md", tool_results[0].content)
        self.assertIn("# demo", tool_results[1].content)
        self.assertIn("wrote 0 bytes", tool_results[2].content)
        self.assertIn("python3 -c pass", tool_results[3].content)

    def test_out_of_stage_and_invalid_calls_are_not_executed(self) -> None:
        client = _ToolClient(
            [
                _call(
                    "bad1",
                    "edit_file",
                    {"path": "x.py", "content": "no"},
                ),
                _call("bad2", "run", "{not json"),
                _call("bad3", "write_file", {"path": "bad.py"}),
                _call("bad4", "done", {"test": "not a list"}),
                _call("good", "done", {"test": []}),
            ]
        )
        accepted = self._run(client, allow_write=True)
        self.assertEqual(accepted, [])
        self.assertEqual(len(client.requests), 5)
        self.assertEqual(client.text_requests, [])
        failures = {
            message.tool_call_id: message.content
            for message in client.requests[-1][0]
            if message.role == "tool"
        }
        self.assertIn("unknown action", failures["bad1"])
        self.assertIn("not valid JSON", failures["bad2"])
        self.assertIn("missing required input", failures["bad3"])
        self.assertIn("needs a list", failures["bad4"])
        self.assertFalse((self.repo / "x.py").exists())
        self.assertFalse((self.repo / "bad.py").exists())

    def test_text_path_for_a_service_without_native_support(self) -> None:
        client = ScriptedModelClient(
            [
                json.dumps(
                    {"action": "run", "command": ["python3", "-c", "pass"]}
                ),
                json.dumps(
                    {"action": "done", "test": ["python3 -c pass"]}
                ),
            ]
        )
        self.assertFalse(getattr(client, "supports_tools", False))
        accepted = self._run(client)
        self.assertEqual(accepted, ["python3 -c pass"])
        self.assertEqual(len(client.requests), 2)

    def test_native_and_text_paths_reach_the_same_test_gate(self) -> None:
        native = _ToolClient(
            [
                _call(
                    "c1",
                    "run",
                    {"command": ["python3", "-c", "pass"]},
                ),
                _call(
                    "c2",
                    "done",
                    {"test": ["python3 -c pass"]},
                ),
            ]
        )
        native_accepted = self._run(native)
        text = ScriptedModelClient(
            [
                json.dumps(
                    {"action": "run", "command": ["python3", "-c", "pass"]}
                ),
                json.dumps(
                    {"action": "done", "test": ["python3 -c pass"]}
                ),
            ]
        )
        text_accepted = self._run(text)
        self.assertEqual(native_accepted, text_accepted)
        self.assertEqual(text_accepted, ["python3 -c pass"])

    def test_native_service_markup_and_fixed_text_are_asked_again(self) -> None:
        client = _ToolClient(
            [
                ModelReply(
                    '<tool_call>{"action": "write_file", "path": '
                    '"markup.txt", "content": "no"}</tool_call>'
                ),
                ModelReply(
                    json.dumps(
                        {
                            "action": "write_file",
                            "path": "fixed.txt",
                            "content": "no",
                        }
                    )
                ),
                ModelReply(
                    json.dumps({"test": ["python3 -c pass"]})
                ),
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "c1",
                            "write_file",
                            json.dumps(
                                {"path": "native.txt", "content": "ok"}
                            ),
                        ),
                        ToolCall(
                            "c2",
                            "run",
                            json.dumps(
                                {
                                    "command": ["python3", "-c", "pass"],
                                }
                            ),
                        ),
                    ),
                ),
                _call(
                    "c3",
                    "done",
                    {"test": ["python3 -c pass"]},
                ),
            ]
        )
        accepted = self._run(client, allow_write=True)
        self.assertEqual(accepted, ["python3 -c pass"])
        self.assertEqual(len(client.requests), 5)
        self.assertEqual(client.text_requests, [])
        self.assertIn("markup", client.requests[1][0][-1].content)
        self.assertIn(
            "declared decision actions",
            client.requests[2][0][-1].content,
        )
        self.assertFalse((self.repo / "markup.txt").exists())
        self.assertFalse((self.repo / "fixed.txt").exists())
        self.assertTrue((self.repo / "native.txt").exists())

    def test_no_counter_stops_repeated_unusable_native_answers(self) -> None:
        turns = 25
        replies = [
            _call(f"bad-{index}", "edit_file", {"path": "x.py"})
            for index in range(turns)
        ]
        replies.append(
            _call(
                "run",
                "run",
                {"command": ["python3", "-c", "pass"]},
            )
        )
        replies.append(
            _call("done", "done", {"test": ["python3 -c pass"]})
        )
        client = _ToolClient(replies)
        accepted = self._run(client)
        self.assertEqual(accepted, ["python3 -c pass"])
        self.assertEqual(len(client.requests), turns + 2)
        self.assertEqual(client.text_requests, [])


class ExistingNativeRolesUnchangedTest(unittest.TestCase):
    def test_existing_native_declarations_stay_in_force(self) -> None:
        from forgel.coding_tools import TOOL_NAMES

        self.assertTrue(
            {"write_file", "edit_file", "run", "done"} <= set(TOOL_NAMES)
        )
        for declaration in (
            chat_declaration(),
            controller_declaration("task_progress"),
            planner_declaration(),
            product.product_declaration(),
        ):
            self.assertIn("list_files", declaration.names)
            self.assertNotIn("write_file", declaration.names)
        self.assertNotIn("write_spec", chat_declaration().names)
        self.assertIn("produce_plan", planner_declaration().names)
        self.assertNotIn(
            "produce_plan", specs.requirements_writer_declaration().names
        )


if __name__ == "__main__":
    unittest.main()
