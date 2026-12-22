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
from forgel.planner import PRODUCE_PLAN, plan_project
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.tasks import list_tasks

REPO_ROOT = Path(__file__).resolve().parents[1]

LOCAL = {"label": "Local file", "description": "One file next to the app"}
SERVER = {
    "label": "Server database",
    "description": "A database the server owns",
}
CSV = {"label": "CSV", "description": "Comma separated values"}
JSON = {"label": "JSON", "description": "JSON documents"}
OPTIONS = [LOCAL, SERVER]

PLAN = {
    "notes": "One small step.",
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
        self, messages: list[ModelMessage], model: str | None = None
    ) -> str:
        self.text_requests.append(list(messages))
        if not self.text_replies:
            raise AssertionError("the native client must not take the text path")
        return self.text_replies.pop(0)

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


def _call(call_id: str, arguments: dict[str, Any]) -> ModelReply:
    return ModelReply(
        "",
        tool_calls=(
            ToolCall(
                call_id,
                questions.QUESTION_CAPABILITY,
                json.dumps(arguments),
            ),
        ),
    )


def _plan_call(call_id: str) -> ModelReply:
    return ModelReply(
        "",
        tool_calls=(
            ToolCall(call_id, PRODUCE_PLAN, json.dumps(PLAN)),
        ),
    )


def _review_call(call_id: str) -> ModelReply:
    return ModelReply(
        "",
        tool_calls=(
            ToolCall(
                call_id,
                specs.RELEASE_REVIEW_CAPABILITY,
                json.dumps(
                    {"sufficient": True, "findings": [], "coverage": []}
                ),
            ),
        ),
    )


def _product_data() -> dict[str, Any]:
    return {
        "goal": "A product with one goal.",
        "stacks": [],
        "repositories": [],
        "decisions": [
            {
                "id": "D-001",
                "decision": "The product stays local.",
                "source": "owner",
            }
        ],
        "roadmap": {"milestones": []},
    }


def _normalized_questions(layout: ProjectLayout, agent: str) -> list[dict]:
    result = []
    for item in questions.all_questions(layout):
        if item.agent != agent:
            continue
        result.append(
            {
                "agent": item.agent,
                "prompt": item.prompt,
                "options": [
                    option.payload() for option in item.options
                ],
                "multi_select": item.multi_select,
                "free_text": item.payload()["free_text"],
                "status": item.status,
            }
        )
    return result


class QuestionCase(unittest.TestCase):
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
            self.settings, self.ledger, "Questions", "A brief."
        )
        project = self.ledger.get_project(self.project_id)
        assert project is not None
        self.project = project
        self.layout = ProjectLayout.detect(project["workspace"])


class NativeQuestionMechanismTest(QuestionCase):
    def test_only_entitled_roles_are_offered_the_owner_question_action(
        self,
    ) -> None:
        for role in (
            questions.PRODUCT,
            questions.PLANNER,
            questions.REQUIREMENTS_WRITER,
        ):
            with self.subTest(role=role):
                declaration = questions.declaration(role)
                self.assertIn(questions.QUESTION_CAPABILITY, declaration)
                tool = next(
                    spec
                    for spec in declaration.tool_specs()
                    if spec["function"]["name"]
                    == questions.QUESTION_CAPABILITY
                )
                parameters = tool["function"]["parameters"]["properties"]
                self.assertIn("question", parameters)
                self.assertIn("options", parameters)
                self.assertIn("multi_select", parameters)
                self.assertIn("questions", parameters)
                item = parameters["questions"]["items"]
                self.assertIn("question", item["properties"])
                self.assertIn("options", item["properties"])
                self.assertIn("multi_select", item["properties"])
                self.assertIn(
                    "free text", tool["function"]["description"].lower()
                )
        for role in (
            "coding",
            "controller",
            "project",
            "reviewer",
            "qa",
            "release audit",
        ):
            with self.subTest(role=role):
                self.assertNotIn(
                    questions.QUESTION_CAPABILITY,
                    questions.declaration(role),
                )
        for declaration in (
            controller_declaration("task_progress"),
            chat_declaration(),
        ):
            self.assertNotIn(
                questions.QUESTION_CAPABILITY, declaration.names
            )
        self.assertNotIn(
            questions.QUESTION_CAPABILITY, TOOL_NAMES
        )

    def test_invalid_answers_leave_the_question_pending_without_a_limit(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout,
            questions.PRODUCT,
            "Which exports do you need?",
            [CSV, JSON],
            multi_select=True,
        )
        for _attempt in range(25):
            with self.assertRaises(questions.AnswerError):
                questions.answer(self.layout, asked.id, [], "   ")
            self.assertEqual(
                [item.id for item in questions.pending(self.layout)],
                [asked.id],
            )
        self.assertIsNone(
            questions.get(self.layout, asked.id).answer
        )
        questions.answer(
            self.layout, asked.id, ["CSV", "JSON"], "Also XML."
        )
        recorded = questions.get(self.layout, asked.id)
        decision = questions.decision(recorded)
        self.assertEqual(
            [item["label"] for item in decision["choices"]],
            ["CSV", "JSON"],
        )
        self.assertEqual(decision["text"], "Also XML.")
        self.assertTrue(decision["own_text"])
        self.assertEqual(decision["choices"][0]["description"], CSV["description"])

    def test_an_invalid_single_answer_for_several_options_stays_pending(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout,
            questions.PLANNER,
            "Which surface first?",
            [LOCAL, SERVER],
        )
        for _attempt in range(12):
            with self.assertRaises(questions.AnswerError):
                questions.answer(
                    self.layout, asked.id, ["Local file", "Server database"]
                )
            self.assertTrue(questions.get(self.layout, asked.id).pending)
        questions.answer(self.layout, asked.id, ["Local file"])
        decision = questions.decision(questions.get(self.layout, asked.id))
        self.assertEqual(
            [item["label"] for item in decision["choices"]], ["Local file"]
        )
        self.assertEqual(decision["text"], "")
        self.assertFalse(decision["own_text"])


class ProductQuestionNativeTest(QuestionCase):
    def _save(self) -> None:
        product.save(self.layout, _product_data())

    def _contradiction(self) -> dict[str, Any]:
        data = _product_data()
        data["question"] = {
            "question": "TEXT-QUESTION?",
            "options": OPTIONS,
            "multi_select": False,
        }
        return data

    def _resumed(self) -> dict[str, Any]:
        data = _product_data()
        data["decisions"] = list(data["decisions"]) + [
            {
                "id": "D-002",
                "decision": "The product runs hosted.",
                "source": "owner",
            }
        ]
        return data

    def test_the_product_agent_asks_by_a_declared_action(
        self,
    ) -> None:
        self._save()
        client = _ToolClient(
            [
                _call(
                    "call-1",
                    {
                        "question": "Local or hosted?",
                        "options": OPTIONS,
                        "multi_select": False,
                    },
                )
            ]
        )
        asked = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Make it hosted.",
            client,
            log=lambda _m: None,
        )
        self.assertEqual(asked["question"], "Local or hosted?")
        pending = questions.pending(self.layout, questions.PRODUCT)
        self.assertEqual([item.id for item in pending], [asked["id"]])
        self.assertEqual(pending[0].prompt, "Local or hosted?")
        self.assertEqual(
            [item.label for item in pending[0].options],
            ["Local file", "Server database"],
        )
        self.assertFalse(pending[0].multi_select)
        self.assertEqual(client.text_requests, [])
        self.assertEqual(
            [tool["function"]["name"] for tool in client.requests[0][1]],
            list(product.product_declaration().names),
        )
        self.assertIn(
            questions.QUESTION_CAPABILITY,
            product.product_declaration().names,
        )

    def test_the_product_agent_does_not_use_a_text_question_when_native(
        self,
    ) -> None:
        self._save()
        client = _ToolClient(
            [
                ModelReply(json.dumps(self._contradiction())),
                _call(
                    "call-2",
                    {
                        "question": "NATIVE-QUESTION?",
                        "options": OPTIONS,
                        "multi_select": False,
                    },
                ),
            ]
        )
        asked = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Make it hosted.",
            client,
            log=lambda _m: None,
        )
        self.assertEqual(asked["question"], "NATIVE-QUESTION?")
        pending = questions.pending(self.layout, questions.PRODUCT)
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0].prompt, "NATIVE-QUESTION?")
        self.assertEqual(client.text_requests, [])
        self.assertEqual(len(client.requests), 2)
        correction = client.requests[1][0][-1]
        self.assertEqual(correction.role, "user")
        self.assertIn("declared natively", correction.content)

    def test_the_product_agent_resumes_from_the_recorded_answer(self) -> None:
        self._save()
        client = _ToolClient(
            [
                _call(
                    "call-1",
                    {
                        "question": "Local or hosted?",
                        "options": OPTIONS,
                        "multi_select": False,
                    },
                )
            ]
        )
        asked = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Make it hosted.",
            client,
            log=lambda _m: None,
        )
        words = "Hosted is fine, keep the same feature set."
        questions.answer(self.layout, asked["id"], [], words)
        next_client = _ToolClient(
            [ModelReply(json.dumps(self._resumed()))]
        )
        saved = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Make it hosted.",
            next_client,
            log=lambda _m: None,
        )
        prompt = next_client.requests[0][0][1].content
        self.assertIn("Owner decisions on your questions", prompt)
        self.assertIn(words, prompt)
        self.assertIn(asked["id"], prompt)
        self.assertEqual(len(saved["decisions"]), 2)
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )
        self.assertEqual(next_client.text_requests, [])

    def test_the_product_agent_does_not_ask_a_question_twice(self) -> None:
        self._save()
        client = _ToolClient(
            [
                _call(
                    "call-1",
                    {
                        "question": "Local or hosted?",
                        "options": OPTIONS,
                        "multi_select": False,
                    },
                )
            ]
        )
        asked = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Make it hosted.",
            client,
            log=lambda _m: None,
        )
        words = "Hosted is fine."
        questions.answer(self.layout, asked["id"], [], words)
        repeated = _call(
            "call-2",
            {
                "question": "Local or hosted?",
                "options": OPTIONS,
                "multi_select": False,
            },
        )
        next_client = _ToolClient(
            [repeated, ModelReply(json.dumps(self._resumed()))]
        )
        saved = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Make it hosted.",
            next_client,
            log=lambda _m: None,
        )
        self.assertEqual(len(saved["decisions"]), 2)
        self.assertEqual(
            len(questions.all_questions(self.layout)), 1
        )
        tool_result = next_client.requests[1][0][-1]
        self.assertEqual(tool_result.role, "tool")
        self.assertIn("already answered by the owner", tool_result.content)
        self.assertIn(words, tool_result.content)


class ProductQuestionFallbackTest(QuestionCase):
    def _project(self, name: str) -> tuple[dict[str, Any], ProjectLayout]:
        project_id = create_project(
            self.settings, self.ledger, name, "A brief."
        )
        record = self.ledger.get_project(project_id)
        assert record is not None
        layout = ProjectLayout.detect(record["workspace"])
        product.save(layout, _product_data())
        return record, layout

    def _question_list(self) -> list[dict[str, Any]]:
        return [
            {
                "question": "Local or hosted?",
                "options": OPTIONS,
                "multi_select": False,
            },
            {
                "question": "Which exports do you need?",
                "options": [CSV, JSON],
                "multi_select": True,
            },
        ]

    def _resumed_product(self) -> dict[str, Any]:
        data = _product_data()
        data["decisions"] = list(data["decisions"]) + [
            {
                "id": "D-002",
                "decision": "The product runs hosted.",
                "source": "owner",
            }
        ]
        return data

    def test_native_and_plain_text_paths_record_and_resume_identically(
        self,
    ) -> None:
        native_project, native_layout = self._project("Native")
        plain_project, plain_layout = self._project("Plain")
        payload = self._question_list()
        native_client = _ToolClient(
            [
                _call(
                    "call-1",
                    {"questions": payload},
                )
            ]
        )
        native_asked = product.refresh(
            self.settings,
            self.ledger,
            native_project,
            "Make it hosted.",
            native_client,
            log=lambda _m: None,
        )
        plain_data = _product_data()
        plain_data["questions"] = payload
        plain_client = ScriptedModelClient([json.dumps(plain_data)])
        plain_asked = product.refresh(
            self.settings,
            self.ledger,
            plain_project,
            "Make it hosted.",
            plain_client,
            log=lambda _m: None,
        )
        self.assertEqual(len(native_asked["questions"]), 2)
        self.assertEqual(len(plain_asked["questions"]), 2)
        self.assertEqual(
            _normalized_questions(native_layout, questions.PRODUCT),
            _normalized_questions(plain_layout, questions.PRODUCT),
        )
        native_pending = questions.pending(
            native_layout, questions.PRODUCT
        )
        plain_pending = questions.pending(
            plain_layout, questions.PRODUCT
        )
        self.assertEqual(
            [item.multi_select for item in native_pending],
            [False, True],
        )
        self.assertEqual(
            [item.multi_select for item in plain_pending],
            [False, True],
        )
        questions.answer(
            native_layout, native_pending[0].id, [], "Hosted is fine."
        )
        questions.answer(
            native_layout,
            native_pending[1].id,
            ["CSV", "JSON"],
            "Also XML.",
        )
        questions.answer(
            plain_layout, plain_pending[0].id, [], "Hosted is fine."
        )
        questions.answer(
            plain_layout,
            plain_pending[1].id,
            ["CSV", "JSON"],
            "Also XML.",
        )
        native_multi = questions.decision(
            questions.get(native_layout, native_pending[1].id)
        )
        plain_multi = questions.decision(
            questions.get(plain_layout, plain_pending[1].id)
        )
        self.assertEqual(
            [item["label"] for item in native_multi["choices"]],
            ["CSV", "JSON"],
        )
        self.assertEqual(native_multi["text"], "Also XML.")
        self.assertEqual(native_multi["choices"][0]["label"], "CSV")
        self.assertTrue(native_multi["own_text"])
        for field in (
            "agent",
            "prompt",
            "multi_select",
            "declined",
            "choices",
            "text",
            "own_text",
        ):
            self.assertEqual(native_multi[field], plain_multi[field])
        resumed = self._resumed_product()
        next_native = _ToolClient([ModelReply(json.dumps(resumed))])
        native_saved = product.refresh(
            self.settings,
            self.ledger,
            native_project,
            "Make it hosted.",
            next_native,
            log=lambda _m: None,
        )
        next_plain = ScriptedModelClient([json.dumps(resumed)])
        plain_saved = product.refresh(
            self.settings,
            self.ledger,
            plain_project,
            "Make it hosted.",
            next_plain,
            log=lambda _m: None,
        )
        self.assertEqual(native_saved, plain_saved)
        for client, ids in (
            (next_native, [item.id for item in native_pending]),
            (next_plain, [item.id for item in plain_pending]),
        ):
            prompt = (
                client.requests[0][0][1].content
                if isinstance(client, _ToolClient)
                else client.requests[0][1].content
            )
            self.assertIn("Owner decisions on your questions", prompt)
            self.assertIn("Hosted is fine.", prompt)
            self.assertIn("Also XML.", prompt)
            self.assertIn(ids[0], prompt)
            self.assertIn(ids[1], prompt)
        self.assertEqual(
            questions.deliveries(native_layout, questions.PRODUCT), []
        )
        self.assertEqual(
            questions.deliveries(plain_layout, questions.PRODUCT), []
        )

    def test_plain_text_fallback_records_a_single_question(
        self,
    ) -> None:
        data = _product_data()
        data["question"] = {
            "question": "Local or hosted?",
            "options": OPTIONS,
            "multi_select": True,
        }
        client = ScriptedModelClient([json.dumps(data)])
        asked = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Make it hosted.",
            client,
            log=lambda _m: None,
        )
        pending = questions.pending(self.layout, questions.PRODUCT)
        self.assertEqual([item.id for item in pending], [asked["id"]])
        self.assertTrue(pending[0].multi_select)
        self.assertEqual(
            [item.label for item in pending[0].options],
            ["Local file", "Server database"],
        )


class PlannerQuestionNativeTest(QuestionCase):
    def _manifests(self) -> None:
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
        (self.layout.repo_path("main")).mkdir(parents=True, exist_ok=True)

    def test_the_planner_asks_by_a_declared_action_and_resumes(
        self,
    ) -> None:
        self._manifests()
        question = {
            "question": "Should the endpoint be public?",
            "options": [LOCAL, SERVER],
            "multi_select": False,
        }
        client = _ToolClient([_call("call-1", question)])
        paused = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Local or hosted?",
            client=client,
            log=lambda _m: None,
        )
        self.assertTrue(paused.paused)
        self.assertTrue(paused.blocked)
        self.assertEqual(paused.tasks, [])
        pending = questions.pending(self.layout, questions.PLANNER)
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0].prompt, "Should the endpoint be public?")
        self.assertEqual(
            [item.label for item in pending[0].options],
            ["Local file", "Server database"],
        )
        self.assertEqual(paused.questions[0]["id"], pending[0].id)
        self.assertEqual(client.text_requests, [])
        offered = [
            tool["function"]["name"] for tool in client.requests[0][1]
        ]
        self.assertIn(PRODUCE_PLAN, offered)
        self.assertIn(questions.QUESTION_CAPABILITY, offered)

        words = "Public, because the team checks it from outside."
        questions.answer(self.layout, pending[0].id, [], words)
        next_client = _ToolClient(
            [
                _call("call-2", question),
                _plan_call("call-3"),
                ModelReply(json.dumps(SPEC)),
                _review_call("call-4"),
            ]
        )
        resumed = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Local or hosted?",
            client=next_client,
            log=lambda _m: None,
        )
        self.assertFalse(resumed.paused)
        self.assertFalse(resumed.blocked)
        self.assertEqual(len(list_tasks(self.layout)), 1)
        self.assertEqual(
            len(questions.all_questions(self.layout)), 1
        )
        prompt = next_client.requests[0][0][1].content
        self.assertIn(words, prompt)
        self.assertIn(pending[0].id, prompt)
        self.assertIn("Do not ask these questions again", prompt)
        rejection = next_client.requests[1][0][-1]
        self.assertEqual(rejection.role, "tool")
        self.assertIn("already answered by the owner", rejection.content)
        self.assertIn(words, rejection.content)
        self.assertIn(words, resumed.notes)
        self.assertIn(pending[0].id, resumed.notes)

    def test_the_planner_does_not_interpret_a_text_question_when_native(
        self,
    ) -> None:
        self._manifests()
        text_question = {
            "question": "TEXT-QUESTION?",
            "options": OPTIONS,
            "multi_select": False,
        }
        native_question = {
            "question": "NATIVE-QUESTION?",
            "options": OPTIONS,
            "multi_select": True,
        }
        client = _ToolClient(
            [
                ModelReply(json.dumps(text_question)),
                _call("call-2", native_question),
            ]
        )
        paused = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Local or hosted?",
            client=client,
            log=lambda _m: None,
        )
        self.assertTrue(paused.paused)
        pending = questions.pending(self.layout, questions.PLANNER)
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0].prompt, "NATIVE-QUESTION?")
        self.assertTrue(pending[0].multi_select)
        self.assertEqual(client.text_requests, [])
        self.assertEqual(len(client.requests), 2)
        correction = client.requests[1][0][-1]
        self.assertEqual(correction.role, "user")
        self.assertIn("declared natively", correction.content)

    def test_a_requirements_writer_question_pauses_the_plan(
        self,
    ) -> None:
        self._manifests()
        client = _ToolClient(
            [
                _plan_call("call-1"),
                _call(
                    "call-2",
                    {
                        "question": "Where does the data live?",
                        "options": OPTIONS,
                        "multi_select": False,
                    },
                ),
            ]
        )
        paused = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
        )
        self.assertTrue(paused.paused)
        self.assertEqual(paused.tasks, [])
        pending = questions.pending(
            self.layout, questions.REQUIREMENTS_WRITER
        )
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0].prompt, "Where does the data live?")
        self.assertEqual(paused.questions[0]["id"], pending[0].id)

    def test_the_planner_plain_text_fallback_records_several_questions(
        self,
    ) -> None:
        self._manifests()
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
        client = ScriptedModelClient([json.dumps(payload)])
        paused = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Local or hosted?",
            client=client,
            log=lambda _m: None,
        )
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
            [item.id for item in pending],
            [entry["id"] for entry in paused.questions],
        )


class RequirementsWriterQuestionNativeTest(QuestionCase):
    def _intent(self) -> dict[str, Any]:
        return {
            "title": "Add a health endpoint",
            "summary": "Expose GET /health",
            "repo_id": "main",
        }

    def _write(
        self, client: Any, intent: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        return specs.write_task_spec(
            self.settings,
            self.layout,
            "Bring the project to M1",
            "One small step.",
            intent or self._intent(),
            client,
            log=lambda _m: None,
        )

    def test_the_requirements_writer_asks_by_a_declared_action_and_resumes(
        self,
    ) -> None:
        payload = {
            "questions": [
                {
                    "question": "Where does the data live?",
                    "options": [LOCAL, SERVER],
                    "multi_select": False,
                },
                {
                    "question": "Which exports are needed?",
                    "options": [CSV, JSON],
                    "multi_select": True,
                },
            ]
        }
        client = _ToolClient([_call("call-1", payload)])
        with self.assertRaises(specs.SpecQuestion) as caught:
            self._write(client)
        records = caught.exception.questions
        self.assertEqual(len(records), 2)
        pending = questions.pending(
            self.layout, questions.REQUIREMENTS_WRITER
        )
        self.assertEqual(
            [item.prompt for item in pending],
            [
                "Where does the data live?",
                "Which exports are needed?",
            ],
        )
        self.assertEqual(
            [item.multi_select for item in pending], [False, True]
        )
        self.assertEqual(client.text_requests, [])
        offered = [
            tool["function"]["name"] for tool in client.requests[0][1]
        ]
        self.assertEqual(
            offered, list(specs.requirements_writer_declaration().names)
        )
        self.assertIn(questions.QUESTION_CAPABILITY, offered)

        waiting = _ToolClient([])
        with self.assertRaises(specs.SpecQuestion):
            self._write(waiting)
        self.assertEqual(waiting.requests, [])

        questions.answer(
            self.layout, pending[0].id, [], "Next to the app."
        )
        questions.answer(
            self.layout,
            pending[1].id,
            ["CSV", "JSON"],
            "Also XML.",
        )
        next_client = _ToolClient(
            [
                _call("call-2", payload["questions"][0]),
                ModelReply(json.dumps(SPEC)),
            ]
        )
        written = self._write(next_client)
        self.assertEqual(written["requirements"], SPEC["requirements"])
        self.assertEqual(
            len(questions.all_questions(self.layout)), 2
        )
        prompt = next_client.requests[0][0][1].content
        self.assertIn("Owner decisions on your questions", prompt)
        self.assertIn("Next to the app.", prompt)
        self.assertIn("Also XML.", prompt)
        self.assertIn(pending[0].id, prompt)
        self.assertIn(pending[1].id, prompt)
        rejection = next_client.requests[1][0][-1]
        self.assertEqual(rejection.role, "tool")
        self.assertIn("already answered by the owner", rejection.content)
        self.assertIn("Next to the app.", rejection.content)
        self.assertEqual(
            questions.deliveries(
                self.layout, questions.REQUIREMENTS_WRITER
            ),
            [],
        )

    def test_the_requirements_writer_plain_text_fallback_records_and_resumes(
        self,
    ) -> None:
        question = {
            "question": "Where does the data live?",
            "options": [LOCAL, SERVER],
            "multi_select": False,
        }
        client = ScriptedModelClient([json.dumps(question)])
        with self.assertRaises(specs.SpecQuestion) as caught:
            self._write(client)
        records = caught.exception.questions
        self.assertEqual(len(records), 1)
        pending = questions.pending(
            self.layout, questions.REQUIREMENTS_WRITER
        )
        self.assertEqual([item.id for item in pending], [records[0].id])
        self.assertEqual(pending[0].prompt, "Where does the data live?")
        self.assertEqual(
            [item.label for item in pending[0].options],
            ["Local file", "Server database"],
        )
        self.assertFalse(pending[0].multi_select)
        self.assertTrue(pending[0].payload()["free_text"])

        words = "Keep it next to the app."
        questions.answer(self.layout, pending[0].id, [], words)
        next_client = ScriptedModelClient([json.dumps(SPEC)])
        written = self._write(next_client)
        self.assertEqual(written["requirements"], SPEC["requirements"])
        prompt = next_client.requests[0][1].content
        self.assertIn("Owner decisions on your questions", prompt)
        self.assertIn(words, prompt)
        self.assertIn(pending[0].id, prompt)

    def test_a_declined_question_from_an_earlier_session_does_not_block(
        self,
    ) -> None:
        earlier = questions.ask(
            self.layout,
            questions.REQUIREMENTS_WRITER,
            "Where does the data live?",
            OPTIONS,
            session="An earlier release goal",
        )
        questions.decline(self.layout, earlier.id)
        client = _ToolClient([ModelReply(json.dumps(SPEC))])
        written = self._write(client)
        self.assertEqual(written["requirements"], SPEC["requirements"])
        self.assertEqual(client.text_requests, [])

    def test_a_declined_question_of_the_current_session_suspends(self) -> None:
        current = questions.ask(
            self.layout,
            questions.REQUIREMENTS_WRITER,
            "Where does the data live?",
            OPTIONS,
            session="Bring the project to M1",
        )
        questions.decline(self.layout, current.id)
        client = _ToolClient([])
        with self.assertRaises(specs.SpecQuestion) as caught:
            self._write(client)
        self.assertEqual(
            [item.id for item in caught.exception.questions], [current.id]
        )
        self.assertEqual(client.requests, [])


if __name__ == "__main__":
    unittest.main()
