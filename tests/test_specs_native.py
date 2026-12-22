from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from typing import Any, Sequence

from forgel import product, questions, specs
from forgel.agent import chat_declaration
from forgel.coding_tools import TOOL_NAMES
from forgel.config import Settings
from forgel.controller import controller_declaration
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ModelMessage, ModelReply, ScriptedModelClient, ToolCall
from forgel.native_tools import NATIVE_TOOL_INSTRUCTION
from forgel.planner import PRODUCE_PLAN, planner_declaration
from forgel.program_manifest import set_entries
from forgel.projects import create_project

REPO_ROOT = Path(__file__).resolve().parents[1]

SPEC = {
    "problem": "No health endpoint",
    "outcome": "GET /health returns 200",
    "product_intent": "Operations can probe the service.",
    "user_experience": "The service reports readiness.",
    "scope": ["the health endpoint"],
    "non_goals": ["authentication"],
    "requirements": ["Expose a health check"],
    "acceptance": ["The health check reports readiness"],
    "constraints": ["No external service is required"],
    "e2e": [],
    "assumptions": ["The endpoint is unauthenticated"],
    "external_dependencies": [],
    "risks": ["A probe may be cached"],
    "goals": ["Readiness is observable"],
    "user_decisions": [
        {"decision": "The probe stays local", "source": "owner message"}
    ],
    "user_stories": ["As an operator I want readiness"],
    "open_questions": [],
    "related_documents": ["PLAN.md"],
    "revision_history": ["1.0.0 — initial"],
}

INTENT = {
    "title": "Add a health endpoint",
    "summary": "Expose GET /health",
    "repo_id": "main",
}


class _ToolClient:
    """A model service that supports declared actions."""

    supports_tools = True

    def __init__(
        self,
        replies: Sequence[ModelReply] = (),
        text_replies: Sequence[str] = (),
    ) -> None:
        self.replies = list(replies)
        self.text_replies = list(text_replies)
        self.requests: list[tuple[list[ModelMessage], list[dict[str, Any]]]] = []
        self.text_requests: list[list[ModelMessage]] = []

    def complete(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ) -> str:
        self.text_requests.append(list(messages))
        if not self.text_replies:
            raise AssertionError("the native client must not take the text path")
        return self.text_replies.pop(0)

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
    raw = (
        arguments
        if isinstance(arguments, str)
        else json.dumps(arguments)
    )
    return ModelReply(
        "",
        tool_calls=(ToolCall(call_id, name, raw),),
    )


class SpecsNativeCase(unittest.TestCase):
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
            self.settings, self.ledger, "Writer native", "A brief."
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
        self.repo = self.layout.repo_path("main")
        self.repo.mkdir(parents=True, exist_ok=True)
        (self.repo / "module.py").write_text(
            "VALUE = 1\n", encoding="utf-8"
        )

    def _write(self, client: Any) -> dict[str, Any]:
        return specs.write_task_spec(
            self.settings,
            self.layout,
            "Bring the project to M1",
            "One small step.",
            INTENT,
            client,
            log=lambda _m: None,
        )


class RequirementsWriterNativeTest(SpecsNativeCase):
    def test_declares_only_its_stage_actions(self) -> None:
        declaration = specs.requirements_writer_declaration()
        self.assertEqual(
            list(declaration.names),
            [
                "list_files",
                "read_file",
                "search_files",
                "web_search",
                "web_fetch",
                questions.QUESTION_CAPABILITY,
            ],
        )
        for foreign in (
            product.UPDATE_PRODUCT,
            product.SIZE_REQUEST,
            PRODUCE_PLAN,
            "write_spec",
            "accept_task",
            "review_release",
            "write_file",
            "edit_file",
            "run",
            "done",
        ):
            self.assertNotIn(foreign, declaration.names)
        for action in declaration.actions:
            self.assertTrue(action.description.strip(), action.name)
            self.assertTrue(action.properties, action.name)
            for required in action.required:
                self.assertIn(required, action.properties, action.name)
        tool_specs = declaration.tool_specs()
        for tool in tool_specs:
            function = tool["function"]
            self.assertTrue(function["description"].strip())
            parameters = function["parameters"]
            self.assertTrue(
                set(parameters["required"])
                <= set(parameters["properties"]),
                function["name"],
            )

    def test_native_request_offers_the_declared_actions_and_prompt(self) -> None:
        client = _ToolClient([ModelReply(json.dumps(SPEC))])
        written = self._write(client)
        self.assertEqual(written["requirements"], SPEC["requirements"])
        self.assertEqual(client.text_requests, [])
        self.assertEqual(
            client.requests[0][1],
            specs.requirements_writer_declaration().tool_specs(),
        )
        messages = client.requests[0][0]
        system = messages[0].content
        user = "\n".join(
            message.content
            for message in messages
            if message.role == "user"
        )
        self.assertIn("provided tools", system)
        self.assertIn("declared natively", system)
        self.assertIn("declared natively", user)
        self.assertNotIn("Return exactly one JSON object", system)
        self.assertNotIn("Return JSON only", system)
        self.assertNotIn('"action": "list_files"', system)
        self.assertIn(NATIVE_TOOL_INSTRUCTION, user)
        for field in (
            "problem",
            "outcome",
            "product_intent",
            "user_experience",
            "scope",
            "non_goals",
            "requirements",
            "acceptance",
            "constraints",
            "e2e",
            "assumptions",
            "external_dependencies",
            "risks",
            "goals",
            "user_decisions",
            "user_stories",
            "open_questions",
            "related_documents",
            "revision_history",
        ):
            self.assertIn(field, system)
        for rule in (
            "real browser",
            "emulator, simulator or real",
            "genuinely external calls",
            "Documentation is text and is verified by review",
            "A respec issue is a binding decision",
            "Group every requirement and acceptance criterion",
            "recorded user decision that names a scenario",
            "English",
        ):
            self.assertIn(rule, system)

    def test_structured_calls_run_in_order_with_results_fed_back(self) -> None:
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "c1",
                            "list_files",
                            json.dumps(
                                {"repo_id": "main", "path": "."}
                            ),
                        ),
                        ToolCall(
                            "c2",
                            "read_file",
                            json.dumps(
                                {
                                    "repo_id": "main",
                                    "path": "module.py",
                                }
                            ),
                        ),
                    ),
                ),
                ModelReply(json.dumps(SPEC)),
            ]
        )
        written = self._write(client)
        self.assertEqual(written, specs._normalize_spec(SPEC, INTENT))
        self.assertEqual(client.text_requests, [])
        self.assertEqual(len(client.requests), 2)
        second = client.requests[1][0]
        assistant = [
            message
            for message in second
            if message.role == "assistant" and message.tool_calls
        ]
        self.assertEqual(len(assistant), 1)
        self.assertEqual(
            [call.id for call in assistant[0].tool_calls], ["c1", "c2"]
        )
        tool_results = [
            message for message in second if message.role == "tool"
        ]
        self.assertEqual(
            [message.tool_call_id for message in tool_results],
            ["c1", "c2"],
        )
        self.assertIn("module.py", tool_results[0].content)
        self.assertIn("VALUE = 1", tool_results[1].content)

    def test_unknown_action_and_unusable_inputs_become_failure_results(
        self,
    ) -> None:
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "c1",
                            product.UPDATE_PRODUCT,
                            json.dumps({"goal": "hijacked"}),
                        ),
                        ToolCall("c2", "read_file", "{not json"),
                        ToolCall(
                            "c3",
                            "read_file",
                            json.dumps({"repo_id": "main"}),
                        ),
                    ),
                ),
                ModelReply(json.dumps(SPEC)),
            ]
        )
        written = self._write(client)
        self.assertEqual(written["requirements"], SPEC["requirements"])
        failures = [
            message
            for message in client.requests[1][0]
            if message.role == "tool"
        ]
        self.assertEqual(
            [message.tool_call_id for message in failures],
            ["c1", "c2", "c3"],
        )
        self.assertIn("unknown action", failures[0].content)
        self.assertIn(product.UPDATE_PRODUCT, failures[0].content)
        self.assertIn("not valid JSON", failures[1].content)
        self.assertIn("missing required input", failures[2].content)
        self.assertNotEqual(
            product.load(self.layout).get("goal", ""), "hijacked"
        )

    def test_no_counter_interrupts_repeated_unusable_calls(self) -> None:
        replies: list[ModelReply] = []
        for index in range(25):
            if index % 2 == 0:
                replies.append(
                    _call(
                        f"bad-{index}",
                        "write_file",
                        {"path": "x.py", "content": ""},
                    )
                )
            else:
                replies.append(
                    _call(
                        f"bad-{index}",
                        "read_file",
                        {"repo_id": "main"},
                    )
                )
        replies.append(ModelReply(json.dumps(SPEC)))
        client = _ToolClient(replies)
        written = self._write(client)
        self.assertEqual(written["requirements"], SPEC["requirements"])
        self.assertEqual(len(client.requests), 26)
        self.assertEqual(client.text_requests, [])

    def test_text_actions_are_not_executed_when_native_tools_exist(
        self,
    ) -> None:
        client = _ToolClient(
            [
                ModelReply(
                    json.dumps(
                        {
                            "action": "list_files",
                            "repo_id": "main",
                            "path": ".",
                        }
                    )
                ),
                ModelReply(
                    json.dumps(
                        {
                            "question": "Where does the data live?",
                            "options": [
                                {
                                    "label": "Local file",
                                    "description": "One file",
                                }
                            ],
                            "multi_select": False,
                        }
                    )
                ),
                ModelReply(json.dumps(SPEC)),
            ]
        )
        written = self._write(client)
        self.assertEqual(written["requirements"], SPEC["requirements"])
        self.assertEqual(client.text_requests, [])
        self.assertEqual(
            questions.pending(
                self.layout, questions.REQUIREMENTS_WRITER
            ),
            [],
        )
        action_correction = client.requests[1][0][-1]
        self.assertEqual(action_correction.role, "user")
        self.assertIn("declared natively", action_correction.content)
        question_correction = client.requests[2][0][-1]
        self.assertEqual(question_correction.role, "user")
        self.assertIn("declared natively", question_correction.content)

    def test_text_fallback_produces_the_same_specification(self) -> None:
        native = _ToolClient([ModelReply(json.dumps(SPEC))])
        native_written = self._write(native)
        fallback = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "read_file",
                        "repo_id": "main",
                        "path": "module.py",
                    }
                ),
                json.dumps(SPEC),
            ]
        )
        self.assertFalse(getattr(fallback, "supports_tools", False))
        fallback_written = self._write(fallback)
        self.assertEqual(fallback_written, native_written)
        self.assertEqual(
            fallback_written["requirements"], SPEC["requirements"]
        )
        observations = "\n".join(
            message.content for message in fallback.requests[1]
        )
        self.assertIn("VALUE = 1", observations)
        self.assertEqual(fallback_written["product_intent"], SPEC["product_intent"])
        self.assertEqual(fallback_written["user_decisions"], SPEC["user_decisions"])

    def test_other_roles_keep_their_stage_declarations(self) -> None:
        self.assertNotIn(
            questions.QUESTION_CAPABILITY,
            TOOL_NAMES,
        )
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
        self.assertIn(
            PRODUCE_PLAN, planner_declaration().names
        )
        self.assertNotIn(
            PRODUCE_PLAN,
            specs.requirements_writer_declaration().names,
        )


if __name__ == "__main__":
    unittest.main()
