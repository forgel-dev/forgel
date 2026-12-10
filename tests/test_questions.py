from __future__ import annotations

import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from forgel import entry
from forgel import product
from forgel import questions
from forgel import session as session_store
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.planner import PlanningError, plan_project
from forgel.projects import create_project
from forgel.tasks import list_tasks

REPO_ROOT = Path(__file__).resolve().parents[1]

LOCAL = {"label": "Local file", "description": "One file next to the app"}
SERVER = {
    "label": "Server database",
    "description": "A database the server owns",
}
NONE = {"label": "No storage", "description": "The product keeps nothing"}
OPTIONS = [LOCAL, SERVER, NONE]


class ProjectCase(unittest.TestCase):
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


class QuestionTest(ProjectCase):
    # Work package 1: a single-select question with the owner's own words.

    def test_a_granted_agent_puts_a_question_with_options_and_own_words(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout,
            questions.PRODUCT,
            "Where does the data live?",
            OPTIONS,
        )
        self.assertTrue(questions.granted(questions.PRODUCT))
        self.assertEqual(asked.status, questions.PENDING)
        pending = questions.pending(self.layout)
        self.assertEqual([item.id for item in pending], [asked.id])
        payload = pending[0].payload()
        self.assertEqual(payload["prompt"], "Where does the data live?")
        self.assertEqual(
            [item["label"] for item in payload["options"]],
            ["Local file", "Server database", "No storage"],
        )
        self.assertEqual(
            payload["options"][1]["description"],
            "A database the server owns",
        )
        self.assertFalse(payload["multi_select"])
        self.assertTrue(payload["free_text"])
        self.assertIsNone(payload["answer"])

    def test_a_chosen_option_is_delivered_with_its_label_and_description(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        questions.answer(self.layout, asked.id, ["Server database"])
        recorded = questions.get(self.layout, asked.id)
        self.assertEqual(recorded.status, questions.ANSWERED)
        decision = questions.decision(recorded)
        self.assertFalse(decision["declined"])
        self.assertEqual(
            [item["label"] for item in decision["choices"]],
            ["Server database"],
        )
        self.assertEqual(
            decision["choices"][0]["description"],
            "A database the server owns",
        )
        self.assertFalse(decision["own_text"])
        self.assertEqual(decision["question"], asked.id)
        delivered = questions.deliveries(self.layout, questions.PRODUCT)
        self.assertEqual([item.id for item in delivered], [asked.id])
        questions.deliver(self.layout, delivered)
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )

    def test_a_single_select_answer_is_one_thing_and_text_is_carried_exactly(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        with self.assertRaises(questions.AnswerError):
            questions.answer(
                self.layout, asked.id, ["Local file"], "Keep it in ./data.db"
            )
        self.assertEqual(
            [item.id for item in questions.pending(self.layout)], [asked.id]
        )
        words = "Keep it in ./data.db, exactly as I typed it."
        questions.answer(self.layout, asked.id, [], words)
        decision = questions.decision(
            questions.get(self.layout, asked.id)
        )
        self.assertTrue(decision["own_text"])
        self.assertEqual(decision["text"], words)
        self.assertEqual(decision["choices"], [])
        with self.assertRaises(questions.AnswerError):
            questions.answer(self.layout, asked.id, ["Local file"])

    # Work package 2: multi-select answers with a free-text answer.

    def test_a_multi_select_answer_carries_the_chosen_options_in_order(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout,
            questions.PRODUCT,
            "Which exports do you need?",
            OPTIONS,
            multi_select=True,
        )
        questions.answer(
            self.layout,
            asked.id,
            ["No storage", "Local file"],
            "Also keep an export.",
        )
        decision = questions.decision(
            questions.get(self.layout, asked.id)
        )
        self.assertEqual(
            [item["label"] for item in decision["choices"]],
            ["Local file", "No storage"],
        )
        self.assertEqual(
            [item["description"] for item in decision["choices"]],
            ["One file next to the app", "The product keeps nothing"],
        )
        self.assertEqual(decision["text"], "Also keep an export.")
        self.assertTrue(decision["own_text"])
        self.assertNotIn(
            "Server database",
            [item["label"] for item in decision["choices"]],
        )

    def test_an_empty_multi_select_answer_is_refused_and_the_question_stays(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout,
            questions.PRODUCT,
            "Which exports do you need?",
            OPTIONS,
            multi_select=True,
        )
        with self.assertRaises(questions.EmptyAnswer):
            questions.answer(self.layout, asked.id, [], "   ")
        self.assertEqual(
            [item.id for item in questions.pending(self.layout)], [asked.id]
        )
        questions.answer(self.layout, asked.id, [], "Only my own text.")
        decision = questions.decision(
            questions.get(self.layout, asked.id)
        )
        self.assertEqual(decision["choices"], [])
        self.assertEqual(decision["text"], "Only my own text.")

    # Work package 3: several pending questions as one ordered list.

    def test_several_pending_questions_are_one_ordered_list_and_route(
        self,
    ) -> None:
        first = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        second = questions.ask(
            self.layout,
            questions.PLANNER,
            "Which surface do we ship first?",
            [LOCAL, SERVER],
        )
        third = questions.ask(
            self.layout, questions.PRODUCT, "Which exports do you need?", OPTIONS
        )
        self.assertEqual(
            [item.id for item in questions.pending(self.layout)],
            [first.id, second.id, third.id],
        )
        questions.answer(self.layout, second.id, ["Server database"])
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )
        planner_answers = questions.deliveries(
            self.layout, questions.PLANNER
        )
        self.assertEqual([item.id for item in planner_answers], [second.id])
        self.assertEqual(
            planner_answers[0].prompt, "Which surface do we ship first?"
        )
        self.assertEqual(
            [item.id for item in questions.pending(self.layout)],
            [first.id, third.id],
        )
        questions.answer(self.layout, first.id, [], "Next to the app.")
        product_answers = questions.deliveries(
            self.layout, questions.PRODUCT
        )
        self.assertEqual([item.id for item in product_answers], [first.id])
        self.assertEqual(
            questions.decision(product_answers[0])["text"], "Next to the app."
        )
        self.assertNotIn(
            third.id,
            [item.id for item in questions.deliveries(
                self.layout, questions.PRODUCT
            )],
        )

    # Work package 4: capability, decline and visibility.

    def test_an_agent_without_the_capability_cannot_put_a_question(
        self,
    ) -> None:
        for agent in ("coding", "controller", "project"):
            with self.subTest(agent=agent):
                self.assertFalse(questions.granted(agent))
                with self.assertRaises(questions.QuestionNotAllowed):
                    questions.ask(
                        self.layout, agent, "A question?", OPTIONS
                    )
        self.assertEqual(questions.all_questions(self.layout), [])

    def test_an_agent_granted_later_can_ask_without_changing_the_mechanism(
        self,
    ) -> None:
        granted = frozenset({questions.QUESTION_CAPABILITY})
        with patch.dict(
            questions.AGENT_CAPABILITIES, {"coding": granted}
        ):
            self.assertTrue(questions.granted("coding"))
            asked = questions.ask(
                self.layout, "coding", "A review decision?", OPTIONS
            )
        self.assertEqual(asked.agent, "coding")
        self.assertEqual(
            [item.id for item in questions.pending(self.layout)],
            [asked.id],
        )

    def test_a_declined_question_tells_the_agent_no_decision_was_given(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        questions.decline(self.layout, asked.id)
        recorded = questions.get(self.layout, asked.id)
        self.assertEqual(recorded.status, questions.DECLINED)
        decision = questions.decision(recorded)
        self.assertTrue(decision["declined"])
        self.assertEqual(decision["choices"], [])
        self.assertEqual(decision["text"], "")
        self.assertIn(
            "No decision was given", questions.decision_text(recorded)
        )
        self.assertIn('"declined": true', questions.decision_json(recorded))
        delivered = questions.deliveries(self.layout, questions.PRODUCT)
        self.assertEqual([item.id for item in delivered], [asked.id])

    def test_the_question_and_its_answer_stay_in_the_history_with_the_asker(
        self,
    ) -> None:
        answered = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        words = "Next to the app, in one file."
        questions.answer(self.layout, answered.id, [], words)
        declined = questions.ask(
            self.layout, questions.PLANNER, "Ship the console first?", OPTIONS
        )
        questions.decline(self.layout, declined.id)
        items = questions.conversation_items(self.layout)
        self.assertEqual(
            [item["role"] for item in items],
            ["question", "answer", "question", "answer"],
        )
        self.assertEqual(items[0]["agent"], questions.PRODUCT)
        self.assertEqual(items[0]["question"], answered.id)
        self.assertEqual(
            [item["label"] for item in items[0]["options"]],
            ["Local file", "Server database", "No storage"],
        )
        self.assertEqual(items[1]["agent"], questions.PRODUCT)
        self.assertEqual(items[1]["question"], answered.id)
        self.assertIn(words, items[1]["text"])
        self.assertEqual(items[2]["agent"], questions.PLANNER)
        self.assertEqual(items[3]["agent"], questions.PLANNER)
        self.assertTrue(items[3]["declined"])
        self.assertIn("No decision was given", items[3]["text"])
        session_store.set_session_project(
            self.ledger, "local", self.project_id
        )
        history = session_store.conversation(self.ledger, "local", limit=20)
        self.assertEqual(
            [item["role"] for item in history],
            ["question", "answer", "question", "answer"],
        )
        self.assertEqual(history[1]["question"], answered.id)
        self.assertEqual(history[2]["agent"], questions.PLANNER)


class ProductQuestionTest(ProjectCase):
    """The product agent asks a structured question and waits for it."""

    def _save(self) -> None:
        product.save(
            self.layout,
            {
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
            },
        )

    def _contradiction(self) -> dict:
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
            "question": {
                "question": "Local or hosted?",
                "options": [
                    {"label": "local", "description": "Runs on my machine"},
                    {"label": "hosted", "description": "Runs on a server"},
                ],
            },
            "reason": "contradicts D-001",
        }

    def test_the_product_agent_suspends_and_resumes_with_the_answer(self) -> None:
        self._save()
        client = ScriptedModelClient(
            [json.dumps(self._contradiction())]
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
        self.assertIn("id", asked)
        pending = questions.pending(self.layout, questions.PRODUCT)
        self.assertEqual([item.id for item in pending], [asked["id"]])
        self.assertEqual(len(product.load(self.layout)["decisions"]), 1)

        waiting = ScriptedModelClient([])
        again = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Make it hosted.",
            waiting,
            log=lambda _m: None,
        )
        self.assertEqual(again["id"], asked["id"])
        self.assertEqual(len(waiting.requests), 0)
        self.assertEqual(len(product.load(self.layout)["decisions"]), 1)

        words = "Hosted is fine, keep the same feature set."
        questions.answer(self.layout, asked["id"], [], words)
        resumed = {
            "goal": "A product with one goal.",
            "stacks": [],
            "repositories": [],
            "decisions": [
                {
                    "id": "D-001",
                    "decision": "The product stays local.",
                    "source": "owner",
                },
                {
                    "id": "D-002",
                    "decision": "The product runs hosted.",
                    "source": "owner",
                },
            ],
            "roadmap": {"milestones": []},
        }
        next_client = ScriptedModelClient([json.dumps(resumed)])
        saved = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Make it hosted.",
            next_client,
            log=lambda _m: None,
        )
        prompt = next_client.requests[0][1].content
        self.assertIn("Owner decisions on your questions", prompt)
        self.assertIn(words, prompt)
        self.assertIn(asked["id"], prompt)
        self.assertEqual(len(saved["decisions"]), 2)
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )

    def test_the_product_agent_reports_a_declined_decision(self) -> None:
        self._save()
        client = ScriptedModelClient(
            [json.dumps(self._contradiction())]
        )
        asked = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Make it hosted.",
            client,
            log=lambda _m: None,
        )
        questions.decline(self.layout, asked["id"])
        waiting = ScriptedModelClient([])
        result = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Make it hosted.",
            waiting,
            log=lambda _m: None,
        )
        self.assertEqual(result["declined"], "Local or hosted?")
        self.assertEqual(len(waiting.requests), 0)
        self.assertEqual(len(product.load(self.layout)["decisions"]), 1)


class PlannerQuestionTest(ProjectCase):
    """The planner asks a product decision and waits for the answer."""

    PLAN = {
        "notes": "One step.",
        "tasks": [
            {
                "title": "Add a health endpoint",
                "summary": "Expose GET /health",
                "repo_id": "main",
            }
        ],
    }

    def _spec(self) -> dict:
        return {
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

    def _manifests(self) -> None:
        from forgel.program_manifest import set_entries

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

    def _blocked_plan(self, client: ScriptedModelClient):
        return plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Local or hosted?",
            client=client,
            log=lambda _m: None,
        )

    def test_the_planner_records_its_question_and_resumes_with_the_answer(
        self,
    ) -> None:
        self._manifests()
        client = ScriptedModelClient(
            [
                json.dumps(self.PLAN),
                json.dumps(self._spec()),
                json.dumps(
                    {
                        "sufficient": False,
                        "findings": [
                            {
                                "task": 0,
                                "kind": "contradiction",
                                "issue": "the decision is missing",
                            }
                        ],
                    }
                ),
                json.dumps(
                    {
                        "plan_decision": "ask",
                        "product_question": "Local or hosted?",
                        "product_options": [
                            {
                                "label": "local",
                                "description": "Runs on my machine",
                            },
                            {
                                "label": "hosted",
                                "description": "Runs on a server",
                            },
                        ],
                        "product_justification": "The request is silent.",
                    }
                ),
            ]
        )
        result = self._blocked_plan(client)
        self.assertTrue(result.blocked)
        pending = questions.pending(self.layout, questions.PLANNER)
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0].prompt, "Local or hosted?")
        self.assertEqual(
            [item.label for item in pending[0].options], ["local", "hosted"]
        )
        entry = result.questions[0]
        self.assertEqual(entry["id"], pending[0].id)
        self.assertEqual(entry["options"], ["local", "hosted"])

        words = "Hosted, because the team shares it."
        questions.answer(self.layout, pending[0].id, [], words)
        next_client = ScriptedModelClient(
            [
                json.dumps(self.PLAN),
                json.dumps(self._spec()),
                json.dumps({"sufficient": True, "findings": []}),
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
        self.assertFalse(resumed.blocked)
        self.assertTrue(list_tasks(self.layout))
        prompt = next_client.requests[0][1].content
        self.assertIn("Owner decisions on your questions", prompt)
        self.assertIn(words, prompt)
        self.assertIn(pending[0].id, prompt)

    def test_the_planner_does_not_proceed_while_the_question_is_open(
        self,
    ) -> None:
        self._manifests()
        client = ScriptedModelClient(
            [
                json.dumps(self.PLAN),
                json.dumps(self._spec()),
                json.dumps(
                    {
                        "sufficient": False,
                        "findings": [
                            {
                                "task": 0,
                                "kind": "contradiction",
                                "issue": "the decision is missing",
                            }
                        ],
                    }
                ),
                json.dumps(
                    {
                        "plan_decision": "ask",
                        "product_question": "Local or hosted?",
                        "product_options": [
                            {"label": "local", "description": "Here"},
                            {"label": "hosted", "description": "There"},
                        ],
                    }
                ),
            ]
        )
        self._blocked_plan(client)
        waiting = ScriptedModelClient([])
        with self.assertRaises(PlanningError) as caught:
            self._blocked_plan(waiting)
        self.assertIn("waits for the owner's decision", str(caught.exception))
        self.assertEqual(len(waiting.requests), 0)
        pending = questions.pending(self.layout, questions.PLANNER)
        questions.decline(self.layout, pending[0].id)
        declined = ScriptedModelClient([])
        with self.assertRaises(PlanningError) as caught:
            self._blocked_plan(declined)
        self.assertIn("no decision was given", str(caught.exception))
        self.assertEqual(len(declined.requests), 0)


class ClientQuestionCommandTest(ProjectCase):
    """The owner answers a pending question through the engine commands."""

    def setUp(self) -> None:
        super().setUp()
        self.env = {
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_MODEL_API_KEY": "",
            "FORGEL_PEAK_POLICY": "always",
        }

    def _call(self, *argv: str) -> tuple[int, dict, str]:
        out = io.StringIO()
        with patch.dict(os.environ, self.env, clear=False):
            with redirect_stdout(out):
                code = entry.main(
                    [*argv, "--project", self.project_id,
                     "--home", str(self.settings.home)]
                )
        lines = [line for line in out.getvalue().splitlines() if line.strip()]
        self.assertEqual(len(lines), 1, out.getvalue())
        return code, json.loads(lines[0]), out.getvalue()

    def test_the_questions_command_lists_the_pending_decisions_in_order(
        self,
    ) -> None:
        first = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        second = questions.ask(
            self.layout,
            questions.PLANNER,
            "Which surface first?",
            [LOCAL, SERVER],
            multi_select=True,
        )
        code, data, _ = self._call("questions", "--json")
        self.assertEqual(code, 0, data)
        self.assertTrue(data["ok"])
        self.assertEqual(data["kind"], "questions")
        self.assertEqual(
            [item["id"] for item in data["questions"]],
            [first.id, second.id],
        )
        self.assertEqual(
            [item["label"] for item in data["questions"][0]["options"]],
            ["Local file", "Server database", "No storage"],
        )
        self.assertTrue(data["questions"][1]["multi_select"])
        self.assertIn("Where does the data live?", data["text"])

    def test_the_answer_command_records_one_choice_and_returns_the_decision(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        code, data, _ = self._call(
            "answer", "--question", asked.id,
            "--option", "Server database", "--json",
        )
        self.assertEqual(code, 0, data)
        self.assertTrue(data["ok"])
        self.assertEqual(data["kind"], "answer")
        self.assertEqual(data["question"]["status"], questions.ANSWERED)
        self.assertEqual(
            [item["label"] for item in data["decision"]["choices"]],
            ["Server database"],
        )
        self.assertEqual(questions.pending(self.layout), [])

    def test_the_answer_command_declines_a_question(self) -> None:
        asked = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        code, data, _ = self._call(
            "answer", "--question", asked.id, "--decline", "--json"
        )
        self.assertEqual(code, 0, data)
        self.assertTrue(data["decision"]["declined"])
        self.assertEqual(data["question"]["status"], questions.DECLINED)

    def test_an_empty_multi_select_answer_is_refused_and_asked_again(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout,
            questions.PRODUCT,
            "Which exports do you need?",
            OPTIONS,
            multi_select=True,
        )
        code, data, _ = self._call(
            "answer", "--question", asked.id, "--json"
        )
        self.assertEqual(code, 1, data)
        self.assertFalse(data["ok"])
        self.assertEqual(data["question"]["id"], asked.id)
        self.assertEqual(data["question"]["status"], questions.PENDING)
        self.assertEqual(
            [item.id for item in questions.pending(self.layout)], [asked.id]
        )


if __name__ == "__main__":
    unittest.main()
