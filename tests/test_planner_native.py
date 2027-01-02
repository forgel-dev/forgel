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
from forgel.planner import (
    CORRECTION_ASK,
    CORRECTION_RESPEC,
    CORRECTION_REVISE,
    PRODUCE_PLAN,
    plan_project,
    planner_correction_declaration,
    planner_declaration,
)
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.tasks import list_tasks

REPO_ROOT = Path(__file__).resolve().parents[1]
GOAL = "Bring the project to M1"

LOCAL = {"label": "Local file", "description": "One file next to the app"}
SERVER = {
    "label": "Server database",
    "description": "A database the server owns",
}
CSV = {"label": "CSV", "description": "Comma separated values"}
JSON = {"label": "JSON", "description": "JSON documents"}
OPTIONS = [LOCAL, SERVER]

PLAN = {
    "notes": "One small step, in order.",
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
    "scope": ["the health endpoint"],
    "non_goals": [],
    "requirements": ["Expose GET /health"],
    "acceptance": ["GET /health returns 200"],
    "constraints": [],
    "assumptions": [],
    "risks": [],
}

CRITIC = {"sufficient": True, "findings": []}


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
            raise AssertionError("no text reply left")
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


def _call(call_id: str, name: str, arguments: dict[str, Any]) -> ModelReply:
    return ModelReply(
        "",
        tool_calls=(
            ToolCall(call_id, name, json.dumps(arguments)),
        ),
    )


def _plan_call(
    call_id: str, payload: dict[str, Any] | None = None
) -> ModelReply:
    return _call(call_id, PRODUCE_PLAN, payload or PLAN)


def _review_call(
    call_id: str = "review-1",
    payload: dict[str, Any] | None = None,
) -> ModelReply:
    return _call(
        call_id,
        specs.RELEASE_REVIEW_CAPABILITY,
        payload or {"sufficient": True, "findings": [], "coverage": []},
    )


def _owner_call(call_id: str, arguments: dict[str, Any]) -> ModelReply:
    return _call(call_id, questions.QUESTION_CAPABILITY, arguments)


class PlannerNativeCase(unittest.TestCase):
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
        self.project_id = create_project(
            self.settings, self.ledger, "Planner native", "A brief."
        )
        project = self.ledger.get_project(self.project_id)
        assert project is not None
        self.project = project
        self.layout = ProjectLayout.detect(project["workspace"])
        self._attach_repo(self.layout)

    def _attach_repo(self, layout: ProjectLayout) -> None:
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
        (layout.repo_path("main")).mkdir(parents=True, exist_ok=True)

    def _fresh(
        self, name: str
    ) -> tuple[Settings, Ledger, dict[str, Any], ProjectLayout]:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        settings = Settings(
            home=Path(tmp.name),
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
        )
        ledger = Ledger(settings.db_path)
        self.addCleanup(ledger.close)
        project_id = create_project(settings, ledger, name, "A brief.")
        project = ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        self._attach_repo(layout)
        return settings, ledger, project, layout

    def _plan(
        self,
        client: Any,
        goal: str = GOAL,
        **kwargs: Any,
    ):
        return plan_project(
            self.settings,
            self.ledger,
            self.project,
            goal,
            client=client,
            log=lambda _m: None,
            **kwargs,
        )

    def test_the_planner_declares_only_its_stage_actions_natively(
        self,
    ) -> None:
        declaration = planner_declaration()
        self.assertEqual(
            set(declaration.names),
            {
                PRODUCE_PLAN,
                questions.QUESTION_CAPABILITY,
                "list_files",
                "read_file",
                "search_files",
                "web_search",
                "web_fetch",
                "context_page",
            },
        )
        coding_only = {"write_file", "edit_file", "run", "done"}
        self.assertTrue(coding_only.issubset(TOOL_NAMES))
        for forbidden in (
            product.UPDATE_PRODUCT,
            product.SIZE_REQUEST,
            "write_spec",
            "review_release",
            "accept_task",
            *coding_only,
        ):
            self.assertNotIn(forbidden, declaration.names)
        for action in declaration.actions:
            self.assertTrue(action.description.strip())
            self.assertTrue(action.properties)
            for required in action.required:
                self.assertIn(required, action.properties)

        client = _ToolClient(
            [
                _owner_call(
                    "call-1",
                    {
                        "question": "Local or hosted?",
                        "options": OPTIONS,
                        "multi_select": False,
                    },
                )
            ]
        )
        paused = self._plan(client, goal="Local or hosted?")
        self.assertTrue(paused.paused)
        self.assertEqual(client.text_requests, [])
        self.assertEqual(
            [tool["function"]["name"] for tool in client.requests[0][1]],
            list(declaration.names),
        )
        contents = "\n".join(
            message.content for message in client.requests[0][0]
        )
        self.assertIn(NATIVE_TOOL_INSTRUCTION, contents)
        self.assertIn(PRODUCE_PLAN, client.requests[0][0][1].content)

    def test_a_structured_plan_call_yields_the_text_path_outcome(
        self,
    ) -> None:
        text_settings, text_ledger, text_project, _ = self._fresh(
            "Text plan"
        )
        text_client = ScriptedModelClient(
            [json.dumps(PLAN), json.dumps(SPEC), json.dumps(CRITIC)]
        )
        text_result = plan_project(
            text_settings,
            text_ledger,
            text_project,
            GOAL,
            client=text_client,
            log=lambda _m: None,
        )

        native_client = _ToolClient(
            [
                _plan_call("call-1"),
                ModelReply(json.dumps(SPEC)),
                _review_call("call-2"),
            ]
        )
        native_result = self._plan(native_client)
        self.assertFalse(native_result.paused)
        self.assertFalse(native_result.blocked)
        self.assertEqual(
            [
                (item["title"], item["summary"], item["repo_id"])
                for item in native_result.tasks
            ],
            [
                (item["title"], item["summary"], item["repo_id"])
                for item in text_result.tasks
            ],
        )
        self.assertEqual(
            [task["title"] for task in list_tasks(self.layout)],
            [PLAN["tasks"][0]["title"]],
        )
        self.assertIn(PLAN["notes"], native_result.notes)
        self.assertIn(PLAN["notes"], text_result.notes)
        self.assertEqual(
            native_result.repositories, text_result.repositories
        )
        self.assertTrue(native_client.requests)

    def test_structured_research_runs_and_unknown_actions_are_rejected(
        self,
    ) -> None:
        repo = self.layout.repo_path("main")
        (repo / "module.py").write_text(
            "VALUE = 1\n", encoding="utf-8"
        )
        client = _ToolClient(
            [
                _call(
                    "call-1",
                    "list_files",
                    {"repo_id": "main", "path": "."},
                ),
                _call(
                    "call-2",
                    product.UPDATE_PRODUCT,
                    {"goal": "hijacked", "decisions": []},
                ),
                _plan_call("call-3"),
                ModelReply(json.dumps(SPEC)),
                _review_call("call-4"),
            ],
        )
        result = self._plan(client)
        self.assertFalse(result.paused)
        self.assertEqual(len(result.tasks), 1)

        second = client.requests[1][0]
        observations = [
            message
            for message in second
            if message.role == "tool" and "module.py" in message.content
        ]
        self.assertTrue(observations)

        third = client.requests[2][0]
        failures = [
            message
            for message in third
            if message.role == "tool"
            and "unknown action" in message.content
        ]
        self.assertTrue(failures)
        self.assertIn(product.UPDATE_PRODUCT, failures[-1].content)
        self.assertIn(PRODUCE_PLAN, failures[-1].content)
        self.assertIn(
            questions.QUESTION_CAPABILITY, failures[-1].content
        )
        self.assertNotEqual(
            product.load(self.layout).get("goal", ""), "hijacked"
        )

    def test_the_planner_asks_several_questions_natively_and_resumes(
        self,
    ) -> None:
        payload = {
            "questions": [
                {
                    "question": "Should the endpoint be public?",
                    "options": OPTIONS,
                    "multi_select": False,
                },
                {
                    "question": "Which formats are needed?",
                    "options": [CSV, JSON],
                    "multi_select": True,
                },
            ]
        }
        client = _ToolClient([_owner_call("call-1", payload)])
        paused = self._plan(client, goal="Local or hosted?")
        self.assertTrue(paused.paused)
        self.assertEqual(paused.tasks, [])
        pending = questions.pending(self.layout, questions.PLANNER)
        self.assertEqual(
            [item.prompt for item in pending],
            [
                "Should the endpoint be public?",
                "Which formats are needed?",
            ],
        )
        self.assertEqual(
            [item.multi_select for item in pending], [False, True]
        )
        self.assertEqual(
            [item.label for item in pending[0].options],
            ["Local file", "Server database"],
        )
        self.assertTrue(pending[1].payload()["free_text"])
        self.assertEqual(
            pending[1].payload()["options"], [CSV, JSON]
        )
        self.assertEqual(
            [entry["id"] for entry in paused.questions],
            [item.id for item in pending],
        )

        questions.answer(
            self.layout,
            pending[0].id,
            ["Server database"],
        )
        questions.answer(
            self.layout,
            pending[1].id,
            ["CSV", "JSON"],
            "Also XML.",
        )
        resumed_client = _ToolClient(
            [
                _plan_call(
                    "call-2",
                    {
                        **PLAN,
                        "notes": "Uses the owner's recorded answers.",
                    },
                ),
                ModelReply(json.dumps(SPEC)),
                _review_call("call-3"),
            ]
        )
        resumed = self._plan(resumed_client, goal="Local or hosted?")
        self.assertFalse(resumed.paused)
        self.assertFalse(resumed.blocked)
        self.assertEqual(len(resumed.tasks), 1)
        prompt = resumed_client.requests[0][0][1].content
        self.assertIn("Owner decisions on your questions", prompt)
        self.assertIn("Server database", prompt)
        self.assertIn("Also XML.", prompt)
        self.assertIn(pending[0].id, prompt)
        self.assertIn(pending[1].id, prompt)
        self.assertIn(
            "Uses the owner's recorded answers.", resumed.notes
        )
        self.assertEqual(
            questions.pending(self.layout, questions.PLANNER), []
        )

    def test_a_text_plan_is_not_accepted_when_native_tools_are_available(
        self,
    ) -> None:
        client = _ToolClient(
            [
                ModelReply(json.dumps(PLAN)),
                _plan_call("call-2"),
                ModelReply(json.dumps(SPEC)),
                _review_call("call-3"),
            ]
        )
        result = self._plan(client)
        self.assertFalse(result.paused)
        self.assertEqual(len(result.tasks), 1)
        correction = client.requests[1][0][-1]
        self.assertEqual(correction.role, "user")
        self.assertIn(PRODUCE_PLAN, correction.content)
        self.assertIn(PLAN["notes"], result.notes)

    def test_repeated_unusable_calls_do_not_stop_planning(self) -> None:
        replies: list[ModelReply] = []
        for index in range(20):
            if index % 3 == 0:
                replies.append(
                    _call(
                        f"bad-{index}",
                        product.SIZE_REQUEST,
                        {"kind": "one_release"},
                    )
                )
            elif index % 3 == 1:
                replies.append(
                    _call(
                        f"bad-{index}",
                        PRODUCE_PLAN,
                        {"notes": "missing tasks"},
                    )
                )
            else:
                replies.append(
                    ModelReply(
                        json.dumps(
                            {
                                "notes": "text plan not allowed",
                                "tasks": [],
                            }
                        )
                    )
                )
        replies.append(_plan_call("good-plan"))
        replies.append(ModelReply(json.dumps(SPEC)))
        replies.append(_review_call("review-1"))
        client = _ToolClient(replies)
        result = self._plan(client)
        self.assertFalse(result.paused)
        self.assertEqual(len(result.tasks), 1)
        self.assertGreaterEqual(len(client.requests), 22)
        self.assertIn(PLAN["notes"], result.notes)

    def test_a_service_without_tool_support_keeps_the_text_path(
        self,
    ) -> None:
        settings, ledger, project, _ = self._fresh("Fallback plan")
        client = ScriptedModelClient(
            [json.dumps(PLAN), json.dumps(SPEC), json.dumps(CRITIC)]
        )
        self.assertFalse(getattr(client, "supports_tools", False))
        result = plan_project(
            settings,
            ledger,
            project,
            GOAL,
            client=client,
            log=lambda _m: None,
        )
        self.assertFalse(result.paused)
        self.assertEqual(len(result.tasks), 1)
        self.assertEqual(
            result.tasks[0]["title"], PLAN["tasks"][0]["title"]
        )
        self.assertIn(PLAN["notes"], result.notes)

        settings, ledger, project, layout = self._fresh(
            "Fallback question"
        )
        payload = {
            "questions": [
                {
                    "question": "Which formats are needed?",
                    "options": [CSV, JSON],
                    "multi_select": True,
                }
            ]
        }
        paused = plan_project(
            settings,
            ledger,
            project,
            "Which formats are needed?",
            client=ScriptedModelClient([json.dumps(payload)]),
            log=lambda _m: None,
        )
        self.assertTrue(paused.paused)
        pending = questions.pending(layout, questions.PLANNER)
        self.assertEqual(len(pending), 1)
        self.assertEqual(
            pending[0].prompt, "Which formats are needed?"
        )
        self.assertTrue(pending[0].multi_select)
        self.assertEqual(
            [item.label for item in pending[0].options],
            ["CSV", "JSON"],
        )

    def test_other_native_roles_keep_their_declarations(self) -> None:
        self.assertNotIn(PRODUCE_PLAN, product.product_declaration().names)
        self.assertIn(
            product.UPDATE_PRODUCT, product.product_declaration().names
        )
        self.assertIn(
            questions.QUESTION_CAPABILITY,
            product.product_declaration().names,
        )
        self.assertNotIn(
            PRODUCE_PLAN, controller_declaration("task_progress").names
        )
        self.assertNotIn(PRODUCE_PLAN, chat_declaration().names)

    def test_planner_correction_declares_only_its_stage_actions(
        self,
    ) -> None:
        declaration = planner_correction_declaration()
        self.assertEqual(
            list(declaration.names),
            [
                CORRECTION_RESPEC,
                CORRECTION_REVISE,
                CORRECTION_ASK,
                "context_page",
            ],
        )
        self.assertEqual(
            declaration.decision_names,
            (CORRECTION_RESPEC, CORRECTION_REVISE, CORRECTION_ASK),
        )
        for foreign in (
            product.UPDATE_PRODUCT,
            product.SIZE_REQUEST,
            PRODUCE_PLAN,
            "list_files",
            "read_file",
            "search_files",
            "web_search",
            "web_fetch",
            questions.QUESTION_CAPABILITY,
            "write_spec",
            "write_file",
            "edit_file",
            "run",
            "done",
            "accept_task",
            "review_chunk",
            "report_findings",
            "submit_audit",
            "agree",
            "return",
        ):
            self.assertNotIn(foreign, declaration.names)
        for action in declaration.actions:
            self.assertTrue(action.description.strip(), action.name)
            self.assertTrue(action.properties, action.name)
            for required in action.required:
                self.assertIn(required, action.properties, action.name)
        for tool in declaration.tool_specs():
            function = tool["function"]
            self.assertTrue(function["description"].strip())
            parameters = function["parameters"]
            self.assertTrue(
                set(parameters["required"])
                <= set(parameters["properties"]),
                function["name"],
            )

    def test_native_correction_respec_matches_the_text_path_outcome(
        self,
    ) -> None:
        issue = "the result conflicts with task 1"
        revised = dict(SPEC)
        revised["requirements"] = ["Deliver the corrected result"]
        native_settings, native_ledger, native_project, native_layout = (
            self._fresh("Native correction")
        )
        native_client = _ToolClient(
            [
                _plan_call("p1"),
                ModelReply(json.dumps(SPEC)),
                _review_call(
                    "r1",
                    {
                        "sufficient": False,
                        "findings": [
                            {
                                "task": 0,
                                "kind": "contradiction",
                                "issue": issue,
                            }
                        ],
                    },
                ),
                _call(
                    "c1",
                    CORRECTION_RESPEC,
                    {"respec": [{"task": 0, "issue": issue}]},
                ),
                ModelReply(json.dumps(revised)),
                _review_call("r2"),
            ]
        )
        native_result = plan_project(
            native_settings,
            native_ledger,
            native_project,
            GOAL,
            client=native_client,
            log=lambda _m: None,
        )
        text_settings, text_ledger, text_project, _ = self._fresh(
            "Text correction"
        )
        text_client = ScriptedModelClient(
            [
                json.dumps(PLAN),
                json.dumps(SPEC),
                json.dumps(
                    {
                        "sufficient": False,
                        "findings": [
                            {
                                "task": 0,
                                "kind": "contradiction",
                                "issue": issue,
                            }
                        ],
                    }
                ),
                json.dumps(
                    {
                        "plan_decision": "respec",
                        "respec": [{"task": 0, "issue": issue}],
                    }
                ),
                json.dumps(revised),
                json.dumps({"sufficient": True, "findings": []}),
            ]
        )
        text_result = plan_project(
            text_settings,
            text_ledger,
            text_project,
            GOAL,
            client=text_client,
            log=lambda _m: None,
        )
        self.assertFalse(native_result.blocked)
        self.assertFalse(text_result.blocked)
        self.assertEqual(native_client.text_requests, [])
        self.assertEqual(
            [item["title"] for item in native_result.tasks],
            [item["title"] for item in text_result.tasks],
        )
        self.assertEqual(
            [item["requirements"] for item in native_result.tasks],
            [item["requirements"] for item in text_result.tasks],
        )
        self.assertEqual(
            native_result.tasks[0]["requirements"],
            ["Deliver the corrected result"],
        )
        declaration = planner_correction_declaration()
        correction_requests = [
            messages
            for messages, tools in native_client.requests
            if [tool["function"]["name"] for tool in tools]
            == list(declaration.names)
        ]
        self.assertTrue(correction_requests)
        prompt = "\n".join(
            message.content for message in correction_requests[0]
        )
        self.assertIn(issue, prompt)
        self.assertIn("Choose the smallest correction", prompt)
        self.assertIn("declared tools", prompt)
        self.assertIn("Never choose a respec or revise that drops", prompt)
        self.assertIn("recorded owner decision", prompt)

    def test_native_correction_does_not_accept_fixed_json_action_text(
        self,
    ) -> None:
        issue = "the result conflicts with task 1"
        revised = dict(SPEC)
        revised["requirements"] = ["Deliver the corrected result"]
        client = _ToolClient(
            [
                _plan_call("p1"),
                ModelReply(json.dumps(SPEC)),
                _review_call(
                    "r1",
                    {
                        "sufficient": False,
                        "findings": [
                            {
                                "task": 0,
                                "kind": "contradiction",
                                "issue": issue,
                            }
                        ],
                    },
                ),
                ModelReply(
                    json.dumps(
                        {
                            "plan_decision": "respec",
                            "respec": [{"task": 0, "issue": issue}],
                        }
                    )
                ),
                _call(
                    "c1",
                    CORRECTION_RESPEC,
                    {"respec": [{"task": 0, "issue": issue}]},
                ),
                ModelReply(json.dumps(revised)),
                _review_call("r2"),
            ]
        )
        result = self._plan(client)
        self.assertFalse(result.blocked)
        self.assertEqual(
            result.tasks[0]["requirements"],
            ["Deliver the corrected result"],
        )
        declaration = planner_correction_declaration()
        correction_requests = [
            messages
            for messages, tools in client.requests
            if [tool["function"]["name"] for tool in tools]
            == list(declaration.names)
        ]
        self.assertEqual(len(correction_requests), 2)
        correction = correction_requests[1][-1]
        self.assertEqual(correction.role, "user")
        self.assertIn("declared decision actions", correction.content)
        self.assertIn("the decision must be called as a declared tool", correction.content)

    def test_native_correction_continues_after_invalid_calls_without_limit(
        self,
    ) -> None:
        issue = "the result is missing its check"
        revised = dict(SPEC)
        revised["requirements"] = ["Deliver the corrected result"]
        replies: list[ModelReply] = [
            _plan_call("p1"),
            ModelReply(json.dumps(SPEC)),
            _review_call(
                "r1",
                {
                    "sufficient": False,
                    "findings": [
                        {
                            "task": 0,
                            "kind": "completeness",
                            "issue": issue,
                        }
                    ],
                },
            ),
        ]
        for index in range(25):
            if index % 4 == 0:
                replies.append(_call(f"bad{index}", PRODUCE_PLAN, PLAN))
            elif index % 4 == 1:
                replies.append(
                    _call(
                        f"bad{index}",
                        CORRECTION_RESPEC,
                        {"respec": []},
                    )
                )
            elif index % 4 == 2:
                replies.append(
                    _call(
                        f"bad{index}",
                        CORRECTION_RESPEC,
                        {"respec": [{"task": 9, "issue": "x"}]},
                    )
                )
            else:
                replies.append(
                    _call(
                        f"bad{index}",
                        CORRECTION_RESPEC,
                        "{not json",
                    )
                )
        replies.extend(
            [
                _call(
                    "good-respec",
                    CORRECTION_RESPEC,
                    {"respec": [{"task": 0, "issue": issue}]},
                ),
                ModelReply(json.dumps(revised)),
                _review_call("r2"),
            ]
        )
        client = _ToolClient(replies)
        result = self._plan(client)
        self.assertFalse(result.paused)
        self.assertFalse(result.blocked)
        self.assertEqual(len(client.requests), 31)
        self.assertEqual(client.text_requests, [])
        failures = [
            message.content
            for messages, _tools in client.requests
            for message in messages
            if message.role == "tool"
        ]
        for expected in (
            "unknown action",
            "no respec changes",
            "task index 9 is outside the plan",
            "must be a JSON object",
        ):
            self.assertTrue(
                any(expected in content for content in failures),
                expected,
            )
        self.assertEqual(
            result.tasks[0]["requirements"],
            ["Deliver the corrected result"],
        )

    def test_native_correction_uses_recorded_owner_answers_and_questions(
        self,
    ) -> None:
        settings, ledger, project, layout = self._fresh(
            "Answered correction"
        )
        answered = questions.ask(
            layout,
            questions.PRODUCT,
            "Where does the data live?",
            [
                {"label": "Local", "description": "One file"},
                {"label": "Server", "description": "A database"},
            ],
        )
        owner_words = "Keep it on the server."
        questions.answer(layout, answered.id, [], owner_words)
        pending = questions.ask(
            layout,
            questions.PRODUCT,
            "Which export format is needed?",
            ["CSV", "JSON"],
        )
        issue = "the result conflicts with task 1"
        revised = dict(SPEC)
        revised["requirements"] = ["Deliver the corrected result"]
        client = _ToolClient(
            [
                _plan_call("p1"),
                ModelReply(json.dumps(SPEC)),
                _review_call(
                    "r1",
                    {
                        "sufficient": False,
                        "findings": [
                            {
                                "task": 0,
                                "kind": "contradiction",
                                "issue": issue,
                            }
                        ],
                    },
                ),
                _call(
                    "ask-again",
                    CORRECTION_ASK,
                    {
                        "product_question": "Where does the data live?",
                        "product_options": [
                            {"label": "Local", "description": "One file"},
                            {
                                "label": "Server",
                                "description": "A database",
                            },
                        ],
                        "product_multi_select": False,
                    },
                ),
                _call(
                    "respec-1",
                    CORRECTION_RESPEC,
                    {"respec": [{"task": 0, "issue": issue}]},
                ),
                ModelReply(json.dumps(revised)),
                _review_call("r2"),
            ]
        )
        result = plan_project(
            settings,
            ledger,
            project,
            GOAL,
            client=client,
            log=lambda _m: None,
        )
        self.assertFalse(result.paused)
        self.assertFalse(result.blocked)
        self.assertEqual(client.text_requests, [])
        failures = [
            message.content
            for messages, _tools in client.requests
            for message in messages
            if message.role == "tool"
        ]
        self.assertTrue(
            any(
                "already answered by the owner" in content
                and owner_words in content
                for content in failures
            )
        )
        declaration = planner_correction_declaration()
        correction_requests = [
            messages
            for messages, tools in client.requests
            if [tool["function"]["name"] for tool in tools]
            == list(declaration.names)
        ]
        self.assertTrue(correction_requests)
        prompt = "\n".join(
            message.content for message in correction_requests[0]
        )
        for marker in (
            answered.id,
            "Where does the data live?",
            owner_words,
            "Status: answered",
            pending.id,
            "Which export format is needed?",
            "unanswered",
        ):
            self.assertIn(marker, prompt)
        self.assertEqual(
            len(questions.all_questions(layout)),
            2,
        )
