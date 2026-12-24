from __future__ import annotations

import io
import json
import os
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from typing import Any
from unittest.mock import patch

from forgel import approvals
from forgel import entry
from forgel import product
from forgel import questions
from forgel import session as session_store
from forgel import tasks as task_store
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.live import open_session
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

    def other_project(self) -> tuple[str, ProjectLayout]:
        """A second project of the same engine, with its own questions."""

        project_id = create_project(
            self.settings, self.ledger, "Other questions", "Another brief."
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        return project_id, ProjectLayout.detect(project["workspace"])

    def open_live(self, project_id: str = "") -> Any:
        """Open a live session and close it with the test."""

        session = open_session(self.settings, self.ledger, project_id)
        self.addCleanup(self._close_live, session)
        return session

    def _close_live(self, session: Any) -> None:
        """Close a live session and wait until its worker has finished."""

        session.close()
        for _event in session.events():
            continue

    def wait_for(
        self, session: Any, match: Any, timeout: float = 10.0
    ) -> dict[str, Any] | None:
        """The next event of the session that the predicate accepts."""

        deadline = time.monotonic() + timeout
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                return None
            try:
                event = session.next_event(timeout=remaining)
            except TimeoutError:
                return None
            if event is None:
                return None
            if match(event):
                return event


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
        # The two product questions wait together, so the first answer is held
        # until the second is settled as well.
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )
        questions.answer(self.layout, third.id, ["No storage"])
        product_answers = questions.deliveries(
            self.layout, questions.PRODUCT
        )
        self.assertEqual(
            [item.id for item in product_answers], [first.id, third.id]
        )
        self.assertEqual(
            questions.decision(product_answers[0])["text"], "Next to the app."
        )
        self.assertEqual(
            [
                item["label"]
                for item in questions.decision(product_answers[1])["choices"]
            ],
            ["No storage"],
        )
        self.assertEqual(
            [item.id for item in questions.deliveries(
                self.layout, questions.PRODUCT
            )],
            [first.id, third.id],
        )

    # Handing the answer over once, after its whole delivery is settled.

    def test_an_answer_is_handed_over_once_its_whole_delivery_is_settled(
        self,
    ) -> None:
        first = questions.ask(
            self.layout, questions.PRODUCT, "First decision?", OPTIONS
        )
        second = questions.ask(
            self.layout, questions.PRODUCT, "Second decision?", OPTIONS
        )
        questions.answer(self.layout, first.id, ["Local file"])
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )
        self.assertEqual(
            [item.id for item in questions.pending(self.layout)], [second.id]
        )
        questions.answer(self.layout, second.id, [], "Both of them.")
        ready = questions.deliveries(self.layout, questions.PRODUCT)
        self.assertEqual([item.id for item in ready], [first.id, second.id])
        self.assertEqual(
            [item["label"] for item in questions.decision(ready[0])["choices"]],
            ["Local file"],
        )
        self.assertEqual(
            questions.decision(ready[1])["text"], "Both of them."
        )
        questions.deliver(self.layout, ready)
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )
        # Reading the state and reopening the project hand nothing again.
        self.assertEqual(
            [question.status for question in questions.all_questions(self.layout)],
            [questions.ANSWERED, questions.ANSWERED],
        )
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )

    def test_a_declined_question_holds_and_then_settles_its_delivery(
        self,
    ) -> None:
        first = questions.ask(
            self.layout, questions.PRODUCT, "First decision?", OPTIONS
        )
        second = questions.ask(
            self.layout, questions.PRODUCT, "Second decision?", OPTIONS
        )
        questions.decline(self.layout, first.id)
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )
        questions.answer(self.layout, second.id, ["No storage"])
        ready = questions.deliveries(self.layout, questions.PRODUCT)
        self.assertEqual([item.id for item in ready], [first.id, second.id])
        self.assertTrue(questions.decision(ready[0])["declined"])
        questions.deliver(self.layout, ready)
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )

    def test_only_a_granted_agent_receives_an_answer(self) -> None:
        asked = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        questions.answer(self.layout, asked.id, ["Local file"])
        self.assertEqual(
            [item.id for item in questions.deliveries(
                self.layout, questions.PRODUCT
            )],
            [asked.id],
        )
        for agent in ("coding", "controller", "qa", "reviewer"):
            with self.subTest(agent=agent):
                self.assertEqual(
                    questions.deliveries(self.layout, agent), []
                )

    # The answer stays with its own question and in the owner's own words.

    def test_the_owner_typed_words_are_recorded_exactly_as_typed(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        words = "  Keep it in ./data.db\nand nowhere else.\t"
        questions.answer(self.layout, asked.id, [], words)
        decision = questions.decision(
            questions.get(self.layout, asked.id)
        )
        self.assertEqual(decision["text"], words)
        self.assertTrue(decision["own_text"])
        self.assertEqual(decision["choices"], [])

    def test_an_answer_is_recorded_against_its_own_question_only(
        self,
    ) -> None:
        first = questions.ask(
            self.layout, questions.PRODUCT, "First decision?", OPTIONS
        )
        second = questions.ask(
            self.layout, questions.PRODUCT, "Second decision?", OPTIONS
        )
        with self.assertRaises(questions.AnswerError):
            questions.answer(self.layout, first.id, ["Local file"], "Both.")
        self.assertEqual(
            [item.id for item in questions.pending(self.layout)],
            [first.id, second.id],
        )
        self.assertIsNone(questions.get(self.layout, first.id).answer)
        questions.answer(self.layout, second.id, ["No storage"])
        self.assertIsNone(questions.get(self.layout, first.id).answer)
        recorded = questions.get(self.layout, second.id)
        self.assertEqual(recorded.status, questions.ANSWERED)
        self.assertEqual(
            [item["label"] for item in questions.decision(recorded)["choices"]],
            ["No storage"],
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

    def test_a_direct_planner_question_is_recorded_and_pauses_no_plan(
        self,
    ) -> None:
        self._manifests()
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "question": "Should the endpoint be public?",
                        "options": ["public", "team only"],
                    }
                )
            ]
        )
        result = self._blocked_plan(client)
        self.assertTrue(result.paused)
        self.assertTrue(result.blocked)
        self.assertEqual(result.tasks, [])
        self.assertEqual(list_tasks(self.layout), [])
        self.assertEqual(
            list(self.layout.artifact("docs/program/plans").glob("*.md")),
            [],
        )
        pending = questions.pending(self.layout, questions.PLANNER)
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0].prompt, "Should the endpoint be public?")
        self.assertEqual(pending[0].agent, questions.PLANNER)
        self.assertTrue(pending[0].payload()["free_text"])
        self.assertEqual(
            [option.label for option in pending[0].options],
            ["public", "team only"],
        )
        self.assertEqual(result.questions[0]["id"], pending[0].id)
        self.assertTrue(result.questions[0]["unanswered"])

        waiting = ScriptedModelClient([])
        again = self._blocked_plan(waiting)
        self.assertTrue(again.paused)
        self.assertEqual(len(again.tasks), 0)
        self.assertEqual(waiting.requests, [])
        self.assertEqual(list_tasks(self.layout), [])

    def test_planning_resumes_from_the_recorded_owner_answer(
        self,
    ) -> None:
        self._manifests()
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "question": "Should the endpoint be public?",
                        "options": ["public", "team only"],
                    }
                )
            ]
        )
        self._blocked_plan(client)
        pending = questions.pending(self.layout, questions.PLANNER)[0]
        words = "Public, because the team checks it from outside."
        questions.answer(self.layout, pending.id, [], words)
        repeated = {
            "question": "Should the endpoint be public?",
            "options": ["public", "team only"],
        }
        next_client = ScriptedModelClient(
            [
                json.dumps(repeated),
                json.dumps(self.PLAN),
                json.dumps(self._spec()),
                json.dumps({"sufficient": True, "findings": []}),
            ]
        )
        resumed = self._blocked_plan(next_client)
        self.assertFalse(resumed.paused)
        self.assertFalse(resumed.blocked)
        self.assertEqual(len(list_tasks(self.layout)), 1)
        prompt = next_client.requests[0][1].content
        self.assertIn(words, prompt)
        self.assertIn(pending.id, prompt)
        self.assertIn("Do not ask these questions again", prompt)
        correction = next_client.requests[1][-1].content
        self.assertIn("already answered by the owner", correction)
        self.assertIn(words, correction)
        self.assertEqual(len(questions.all_questions(self.layout)), 1)
        self.assertIn(words, resumed.notes)
        self.assertIn(pending.id, resumed.notes)
        plan_file = (self.layout.root / resumed.artifact).read_text(
            encoding="utf-8"
        )
        self.assertIn(words, plan_file)

    def test_a_declined_planner_question_resumes_when_answered_later(
        self,
    ) -> None:
        self._manifests()
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "question": "Should the endpoint be public?",
                        "options": ["public", "team only"],
                    }
                )
            ]
        )
        self._blocked_plan(client)
        asked = questions.pending(self.layout, questions.PLANNER)[0]
        questions.decline(self.layout, asked.id)
        paused = self._blocked_plan(ScriptedModelClient([]))
        self.assertTrue(paused.paused)
        self.assertEqual(paused.tasks, [])

        words = "Public for the team."
        questions.answer(self.layout, asked.id, [], words)
        next_client = ScriptedModelClient(
            [
                json.dumps(self.PLAN),
                json.dumps(self._spec()),
                json.dumps({"sufficient": True, "findings": []}),
            ]
        )
        resumed = self._blocked_plan(next_client)
        self.assertFalse(resumed.paused)
        self.assertEqual(len(list_tasks(self.layout)), 1)
        self.assertIn(words, next_client.requests[0][1].content)
        self.assertIn(words, resumed.notes)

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
        paused = self._blocked_plan(waiting)
        self.assertTrue(paused.paused)
        self.assertEqual(len(paused.tasks), 0)
        self.assertIn("waits for the owner's decision", paused.paused_reason)
        self.assertEqual(len(waiting.requests), 0)
        self.assertEqual(list_tasks(self.layout), [])
        pending = questions.pending(self.layout, questions.PLANNER)
        questions.decline(self.layout, pending[0].id)
        declined_client = ScriptedModelClient([])
        declined = self._blocked_plan(declined_client)
        self.assertTrue(declined.paused)
        self.assertEqual(len(declined.tasks), 0)
        self.assertIn("no decision was given", declined.paused_reason)
        self.assertEqual(len(declined_client.requests), 0)
        again_client = ScriptedModelClient([])
        again = self._blocked_plan(again_client)
        self.assertTrue(again.paused)
        self.assertEqual(len(again.tasks), 0)
        self.assertEqual(len(again_client.requests), 0)
        self.assertEqual(list_tasks(self.layout), [])


class QuestionReportingTest(ProjectCase):
    """A session that sends nothing still reports the questions it waits on."""

    def test_an_idle_session_reports_the_question_with_its_options(self) -> None:
        asked = questions.ask(
            self.layout,
            questions.PRODUCT,
            "Where does the data live?",
            OPTIONS,
            multi_select=True,
        )
        session = self.open_live(self.project_id)
        event = self.wait_for(
            session, lambda item: item.get("event") == "question"
        )
        self.assertIsNotNone(event, "the session reported no waiting question")
        assert event is not None
        self.assertTrue(event["pending"])
        self.assertEqual(event["id"], asked.id)
        self.assertEqual(event["project"], self.project_id)
        self.assertEqual(event["prompt"], "Where does the data live?")
        self.assertEqual(
            [option["label"] for option in event["options"]],
            ["Local file", "Server database", "No storage"],
        )
        self.assertEqual(
            [option["description"] for option in event["options"]],
            [
                "One file next to the app",
                "A database the server owns",
                "The product keeps nothing",
            ],
        )
        self.assertTrue(event["multi_select"])
        self.assertTrue(event["free_text"])

    def test_a_question_raised_while_the_session_is_open_appears(self) -> None:
        session = self.open_live(self.project_id)
        with self.assertRaises(TimeoutError):
            session.next_event(timeout=0.5)
        asked = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        event = self.wait_for(
            session,
            lambda item: item.get("event") == "question"
            and item.get("id") == asked.id,
        )
        self.assertIsNotNone(
            event, "the question raised while the session was open never came"
        )
        assert event is not None
        self.assertEqual(event["prompt"], "Where does the data live?")
        self.assertFalse(event["multi_select"])
        # It stays reported for as long as it waits: nothing says it settled.
        with self.assertRaises(TimeoutError):
            session.next_event(timeout=0.6)
        self.assertEqual(
            [item.id for item in questions.pending(self.layout)], [asked.id]
        )

    def test_an_answered_question_stops_waiting_and_is_no_longer_pending(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        session = self.open_live(self.project_id)
        self.assertIsNotNone(
            self.wait_for(session, lambda item: item.get("event") == "question")
        )
        questions.answer(self.layout, asked.id, ["Server database"])
        settled = self.wait_for(
            session, lambda item: item.get("event") == "question_settled"
        )
        self.assertIsNotNone(
            settled, "the answered question was never reported as settled"
        )
        assert settled is not None
        self.assertEqual(settled["id"], asked.id)
        self.assertEqual(settled["project"], self.project_id)
        self.assertEqual(settled["status"], questions.ANSWERED)
        self.assertEqual(questions.pending(self.layout), [])

    def test_a_session_following_one_project_reports_only_its_questions(
        self,
    ) -> None:
        other_id, other_layout = self.other_project()
        theirs = questions.ask(
            other_layout, questions.PRODUCT, "Theirs?", OPTIONS
        )
        mine = questions.ask(self.layout, questions.PRODUCT, "Mine?", OPTIONS)
        session = self.open_live(self.project_id)
        event = self.wait_for(
            session, lambda item: item.get("event") == "question"
        )
        self.assertIsNotNone(event)
        assert event is not None
        self.assertEqual(event["id"], mine.id)
        self.assertEqual(event["project"], self.project_id)
        self.assertNotEqual(event["id"], theirs.id)
        self.assertNotEqual(event["project"], other_id)
        with self.assertRaises(TimeoutError):
            session.next_event(timeout=0.6)

    def test_a_session_following_every_project_reports_each_with_its_project(
        self,
    ) -> None:
        other_id, other_layout = self.other_project()
        mine = questions.ask(self.layout, questions.PRODUCT, "Mine?", OPTIONS)
        theirs = questions.ask(
            other_layout, questions.PRODUCT, "Theirs?", OPTIONS
        )
        session = self.open_live()
        first = self.wait_for(
            session, lambda item: item.get("event") == "question"
        )
        second = self.wait_for(
            session, lambda item: item.get("event") == "question"
        )
        self.assertIsNotNone(first)
        self.assertIsNotNone(second)
        assert first is not None and second is not None
        self.assertEqual(
            [(first["id"], first["project"]), (second["id"], second["project"])],
            [(mine.id, self.project_id), (theirs.id, other_id)],
        )
        self.assertEqual(first["prompt"], "Mine?")
        self.assertEqual(second["prompt"], "Theirs?")

    def test_a_question_and_its_answer_survive_following_again(self) -> None:
        asked = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        first = self.open_live(self.project_id)
        self.assertIsNotNone(
            self.wait_for(first, lambda item: item.get("event") == "question")
        )
        questions.answer(self.layout, asked.id, ["Local file"])
        ready = questions.deliveries(self.layout, questions.PRODUCT)
        self.assertEqual([item.id for item in ready], [asked.id])
        questions.deliver(self.layout, ready)
        # The owner follows again after the answer was recorded: the question
        # no longer waits and the decision is never handed over a second time.
        second = self.open_live(self.project_id)
        with self.assertRaises(TimeoutError):
            second.next_event(timeout=0.6)
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )


    def test_several_pending_questions_are_reported_and_delivered_as_a_group(
        self,
    ) -> None:
        first = questions.ask(
            self.layout,
            questions.PRODUCT,
            "Where does the data live?",
            OPTIONS,
        )
        second = questions.ask(
            self.layout,
            questions.PRODUCT,
            "Which surface do we ship first?",
            [LOCAL, SERVER],
            multi_select=True,
        )
        third = questions.ask(
            self.layout,
            questions.PRODUCT,
            "Which exports do you need?",
            [SERVER, NONE],
        )
        session = self.open_live(self.project_id)
        reported: list[dict[str, Any]] = []
        for _ in range(3):
            event = self.wait_for(
                session, lambda item: item.get("event") == "question"
            )
            self.assertIsNotNone(event, "a pending question was not reported")
            assert event is not None
            reported.append(event)
        self.assertEqual(
            [item["id"] for item in reported],
            [first.id, second.id, third.id],
        )
        self.assertEqual(
            [item["prompt"] for item in reported],
            [
                "Where does the data live?",
                "Which surface do we ship first?",
                "Which exports do you need?",
            ],
        )
        self.assertEqual(
            [
                [option["label"] for option in item["options"]]
                for item in reported
            ],
            [
                ["Local file", "Server database", "No storage"],
                ["Local file", "Server database"],
                ["Server database", "No storage"],
            ],
        )
        self.assertTrue(
            all(
                option["description"]
                for item in reported
                for option in item["options"]
            )
        )
        self.assertEqual(
            [item["multi_select"] for item in reported],
            [False, True, False],
        )
        self.assertTrue(all(item["free_text"] for item in reported))

        questions.answer(self.layout, first.id, ["Local file"])
        settled = self.wait_for(
            session,
            lambda item: item.get("event") == "question_settled"
            and item.get("id") == first.id,
        )
        self.assertIsNotNone(settled, "the first answer was not reported settled")
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )
        questions.answer(self.layout, second.id, ["Server database"])
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )
        questions.answer(self.layout, third.id, ["No storage"])
        ready = questions.deliveries(self.layout, questions.PRODUCT)
        self.assertEqual(
            [item.id for item in ready], [first.id, second.id, third.id]
        )
        self.assertEqual(
            [
                (item["prompt"], [choice["label"] for choice in item["choices"]])
                for item in (questions.decision(question) for question in ready)
            ],
            [
                ("Where does the data live?", ["Local file"]),
                ("Which surface do we ship first?", ["Server database"]),
                ("Which exports do you need?", ["No storage"]),
            ],
        )
        questions.deliver(self.layout, ready)
        self.assertEqual(
            questions.deliveries(self.layout, questions.PRODUCT), []
        )

    def test_a_waiting_question_never_displaces_the_reported_work(self) -> None:
        created = task_store.create_task(
            self.layout,
            "A running change",
            ["The change is made"],
            ["The change is visible"],
        )
        task_store.update_task(
            self.layout, str(created["id"]), status="running"
        )
        asked = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        session = open_session(
            self.settings,
            self.ledger,
            self.project_id,
            progress=True,
        )
        self.addCleanup(self._close_live, session)
        reported: list[dict[str, Any]] = []
        for _ in range(2):
            try:
                reported.append(session.next_event(timeout=10))
            except TimeoutError:
                break
        kinds = [event.get("event") for event in reported]
        self.assertIn("progress", kinds)
        self.assertIn("question", kinds)
        progress_event = reported[kinds.index("progress")]
        question_event = reported[kinds.index("question")]
        self.assertEqual(progress_event["id"], created["id"])
        self.assertEqual(progress_event["stage"], "running")
        self.assertEqual(question_event["id"], asked.id)


class GateQuestionTest(ProjectCase):
    """An approval gate stays apart from the agent question mechanism."""

    def test_an_approval_gate_is_never_a_question_and_gets_no_answer(
        self,
    ) -> None:
        self.ledger.set_checkpoint(self.project_id, "approval")
        gate = approvals.record_approval(
            self.ledger,
            self.project_id,
            scope="staging",
            actor="@owner",
            notes="ship it",
        )
        self.assertEqual(gate["decision"], "approved")
        self.assertEqual(questions.all_questions(self.layout), [])
        self.assertEqual(questions.pending(self.layout), [])
        session = self.open_live(self.project_id)
        with self.assertRaises(TimeoutError):
            session.next_event(timeout=0.6)

        asked = questions.ask(
            self.layout, questions.PRODUCT, "Where does the data live?", OPTIONS
        )
        questions.answer(self.layout, asked.id, ["Local file"])
        decision = questions.decision(
            questions.get(self.layout, asked.id)
        )
        self.assertEqual(
            [item["label"] for item in decision["choices"]], ["Local file"]
        )
        self.assertFalse(decision["declined"])
        # The gate keeps its own decision: the answer to the question never
        # becomes a gate decision and the gate never becomes an answer.
        latest = approvals.latest_approval(
            self.ledger, self.project_id, "staging"
        )
        assert latest is not None
        self.assertEqual(latest["decision"], "approved")
        self.assertEqual(
            [item["seq"] for item in self.ledger.approvals(self.project_id)],
            [gate["seq"]],
        )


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
                code = entry.execute(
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
