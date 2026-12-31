from __future__ import annotations

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from forgel.agent import ProjectAgent
from forgel.approvals import record_approval
from forgel.artifacts import write_json, write_text
from forgel.config import Settings
from forgel.control import is_paused
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.planner import PlanningError
from forgel.project_config import (
    load_project_config,
    render_project_config,
)
from forgel.chat import HELP, CommandRouter
from forgel.projects import create_project
from forgel.providers.github_api import GithubAPIError
from forgel.secrets import get_secret
from forgel.tasks import create_task, get_task, update_task
from tests import github_support

REPO_ROOT = Path(__file__).resolve().parents[1]


class _ProviderClient:
    """A client whose answers come from the provider itself.

    It is never called by a test that expects the peak pause to hold the
    work, so a call means the pause did not hold.
    """

    answers_local = False
    supports_tools = False
    supports_stream = False

    def __init__(self) -> None:
        self.requests: list[object] = []

    def complete(self, messages, model: str | None = None) -> str:
        self.requests.append(messages)
        raise AssertionError("live model work must not run while the pause holds")


class RouterTest(unittest.TestCase):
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
        self.router = CommandRouter(self.settings, self.ledger)

    def _project(self, name: str = "demo", brief: str = "A demo brief.") -> str:
        return create_project(self.settings, self.ledger, name, brief)

    def send(self, text: str, actor: str = "@tester"):
        return self.router.handle(7, text, actor)

    def test_help(self) -> None:
        self.assertEqual(self.send("/help").text, HELP)
        self.assertEqual(self.send("/start").text, HELP)

    def test_new_creates_a_project(self) -> None:
        reply = self.send("/new Demo App | A small web app.")
        self.assertIn("created", reply.text)
        projects = self.ledger.list_projects()
        self.assertEqual(len(projects), 1)
        self.assertEqual(projects[0]["name"], "Demo App")
        self.assertEqual(projects[0]["brief"], "A small web app.")

    def test_new_without_name_derives_one(self) -> None:
        self.send("/new A tiny notes app")
        project = self.ledger.list_projects()[0]
        self.assertEqual(project["name"], "A tiny notes app")

    def test_list_and_status(self) -> None:
        project_id = self._project()
        listing = self.send("/list")
        self.assertIn(project_id, listing.text)
        status = self.send(f"/status {project_id[:10]}")
        self.assertIn(f"project: {project_id}", status.text)
        self.assertIn("staging approval: none", status.text)

    def test_unknown_project_is_reported(self) -> None:
        reply = self.send("/status missing")
        self.assertIn("error", reply.text)

    def test_run_reports_a_disabled_daemon(self) -> None:
        project_id = self._project()
        router = CommandRouter(
            self.settings, self.ledger, daemon_enabled=False
        )
        reply = router.handle(7, f"/run {project_id}", "@tester")
        self.assertIn("does not run iterations", reply.text)

    def test_pause_and_resume(self) -> None:
        self.send("/pause")
        self.assertTrue(is_paused(self.settings.home))
        self.send("/resume")
        self.assertFalse(is_paused(self.settings.home))

    def test_staging_approval_through_chat(self) -> None:
        project_id = self._project()
        self.ledger.set_checkpoint(project_id, "approval")
        reply = self.send(f"/approve {project_id} staging looks good")
        self.assertIn("Staging approval recorded", reply.text)
        rows = self.ledger.approvals(project_id, "staging")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["actor"], "@tester")
        self.assertEqual(rows[0]["notes"], "looks good")

    def test_reject_stays_at_the_gate(self) -> None:
        project_id = self._project()
        self.ledger.set_checkpoint(project_id, "approval")
        reply = self.send(f"/reject {project_id} staging not ready")
        self.assertIn("Staging rejected", reply.text)
        rows = self.ledger.approvals(project_id, "staging")
        self.assertEqual(rows[0]["decision"], "rejected")

    def test_production_requires_the_disclaimer_acknowledgement(self) -> None:
        project_id = self._project()
        self.ledger.set_checkpoint(project_id, "approval")
        record_approval(
            self.ledger, project_id, scope="staging", actor="@tester"
        )
        self.ledger.set_checkpoint(project_id, "done")

        prompt = self.send(f"/approve {project_id} production")
        self.assertIn("not a law firm", prompt.text)
        self.assertEqual(
            self.ledger.approvals(project_id, "production"), []
        )

        reply = self.send(
            f"/approve {project_id} production "
            "--accept-compliance-responsibility"
        )
        self.assertIn("Production approval recorded", reply.text)
        rows = self.ledger.approvals(project_id, "production")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["compliance_ack"], 1)

    def test_production_is_blocked_before_the_release_closes(self) -> None:
        project_id = self._project()
        self.ledger.set_checkpoint(project_id, "approval")
        record_approval(
            self.ledger, project_id, scope="staging", actor="@tester"
        )
        reply = self.send(f"/approve {project_id} production")
        self.assertIn("requires a completed release", reply.text)

    def test_former_bot_settings_have_no_effect(self) -> None:
        reply = self.send("/config set telegram.poll_timeout 10")
        self.assertIn("Unknown setting", reply.text)
        listing = self.send("/secret")
        self.assertNotIn("telegram.bot_token", listing.text)

    def test_sync_and_proposals_on_a_fresh_workspace(self) -> None:
        project_id = self._project()
        sync = self.send(f"/sync {project_id}")
        self.assertIn("No external changes", sync.text)
        proposals = self.send(f"/proposals {project_id}")
        self.assertIn("No proposals", proposals.text)


class SelectionAndAgentTest(unittest.TestCase):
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

    def _router(self, responses: list[str] | None = None) -> CommandRouter:
        if responses is None:
            return CommandRouter(self.settings, self.ledger)
        client = ScriptedModelClient(responses)
        self.client = client
        agent = ProjectAgent(self.settings, self.ledger, client)
        return CommandRouter(self.settings, self.ledger, agent=agent)

    def _project(self, name: str, brief: str) -> str:
        return create_project(self.settings, self.ledger, name, brief)

    def test_new_selects_the_created_project(self) -> None:
        router = self._router()
        reply = router.handle(7, "/new Demo | A demo brief.", "@tester")
        project = self.ledger.list_projects()[0]
        self.assertEqual(self.ledger.get_session(7), project["id"])
        self.assertIn("selected", reply.text)
        status = router.handle(7, "/status", "@tester")
        self.assertIn(project["id"], status.text)

    def test_use_switches_the_selected_project(self) -> None:
        router = self._router()
        first = self._project("First", "First brief.")
        second = self._project("Second", "Second brief.")
        self.ledger.set_session(7, first)
        reply = router.handle(7, f"/use {second}", "@tester")
        self.assertIn("Selected", reply.text)
        self.assertEqual(self.ledger.get_session(7), second)
        projects = router.handle(7, "/projects", "@tester")
        self.assertIn(f"* {second}", projects.text)
        self.assertIn(f"  {first}", projects.text)

    def test_missing_selection_is_reported(self) -> None:
        router = self._router()
        self.assertIn(
            "No project selected", router.handle(7, "/status", "@tester").text
        )
        self.assertIn(
            "No project selected", router.handle(7, "hello", "@tester").text
        )

    def test_plain_message_goes_to_the_selected_agent(self) -> None:
        router = self._router(
            [json.dumps({"kind": "answer", "reply": "project answer"})]
        )
        project = self._project("Alpha", "Alpha brief marker.")
        self.ledger.set_session(7, project)
        reply = router.handle(7, "What is this project?", "@tester")
        self.assertEqual(reply.text, "project answer")

    def test_multiple_actions_run_in_one_message(self) -> None:
        router = self._router(
            [
                json.dumps(
                    {
                        "kind": "actions",
                        "reply": "Pausing and resuming.",
                        "actions": [
                            {"action": "pause"},
                            {"action": "resume"},
                        ],
                    }
                ),
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "Paused, then running again.",
                    }
                ),
            ]
        )
        project = self._project("Alpha", "Alpha brief marker.")
        self.ledger.set_session(7, project)
        reply = router.handle(7, "pause and resume", "@tester")
        self.assertEqual(reply.text, "Paused, then running again.")
        self.assertFalse(is_paused(self.settings.home))
        narration = self.client.requests[2][-1].content
        self.assertIn("paused", narration.lower())
        self.assertIn("running", narration.lower())

    def test_an_action_error_keeps_earlier_results(self) -> None:
        router = self._router(
            [
                json.dumps(
                    {
                        "kind": "actions",
                        "reply": "",
                        "actions": [
                            {"action": "pause"},
                            {
                                "action": "plan",
                                "action_args": {"goal": "Bring it to M1"},
                            },
                            {"action": "resume"},
                        ],
                    }
                )
            ]
        )
        project = self._project("Alpha", "Alpha brief marker.")
        self.ledger.set_session(7, project)
        with patch(
            "forgel.chat.plan_project",
            side_effect=PlanningError(
                "Tell me the milestone goal."
            ),
        ):
            reply = router.handle(7, "pause then plan", "@tester")
        self.assertIn("error: Tell me the milestone goal.", reply.text)
        self.assertLess(
            reply.text.index("error: Tell me the milestone goal."),
            reply.text.index("Earlier in this request:"),
        )
        self.assertIn("daemon is paused", reply.text.lower())
        self.assertTrue(is_paused(self.settings.home))

    def test_fixed_replies_follow_the_user_language(self) -> None:
        router = self._router()
        project = self._project("Lang", "A brief.")
        self.ledger.set_session(7, project)
        self.ledger.set_session(8, project)
        russian = router.handle(7, "/tasks задачи", "@tester")
        self.assertIn("Задач нет", russian.text)
        english = router.handle(8, "/tasks", "@tester")
        self.assertIn("No tasks", english.text)

    def test_plain_language_review_action_reruns_the_review(self) -> None:
        response = {
            "kind": "action",
            "reply": "Re-running the review.",
            "action": "review",
            "action_args": {},
        }
        router = self._router(
            [
                json.dumps(response),
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "QA и ревью перезапущены.",
                    }
                ),
            ]
        )
        project = self._project("Review", "A brief.")
        self.ledger.set_session(7, project)
        layout = ProjectLayout.detect(
            self.ledger.get_project(project)["workspace"]
        )
        task = create_task(
            layout, "Review me", ["A"], ["B"], repo_id="api"
        )
        update_task(layout, task["id"], status="review", result={})
        with patch(
            "forgel.chat.rerun_review",
            return_value={"id": task["id"], "status": "done"},
        ) as rerun:
            reply = router.handle(7, "перезапусти ревью", "@tester")
        self.assertEqual(reply.text, "QA и ревью перезапущены.")
        rerun.assert_called_once()
        narration = self.client.requests[2][-1].content
        self.assertIn("перезапущены", narration)

    def test_status_question_is_answered_in_natural_language(self) -> None:
        router = self._router(
            [
                json.dumps(
                    {
                        "kind": "action",
                        "reply": "",
                        "action": "status",
                        "action_args": {},
                    }
                ),
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "Проект принят в работу, задач пока нет.",
                    }
                ),
            ]
        )
        project = self._project("Alpha", "Alpha brief marker.")
        self.ledger.set_session(7, project)
        reply = router.handle(7, "Какой статус проекта?", "@tester")
        self.assertEqual(
            reply.text, "Проект принят в работу, задач пока нет."
        )
        narration_prompt = self.client.requests[1][-1].content
        self.assertIn("Alpha brief marker.", narration_prompt)
        self.assertNotIn("layout:", narration_prompt)

    def test_plan_dry_run_previews_without_creating(self) -> None:
        router = self._router()
        project = self._project("Plan", "A brief.")
        self.ledger.set_session(7, project)
        planned = SimpleNamespace(
            plan_id="plan-dry",
            notes="",
            dry_run=True,
            tasks=[
                {
                    "title": "First",
                    "repo_id": "main",
                    "depends_on": [],
                }
            ],
        )
        with patch(
            "forgel.chat.plan_project", return_value=planned
        ) as plan:
            reply = router.handle(
                7, "/plan --dry-run Bring it to M1", "@tester"
            )
        self.assertIn("dry run", reply.text)
        self.assertTrue(plan.call_args.kwargs["dry_run"])
        self.assertEqual(
            plan.call_args.args[3], "Bring it to M1"
        )

    def test_the_owner_can_disable_e2e_in_chat(self) -> None:
        response = {
            "kind": "action",
            "reply": "Disabled.",
            "action": "e2e",
            "action_args": {"enabled": False},
        }
        router = self._router(
            [
                json.dumps(response),
                json.dumps(
                    {"kind": "answer", "reply": "E2E is disabled."}
                ),
            ]
        )
        project = self._project("E2E", "A brief.")
        self.ledger.set_session(7, project)
        reply = router.handle(7, "disable e2e", "@tester")
        self.assertIn("disabled", reply.text.lower())
        layout = ProjectLayout.detect(
            self.ledger.get_project(project)["workspace"]
        )
        config = load_project_config(layout.control)
        assert config is not None
        self.assertFalse(config.e2e.enabled)

    def test_plain_language_plan_action(self) -> None:
        response = {
            "kind": "action",
            "reply": "Planning the milestone.",
            "action": "plan",
            "action_args": {"goal": "Bring it to M1"},
        }
        router = self._router(
            [
                json.dumps(response),
                json.dumps(
                    {"kind": "answer", "reply": "План plan-nl готов."}
                ),
            ]
        )
        project = self._project("Plain", "A brief.")
        self.ledger.set_session(7, project)
        planned = SimpleNamespace(
            plan_id="plan-nl",
            notes="",
            dry_run=False,
            tasks=[
                {
                    "title": "First",
                    "repo_id": "main",
                    "task_id": "task-1",
                    "checks": [{"criterion": "It works"}],
                }
            ],
        )
        with patch(
            "forgel.chat.plan_project", return_value=planned
        ) as plan:
            reply = router.handle(7, "доведи до M1", "@tester")
        self.assertEqual(reply.text, "План plan-nl готов.")
        self.assertEqual(plan.call_args.args[3], "Bring it to M1")
        narration = self.client.requests[2][-1].content
        self.assertIn("План plan-nl", narration)

    def test_an_implicit_task_is_the_current_one_not_an_older_failure(
        self,
    ) -> None:
        project = self._project("Current", "A brief.")
        self.ledger.set_session(7, project)
        layout = ProjectLayout.detect(
            self.ledger.get_project(project)["workspace"]
        )
        stale = create_task(
            layout,
            "Old failure",
            ["A"],
            ["B"],
            repo_id="api",
            task_id="20260101000000_old-failure",
        )
        update_task(layout, stale["id"], status="failed")
        current = create_task(
            layout,
            "Current work",
            ["A"],
            ["B"],
            repo_id="api",
            task_id="20260101000001_current-work",
        )
        update_task(layout, current["id"], status="done")
        response = {
            "kind": "action",
            "reply": "Retrying.",
            "action": "retry",
            "action_args": {},
        }
        router = self._router(
            [
                json.dumps(response),
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "Задача current-work повторена.",
                    }
                ),
            ]
        )

        reply = router.handle(7, "повтори", "@tester")

        self.assertEqual(reply.text, "Задача current-work повторена.")
        current_stored = get_task(layout, current["id"])
        assert current_stored is not None
        self.assertEqual(current_stored["status"], "pending")
        stored = get_task(layout, stale["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "failed")
        narration = self.client.requests[2][-1].content
        self.assertIn("current-work", narration)

    def test_plain_language_release_resume_action(self) -> None:
        response = {
            "kind": "action",
            "reply": "",
            "action": "release_resume",
            "action_args": {"release_id": "20260101000000_widget"},
        }
        router = self._router(
            [
                json.dumps(response),
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "Релиз 20260101000000_widget возобновлён.",
                    }
                ),
            ]
        )
        project = self._project("Resume", "A brief.")
        self.ledger.set_session(7, project)
        with patch(
            "forgel.chat.resume_release",
            return_value={"id": "20260101000000_widget"},
        ) as resume:
            reply = router.handle(7, "возобнови релиз", "@tester")
        resume.assert_called_once()
        self.assertEqual(
            reply.text, "Релиз 20260101000000_widget возобновлён."
        )
        narration = self.client.requests[2][-1].content
        self.assertIn("20260101000000_widget", narration)

    def test_a_status_question_changes_no_running_work(self) -> None:
        project = self._project("Status question", "A brief.")
        self.ledger.set_session(7, project)
        stored_project = self.ledger.get_project(project)
        assert stored_project is not None
        layout = ProjectLayout.detect(stored_project["workspace"])
        task = create_task(
            layout,
            "Running work",
            ["A"],
            ["B"],
            repo_id="main",
            release_id="r1",
        )
        update_task(layout, str(task["id"]), status="running")
        release_path = layout.artifact(
            "docs/program/releases/r1/release.json"
        )
        write_json(
            release_path,
            {
                "id": "r1",
                "title": "Release one",
                "status": "running",
                "plan_id": "",
                "tasks": [],
                "repos": {},
            },
        )
        router = self._router(
            [json.dumps({"kind": "answer", "reply": "It is running."})]
        )

        reply = router.handle(7, "where are we?", "@tester")

        self.assertEqual(reply.text, "It is running.")
        current = get_task(layout, str(task["id"]))
        assert current is not None
        self.assertEqual(current["status"], "running")
        self.assertEqual(
            json.loads(release_path.read_text(encoding="utf-8"))["status"],
            "running",
        )

    def test_plain_language_release_stop_action(self) -> None:
        project = self._project("Stop", "A brief.")
        self.ledger.set_session(7, project)
        response = {
            "kind": "action",
            "reply": "",
            "action": "runtime",
            "action_args": {
                "operation": "release_stop",
                "release_id": "20260101000000_widget",
            },
        }
        router = self._router(
            [
                json.dumps(response),
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "Релиз остановлен.",
                    }
                ),
            ]
        )
        result = (
            "Release 20260101000000_widget is stopped; no further task "
            "of it starts work."
        )
        with patch(
            "forgel.chat.run_operation", return_value=result
        ) as operation:
            reply = router.handle(7, "останови релиз", "@tester")
        operation.assert_called_once()
        self.assertEqual(reply.text, "Релиз остановлен.")
        self.assertFalse(reply.drain)
        narration = self.client.requests[2][-1].content
        self.assertIn("runtime:release_stop", narration)
        self.assertIn("carried out these actions itself", narration)
        self.assertIn("as it stands after the actions", narration)
        self.assertIn("20260101000000_widget", narration)

    def test_plain_language_direct_release_stop_action(self) -> None:
        project = self._project("Direct stop", "A brief.")
        self.ledger.set_session(7, project)
        response = {
            "kind": "action",
            "reply": "",
            "action": "release_stop",
            "action_args": {"release_id": "r1"},
        }
        router = self._router(
            [
                json.dumps(response),
                json.dumps({"kind": "answer", "reply": "Остановлен."}),
            ]
        )
        with patch(
            "forgel.chat.run_operation",
            return_value="Release r1 is stopped.",
        ) as operation:
            reply = router.handle(7, "останови релиз", "@tester")
        self.assertEqual(reply.text, "Остановлен.")
        self.assertEqual(operation.call_args.args[3], "release_stop")

    def test_a_release_change_is_routed_to_replanning_that_release(self) -> None:
        project = self._project("Release change", "A brief.")
        self.ledger.set_session(7, project)
        response = {
            "kind": "action",
            "reply": "",
            "action": "release_replan",
            "action_args": {"changes": "Add the status line."},
        }
        router = self._router(
            [
                json.dumps(response),
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "Release r1 replanned with the added requirement.",
                    }
                ),
            ]
        )

        with patch(
            "forgel.chat.run_operation",
            return_value="Release r1 replanned with the added requirement.",
        ) as operation:
            reply = router.handle(
                7, "Add a status line to the current release.", "@tester"
            )

        operation.assert_called_once()
        self.assertEqual(operation.call_count, 1)
        self.assertEqual(operation.call_args.args[3], "release_replan")
        self.assertNotIn("release_id", operation.call_args.args[4])
        self.assertEqual(
            operation.call_args.args[4]["changes"], "Add the status line."
        )
        self.assertIn("replanned", reply.text)
        narration = self.client.requests[2][-1].content
        self.assertIn("release_replan", narration)
        self.assertIn("replanned", narration)

    def test_a_single_task_change_is_not_routed_to_a_release_replan(self) -> None:
        project = self._project("Task change", "A brief.")
        self.ledger.set_session(7, project)
        response = {
            "kind": "action",
            "reply": "",
            "action": "runtime",
            "action_args": {
                "operation": "task_respec",
                "task_id": "t1",
                "changes": "The task must show a status line.",
            },
        }
        router = self._router(
            [
                json.dumps(response),
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "Task t1: requirements replaced.",
                    }
                ),
            ]
        )

        with patch(
            "forgel.chat.run_operation",
            return_value="Task t1: requirements replaced.",
        ) as operation:
            reply = router.handle(
                7, "Change this task's requirements.", "@tester"
            )

        operation.assert_called_once()
        self.assertEqual(operation.call_args.args[3], "task_respec")
        self.assertEqual(
            [call.args[3] for call in operation.call_args_list],
            ["task_respec"],
        )
        self.assertNotIn("release_replan", reply.text)
        self.assertIn("requirements replaced", reply.text)

    def test_one_message_carries_out_every_requested_action(self) -> None:
        project = self._project("Two actions", "A brief.")
        self.ledger.set_session(7, project)
        response = {
            "kind": "actions",
            "reply": "",
            "actions": [
                {
                    "action": "runtime",
                    "action_args": {
                        "operation": "task_respec",
                        "task_id": "t1",
                        "changes": "Add the export.",
                    },
                },
                {
                    "action": "release_replan",
                    "action_args": {
                        "release_id": "r1",
                        "changes": "Add the export.",
                    },
                },
            ],
        }
        router = self._router(
            [
                json.dumps(response),
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "Both changes are in.",
                    }
                ),
            ]
        )

        def fake_operation(*args, **_kwargs):
            operation = str(args[3])
            if operation == "task_respec":
                return "Task t1: requirements replaced."
            return "Release r1 replanned with the added requirement."

        with patch(
            "forgel.chat.run_operation", side_effect=fake_operation
        ) as operation:
            reply = router.handle(7, "change t1 and replan", "@tester")

        self.assertEqual(reply.text, "Both changes are in.")
        self.assertEqual(
            [call.args[3] for call in operation.call_args_list],
            ["task_respec", "release_replan"],
        )
        narration = self.client.requests[2][-1].content
        self.assertIn("task_respec", narration)
        self.assertIn("release_replan", narration)
        self.assertIn("Task t1: requirements replaced.", narration)
        self.assertIn("Release r1 replanned", narration)

    def test_task_accept_is_refused_and_rework_still_returns_work(self) -> None:
        project = self._project("Acceptance gone", "A brief.")
        self.ledger.set_session(7, project)
        layout = ProjectLayout.detect(
            self.ledger.get_project(project)["workspace"]
        )
        task = create_task(
            layout, "Finished work", ["Add it"], ["It works"], repo_id="main"
        )
        update_task(
            layout,
            str(task["id"]),
            status="done",
            started_at="2026-01-01T00:00:00+00:00",
            finished_at="2026-01-01T00:00:00+00:00",
        )
        before = get_task(layout, str(task["id"]))
        assert before is not None

        usage = CommandRouter(self.settings, self.ledger).handle(
            7, f"/task accept {task['id']}", "@tester"
        )
        self.assertTrue(usage.failed)
        self.assertIn("Usage:", usage.text)
        self.assertNotIn("accept", usage.text.casefold())
        after_refusal = get_task(layout, str(task["id"]))
        assert after_refusal is not None
        self.assertEqual(after_refusal["status"], "done")
        self.assertEqual(
            after_refusal["finished_at"], before["finished_at"]
        )
        self.assertEqual(
            after_refusal.get("result") or {}, before.get("result") or {}
        )
        self.assertNotIn(
            "task_accept",
            [event["stage"] for event in self.ledger.events(project)],
        )

    def test_the_chat_agent_refuses_accept_and_keeps_rework(self) -> None:
        project = self._project("Acceptance chat", "A brief.")
        self.ledger.set_session(7, project)
        layout = ProjectLayout.detect(
            self.ledger.get_project(project)["workspace"]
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

        refusing = self._router(
            [
                json.dumps(
                    {
                        "kind": "action",
                        "reply": "",
                        "action": "accept",
                        "action_args": {"task_id": task["id"]},
                    }
                ),
                json.dumps(
                    {"kind": "answer", "reply": "I cannot accept a task."}
                ),
            ]
        )
        refused = refusing.handle(7, "accept the task", "@tester")
        self.assertIn("cannot accept", refused.text.casefold())
        direct = CommandRouter(self.settings, self.ledger)._execute_action(
            7,
            "@tester",
            SimpleNamespace(action="accept", args={}, text=""),
        )
        self.assertTrue(direct.failed)
        self.assertIn("can't perform", direct.text)
        after = get_task(layout, str(task["id"]))
        assert after is not None
        self.assertEqual(after["status"], "done")
        self.assertEqual(after["finished_at"], before["finished_at"])
        self.assertEqual(after.get("result") or {}, before.get("result") or {})
        self.assertNotIn(
            "task_accept",
            [event["stage"] for event in self.ledger.events(project)],
        )

        reworking = self._router(
            [
                json.dumps(
                    {
                        "kind": "action",
                        "reply": "",
                        "action": "runtime",
                        "action_args": {
                            "operation": "task_rework",
                            "task_id": task["id"],
                            "feedback": ["the header is wrong"],
                        },
                    }
                ),
                json.dumps(
                    {"kind": "answer", "reply": "Sent back to implementation."}
                ),
            ]
        )
        reply = reworking.handle(
            7, "send it back: the header is wrong", "@tester"
        )
        self.assertFalse(reply.failed, reply.text)
        returned = get_task(layout, str(task["id"]))
        assert returned is not None
        self.assertEqual(returned["status"], "pending")
        self.assertIn(
            "the header is wrong", returned["result"]["feedback"]
        )

    def test_an_unoffered_chat_action_is_refused_and_changes_nothing(
        self,
    ) -> None:
        project = self._project("Unoffered action", "A brief.")
        self.ledger.set_session(7, project)
        layout = ProjectLayout.detect(
            self.ledger.get_project(project)["workspace"]
        )
        task = create_task(
            layout,
            "Finished work",
            ["Add it"],
            ["It works"],
            repo_id="main",
        )
        update_task(
            layout,
            str(task["id"]),
            status="done",
            finished_at="2026-01-01T00:00:00+00:00",
        )
        before = get_task(layout, str(task["id"]))
        assert before is not None
        stages = [event["stage"] for event in self.ledger.events(project)]
        router = CommandRouter(self.settings, self.ledger)
        for action in ("accept", "deploy", "reject"):
            with self.subTest(action=action):
                reply = router._execute_action(
                    7,
                    "@tester",
                    SimpleNamespace(action=action, args={}, text=""),
                )
                self.assertTrue(reply.failed)
                self.assertIn("not carried out", reply.text)
                self.assertIn("can't perform", reply.text)
        after = get_task(layout, str(task["id"]))
        assert after is not None
        self.assertEqual(after["status"], "done")
        self.assertEqual(after.get("result") or {}, before.get("result") or {})
        self.assertEqual(
            [event["stage"] for event in self.ledger.events(project)],
            stages,
        )

    def test_an_action_that_cannot_run_is_reported_as_not_carried_out(
        self,
    ) -> None:
        project = self._project("Refused action", "A brief.")
        self.ledger.set_session(7, project)
        response = {
            "kind": "action",
            "reply": "",
            "action": "runtime",
            "action_args": {
                "operation": "release_stop",
                "release_id": "r1",
            },
        }
        router = self._router([json.dumps(response)])
        with patch(
            "forgel.chat.run_operation",
            side_effect=ValueError("the release is already published"),
        ):
            reply = router.handle(7, "stop the release", "@tester")

        self.assertTrue(reply.failed, reply.text)
        self.assertIn("the release is already published", reply.text)

    def test_plain_language_runtime_action(self) -> None:
        project = self._project("Runtime", "A brief.")
        self.ledger.set_session(7, project)
        response = {
            "kind": "action",
            "reply": "",
            "action": "runtime",
            "action_args": {"operation": "drive"},
        }
        router = self._router(
            [
                json.dumps(response),
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "Рантайм продвинулся.",
                    }
                ),
            ]
        )
        with patch(
            "forgel.chat.run_operation",
            return_value="The runtime advanced.",
        ) as operation:
            reply = router.handle(7, "подтолкни рантайм", "@tester")
        operation.assert_called_once()
        self.assertEqual(reply.text, "Рантайм продвинулся.")
        narration = self.client.requests[2][-1].content
        self.assertIn("advanced", narration)

    def test_plain_language_control_extract_action(self) -> None:
        project = self._project("Move", "A brief.")
        self.ledger.set_session(7, project)
        response = {
            "kind": "action",
            "reply": "",
            "action": "control_extract",
            "action_args": {"path": "../state"},
        }
        router = self._router(
            [
                json.dumps(response),
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "Состояние перенесено.",
                    }
                ),
            ]
        )
        with patch(
            "forgel.chat.extract_control",
            return_value=SimpleNamespace(control="/tmp/state"),
        ) as extract:
            reply = router.handle(
                7, "вынеси состояние в отдельный репозиторий", "@tester"
            )
        extract.assert_called_once()
        self.assertEqual(extract.call_args.args[3], "../state")
        self.assertEqual(reply.text, "Состояние перенесено.")
        narration = self.client.requests[2][-1].content
        self.assertIn("/tmp/state", narration)

    def test_the_agent_decides_whether_the_runtime_continues(self) -> None:
        project = self._project("Drain", "A brief.")
        self.ledger.set_session(7, project)
        answer = self._router(
            [json.dumps({"kind": "answer", "reply": "ok"})]
        )
        reply = answer.handle(7, "Что это?", "@tester")
        self.assertFalse(reply.drain)

        self.ledger.set_session(7, project)
        run_router = self._router(
            [
                json.dumps(
                    {
                        "kind": "action",
                        "action": "run",
                        "reply": "",
                    }
                )
            ]
        )
        reply = run_router.handle(7, "Запускай", "@tester")
        self.assertTrue(reply.drain)

        self.ledger.set_session(7, project)
        runtime = self._router(
            [
                json.dumps(
                    {
                        "kind": "action",
                        "action": "runtime",
                        "action_args": {"operation": "drive"},
                        "reply": "",
                    }
                )
            ]
        )
        with patch(
            "forgel.chat.run_operation", return_value="ran"
        ):
            reply = runtime.handle(7, "Один шаг", "@tester")
        self.assertTrue(reply.drain)

    def test_plan_command_queues_a_backlog(self) -> None:
        router = self._router()
        project = self._project("Plan", "A brief.")
        self.ledger.set_session(7, project)
        planned = SimpleNamespace(
            plan_id="plan-1",
            notes="Two steps.",
            tasks=[
                {
                    "title": "First",
                    "repo_id": "main",
                    "task_id": "task-1",
                },
                {
                    "title": "Second",
                    "repo_id": "main",
                    "task_id": "task-2",
                },
            ],
        )
        with patch(
            "forgel.chat.plan_project", return_value=planned
        ) as plan:
            reply = router.handle(
                7, "/plan Bring the project to M1", "@tester"
            )
        self.assertIn("Plan plan-1: 2 task(s)", reply.text)
        self.assertIn("task-1", reply.text)
        self.assertEqual(
            plan.call_args.args[3], "Bring the project to M1"
        )

    def test_the_sizing_statement_precedes_the_plan(self) -> None:
        router = self._router()
        project = self._project("Sized", "A brief.")
        self.ledger.set_session(7, project)
        planned = SimpleNamespace(
            plan_id="plan-sized",
            notes="Two steps.",
            tasks=[
                {
                    "title": "First",
                    "repo_id": "main",
                    "task_id": "task-1",
                }
            ],
        )

        def fake_plan(*args: object, **kwargs: object):
            announce = kwargs.get("announce")
            self.assertIsNotNone(announce)
            announce(
                "Sizing: this request is one release.\n"
                "Planning starts now."
            )  # type: ignore[operator]
            return planned

        with patch("forgel.chat.plan_project", side_effect=fake_plan):
            reply = router.handle(
                7, "/plan Bring the project to M2", "@tester"
            )
        self.assertIn("Sizing: this request is one release.", reply.text)
        self.assertLess(
            reply.text.index("Sizing: this request is one release."),
            reply.text.index("Plan plan-sized"),
        )

    def test_peak_hours_hold_free_text(self) -> None:
        # Work that needs the provider's own answers is held by the pause.
        client = _ProviderClient()
        agent = ProjectAgent(self.settings, self.ledger, client)
        router = CommandRouter(self.settings, self.ledger, agent=agent)
        project = self._project("Peak", "A brief.")
        self.ledger.set_session(7, project)
        with (
            patch.dict(os.environ, {"FORGEL_MODEL_MODE": "auto"}),
            patch(
                "forgel.model_adapters.DeepSeekAdapter.defer", return_value=True
            ),
        ):
            reply = router.handle(7, "Build a page", "@tester")
        self.assertIn("paused", reply.text)
        self.assertEqual(client.requests, [])

    def test_locally_answered_free_text_is_not_held_by_the_pause(self) -> None:
        # The answer comes from outside the product, so no provider budget is
        # at stake and the request runs while the pause holds.
        client = ScriptedModelClient(
            ['{"kind": "answer", "reply": "It is an app."}']
        )
        agent = ProjectAgent(self.settings, self.ledger, client)
        router = CommandRouter(self.settings, self.ledger, agent=agent)
        project = self._project("Peak", "A brief.")
        self.ledger.set_session(7, project)
        with patch(
            "forgel.model_adapters.DeepSeekAdapter.defer", return_value=True
        ):
            reply = router.handle(7, "What is this?", "@tester")
        self.assertNotIn("paused", reply.text)
        self.assertIn("It is an app.", reply.text)
        self.assertTrue(client.requests)

    def test_peak_command_shows_and_sets_the_policy(self) -> None:
        router = self._router()
        project = self._project("Peak", "A brief.")
        self.ledger.set_session(7, project)
        layout = ProjectLayout.detect(
            self.ledger.get_project(project)["workspace"]
        )
        write_text(
            layout.control / "forgel.toml",
            render_project_config("Peak"),
        )
        status = router.handle(7, "/peak", "@tester")
        self.assertIn("Peak policy: off_peak", status.text)
        changed = router.handle(7, "/peak always", "@tester")
        self.assertIn("Peak policy: always", changed.text)
        text = (layout.control / "forgel.toml").read_text(encoding="utf-8")
        self.assertIn('peak_policy = "always"', text)

    def test_agent_prompts_are_isolated_between_projects(self) -> None:
        client = ScriptedModelClient(
            [
                json.dumps({"kind": "answer", "reply": "alpha"}),
                json.dumps({"kind": "answer", "reply": "beta"}),
            ]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)
        router = CommandRouter(self.settings, self.ledger, agent=agent)
        alpha = self._project("Alpha One", "Alpha brief marker.")
        beta = self._project("Beta Two", "Beta brief marker.")

        self.ledger.set_session(7, alpha)
        router.handle(7, "first", "@tester")
        self.ledger.set_session(7, beta)
        router.handle(7, "second", "@tester")

        alpha_prompt = client.requests[1][1].content
        beta_prompt = client.requests[3][1].content
        self.assertIn("Alpha brief marker.", alpha_prompt)
        self.assertNotIn("Beta brief marker.", alpha_prompt)
        self.assertIn("Beta brief marker.", beta_prompt)
        self.assertNotIn("Alpha brief marker.", beta_prompt)

    def test_secret_like_message_is_not_sent_to_the_agent(self) -> None:
        client = ScriptedModelClient([])
        agent = ProjectAgent(self.settings, self.ledger, client)
        router = CommandRouter(self.settings, self.ledger, agent=agent)
        project = self._project("Alpha", "Alpha brief.")
        self.ledger.set_session(7, project)

        reply = router.handle(7, "sk-" + "b" * 24, "@tester")

        self.assertIn("looks like a secret", reply.text)
        self.assertEqual(client.requests, [])

    def test_secret_set_never_echoes_the_value(self) -> None:
        router = self._router()
        value = "sk-" + "c" * 24
        reply = router.handle(
            7, f"/secret set model.api_key {value}", "@tester"
        )
        self.assertNotIn(value, reply.text)
        self.assertEqual(
            get_secret(self.settings.home, "model.api_key", {}), value
        )
        with patch.dict(os.environ, {}, clear=False):
            os.environ.pop("FORGEL_MODEL_API_KEY", None)
            listing = router.handle(7, "/secret", "@tester")
        self.assertNotIn(value, listing.text)
        self.assertNotIn("telegram.bot_token", listing.text)
        self.assertIn("model.api_key: file", listing.text)

    def test_config_supports_daemon_keys_and_secret_hints(self) -> None:
        router = self._router()
        reply = router.handle(7, "/config set daemon.interval 3", "@tester")
        self.assertIn("daemon.interval = 3", reply.text)
        hint = router.handle(
            7, "/config set model.api_key sk-value", "@tester"
        )
        self.assertIn("is a secret", hint.text)

    def test_config_view_and_set(self) -> None:
        router = self._router()
        project = self._project("Demo", "A demo brief.")
        self.ledger.set_session(7, project)
        root = Path(self.ledger.get_project(project)["workspace"])
        write_text(
            ProjectLayout.detect(root).control / "forgel.toml",
            render_project_config("Demo"),
        )
        view = router.handle(7, "/config", "@tester")
        self.assertIn("qa.runtime = auto (project)", view.text)
        set_reply = router.handle(
            7, "/config set qa.runtime docker", "@tester"
        )
        self.assertIn("qa.runtime = docker", set_reply.text)
        after = router.handle(7, "/config", "@tester")
        self.assertIn("qa.runtime = docker (project)", after.text)


class AdoptCommandsTest(unittest.TestCase):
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
        github_support.isolate_github(self)
        self.router = CommandRouter(self.settings, self.ledger)

    def _repo(self, name: str) -> Path:
        path = self.settings.home / "sources" / name
        path.mkdir(parents=True)
        (path / "README.md").write_text("hello\n", encoding="utf-8")
        subprocess.run(["git", "init", "-q"], cwd=path, check=True)
        subprocess.run(["git", "add", "-A"], cwd=path, check=True)
        subprocess.run(
            [
                "git",
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.com",
                "commit",
                "-q",
                "-m",
                "initial",
            ],
            cwd=path,
            check=True,
        )
        return path

    def test_adopt_selects_and_adds_related_repositories(self) -> None:
        backend = self._repo("backend")
        adopted = self.router.handle(
            7, f"/adopt {backend} | Backend service", "@tester"
        )
        self.assertIn("Adopted", adopted.text)
        project = self.ledger.list_projects()[0]
        self.assertEqual(self.ledger.get_session(7), project["id"])
        listing = self.router.handle(7, "/repo list", "@tester")
        self.assertIn("main", listing.text)
        self.assertIn(str(backend), listing.text)

        frontend = self._repo("frontend")
        added = self.router.handle(
            7,
            f"/repo add {frontend} web depends_on=main",
            "@tester",
        )
        self.assertIn("Added repository web", added.text)
        self.assertIn("Dependency edges: main", added.text)
        layout = ProjectLayout.detect(project["workspace"])
        program = (layout.control / "program.yaml").read_text(
            encoding="utf-8"
        )
        self.assertIn("id: web", program)
        self.assertIn("depends_on: [main]", program)

        infra = self._repo("infra")
        independent = self.router.handle(
            7, f"/repo add {infra} infra", "@tester"
        )
        self.assertIn("No dependency edges", independent.text)

        linked = self.router.handle(
            7, "/repo link infra depends_on=main", "@tester"
        )
        self.assertIn("Updated dependencies for infra: main", linked.text)
        program = (layout.control / "program.yaml").read_text(
            encoding="utf-8"
        )
        self.assertIn("depends_on: [main]", program)

    def test_repo_create_and_publish_are_chat_commands(self) -> None:
        project = create_project(
            self.settings, self.ledger, "Git demo", "A demo brief."
        )
        self.ledger.set_session(7, project)
        created = SimpleNamespace(
            entry={"id": "billing"},
            url="https://github.com/acme/billing.git",
        )
        with patch(
            "forgel.chat.create_repository", return_value=created
        ) as create:
            reply = self.router.handle(
                7,
                "/repo create billing org=acme depends_on=main "
                "| Billing service",
                "@tester",
            )
        self.assertIn("Created billing", reply.text)
        self.assertEqual(create.call_args.args[3], "billing")
        self.assertEqual(create.call_args.kwargs["org"], "acme")
        self.assertEqual(create.call_args.kwargs["depends_on"], ["main"])
        self.assertEqual(
            create.call_args.kwargs["description"], "Billing service"
        )
        self.assertTrue(create.call_args.kwargs["private"])

        published = SimpleNamespace(
            url="https://github.com/acme/api.git",
        )
        with patch(
            "forgel.chat.publish_repository", return_value=published
        ) as publish:
            reply = self.router.handle(
                7, "/repo publish api org=acme", "@tester"
            )
        self.assertIn("api: https://github.com/acme/api.git", reply.text)
        self.assertEqual(publish.call_args.args[3], "api")
        self.assertEqual(publish.call_args.kwargs["org"], "acme")

        with patch(
            "forgel.chat.publish_repository", return_value=published
        ) as publish_all:
            self.router.handle(7, "/repo publish public", "@tester")
        self.assertEqual(publish_all.call_count, 4)
        self.assertFalse(publish_all.call_args.kwargs["private"])

    def test_repo_add_requires_a_selected_project(self) -> None:
        reply = self.router.handle(
            7, f"/repo add {self._repo('x')}", "@tester"
        )
        self.assertIn("No project selected", reply.text)

    def test_tasks_can_be_listed_and_cancelled(self) -> None:
        backend = self._repo("backend")
        self.router.handle(7, f"/adopt {backend}", "@tester")
        project = self.ledger.list_projects()[0]
        layout = ProjectLayout.detect(project["workspace"])
        task = create_task(
            layout,
            "Add a page",
            ["Add /page"],
            ["The page exists"],
            repo_id="main",
        )
        listing = self.router.handle(7, "/tasks", "@tester")
        self.assertIn(task["id"], listing.text)
        self.assertIn("queued", listing.text)
        cancelled = self.router.handle(
            7, f"/task cancel {task['id']}", "@tester"
        )
        self.assertIn("Cancelled", cancelled.text)

    def test_adoption_states_why_no_remote_was_created(self) -> None:
        backend = self._repo("offline")
        service = github_support.FakeGithubService(
            user_error=GithubAPIError(
                401, "GitHub API 401: Bad credentials"
            ),
        )
        with patch(
            "forgel.adopt.GithubAuth",
            github_support.ConfiguredAuth,
        ), patch(
            "forgel.adopt.GithubAPI",
            return_value=service,
        ), patch.dict(
            os.environ, {"FORGEL_GITHUB_ORG": ""}, clear=False
        ):
            reply = self.router.handle(
                7, f"/adopt {backend}", "@tester"
            )
        self.assertIn("Adopted", reply.text)
        self.assertIn("no remote repository was created", reply.text)
        self.assertIn("Bad credentials", reply.text)

    def test_github_status_reports_the_project_repositories(self) -> None:
        backend = self._repo("backend")
        self.router.handle(7, f"/adopt {backend}", "@tester")
        status = self.router.handle(7, "/github", "@tester")
        self.assertIn("merge policy: auto", status.text)
        self.assertIn("main: local", status.text)
        usage = self.router.handle(7, "/github nope", "@tester")
        self.assertIn("Usage:", usage.text)


if __name__ == "__main__":
    unittest.main()
