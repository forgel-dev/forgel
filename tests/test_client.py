from __future__ import annotations

import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from forgel import approvals
from forgel import entry
from forgel import questions as question_store
from forgel import release_train
from forgel.agent import append_history
from forgel.artifacts import read_json, write_json
from forgel.client import maybe_dispatch
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.planner import PlanResult
from forgel.program_manifest import set_entries
from forgel.project_config import load_project_config
from forgel.projects import create_project
from forgel.tasks import (
    create_task,
    get_task,
    list_tasks,
    task_stage,
    update_task,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
ENVELOPE = {"ok", "kind", "text", "error"}


class ClientCommandsTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name)
        self.settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        self.project_id = create_project(
            self.settings, self.ledger, "Client", "A brief.", mode="brownfield"
        )
        project = self.ledger.get_project(self.project_id)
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
        self.env = {
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_MODEL_API_KEY": "",
            "FORGEL_PEAK_POLICY": "always",
            "FORGEL_PRODUCT_AGENT": "0",
        }

    def _raw(self, *argv: str) -> tuple[int, str]:
        out = io.StringIO()
        with patch.dict(os.environ, self.env, clear=False):
            with redirect_stdout(out):
                code = entry.execute([*argv, "--home", str(self.home)])
        return code, out.getvalue()

    def _call(self, *argv: str) -> tuple[int, dict, str]:
        code, text = self._raw(*argv)
        lines = [line for line in text.splitlines() if line.strip()]
        self.assertEqual(len(lines), 1, text)
        data = json.loads(lines[0])
        self.assertIsInstance(data, dict)
        return code, data, text

    def _assert_envelope(self, data: dict) -> None:
        self.assertTrue(ENVELOPE.issubset(data.keys()), data)
        self.assertIsInstance(data["ok"], bool)
        self.assertIsInstance(data["kind"], str)
        self.assertIsInstance(data["text"], str)
        self.assertIsInstance(data["error"], str)

    def _review_task(self) -> str:
        task = create_task(
            self.layout,
            "Add a health endpoint",
            ["Expose /health"],
            ["GET /health returns 200"],
            repo_id="main",
        )
        update_task(
            self.layout,
            str(task["id"]),
            status="review",
            result={"summary": "implemented"},
        )
        return str(task["id"])

    def _release(
        self,
        status: str,
        release_id: str = "20260101000000000000_client-release",
    ) -> dict:
        """Record one release of the project in the given stage."""

        project = self.ledger.get_project(self.project_id)
        assert project is not None
        release = release_train.plan_release(
            self.layout,
            project,
            release_id,
            "the client release",
            "run the client release",
            "minor",
            [],
        )
        release["status"] = status
        release_train.save_release(self.layout, release)
        return release

    def _finished_task(self, summary: str = "implemented") -> str:
        task = create_task(
            self.layout,
            "Add a health endpoint",
            ["Expose /health"],
            ["GET /health returns 200"],
            repo_id="main",
        )
        update_task(
            self.layout,
            str(task["id"]),
            status="done",
            finished_at="2026-01-01T00:00:00+00:00",
            result={"summary": summary},
        )
        return str(task["id"])

    def _failed_task(self) -> str:
        task = create_task(
            self.layout,
            "Broken change",
            ["Change it"],
            ["It works"],
            repo_id="main",
        )
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={"summary": "failed", "failure": {"kind": "agent"}},
        )
        return str(task["id"])

    def _session_questions(self, *argv: str) -> list[dict]:
        """The questions the session state reports, exactly as a client reads them."""

        code, data, _ = self._call("session", *argv, "--json")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        return data["questions"]

    def _second_project(self) -> tuple[str, ProjectLayout]:
        """Another project of the same engine, with its own questions."""

        project_id = create_project(
            self.settings, self.ledger, "Other client", "Another brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        return project_id, ProjectLayout.detect(project["workspace"])

    def _free_text_question(
        self, prompt: str = "What should it be called?"
    ) -> str:
        """Record a question that offers no options.

        The question store reads a record without options as a question the
        owner answers only in their own words; the reported form must carry it.
        """

        asked = question_store.ask(
            self.layout,
            question_store.PRODUCT,
            prompt,
            [{"label": "Placeholder"}],
        )
        path = question_store.questions_dir(self.layout) / asked.file
        record = read_json(path)
        record["options"] = []
        write_json(path, record)
        return asked.id

    def test_status_json_returns_a_project_payload(self) -> None:
        code, data, _ = self._call("status", self.project_id, "--json")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertTrue(data["ok"])
        self.assertEqual(data["kind"], "status")
        self.assertEqual(data["project"]["id"], self.project_id)
        self.assertEqual(data["project"]["name"], "Client")

    def test_tasks_json_lists_the_queue(self) -> None:
        task_id = self._review_task()
        code, data, _ = self._call("tasks", self.project_id, "--json")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertEqual(data["kind"], "tasks")
        self.assertEqual([item["id"] for item in data["tasks"]], [task_id])

    def test_status_json_names_the_release_the_engine_is_running(self) -> None:
        release = self._release("running")
        code, data, _ = self._call("status", self.project_id, "--json")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertEqual(data["release"]["id"], release["id"])
        self.assertEqual(data["release"]["title"], release["title"])
        self.assertEqual(data["release"]["status"], "running")

    def test_status_json_names_the_stage_the_release_holds(self) -> None:
        self._release("finalizing")
        code, data, _ = self._call("status", self.project_id, "--json")
        self.assertEqual(code, 0)
        self.assertEqual(data["release"]["status"], "finalizing")

    def test_status_json_names_the_planned_release(self) -> None:
        self._release("planned")
        self._release("released", release_id="20260101000000000001_finished")
        code, data, _ = self._call("status", self.project_id, "--json")
        self.assertEqual(code, 0)
        self.assertIsNotNone(data["release"])
        self.assertEqual(data["release"]["status"], "planned")

    def test_status_json_still_answers_a_project_without_a_release(self) -> None:
        code, data, _ = self._call("status", self.project_id, "--json")
        self.assertEqual(code, 0)
        self.assertIsNone(data["release"])
        self.assertEqual(data["project"]["id"], self.project_id)

    def test_task_retry_json_requeues_a_failed_task(self) -> None:
        task_id = self._failed_task()
        code, data, _ = self._call(
            "task",
            "retry",
            "--task",
            task_id,
            "--project",
            self.project_id,
            "--json",
        )
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertEqual(data["task"]["id"], task_id)
        self.assertEqual(data["task"]["status"], "pending")

    def test_task_accept_json_is_refused_and_changes_nothing(self) -> None:
        task_id = self._finished_task()
        before = get_task(self.layout, task_id)
        assert before is not None
        code, data, _ = self._call(
            "task",
            "accept",
            "--task",
            task_id,
            "--project",
            self.project_id,
            "--json",
        )
        self.assertNotEqual(code, 0)
        self._assert_envelope(data)
        self.assertFalse(data["ok"])
        stored = get_task(self.layout, task_id)
        assert stored is not None
        self.assertEqual(stored["status"], before["status"])
        self.assertEqual(stored["finished_at"], before["finished_at"])
        self.assertEqual(
            stored.get("state_history") or [],
            before.get("state_history") or [],
        )
        self.assertEqual(stored.get("result") or {}, before.get("result") or {})
        self.assertNotIn("acceptance", stored.get("result") or {})
        stages = [
            event["stage"] for event in self.ledger.events(self.project_id)
        ]
        self.assertNotIn("task_accept", stages)

    def test_task_accept_json_leaves_unfinished_work_unchanged(self) -> None:
        task_id = self._failed_task()
        before = get_task(self.layout, task_id)
        assert before is not None
        code, data, _ = self._call(
            "task",
            "accept",
            "--task",
            task_id,
            "--project",
            self.project_id,
            "--json",
        )
        self._assert_envelope(data)
        self.assertFalse(data["ok"])
        self.assertNotEqual(code, 0)
        stored = get_task(self.layout, task_id)
        assert stored is not None
        self.assertEqual(stored["status"], "failed")
        self.assertEqual(stored["finished_at"], before["finished_at"])
        self.assertEqual(stored.get("result") or {}, before.get("result") or {})

    def test_task_reject_json_returns_the_reason_with_the_task(self) -> None:
        task_id = self._finished_task()
        reason = "The greeting is already produced elsewhere."
        code, data, _ = self._call(
            "task",
            "reject",
            "--task",
            task_id,
            "--notes",
            reason,
            "--project",
            self.project_id,
            "--json",
        )
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertTrue(data["ok"])
        self.assertEqual(data["kind"], "task")
        self.assertEqual(data["task"]["status"], "pending")
        self.assertIn(reason, data["text"])
        stored = get_task(self.layout, task_id)
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertEqual(stored["finished_at"], "")
        self.assertEqual(task_stage(stored), "developer")
        self.assertEqual(stored["result"]["feedback"], [reason])

    def test_task_reject_json_requires_the_stated_reason(self) -> None:
        task_id = self._finished_task()
        code, data, _ = self._call(
            "task",
            "reject",
            "--task",
            task_id,
            "--project",
            self.project_id,
            "--json",
        )
        self._assert_envelope(data)
        self.assertEqual(data["kind"], "task")
        self.assertFalse(data["ok"])
        self.assertEqual(code, 1)
        stored = get_task(self.layout, task_id)
        assert stored is not None
        self.assertEqual(stored["status"], "done")

    def test_plan_status_json_returns_the_milestone(self) -> None:
        task = create_task(
            self.layout,
            "Milestone step",
            ["Do it"],
            ["It is done"],
            repo_id="main",
            plan_id="plan-1",
            plan_goal="Ship M1",
        )
        update_task(self.layout, str(task["id"]), status="done")
        code, data, _ = self._call(
            "plan", self.project_id, "--status", "--json"
        )
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertEqual(data["kind"], "plan")
        self.assertEqual(data["plan"]["plan_id"], "plan-1")
        self.assertEqual(data["plan"]["status"], "done")

    def test_the_sizing_statement_precedes_the_plan_reply(self) -> None:
        planned = PlanResult(
            plan_id="plan-sized",
            goal="Add a health endpoint",
            notes="One step.",
            tasks=[
                {
                    "title": "Add a health endpoint",
                    "repo_id": "main",
                    "task_id": "task-1",
                }
            ],
            sizing_statement="Sizing: this request is one release.",
        )
        with patch(
            "forgel.client_cli.plan_project", return_value=planned
        ) as planning:
            code, data, _ = self._call(
                "plan",
                "--project",
                self.project_id,
                "--goal",
                "Add a health endpoint",
                "--json",
            )
        self.assertEqual(code, 0, data)
        self._assert_envelope(data)
        self.assertEqual(
            planning.call_args.args[3], "Add a health endpoint"
        )
        text = data["text"]
        self.assertLess(
            text.index("Sizing: this request is one release."),
            text.index("Plan plan-sized"),
        )

    def test_projects_json_lists_every_project(self) -> None:
        code, data, _ = self._call("projects", "--json")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertEqual(data["kind"], "projects")
        ids = [item["id"] for item in data["projects"]]
        self.assertIn(self.project_id, ids)

    def test_session_commands_set_and_read_the_default_session(self) -> None:
        code, data, _ = self._call("session", self.project_id, "--json")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertEqual(data["session"], "local")
        self.assertEqual(data["project"]["id"], self.project_id)

        code, data, _ = self._call("session", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(data["session"], "local")
        self.assertEqual(data["project"]["id"], self.project_id)
        self.assertEqual(self.ledger.get_session(0), self.project_id)

        code, data, _ = self._call(
            "session", self.project_id, "--session", "other", "--json"
        )
        self.assertEqual(code, 0)
        self.assertEqual(data["session"], "other")

    def test_session_json_reports_the_questions_its_project_waits_on(self) -> None:
        asked = question_store.ask(
            self.layout,
            question_store.PRODUCT,
            "Where does the data live?",
            [
                {"label": "Local file", "description": "One machine"},
                {"label": "Server database", "description": "Shared"},
            ],
        )
        code, data, _ = self._call("session", self.project_id, "--json")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertEqual([item["id"] for item in data["questions"]], [asked.id])
        item = data["questions"][0]
        self.assertEqual(item["prompt"], "Where does the data live?")
        self.assertEqual(
            [option["label"] for option in item["options"]],
            ["Local file", "Server database"],
        )
        self.assertEqual(
            [option["description"] for option in item["options"]],
            ["One machine", "Shared"],
        )
        self.assertFalse(item["multi_select"])
        self.assertTrue(item["free_text"])

        question_store.answer(self.layout, asked.id, text="In a local file")
        code, data, _ = self._call("session", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(data["questions"], [])

    def test_session_json_reports_each_question_with_its_identifier_and_asker(
        self,
    ) -> None:
        asked = question_store.ask(
            self.layout,
            question_store.PLANNER,
            "Which surface do we ship first?",
            [{"label": "Terminal"}, {"label": "Web"}],
            multi_select=True,
        )
        first = self._session_questions(self.project_id)
        later = self._session_questions()
        self.assertEqual([item["id"] for item in first], [asked.id])
        self.assertEqual([item["id"] for item in later], [asked.id])
        item = first[0]
        self.assertEqual(item["agent"], question_store.PLANNER)
        self.assertEqual(item["prompt"], "Which surface do we ship first?")
        self.assertTrue(item["multi_select"])
        self.assertTrue(item["free_text"])
        self.assertEqual(item["status"], question_store.PENDING)

    def test_session_json_tells_the_answer_forms_apart(self) -> None:
        free_text = self._free_text_question()
        single = question_store.ask(
            self.layout,
            question_store.PRODUCT,
            "Where does the data live?",
            [{"label": "Local file"}],
        )
        several = question_store.ask(
            self.layout,
            question_store.PLANNER,
            "Which exports do you need?",
            [{"label": "CSV"}, {"label": "JSON"}],
            multi_select=True,
        )
        items = {
            item["id"]: item for item in self._session_questions(self.project_id)
        }
        self.assertEqual(
            sorted(items), sorted([free_text, single.id, several.id])
        )
        only_words = items[free_text]
        self.assertEqual(only_words["options"], [])
        self.assertTrue(only_words["free_text"])
        self.assertFalse(only_words["multi_select"])
        one_or_words = items[single.id]
        self.assertEqual(
            [option["label"] for option in one_or_words["options"]],
            ["Local file"],
        )
        self.assertTrue(one_or_words["free_text"])
        self.assertFalse(one_or_words["multi_select"])
        many_or_words = items[several.id]
        self.assertEqual(
            [option["label"] for option in many_or_words["options"]],
            ["CSV", "JSON"],
        )
        self.assertTrue(many_or_words["free_text"])
        # A question taking several answers is never reported as taking one.
        self.assertTrue(many_or_words["multi_select"])

    def test_session_json_reports_options_in_order_with_their_descriptions(
        self,
    ) -> None:
        question_store.ask(
            self.layout,
            question_store.PRODUCT,
            "Where does the data live?",
            [
                {"label": "Server database", "description": "Shared"},
                {"label": "Local file"},
                {"label": "No storage", "description": "The product keeps nothing"},
            ],
        )
        item = self._session_questions(self.project_id)[0]
        self.assertEqual(
            [option["label"] for option in item["options"]],
            ["Server database", "Local file", "No storage"],
        )
        self.assertEqual(
            [option["description"] for option in item["options"]],
            ["Shared", "", "The product keeps nothing"],
        )
        free_text = self._free_text_question()
        items = {
            entry["id"]: entry for entry in self._session_questions()
        }
        self.assertEqual(items[free_text]["options"], [])

    def test_session_json_keeps_reporting_a_waiting_question_on_every_look(
        self,
    ) -> None:
        self.assertEqual(self._session_questions(self.project_id), [])
        asked = question_store.ask(
            self.layout,
            question_store.PRODUCT,
            "Where does the data live?",
            [{"label": "Local file"}],
        )
        # The session sits idle between the looks and progresses nothing: each
        # look reports the same waiting question with the same identifier.
        for _ in range(4):
            items = self._session_questions()
            self.assertEqual([item["id"] for item in items], [asked.id])
            self.assertEqual(items[0]["prompt"], "Where does the data live?")
        self.assertEqual(
            [item.status for item in question_store.pending(self.layout)],
            [question_store.PENDING],
        )

    def test_session_json_drops_an_answered_question_and_keeps_the_others(
        self,
    ) -> None:
        first = question_store.ask(
            self.layout,
            question_store.PRODUCT,
            "First decision?",
            [{"label": "Local file"}],
        )
        second = question_store.ask(
            self.layout,
            question_store.PRODUCT,
            "Second decision?",
            [{"label": "Server database"}],
        )
        self.assertEqual(
            {item["id"] for item in self._session_questions(self.project_id)},
            {first.id, second.id},
        )
        question_store.answer(self.layout, first.id, text="My own words")
        items = self._session_questions()
        self.assertEqual([item["id"] for item in items], [second.id])
        self.assertEqual(items[0]["prompt"], "Second decision?")
        question_store.answer(self.layout, second.id, ["Server database"])
        self.assertEqual(self._session_questions(), [])

    def test_session_json_reports_only_the_selected_projects_questions(
        self,
    ) -> None:
        other_id, other_layout = self._second_project()
        theirs = question_store.ask(
            other_layout,
            question_store.PRODUCT,
            "Where does the data live?",
            [{"label": "Theirs"}],
        )
        mine = question_store.ask(
            self.layout,
            question_store.PRODUCT,
            "Where does the data live?",
            [{"label": "Mine"}],
        )
        items = self._session_questions(self.project_id)
        self.assertEqual([item["id"] for item in items], [mine.id])
        self.assertNotIn(theirs.id, [item["id"] for item in items])
        other_items = self._session_questions(
            other_id, "--session", "other"
        )
        self.assertEqual([item["id"] for item in other_items], [theirs.id])
        self.assertNotIn(mine.id, [item["id"] for item in other_items])
        self.assertEqual(
            [item["id"] for item in self._session_questions()], [mine.id]
        )

    def test_session_json_reports_no_question_without_a_project(self) -> None:
        asked = question_store.ask(
            self.layout,
            question_store.PRODUCT,
            "Where does the data live?",
            [{"label": "Local file"}],
        )
        code, data, _ = self._call("session", "--release", "--json")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertIsNone(data["project"])
        self.assertEqual(data["questions"], [])
        # A later look while the question still waits reports none as well.
        code, data, _ = self._call("session", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(data["questions"], [])
        self.assertEqual(
            [item.id for item in question_store.pending(self.layout)],
            [asked.id],
        )

    def test_session_json_never_reports_an_approval_as_a_question(self) -> None:
        self.ledger.set_checkpoint(self.project_id, "approval")
        approvals.record_approval(
            self.ledger,
            self.project_id,
            scope="staging",
            actor="@owner",
            notes="ship it",
        )
        self.assertEqual(self._session_questions(self.project_id), [])

    def test_history_json_returns_the_recent_conversation(self) -> None:
        self.ledger.set_session(0, self.project_id)
        append_history(self.layout, "user", "hello", "local", session="0")
        append_history(self.layout, "assistant", "hi", "local", session="0")
        code, data, _ = self._call("history", "--json")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertEqual(data["kind"], "history")
        self.assertEqual(
            [item["text"] for item in data["history"]], ["hello", "hi"]
        )

    def test_pause_resume_and_daemon_json(self) -> None:
        code, data, _ = self._call("pause", "--json")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertTrue(data["paused"])

        code, data, _ = self._call("resume", "--json")
        self.assertEqual(code, 0)
        self.assertFalse(data["paused"])

        code, data, _ = self._call("daemon", "--json")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertEqual(data["kind"], "daemon")
        self.assertGreaterEqual(data["cycles"], 1)

    def test_resume_after_picking_a_project_continues_its_session(self) -> None:
        self._call("use", self.project_id, "--json")
        append_history(self.layout, "user", "hello", "local", session="0")
        append_history(self.layout, "assistant", "hi", "local", session="0")

        code, data, _ = self._call(
            "resume", "--project", self.project_id, "--json"
        )
        self.assertEqual(code, 0, data)
        self._assert_envelope(data)
        self.assertTrue(data["ok"])
        self.assertFalse(data["paused"])
        self.assertEqual(data["project"]["id"], self.project_id)
        self.assertEqual(self.ledger.get_session(0), self.project_id)

        code, data, _ = self._call("history", "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(
            [item["text"] for item in data["history"]], ["hello", "hi"]
        )

    def test_resume_after_picking_a_project_is_not_an_invalid_request(self) -> None:
        self._call("use", self.project_id, "--json")

        code, data, _ = self._call(
            "resume", "--json", "--project", self.project_id
        )
        self.assertEqual(code, 0, data)
        self._assert_envelope(data)
        self.assertTrue(data["ok"], data)
        self.assertEqual(data["error"], "")
        self.assertNotIn("invalid", data["text"].lower())

    def test_a_failed_resume_names_the_reason_and_keeps_the_picked_project(
        self,
    ) -> None:
        self._call("use", self.project_id, "--json")

        code, data, _ = self._call(
            "resume", "--project", "missing-project", "--json"
        )
        self.assertNotEqual(code, 0)
        self.assertFalse(data["ok"])
        self.assertIn("unknown project", data["error"])
        self.assertNotIn("invalid arguments", data["error"])
        self.assertEqual(self.ledger.get_session(0), self.project_id)

        # Repeating the request targets the project that was picked before.
        code, data, _ = self._call("resume", "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["project"]["id"], self.project_id)
        self.assertEqual(self.ledger.get_session(0), self.project_id)

    def test_a_failing_call_returns_one_error_object_and_non_zero(self) -> None:
        code, data, _ = self._call("status", "missing-project", "--json")
        self.assertNotEqual(code, 0)
        self._assert_envelope(data)
        self.assertFalse(data["ok"])
        self.assertEqual(data["kind"], "status")
        self.assertIn("unknown project", data["error"])

    def test_the_e2e_command_turns_the_project_flag_off_and_on(self) -> None:
        code, text = self._raw("e2e", self.project_id, "off")
        self.assertEqual(code, 0, text)
        config = load_project_config(self.layout.control)
        assert config is not None
        self.assertFalse(config.e2e.enabled)
        code, text = self._raw("e2e", self.project_id, "on")
        self.assertEqual(code, 0, text)
        config = load_project_config(self.layout.control)
        assert config is not None
        self.assertTrue(config.e2e.enabled)

    def test_say_without_text_is_an_error_envelope(self) -> None:
        code, data, _ = self._call("say", "--json")
        self.assertNotEqual(code, 0)
        self.assertFalse(data["ok"])
        self.assertEqual(data["kind"], "say")
        self.assertTrue(data["error"])

    def test_say_routes_a_product_request_to_the_planner(self) -> None:
        self.layout.repo_path("main").mkdir(parents=True, exist_ok=True)
        agent = {
            "kind": "action",
            "reply": "Planning.",
            "action": "plan",
            "action_args": {
                "goal": "Add a health endpoint",
                "requirements": ["Expose GET /health"],
                "acceptance": ["GET /health returns 200"],
                "assumptions": ["The endpoint lives in the main app"],
            },
        }
        plan = {
            "notes": "One small step.",
            "tasks": [
                {
                    "title": "Add a health endpoint",
                    "summary": "Expose GET /health",
                    "repo_id": "main",
                }
            ],
        }
        spec = {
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
        critic = {"sufficient": True, "findings": []}
        (self.home / "model-script.json").write_text(
            json.dumps(
                {
                    "responses": [
                        json.dumps(agent),
                        json.dumps(plan),
                        json.dumps(spec),
                        json.dumps(critic),
                        json.dumps(
                            {"kind": "answer", "reply": "Planned."}
                        ),
                    ]
                }
            ),
            encoding="utf-8",
        )
        code, data, _ = self._call(
            "say",
            "--project",
            self.project_id,
            "--text",
            "add a health endpoint",
            "--json",
        )
        self.assertEqual(code, 0, data)
        self._assert_envelope(data)
        self.assertTrue(data["ok"])
        self.assertEqual(data["kind"], "plan")
        self.assertEqual(data["actions"][0]["action"], "plan")
        self.assertTrue(data["request"])
        queued = list_tasks(self.layout)
        self.assertEqual(len(queued), 1)
        self.assertEqual(queued[0]["repo_id"], "main")
        self.assertIsNotNone(get_task(self.layout, str(queued[0]["id"])))

    def test_say_answers_a_question(self) -> None:
        response = {"kind": "answer", "reply": "It is an app."}
        (self.home / "model-script.json").write_text(
            json.dumps({"responses": [json.dumps(response)]}),
            encoding="utf-8",
        )
        code, data, _ = self._call(
            "say",
            "--project",
            self.project_id,
            "--text",
            "what is this?",
            "--json",
        )
        self.assertEqual(code, 0)
        self.assertEqual(data["kind"], "answer")
        self.assertEqual(data["text"], "It is an app.")
        self.assertEqual(list_tasks(self.layout), [])

    def test_say_answers_while_the_peak_pause_holds(self) -> None:
        # The answers come from the local script, outside the product, so no
        # provider budget is at stake and the pause must not queue the request.
        self.env["FORGEL_PEAK_POLICY"] = "off_peak"
        response = {"kind": "answer", "reply": "It is an app."}
        (self.home / "model-script.json").write_text(
            json.dumps({"responses": [json.dumps(response)]}),
            encoding="utf-8",
        )
        with patch(
            "forgel.model_adapters.DeepSeekAdapter.defer", return_value=True
        ):
            code, data, _ = self._call(
                "say",
                "--project",
                self.project_id,
                "--text",
                "what is this?",
                "--json",
            )
        self.assertEqual(code, 0, data)
        self.assertEqual(data["kind"], "answer")
        self.assertEqual(data["text"], "It is an app.")
        self.assertFalse(data.get("queued"))
        self.assertEqual(list_tasks(self.layout), [])

    def test_say_keeps_a_request_that_needs_the_provider_itself(self) -> None:
        # Work whose answers must come from the provider is still held: the
        # request keeps its place and the answer reports the paused state.
        self.env["FORGEL_PEAK_POLICY"] = "off_peak"
        self.env["FORGEL_MODEL_MODE"] = "auto"
        with patch(
            "forgel.model_adapters.DeepSeekAdapter.defer", return_value=True
        ):
            code, data, _ = self._call(
                "say",
                "--project",
                self.project_id,
                "--text",
                "what is this?",
                "--json",
            )
        self.assertEqual(code, 0, data)
        self.assertEqual(data["kind"], "answer")
        self.assertTrue(data.get("queued"))
        self.assertIn("peak", data["text"].lower())

    def test_say_reports_the_actions_of_a_streamed_request(self) -> None:
        repo = self.layout.repo_path("main")
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "notes.md").write_text("fixture notes\n", encoding="utf-8")
        (self.home / "model-script.json").write_text(
            json.dumps(
                {
                    "responses": [
                        json.dumps(
                            {
                                "kind": "action",
                                "action": "read_file",
                                "action_args": {"path": "notes.md"},
                            }
                        ),
                        json.dumps(
                            {"kind": "answer", "reply": "It is a fixture."}
                        ),
                    ]
                }
            ),
            encoding="utf-8",
        )
        out = io.StringIO()
        with patch.dict(os.environ, self.env, clear=False):
            with patch("sys.stdin", io.StringIO("")):
                with redirect_stdout(out):
                    code = entry.execute(
                        [
                            "say",
                            "--project",
                            self.project_id,
                            "--text",
                            "what is in the notes?",
                            "--json",
                            "--home",
                            str(self.home),
                        ]
                    )
        self.assertEqual(code, 0, out.getvalue())
        events = [
            json.loads(line)
            for line in out.getvalue().splitlines()
            if line.strip()
        ]
        tools = [
            item
            for item in events
            if str(item.get("kind", "")).startswith("tool")
        ]
        self.assertEqual([item["state"] for item in tools], ["started", "completed"])
        self.assertEqual(tools[0]["tool"], "read_file")
        self.assertEqual(tools[0]["target"], "notes.md")
        self.assertEqual(tools[0]["id"], tools[1]["id"])
        self.assertEqual(events[-1]["kind"], "answer")
        self.assertEqual(events[-1]["text"], "It is a fixture.")

    def test_without_json_the_human_readable_text_is_printed(self) -> None:
        task_id = self._review_task()
        code, text = self._raw("tasks", self.project_id)
        self.assertEqual(code, 0)
        self.assertNotIn('"ok"', text)
        self.assertIn("Tasks: 1", text)
        self.assertIn(task_id, text)

        code, text = self._raw("projects")
        self.assertEqual(code, 0)
        self.assertIn("Projects: 1", text)
        self.assertNotIn('"projects"', text)

        response = {"kind": "answer", "reply": "It is an app."}
        (self.home / "model-script.json").write_text(
            json.dumps({"responses": [json.dumps(response)]}),
            encoding="utf-8",
        )
        code, text = self._raw(
            "say", "--project", self.project_id, "--text", "what is this?"
        )
        self.assertEqual(code, 0)
        self.assertEqual(text.strip(), "It is an app.")

        code, text = self._raw("session", self.project_id)
        self.assertEqual(code, 0)
        self.assertIn("Session local selects", text)

        code, text = self._raw("history")
        self.assertEqual(code, 0)
        self.assertIn("History of session local", text)

    def test_human_text_follows_a_russian_argument(self) -> None:
        code, data, _ = self._call(
            "task",
            "add",
            "--project",
            self.project_id,
            "--title",
            "Добавь страницу",
            "--require",
            "Страница существует",
            "--accept",
            "Она открывается",
            "--json",
        )
        self.assertEqual(code, 0, data)
        self.assertIn("поставлена в очередь", data["text"])

    def test_failing_call_without_json_prints_no_object(self) -> None:
        code, text = self._raw("tasks", "missing-project")
        self.assertNotEqual(code, 0)
        self.assertEqual(text.strip(), "")

    def test_existing_commands_are_not_taken_over(self) -> None:
        self.assertIsNone(maybe_dispatch(["status", self.project_id]))
        self.assertIsNone(maybe_dispatch(["task", "list", self.project_id]))
        self.assertIsNone(maybe_dispatch(["chat"]))
        self.assertIsNone(maybe_dispatch([]))
        self.assertIsNone(maybe_dispatch(["version"]))


if __name__ == "__main__":
    unittest.main()
