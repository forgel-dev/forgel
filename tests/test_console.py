from __future__ import annotations

import io
import json
import os
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from forgel import entry
from forgel.agent import ProjectAgent, load_history
from forgel.artifacts import write_json, write_text
from forgel.config import Settings
from forgel.console import (
    _drain,
    _explain_outcomes,
    _explain_release_outcome,
    _final_answer,
    _peak_wait,
    _release_marker,
    _read_input,
    _release_fallback,
    _report_task_change,
    _running_work_line,
    _task_observation,
    _task_snapshot,
    _WorkHeartbeat,
    run_console,
)
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ModelError, ScriptedModelClient
from forgel.planner import PlanResult
from forgel.project_config import load_project_config
from forgel.projects import create_project
from forgel.tasks import create_task, get_task, list_tasks, update_task

REPO_ROOT = Path(__file__).resolve().parents[1]


def _feed(lines: list[str]):
    remaining = list(lines)

    def read(_prompt: str) -> str:
        if not remaining:
            raise EOFError
        return remaining.pop(0)

    return read


class _FlakyClient(ScriptedModelClient):
    """Refuse a few answers, then answer: the session must survive."""

    def __init__(self, responses, failures: int, error: str = "") -> None:
        super().__init__(responses)
        self.failures = failures
        self.error = error or "connection refused"

    def complete(self, messages, model=None):
        self.requests.append(list(messages))
        if (
            messages
            and messages[0].role == "system"
            and "You classify the owner's message" in messages[0].content
        ):
            return json.dumps({"kind": self.classification})
        if self.failures:
            self.failures -= 1
            raise ModelError(self.error)
        return self._responses.pop(0)


class ConsoleTest(unittest.TestCase):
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

    def _run(self, lines: list[str], agent=None):
        output: list[str] = []
        run_console(
            self.settings,
            self.ledger,
            daemon=False,
            input_fn=_feed(lines),
            output=output.append,
            agent=agent,
        )
        return "\n".join(output)

    def test_a_finished_release_task_is_reported(self) -> None:
        def task(status: str) -> dict:
            return {
                "id": "task",
                "release_id": "release",
                "status": status,
                "result": {},
            }

        self.assertFalse(_report_task_change(task("running")))
        self.assertFalse(_report_task_change(task("review")))
        self.assertFalse(_report_task_change(task("cancelled")))
        # Review is the last stage: a finished task is reported.
        self.assertTrue(_report_task_change(task("done")))
        loose = task("review")
        loose["release_id"] = ""
        self.assertTrue(_report_task_change(loose))

    def test_banner_stays_out_of_captured_output(self) -> None:
        text = self._run(["/quit"])
        self.assertNotIn("████", text)

    def test_new_project_and_selection_work_in_the_console(self) -> None:
        text = self._run(["/new Demo | A demo brief.", "/projects", "/quit"])
        self.assertIn("Forgel console", text)
        projects = self.ledger.list_projects()
        self.assertEqual(len(projects), 1)
        self.assertEqual(projects[0]["name"], "Demo")
        self.assertEqual(self.ledger.get_session(0), projects[0]["id"])
        self.assertIn(projects[0]["id"], text)

    def test_starts_with_a_selected_project(self) -> None:
        project_id = create_project(
            self.settings, self.ledger, "Selected", "A brief."
        )
        output: list[str] = []
        run_console(
            self.settings,
            self.ledger,
            project_id=project_id,
            daemon=False,
            input_fn=_feed(["/status", "/quit"]),
            output=output.append,
        )
        self.assertIn(f"Selected {project_id}", "\n".join(output))
        self.assertEqual(self.ledger.get_session(0), project_id)

    def test_free_text_hands_a_product_request_to_the_planner(self) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Console agent",
            "A brief.",
            mode="brownfield",
        )
        layout = ProjectLayout.detect(
            self.ledger.get_project(project_id)["workspace"]
        )
        from forgel.program_manifest import set_entries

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
        self.ledger.set_session(0, project_id)
        response = {
            "kind": "action",
            "reply": "Recorded.",
            "action": "plan",
            "action_args": {
                "goal": "Add a page to the app",
                "title": "Add a page",
                "requirements": ["Add a page"],
                "acceptance": ["The page exists"],
                "assumptions": ["The page goes in the main app"],
            },
        }
        agent = ProjectAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient(
                [
                    json.dumps(response),
                    json.dumps({"kind": "answer", "reply": "Planned."}),
                ]
            ),
        )
        planned = PlanResult(
            plan_id="plan-1",
            goal="Add a page to the app",
            notes="One step.",
            tasks=[
                {
                    "title": "Add a page",
                    "repo_id": "main",
                    "task_id": "task-1",
                }
            ],
        )
        with patch(
            "forgel.chat.plan_project", return_value=planned
        ) as planning:
            text = self._run(
                ["Add a page to the app", "/tasks", "/quit"], agent=agent
            )
        self.assertIn("Planned.", text)
        self.assertEqual(
            planning.call_args.args[3], "Add a page to the app"
        )
        requests = layout.artifact("docs/program/requests")
        self.assertEqual(len(list(requests.glob("*.md"))), 1)

    def test_the_sizing_statement_is_shown_before_the_plan(self) -> None:
        project_id = create_project(
            self.settings, self.ledger, "Sized console", "A brief."
        )
        self.ledger.set_session(0, project_id)
        planned = PlanResult(
            plan_id="plan-sized",
            goal="Add a page",
            notes="",
            tasks=[
                {
                    "title": "Add a page",
                    "repo_id": "main",
                    "task_id": "task-1",
                }
            ],
        )

        def fake_plan(*args: object, **kwargs: object):
            announce = kwargs.get("announce")
            self.assertIsNotNone(announce)
            announce("Sizing: this request is one release.")  # type: ignore[operator]
            return planned

        with patch("forgel.chat.plan_project", side_effect=fake_plan):
            text = self._run(["/plan Add a page", "/quit"])

        self.assertIn("Sizing: this request is one release.", text)
        self.assertLess(
            text.index("Sizing: this request is one release."),
            text.index("Plan plan-sized"),
        )

    def test_a_russian_free_text_request_reaches_the_planner(
        self,
    ) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Russian console",
            "A brief.",
            mode="brownfield",
        )
        layout = ProjectLayout.detect(
            self.ledger.get_project(project_id)["workspace"]
        )
        from forgel.program_manifest import set_entries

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
        self.ledger.set_session(0, project_id)
        response = {
            "kind": "action",
            "reply": "Записал.",
            "action": "plan",
            "action_args": {
                "goal": "Добавить страницу",
                "requirements": ["Добавить страницу"],
                "acceptance": ["Страница существует"],
                "assumptions": ["Страница в основном приложении"],
            },
        }
        agent = ProjectAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient(
                [
                    json.dumps(response),
                    json.dumps({"kind": "answer", "reply": "Планирую."}),
                ]
            ),
        )
        planned = PlanResult(
            plan_id="plan-1",
            goal="Добавить страницу",
            notes="",
        )
        with patch(
            "forgel.chat.plan_project", return_value=planned
        ) as planning:
            self._run(["Добавь страницу", "/quit"], agent=agent)
        self.assertEqual(planning.call_args.args[3], "Добавить страницу")

    def test_a_running_task_has_a_visible_work_line(self) -> None:
        project_id = create_project(
            self.settings, self.ledger, "Running", "A brief."
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        task = create_task(
            layout,
            "Fix the login screen",
            ["Update the screen"],
            ["The screen works"],
            repo_id="main",
        )
        update_task(
            layout,
            str(task["id"]),
            status="running",
            started_at="2026-12-06T10:00:00+00:00",
        )
        line = _running_work_line(layout, "en")
        self.assertIn("Fix the login screen", line)
        self.assertIn("min", line)

    def test_the_work_line_is_one_line_of_its_own_and_cleared(self) -> None:
        project_id = create_project(
            self.settings, self.ledger, "Running", "A brief."
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        task = create_task(
            layout,
            "Fix the login screen",
            ["Update the screen"],
            ["The screen works"],
            repo_id="main",
        )
        update_task(
            layout,
            str(task["id"]),
            status="running",
            started_at="2026-12-06T10:00:00+00:00",
        )
        drawn: list[str] = []
        heartbeat = _WorkHeartbeat(
            layout, "en", write=drawn.append, terminal=True
        )
        heartbeat._frame()
        self.assertTrue(drawn)
        self.assertIn("Fix the login screen", drawn[0])
        # The activity is drawn in place on one line of its own: it never
        # becomes a line of the dialog.
        self.assertTrue(drawn[0].startswith("\r"))
        self.assertEqual(drawn[0].count("\n"), 0)

        # An unchanged line is not written again, so nothing is repeated.
        heartbeat._frame()
        self.assertEqual(len(drawn), 1)

        # A changed line replaces the same line instead of adding one.
        with patch(
            "forgel.console._running_work_line",
            return_value="another task — running, 1 min.",
        ):
            heartbeat._frame()
        self.assertEqual(len(drawn), 2)
        self.assertTrue(drawn[1].startswith("\r"))
        self.assertEqual(drawn[1].count("\n"), 0)

        # The line is cleared when the work is over.
        heartbeat.stop()
        self.assertEqual(drawn[-1], "\r\033[K")
        self.assertFalse(
            [line for line in drawn if "\n" in line],
            "the activity never starts a dialog line",
        )

    def test_task_observation_contains_the_real_cause(self) -> None:
        project_id = create_project(
            self.settings, self.ledger, "Tasks", "A brief."
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        task = create_task(
            layout,
            "Fix the README",
            ["Update README"],
            ["README is updated"],
            repo_id="main",
            test_command=[],
        )
        update_task(
            layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "repeated action loop: read_file:README.md",
                "failure": {
                    "kind": "agent",
                    "message": "the agent read README.md five times",
                },
                "files_changed": ["README.md"],
                "report": "docs/program/agent/run.md",
            },
        )
        stored = get_task(layout, task["id"])
        assert stored is not None
        observation = _task_observation(stored, layout)
        self.assertEqual(observation["status"], "failed")
        self.assertIn(
            "repeated action loop", observation["summary"]
        )
        self.assertIn(
            "read README.md five times",
            observation["failure"]["message"],
        )
        self.assertEqual(
            observation["files_changed"], ["README.md"]
        )

    def test_a_long_failure_context_reaches_the_explainer_whole(self) -> None:
        project_id = create_project(
            self.settings, self.ledger, "Long failure", "A brief."
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        task = create_task(
            layout,
            "Fix the long failure",
            ["Update the code"],
            ["The code works"],
            repo_id="main",
            test_command=[],
        )
        qa_output = (
            "QA-OUTPUT-" + "Q" * 12_000 + "-QA-TAIL-MARKER"
        )
        qa_report = (
            "# Task QA\n\n## Output\n\n```\n" + qa_output + "\n```\n"
        )
        qa_ref = f"docs/program/agent/{task['id']}.qa.md"
        write_text(layout.artifact(qa_ref), qa_report)
        test_output = (
            "TEST-OUTPUT-" + "T" * 12_000 + "-TEST-TAIL-MARKER"
        )
        update_task(
            layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "task QA failed",
                "failure": {
                    "kind": "check",
                    "message": "task QA failed",
                },
                "qa": {"status": "fail", "report": qa_ref},
                "test_output": test_output,
            },
        )
        stored = get_task(layout, task["id"])
        assert stored is not None
        observation = _task_observation(stored, layout)
        self.assertEqual(observation["qa"]["report"], qa_report)
        self.assertIn("QA-TAIL-MARKER", observation["qa"]["report"])
        self.assertEqual(observation["final_test_output"], test_output)
        self.assertIn(
            "TEST-TAIL-MARKER", observation["final_test_output"]
        )

    def test_an_ordinary_failure_context_is_unchanged(self) -> None:
        project_id = create_project(
            self.settings, self.ledger, "Ordinary failure", "A brief."
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        task = create_task(
            layout,
            "Fix the ordinary failure",
            ["Update the code"],
            ["The code works"],
            repo_id="main",
            test_command=[],
        )
        qa_report = "# Task QA\n\n## Output\n\n```\nshort output\n```\n"
        qa_ref = f"docs/program/agent/{task['id']}.qa.md"
        write_text(layout.artifact(qa_ref), qa_report)
        update_task(
            layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "task QA failed",
                "failure": {
                    "kind": "check",
                    "message": "task QA failed",
                },
                "qa": {"status": "fail", "report": qa_ref},
                "test_output": "short failed test output",
            },
        )
        stored = get_task(layout, task["id"])
        assert stored is not None
        observation = _task_observation(stored, layout)
        self.assertEqual(observation["qa"]["report"], qa_report)
        self.assertEqual(
            observation["final_test_output"], "short failed test output"
        )

    def test_outcome_explanation_uses_the_model_and_the_request(self) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Outcomes",
            "A brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        task = create_task(
            layout,
            "Fix the README",
            ["Update README"],
            ["README is updated"],
            repo_id="main",
            test_command=[],
        )
        before = _task_snapshot(layout)
        update_task(
            layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "repeated action loop: read_file:README.md",
                "failure": {
                    "kind": "agent",
                    "message": "the agent read README.md five times",
                },
                "files_changed": ["README.md"],
                "report": "docs/program/agent/run.md",
            },
        )
        reply = (
            "Агент зациклился на перечитывании README и не дошёл до правки. "
            "Задача не закрыта; её нужно перезапустить, иначе очередь стоит."
        )
        client = ScriptedModelClient([reply])
        answer = _explain_outcomes(
            ProjectAgent(self.settings, self.ledger, client),
            project,
            layout,
            before,
            "ru",
            "Продолжаем",
        )
        self.assertEqual(answer, reply)
        prompt = client.requests[0][-1].content
        self.assertIn("Продолжаем", prompt)
        self.assertIn("repeated action loop", prompt)
        self.assertIn("README.md", prompt)

    def test_a_finished_task_reports_only_the_outcome(self) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Finished",
            "A brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        task = create_task(
            layout,
            "Declare test dependencies",
            ["Declare a test extra"],
            ["The extra is declared"],
            repo_id="main",
            test_command=[],
        )
        before = _task_snapshot(layout)
        update_task(
            layout,
            str(task["id"]),
            status="done",
            result={
                "summary": "Fixed the retry's only remaining failure.",
                "feedback": ["QA check failed: A3"],
                "last_failure": {
                    "kind": "qa",
                    "message": "task QA failed: A3",
                },
                "rework_count": 2,
                "files_changed": ["pyproject.toml"],
                "acceptance": {
                    "status": "accepted",
                    "actor": "auto",
                    "at": "2026-11-20T01:05:18+00:00",
                    "notes": "",
                },
                "push": {
                    "status": "failed",
                    "repo": "main",
                    "branch": "",
                    "detail": "ssh: Could not resolve hostname",
                },
            },
        )
        reply = (
            "Готово: тестовые зависимости объявлены. Работа завершена "
            "локально, но ещё не опубликована — повторю автоматически."
        )
        client = ScriptedModelClient([reply])
        answer = _explain_outcomes(
            ProjectAgent(self.settings, self.ledger, client),
            project,
            layout,
            before,
            "ru",
            "Добавь тестовые зависимости",
        )

        self.assertEqual(answer, reply)
        system = client.requests[0][0].content
        self.assertIn("Report only the outcome", system)
        prompt = client.requests[0][-1].content
        self.assertIn("Добавь тестовые зависимости", prompt)
        self.assertIn('"push"', prompt)
        self.assertIn('"failed"', prompt)
        self.assertNotIn("Fixed the retry's only remaining failure", prompt)
        self.assertNotIn("QA check failed", prompt)
        self.assertNotIn("task QA failed", prompt)
        self.assertNotIn('"accepted"', prompt)
        self.assertNotIn('"outcome"', prompt)

    def test_a_release_is_reported_instead_of_its_tasks(self) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Releases",
            "A brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        write_json(
            layout.artifact(
                "docs/program/releases/20261120120000_widget/release.json"
            ),
            {
                "id": "20261120120000_widget",
                "project": project_id,
                "title": "Add a widget",
                "request": "Add a widget",
                "release_class": "minor",
                "status": "released",
                "created_at": "2026-11-20T12:00:00+00:00",
                "finalized_at": "2026-11-20T12:30:00+00:00",
                "repos": {
                    "web": {
                        "version": "1.9.0",
                        "tag": "v1.9.0",
                        "status": "released",
                        "release": "https://github.com/o/r/releases/tag/v1.9.0",
                        "detail": "",
                    }
                },
                "audit": {"verdict": "pass", "summary": "", "rounds": 1},
            },
        )
        reply = "Релиз 1.9.0 репозитория web опубликован."
        client = ScriptedModelClient([reply])

        # A tagged release whose provider publication was just retried is a
        # reportable outcome: the user must receive the publication answer,
        # not the earlier "publication is missing" state.
        before = {
            "20261120120000_widget": _release_marker(
                {
                    "status": "tagged",
                    "detail": "",
                    "next_at": "",
                    "error_retries": 0,
                    "last_error": {},
                }
            )
        }
        answer = _explain_release_outcome(
            ProjectAgent(self.settings, self.ledger, client),
            project,
            layout,
            before,
            "ru",
            "Добавь виджет",
        )

        self.assertEqual(answer, reply)
        system = client.requests[0][0].content
        self.assertIn("Report only the result", system)
        prompt = client.requests[0][-1].content
        self.assertIn("1.9.0", prompt)
        self.assertIn("v1.9.0", prompt)
        self.assertNotIn("audit.md", prompt)

    def test_a_text_request_without_a_report_gets_a_final_answer(
        self,
    ) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Final answer",
            "A brief.",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        output: list[str] = []
        reply = "Итог: выпуск опубликован."
        client = ScriptedModelClient(
            [json.dumps({"kind": "answer", "reply": reply})]
        )
        answer = _final_answer(
            ProjectAgent(self.settings, self.ledger, client),
            project,
            self.ledger,
            output.append,
            "ru",
            "0",
            "local",
        )
        self.assertEqual(answer, reply)
        self.assertIn(reply, output)
        reports = [
            row
            for row in load_history(layout, session="0")
            if row.get("role") == "report"
        ]
        self.assertTrue(reports)
        self.assertEqual(reports[-1]["text"], reply)

    def test_a_release_fallback_mentions_retry_only_when_scheduled(
        self,
    ) -> None:
        retrying = {
            "id": "release-1",
            "status": "failed",
            "detail": "respec failed: invalid work package",
            "next_at": "2026-11-27T20:30:00+00:00",
            "repos": {},
        }
        self.assertIn(
            "Повтор запланирован",
            _release_fallback("ru", retrying),
        )
        stopped = {
            "id": "release-2",
            "status": "blocked",
            "detail": "the work cannot continue",
            "repos": {},
        }
        self.assertIn(
            "Автоматического повтора не будет",
            _release_fallback("ru", stopped),
        )
        self.assertNotIn(
            "Повтор запланирован",
            _release_fallback("ru", stopped),
        )

    def test_a_finished_task_in_a_release_is_reported(self) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Task report",
            "A brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        task = create_task(
            layout,
            "Add a widget",
            ["Add a widget"],
            ["The widget works"],
            repo_id="web",
            release_id="20261120120000_widget",
            release_class="minor",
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
                }
            },
        )
        client = ScriptedModelClient(
            [json.dumps({"kind": "answer", "reply": "Виджет добавлен."})]
        )

        answer = _explain_outcomes(
            ProjectAgent(self.settings, self.ledger, client),
            project,
            layout,
            {},
            "ru",
            "Добавь виджет",
        )

        self.assertEqual(answer, "Виджет добавлен.")
        self.assertTrue(client.requests)
        prompt = client.requests[0][-1].content
        self.assertNotIn('"accepted"', prompt)
        self.assertNotIn('"outcome"', prompt)

    def test_a_review_stage_in_a_release_is_not_reported(self) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "No stage report",
            "A brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        task = create_task(
            layout,
            "Add a widget",
            ["Add a widget"],
            ["The widget works"],
            repo_id="web",
            release_id="20261120120000_widget",
            release_class="minor",
        )
        update_task(layout, str(task["id"]), status="review", result={})
        client = ScriptedModelClient([])

        answer = _explain_outcomes(
            ProjectAgent(self.settings, self.ledger, client),
            project,
            layout,
            {},
            "ru",
            "Добавь виджет",
        )

        self.assertEqual(answer, "")
        self.assertEqual(client.requests, [])

    def test_a_long_wait_is_sliced_and_rechecked(self) -> None:
        output: list[str] = []
        slept: list[float] = []
        moment = datetime.now(timezone.utc) + timedelta(minutes=2)
        waits = iter([(120.0, moment), None])
        with (
            patch("forgel.console.run_once", return_value=[]),
            patch("forgel.console.next_retry_wait", return_value=None),
            patch(
                "forgel.console._peak_wait",
                side_effect=lambda *_a: next(waits),
            ),
        ):
            _drain(
                self.settings,
                self.ledger,
                output.append,
                sleep_fn=slept.append,
            )
        self.assertEqual(slept, [60.0])
        self.assertEqual(
            "\n".join(output).count("Peak hours: waiting"), 1
        )

    def test_peak_deferral_waits_instead_of_returning(self) -> None:
        output: list[str] = []
        slept: list[float] = []
        moment = datetime.now(timezone.utc) + timedelta(minutes=30)

        def sleep(seconds: float) -> None:
            slept.append(seconds)
            raise KeyboardInterrupt

        with (
            patch("forgel.console.run_once", return_value=[]),
            patch(
                "forgel.console._peak_wait",
                return_value=(1800.0, moment),
            ),
        ):
            _drain(
                self.settings,
                self.ledger,
                output.append,
                sleep_fn=sleep,
            )
        self.assertEqual(len(slept), 1)
        text = "\n".join(output)
        self.assertIn("Peak hours: waiting", text)
        self.assertIn("Ctrl-C returns to the prompt", text)

    def test_peak_wait_finds_deferred_pending_work(self) -> None:
        from forgel.program_manifest import set_entries

        project_id = create_project(
            self.settings,
            self.ledger,
            "Peak",
            "A brief.",
            mode="brownfield",
        )
        layout = ProjectLayout.detect(
            self.ledger.get_project(project_id)["workspace"]
        )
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
        create_task(layout, "Do it", ["Do it"], ["It is done"], repo_id="main")
        boundary = datetime.now(timezone.utc) + timedelta(minutes=20)
        with (
            patch(
                "forgel.model_adapters.DeepSeekAdapter.defer", return_value=True
            ),
            patch(
                "forgel.model_adapters.DeepSeekAdapter.next_allowed",
                return_value=boundary,
            ),
        ):
            result = _peak_wait(self.settings, self.ledger)
        self.assertIsNotNone(result)
        wait, moment = result  # type: ignore[misc]
        self.assertGreater(wait, 0)
        self.assertEqual(moment, boundary)

    def test_peak_wait_is_none_without_pending_work(self) -> None:
        self.assertIsNone(_peak_wait(self.settings, self.ledger))

    def test_peak_wait_is_none_for_locally_answered_work(self) -> None:
        from forgel.program_manifest import set_entries

        project_id = create_project(
            self.settings,
            self.ledger,
            "Local answers",
            "A brief.",
            mode="brownfield",
        )
        layout = ProjectLayout.detect(
            self.ledger.get_project(project_id)["workspace"]
        )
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
        create_task(layout, "Do it", ["Do it"], ["It is done"], repo_id="main")
        # The pause is in effect, but every answer comes from outside the
        # product, so nothing waits for the cheap window.
        with patch(
            "forgel.model_adapters.DeepSeekAdapter.defer", return_value=True
        ):
            self.assertIsNone(
                _peak_wait(
                    self.settings, self.ledger, ScriptedModelClient([])
                )
            )
            with patch.dict(os.environ, {"FORGEL_MODEL_MODE": "bridge"}):
                self.assertIsNone(_peak_wait(self.settings, self.ledger))

    def test_quit_and_eof_end_the_console(self) -> None:
        text = self._run(["/quit"])
        self.assertIn("Bye.", text)
        text = self._run([])
        self.assertIn("Bye.", text)

    def test_a_missing_model_is_reported_with_the_setup_command(
        self,
    ) -> None:
        output: list[str] = []
        with patch(
            "forgel.console.build_model_client", return_value=None
        ):
            run_console(
                self.settings,
                self.ledger,
                daemon=False,
                input_fn=_feed(["/quit"]),
                output=output.append,
            )
        text = "\n".join(output)
        self.assertIn("not fully configured", text)
        self.assertIn("forgel setup", text)
        self.assertIn("FORGEL_MODEL_API_KEY", text)

    def test_daemon_mode_returns_when_there_is_nothing_to_do(self) -> None:
        output: list[str] = []
        run_console(
            self.settings,
            self.ledger,
            daemon=True,
            input_fn=_feed(["/projects", "/quit"]),
            output=output.append,
        )
        self.assertIn("Bye.", "\n".join(output))

    def test_a_model_configured_after_start_enables_free_text(self) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Late model",
            "A brief.",
            mode="brownfield",
        )
        from forgel.program_manifest import set_entries

        layout = ProjectLayout.detect(
            self.ledger.get_project(project_id)["workspace"]
        )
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
        client = ScriptedModelClient(
            [json.dumps({"kind": "answer", "reply": "late answer"})]
        )
        output: list[str] = []
        with patch(
            "forgel.console.build_model_client",
            side_effect=[None, client],
        ):
            run_console(
                self.settings,
                self.ledger,
                project_id=project_id,
                daemon=False,
                input_fn=_feed(["hello", "/quit"]),
                output=output.append,
            )
        self.assertIn("late answer", "\n".join(output))
        self.assertEqual(len(client.requests), 2)

    def test_help_puts_plain_language_first(self) -> None:
        text = self._run(["/help", "/quit"])
        self.assertIn("Talk in plain language", text)
        self.assertIn("/adopt", text)
        self.assertIn("send it back", text)
        self.assertNotIn("accept the latest task", text)
        self.assertNotIn("/accept", text)
        self.assertNotIn("task acceptance", text.casefold())
        self.assertNotIn("deploy", text.casefold())

    def test_the_console_refuses_a_task_accept_request(self) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Console refusal",
            "A brief.",
            mode="brownfield",
        )
        layout = ProjectLayout.detect(
            self.ledger.get_project(project_id)["workspace"]
        )
        task = create_task(
            layout, "Finished work", ["Add it"], ["It works"], repo_id="main"
        )
        update_task(
            layout,
            str(task["id"]),
            status="done",
            finished_at="2026-01-01T00:00:00+00:00",
        )
        before = get_task(layout, str(task["id"]))
        assert before is not None
        self.ledger.set_session(0, project_id)
        client = ScriptedModelClient([])
        agent = ProjectAgent(self.settings, self.ledger, client)
        text = self._run(
            [f"/task accept {task['id']}", "/quit"],
            agent=agent,
        )
        self.assertIn("Usage:", text)
        self.assertIn("cancel|retry|review", text)
        self.assertNotIn("accept", text.casefold())
        self.assertEqual(client.requests, [])
        after = get_task(layout, str(task["id"]))
        assert after is not None
        self.assertEqual(after["status"], "done")
        self.assertEqual(after["finished_at"], before["finished_at"])
        self.assertEqual(after.get("result") or {}, before.get("result") or {})

    def test_console_wording_contains_no_task_acceptance(self) -> None:
        from forgel.i18n import t

        for lang in ("en", "ru"):
            for key in (
                "help",
                "console_greeting",
                "outcome_question",
                "outcome_fallback",
                "outcome_push_failed",
            ):
                with self.subTest(lang=lang, key=key):
                    value = t(lang, key).casefold()
                    self.assertNotIn("task acceptance", value)
                    self.assertNotIn("принятие задачи", value)
                    self.assertNotIn("/accept", value)
                    self.assertNotIn("accept the latest task", value)
                    self.assertNotIn("deploy", value)
                    if key != "help":
                        self.assertNotIn("accept", value)
                        self.assertNotIn("принят", value)
                        self.assertNotIn("принять", value)
                        self.assertNotIn("прими", value)

    def test_the_e2e_command_toggles_the_project_flag(self) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "E2E flag",
            "A brief.",
            mode="brownfield",
        )
        layout = ProjectLayout.detect(
            self.ledger.get_project(project_id)["workspace"]
        )
        self.ledger.set_session(0, project_id)
        text = self._run(["/e2e off", "/e2e status", "/quit"])
        self.assertIn("disabled", text.lower())
        config = load_project_config(layout.control)
        assert config is not None
        self.assertFalse(config.e2e.enabled)

    def _console_project(self, client=None):
        project_id = create_project(
            self.settings,
            self.ledger,
            "Console input",
            "A brief.",
            mode="brownfield",
        )
        layout = ProjectLayout.detect(
            self.ledger.get_project(project_id)["workspace"]
        )
        from forgel.program_manifest import set_entries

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
        self.ledger.set_session(0, project_id)
        if client is None:
            response = {"kind": "answer", "reply": "Recorded."}
            client = ScriptedModelClient([json.dumps(response)])
        agent = ProjectAgent(self.settings, self.ledger, client)
        return layout, agent

    def _entered_texts(self, layout) -> list[str]:
        return [
            str(row.get("text"))
            for row in load_history(layout, session="0")
            if row.get("role") == "user"
        ]

    def test_a_continued_entry_keeps_every_character(self) -> None:
        entered = _read_input(
            _feed(["first line\\", "  second line  \\", "third line"]),
            "forgel> ",
            True,
        )
        self.assertEqual(
            entered, "first line\n  second line  \nthird line"
        )

    def test_the_entered_text_reaches_the_work_unaltered(self) -> None:
        layout, agent = self._console_project()
        entered = "  Explain the deployment flow?  "
        self._run([entered, "/quit"], agent=agent)
        self.assertEqual(self._entered_texts(layout)[-1], entered)

    def test_a_pasted_block_reaches_the_work_whole(self) -> None:
        layout, agent = self._console_project()
        block = "\n".join(
            f"line {index:03d}: " + "x" * 60 for index in range(120)
        )
        self.assertGreater(len(block), 7000)
        self._run([block, "/quit"], agent=agent)
        self.assertEqual(self._entered_texts(layout)[-1], block)

    def test_each_kind_of_failure_keeps_the_console_open(self) -> None:
        answer = json.dumps({"kind": "answer", "reply": "Recovered."})
        cases = {
            "unreachable": _FlakyClient(
                [answer],
                failures=3,
                error="the engine could not be reached: connection refused",
            ),
            "refused": _FlakyClient(
                [answer],
                failures=3,
                error="the provider refused the request",
            ),
            "timed out": _FlakyClient(
                [answer],
                failures=3,
                error="the model did not answer in time",
            ),
        }
        for kind, client in cases.items():
            with self.subTest(kind=kind):
                _layout, agent = self._console_project(client)
                output: list[str] = []
                with patch("forgel.agent.time.sleep"):
                    run_console(
                        self.settings,
                        self.ledger,
                        daemon=False,
                        input_fn=_feed(["do the work", "again", "/quit"]),
                        output=output.append,
                        agent=agent,
                    )
                text = "\n".join(output)
                self.assertIn("could not be completed", text)
                self.assertIn("Fix the cause and retry", text)
                self.assertIn("Recovered.", text)
                self.assertIn("Bye.", text)

    def test_the_work_is_reported_in_the_order_it_happens(self) -> None:
        steps = [
            "[daemon] demo: starting task t1",
            "[controller] task t1: review",
            "[controller] task t1: accepted",
        ]

        def fake_run_once(_settings, _ledger, log=print, client=None):
            for step in steps:
                log(step)
            return []

        output: list[str] = []
        with patch("forgel.console.run_once", side_effect=fake_run_once):
            _drain(
                self.settings,
                self.ledger,
                output.append,
                sleep_fn=lambda _seconds: None,
            )
        self.assertEqual(output, steps)
        self.assertEqual(
            [line for line in output if "\r" in line or "\x1b" in line],
            [],
        )

    def _cli(self, *argv: str) -> tuple[int, str]:
        out = io.StringIO()
        with redirect_stdout(out):
            code = entry.execute([*argv, "--home", str(self.home)])
        return int(code), out.getvalue()

    def test_a_script_gets_the_same_result_while_the_console_is_open(
        self,
    ) -> None:
        saved = dict(os.environ)
        self.addCleanup(os.environ.update, saved)
        self.addCleanup(os.environ.clear)
        project_id = create_project(
            self.settings, self.ledger, "Scripted", "A brief."
        )
        commands = (
            ("status", "--json", "--project", project_id),
            ("tasks", "--json", "--project", project_id),
            ("history", "--json"),
        )
        before = [self._cli(*command) for command in commands]

        waiting = threading.Event()
        release = threading.Event()

        def read(_prompt: str) -> str:
            waiting.set()
            release.wait(30)
            raise EOFError

        def console() -> None:
            ledger = Ledger(self.settings.db_path)
            try:
                run_console(
                    self.settings,
                    ledger,
                    daemon=False,
                    input_fn=read,
                    output=lambda _text: None,
                )
            finally:
                ledger.close()

        session = threading.Thread(target=console, daemon=True)
        session.start()
        self.assertTrue(
            waiting.wait(30), "the console did not reach its prompt"
        )
        for command, expected in zip(commands, before):
            self.assertEqual(self._cli(*command), expected, command[0])
        release.set()
        session.join(30)
        self.assertFalse(session.is_alive(), "the console did not end")


if __name__ == "__main__":
    unittest.main()
