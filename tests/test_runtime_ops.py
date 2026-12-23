from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from forgel import specs, tasks
from forgel.agent import append_history
from forgel.artifacts import write_text
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.projects import create_project
from forgel.program_manifest import set_entries
from forgel.release_train import (
    load_release,
    release_tasks,
    save_release,
)
from forgel.runtime_ops import OPERATIONS, run_operation
from forgel.tasks import create_task, get_task, listed_tasks, update_task

REPO_ROOT = Path(__file__).resolve().parents[1]


RESTART_SPEC = {
    "problem": "The work is missing.",
    "outcome": "The work is done.",
    "scope": ["the work"],
    "non_goals": [],
    "requirements": ["The work is done."],
    "acceptance": ["The work works."],
    "constraints": [],
    "assumptions": [],
    "risks": [],
    "goals": ["The work exists."],
    "user_decisions": [],
    "user_stories": [],
    "open_questions": [],
    "related_documents": [],
    "revision_history": [],
    "checks": [
        {
            "criterion": "The work is correct",
            "verification": "review",
            "command": [],
        }
    ],
    "test_command": [],
    "external_dependencies": [],
}


class RuntimeOpsTest(unittest.TestCase):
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
            self.settings, self.ledger, "runtime-ops", "A brief."
        )
        self.project = self.ledger.get_project(project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])

    def _task(self, status: str = "running") -> dict:
        task = create_task(
            self.layout, "Do work", ["A"], ["B"], repo_id="main"
        )
        update_task(self.layout, task["id"], status=status)
        return task

    def _release(self, status: str = "running") -> str:
        release_id = "20260101000000_release"
        save_release(
            self.layout,
            {
                "id": release_id,
                "title": "A release",
                "status": status,
                "repos": {},
                "tasks": [],
            },
        )
        return release_id

    def test_task_pause_resumes_on_retry(self) -> None:
        task = self._task(status="failed")
        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_pause",
            {"task_id": task["id"], "reason": "blocked by another defect"},
            ScriptedModelClient([]),
            log=lambda _m: None,
        )
        self.assertIn("paused", text)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "paused")
        retried = tasks.retry_task(self.layout, task["id"])
        self.assertEqual(retried["status"], "pending")

    def test_finalize_commits_the_files_and_resumes_at_qa(self) -> None:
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
        subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        for key, value in (
            ("user.name", "t"),
            ("user.email", "t@example.com"),
        ):
            subprocess.run(
                ["git", "config", key, value], cwd=repo, check=True
            )
        task = self._task(status="failed")
        update_task(
            self.layout,
            task["id"],
            result={
                "files_changed": ["README.md"],
                "qa": {"status": "fail"},
                "failure": {"kind": "check", "message": "uncommitted"},
            },
        )
        (repo / "README.md").write_text("fixed\n", encoding="utf-8")
        decision = json.dumps(
            {
                "commit": ["README.md"],
                "revert": [],
                "ignore": [],
                "escalate": [],
            }
        )
        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_finalize",
            {"task_id": task["id"]},
            ScriptedModelClient([decision]),
            log=lambda _m: None,
        )
        self.assertIn("continues at qa", text)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertEqual(
            stored["result"]["resume_stage"], "qa"
        )
        self.assertEqual(
            stored["result"]["files_changed"], ["README.md"]
        )
        self.assertEqual(
            subprocess.run(
                ["git", "-C", str(repo), "status", "--porcelain",
                 "--", "README.md"],
                capture_output=True,
                text=True,
            ).stdout.strip(),
            "",
        )

    def test_handover_creates_a_task_and_pauses_the_source(self) -> None:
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
        task = self._task(status="failed")
        spec = json.dumps(
            {
                "problem": "The installer check is flaky.",
                "outcome": "The installer check is stable.",
                "scope": ["the installer check"],
                "non_goals": [],
                "requirements": ["Make the installer check stable"],
                "acceptance": ["The installer check passes repeatedly"],
                "constraints": [],
                "assumptions": [],
                "risks": [],
                "goals": ["The installer check is stable"],
                "user_decisions": [],
                "user_stories": [],
                "open_questions": [],
                "related_documents": [],
                "revision_history": [],
                "external_dependencies": [],
            }
        )
        client = ScriptedModelClient([spec])
        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_handover",
            {
                "task_id": task["id"],
                "title": "Stabilize the installer check",
                "request": "Make the installer check stable.",
                "pause": True,
            },
            client,
            log=lambda _m: None,
        )
        self.assertIn("queued", text)
        source = get_task(self.layout, task["id"])
        assert source is not None
        self.assertEqual(source["status"], "paused")
        created = [
            item
            for item in listed_tasks(self.layout)
            if item.get("title") == "Stabilize the installer check"
        ]
        self.assertEqual(len(created), 1)
        self.assertEqual(created[0]["status"], "pending")
        self.assertTrue(
            self.layout.artifact(created[0]["spec"]).is_file()
        )

    def test_handover_from_a_failed_source_pauses_it_without_asking(
        self,
    ) -> None:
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
        task = self._task(status="failed")
        spec = json.dumps(
            {
                "problem": "The installer check is flaky.",
                "outcome": "The installer check is stable.",
                "scope": ["the installer check"],
                "non_goals": [],
                "requirements": ["Make the installer check stable"],
                "acceptance": ["The installer check passes repeatedly"],
                "constraints": [],
                "assumptions": [],
                "risks": [],
                "goals": ["The installer check is stable"],
                "user_decisions": [],
                "user_stories": [],
                "open_questions": [],
                "related_documents": [],
                "revision_history": [],
                "external_dependencies": [],
            }
        )
        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_handover",
            {
                "task_id": task["id"],
                "title": "Stabilize the installer check",
                "request": "Make the installer check stable.",
            },
            ScriptedModelClient([spec]),
            log=lambda _m: None,
        )
        # A failed source is held by the handover itself, so the failure
        # handler does not ask the controller again and no duplicate task
        # is created.
        self.assertIn("is paused until it lands", text)
        source = get_task(self.layout, task["id"])
        assert source is not None
        self.assertEqual(source["status"], "paused")
        created = [
            item
            for item in listed_tasks(self.layout)
            if item.get("title") == "Stabilize the installer check"
        ]
        self.assertEqual(len(created), 1)
        self.assertEqual(created[0]["status"], "pending")

    def test_handover_carries_uncommitted_files_to_the_new_task(self) -> None:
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
        subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        (repo / "notes.txt").write_text("notes\n", encoding="utf-8")
        task = self._task(status="failed")
        spec = json.dumps(
            {
                "problem": "The notes are useful.",
                "outcome": "The notes live in the repository.",
                "scope": ["the notes"],
                "non_goals": [],
                "requirements": ["Keep the notes"],
                "acceptance": ["The notes are present"],
                "constraints": [],
                "assumptions": [],
                "risks": [],
                "goals": ["The notes are present"],
                "user_decisions": [],
                "user_stories": [],
                "open_questions": [],
                "related_documents": [],
                "revision_history": [],
                "external_dependencies": [],
            }
        )
        run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_handover",
            {
                "task_id": task["id"],
                "title": "Keep the notes",
                "request": "Keep the notes in the repository.",
                "paths": ["notes.txt"],
            },
            ScriptedModelClient([spec]),
            log=lambda _m: None,
        )
        created = [
            item
            for item in listed_tasks(self.layout)
            if item.get("title") == "Keep the notes"
        ]
        self.assertEqual(len(created), 1)
        self.assertEqual(
            created[0]["carry_over"]["files"], ["notes.txt"]
        )

    def test_handover_clears_the_source_escalation(self) -> None:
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
        subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        (repo / "notes.txt").write_text("notes\n", encoding="utf-8")
        task = self._task(status="review")
        update_task(
            self.layout,
            task["id"],
            result={
                "escalated": [
                    {"path": "notes.txt", "reason": "separate work"}
                ]
            },
        )
        spec = json.dumps(
            {
                "problem": "The notes are useful.",
                "outcome": "The notes live in the repository.",
                "scope": ["the notes"],
                "non_goals": [],
                "requirements": ["Keep the notes"],
                "acceptance": ["The notes are present"],
                "constraints": [],
                "assumptions": [],
                "risks": [],
                "goals": ["The notes are present"],
                "user_decisions": [],
                "user_stories": [],
                "open_questions": [],
                "related_documents": [],
                "revision_history": [],
                "external_dependencies": [],
            }
        )
        run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_handover",
            {
                "task_id": task["id"],
                "title": "Keep the notes",
                "request": "Keep the notes in the repository.",
                "paths": ["notes.txt"],
            },
            ScriptedModelClient([spec]),
            log=lambda _m: None,
        )
        source = get_task(self.layout, task["id"])
        assert source is not None
        self.assertEqual(source["result"]["escalated"], [])
        self.assertEqual(source["status"], "pending")
        self.assertEqual(source["result"]["resume_stage"], "review")

    def test_release_replan_supersedes_and_carries_over(self) -> None:
        task = self._task(status="running")
        update_task(
            self.layout,
            str(task["id"]),
            result={"files_changed": ["src/a.py"]},
        )
        release_id = self._release(status="running")
        update_task(
            self.layout, str(task["id"]), release_id=release_id
        )
        release = load_release(self.layout, release_id)
        assert release is not None
        release["tasks"] = [str(task["id"])]
        release["request"] = "Build the feature"
        release["release_class"] = "minor"
        save_release(self.layout, release)
        new_task = create_task(
            self.layout, "New work", ["N"], ["N"], repo_id="main"
        )
        plan = SimpleNamespace(
            plan_id="plan-2",
            tasks=[
                {
                    "task_id": str(new_task["id"]),
                    "repo_id": "main",
                }
            ],
        )
        with patch(
            "forgel.planner.plan_project", return_value=plan
        ) as plan_project:
            text = run_operation(
                self.settings,
                self.ledger,
                self.project,
                "release_replan",
                {"release_id": release_id},
                ScriptedModelClient([]),
                log=lambda _m: None,
            )
        self.assertIn("replanned", text)
        plan_project.assert_called_once()
        old = get_task(self.layout, str(task["id"]))
        assert old is not None
        self.assertEqual(old["status"], "cancelled")
        self.assertEqual(
            old["result"]["superseded_by"], "release_replan"
        )
        stored = get_task(self.layout, str(new_task["id"]))
        assert stored is not None
        self.assertEqual(
            stored["carry_over"]["from_tasks"], [str(task["id"])]
        )
        self.assertIn("src/a.py", stored["carry_over"]["files"])
        refreshed = load_release(self.layout, release_id)
        assert refreshed is not None
        self.assertEqual(
            refreshed["tasks"], [str(new_task["id"])]
        )
        self.assertEqual(refreshed["status"], "planned")
        self.assertEqual(refreshed["plan_id"], "plan-2")

    def test_release_stop_records_the_task_it_stopped_at(self) -> None:
        release_id = self._release(status="running")
        running = self._task(status="running")
        update_task(
            self.layout, running["id"], release_id=release_id
        )

        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "release_stop",
            {"release_id": release_id},
            log=lambda _m: None,
        )

        self.assertIn("stopped", text)
        self.assertIn(str(running["id"]), text)
        stored = load_release(self.layout, release_id)
        assert stored is not None
        self.assertEqual(stored["status"], "stopped")
        self.assertEqual(stored["stopped_at_task"], running["id"])
        self.assertTrue(stored["stopped_at"])
        self.assertEqual(
            get_task(self.layout, str(running["id"]))["status"], "running"
        )

    def test_a_stopped_release_resumes_only_on_an_instruction(self) -> None:
        release_id = self._release(status="running")
        run_operation(
            self.settings,
            self.ledger,
            self.project,
            "release_stop",
            {"release_id": release_id},
            log=lambda _m: None,
        )

        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "release_resume",
            {"release_id": release_id},
            log=lambda _m: None,
        )

        self.assertIn("running again", text)
        stored = load_release(self.layout, release_id)
        assert stored is not None
        self.assertEqual(stored["status"], "running")

    def test_a_published_release_cannot_be_stopped(self) -> None:
        release_id = self._release(status="released")
        with self.assertRaises(ValueError):
            run_operation(
                self.settings,
                self.ledger,
                self.project,
                "release_stop",
                {"release_id": release_id},
                log=lambda _m: None,
            )

    def test_release_replan_keeps_a_completed_task_completed(self) -> None:
        release_id = self._release(status="running")
        completed = create_task(
            self.layout,
            "Completed work",
            ["A"],
            ["B"],
            repo_id="main",
            release_id=release_id,
        )
        update_task(
            self.layout,
            completed["id"],
            status="done",
            result={"summary": "done work"},
        )
        open_task = create_task(
            self.layout,
            "Open work",
            ["A"],
            ["B"],
            repo_id="main",
            release_id=release_id,
        )
        update_task(self.layout, open_task["id"], status="pending")
        release = load_release(self.layout, release_id)
        assert release is not None
        release["tasks"] = [completed["id"], open_task["id"]]
        release["request"] = "Build the feature"
        save_release(self.layout, release)
        new_task = create_task(
            self.layout,
            "New work",
            ["N"],
            ["N"],
            repo_id="main",
            release_id=release_id,
        )
        plan = SimpleNamespace(
            plan_id="plan-2",
            tasks=[
                {
                    "id": str(new_task["id"]),
                    "title": "New work",
                    "repo_id": "main",
                }
            ],
        )
        with patch(
            "forgel.planner.plan_project", return_value=plan
        ):
            text = run_operation(
                self.settings,
                self.ledger,
                self.project,
                "release_replan",
                {
                    "release_id": release_id,
                    "changes": "Add the export requirement.",
                },
                ScriptedModelClient([]),
                log=lambda _m: None,
            )

        kept = get_task(self.layout, str(completed["id"]))
        assert kept is not None
        self.assertEqual(kept["status"], "done")
        self.assertEqual(kept["result"]["summary"], "done work")
        replaced = get_task(self.layout, str(open_task["id"]))
        assert replaced is not None
        self.assertEqual(replaced["status"], "cancelled")
        self.assertEqual(
            replaced["result"]["superseded_by"], "release_replan"
        )
        refreshed = load_release(self.layout, release_id)
        assert refreshed is not None
        self.assertEqual(refreshed["carried_tasks"], [completed["id"]])
        self.assertIn(completed["id"], refreshed["tasks"])
        self.assertIn(str(new_task["id"]), refreshed["tasks"])
        self.assertIn("Add the export requirement.", text)
        self.assertIn(str(new_task["id"]), text)

    def test_a_replan_that_cannot_run_changes_no_task(self) -> None:
        release_id = self._release(status="running")
        task = create_task(
            self.layout,
            "Open work",
            ["A"],
            ["B"],
            repo_id="main",
            release_id=release_id,
        )
        update_task(self.layout, task["id"], status="running")
        release = load_release(self.layout, release_id)
        assert release is not None
        release["tasks"] = [task["id"]]
        release["request"] = "Build the feature"
        save_release(self.layout, release)
        with patch(
            "forgel.planner.plan_project",
            side_effect=RuntimeError("no plan"),
        ):
            with self.assertRaises(RuntimeError):
                run_operation(
                    self.settings,
                    self.ledger,
                    self.project,
                    "release_replan",
                    {"release_id": release_id, "changes": "Add export."},
                    ScriptedModelClient([]),
                    log=lambda _m: None,
                )
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        self.assertNotIn("superseded_by", stored["result"])
        unchanged = load_release(self.layout, release_id)
        assert unchanged is not None
        self.assertEqual(unchanged["status"], "running")

    def test_the_refreshed_request_is_linked_to_the_new_plan(self) -> None:
        task = self._task(status="running")
        release_id = self._release(status="running")
        update_task(
            self.layout, str(task["id"]), release_id=release_id
        )
        release = load_release(self.layout, release_id)
        assert release is not None
        release["tasks"] = [str(task["id"])]
        release["request"] = "Build the feature"
        release["release_class"] = "minor"
        save_release(self.layout, release)
        append_history(
            self.layout, "user", "Change the feature", "@tester"
        )
        new_task = create_task(
            self.layout, "New work", ["N"], ["N"], repo_id="main"
        )
        plan = SimpleNamespace(
            plan_id="plan-2",
            tasks=[
                {
                    "task_id": str(new_task["id"]),
                    "repo_id": "main",
                }
            ],
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "title": "Refreshed request",
                        "summary": "The refreshed request.",
                        "requirements": ["Do it"],
                        "acceptance": ["It works"],
                    }
                )
            ]
        )
        with patch(
            "forgel.planner.plan_project", return_value=plan
        ):
            run_operation(
                self.settings,
                self.ledger,
                self.project,
                "release_replan",
                {"release_id": release_id},
                client,
                log=lambda _m: None,
            )
        requests = sorted(
            self.layout.artifact("docs/program/requests").glob("*.md")
        )
        self.assertEqual(len(requests), 1)
        text = requests[0].read_text(encoding="utf-8")
        self.assertIn("| Status | Planned |", text)
        self.assertIn("`plan-2`", text)

    def test_a_blocked_replan_runs_the_planned_tasks(
        self,
    ) -> None:
        release_id = self._release(status="running")
        release = load_release(self.layout, release_id)
        assert release is not None
        release["request"] = "Build the feature"
        release["release_class"] = "minor"
        release["created_at"] = "2026-11-30T19:58:13+00:00"
        save_release(self.layout, release)
        planned = {
            **release,
            "created_at": "2026-12-01T10:00:00+00:00",
            "status": "planned",
            "plan_id": "plan-9",
            "repos": {
                "main": {
                    "base_sha": "abc123",
                    "base_version": "0.1.0",
                }
            },
        }

        def blocked_plan(*_args, **_kwargs):
            save_release(self.layout, planned)
            return SimpleNamespace(
                blocked=True,
                plan_id="plan-9",
                tasks=[],
                questions=["Which behaviour should this copy?"],
                blockers=["needs the owner"],
            )

        with patch(
            "forgel.planner.plan_project", side_effect=blocked_plan
        ):
            text = run_operation(
                self.settings,
                self.ledger,
                self.project,
                "release_replan",
                {"release_id": release_id},
                ScriptedModelClient([]),
                log=lambda _m: None,
            )
        self.assertIn("replanned", text)
        refreshed = load_release(self.layout, release_id)
        assert refreshed is not None
        self.assertNotEqual(refreshed["status"], "blocked")
        self.assertEqual(refreshed["plan_notes"], "needs the owner")
        self.assertEqual(refreshed["plan_id"], "plan-9")
        self.assertEqual(
            refreshed["created_at"], "2026-12-01T10:00:00+00:00"
        )
        self.assertEqual(
            refreshed["repos"]["main"]["base_sha"], "abc123"
        )

    def test_an_unknown_operation_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            run_operation(
                self.settings, self.ledger, self.project, "secret"
            )

    def test_the_template_pipeline_is_not_a_chat_operation(self) -> None:
        self.assertNotIn("orchestrate", OPERATIONS)
        with self.assertRaises(ValueError):
            run_operation(
                self.settings, self.ledger, self.project, "orchestrate"
            )

    def test_drive_advances_the_runtime(self) -> None:
        with patch(
            "forgel.runtime_ops.run_once", return_value=["p1"]
        ) as run_once:
            text = run_operation(
                self.settings, self.ledger, self.project, "drive"
            )
        run_once.assert_called_once()
        self.assertIn("p1", text)

    def test_task_process_runs_the_post_agent_pipeline(self) -> None:
        task = self._task()
        with patch(
            "forgel.runtime_ops.process_task_result"
        ) as process:
            text = run_operation(
                self.settings,
                self.ledger,
                self.project,
                "task_process",
                {"task_id": task["id"]},
            )
        process.assert_called_once()
        self.assertIn(task["id"], text)

    def test_task_qa_reports_the_verdict(self) -> None:
        task = self._task()
        with patch(
            "forgel.runtime_ops.run_task_qa",
            return_value=SimpleNamespace(status="pass"),
        ):
            text = run_operation(
                self.settings,
                self.ledger,
                self.project,
                "task_qa",
                {"task_id": task["id"]},
            )
        self.assertIn("QA pass", text)

    def test_release_audit_reports_the_verdict(self) -> None:
        release_id = self._release()
        with patch(
            "forgel.runtime_ops.audit_release", return_value=True
        ):
            text = run_operation(
                self.settings,
                self.ledger,
                self.project,
                "release_audit",
                {"release_id": release_id},
                client=object(),
            )
        self.assertIn("audit passed", text)

    def test_release_finalize_publishes(self) -> None:
        release_id = self._release("ready")
        with patch(
            "forgel.runtime_ops.finalize_release",
            return_value={"id": release_id, "status": "released"},
        ):
            text = run_operation(
                self.settings,
                self.ledger,
                self.project,
                "release_finalize",
                {"release_id": release_id},
            )
        self.assertIn("released", text)


    def test_task_retry_accepts_any_status(self) -> None:
        task = self._task(status="running")
        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_retry",
            {"task_id": task["id"]},
        )
        self.assertIn("queued", text)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "pending")

    def test_task_rework_returns_the_task_with_feedback_and_keeps_the_spec(
        self,
    ) -> None:
        task = self._task(status="done")
        spec_before = str(task.get("spec") or "")
        requirements_before = list(task.get("requirements") or [])
        feedback = [
            "The parser drops the last line",
            "Evidence: parser.py line 42",
        ]
        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_rework",
            {"task_id": task["id"], "feedback": feedback},
        )
        self.assertIn("back to implementation", text)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertEqual(stored["result"].get("feedback"), feedback)
        self.assertEqual(stored["result"].get("rework_count"), 1)
        self.assertEqual(str(stored.get("spec") or ""), spec_before)
        self.assertEqual(
            list(stored.get("requirements") or []), requirements_before
        )

    def test_task_rework_requires_a_finding(self) -> None:
        task = self._task(status="done")
        with self.assertRaises(ValueError):
            run_operation(
                self.settings,
                self.ledger,
                self.project,
                "task_rework",
                {"task_id": task["id"], "feedback": []},
            )

    def test_task_restart_rewrites_the_spec_and_starts_over(self) -> None:
        task = self._task(status="done")
        client = ScriptedModelClient([json.dumps(RESTART_SPEC)])
        with patch("forgel.runtime_ops._run_task") as run_task:
            text = run_operation(
                self.settings,
                self.ledger,
                self.project,
                "task_restart",
                {"task_id": task["id"]},
                client=client,
            )
        self.assertIn("restarted", text)
        run_task.assert_called_once()
        started = run_task.call_args.args[4]
        self.assertEqual(started["id"], task["id"])
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertEqual(
            stored["requirements"], RESTART_SPEC["requirements"]
        )
        self.assertEqual(
            stored["result"].get("manual_restarts"), 1
        )
        spec_path = self.layout.artifact(
            f"docs/program/specs/{task['id']}.md"
        )
        self.assertTrue(spec_path.exists())
        prompt = client.requests[0][-1].content
        self.assertIn("The current specification is", prompt)
        self.assertIn("You are the requirements writer.", prompt)
        self.assertIn("Control handoffs:", prompt)
        stages = [
            event["stage"]
            for event in self.ledger.events(self.project["id"])
        ]
        self.assertIn("task_restart", stages)

    def test_task_restart_passes_requested_changes_to_the_writer(self) -> None:
        task = self._task(status="done")
        client = ScriptedModelClient([json.dumps(RESTART_SPEC)])
        changes = "The documentation test must be removed."
        with patch("forgel.runtime_ops._run_task"):
            run_operation(
                self.settings,
                self.ledger,
                self.project,
                "task_restart",
                {"task_id": task["id"], "changes": changes},
                client=client,
            )
        prompt = client.requests[0][-1].content
        self.assertIn("The owner requires these changes", prompt)
        self.assertIn(changes, prompt)
        self.assertIn("Apply only these changes", prompt)
        self.assertIn("exactly as it is", prompt)

    def test_task_restart_uses_the_explicit_task(self) -> None:
        first = self._task(status="done")
        second = self._task(status="done")
        update_task(
            self.layout,
            second["id"],
            started_at="2026-12-01T00:00:00+00:00",
        )
        client = ScriptedModelClient([json.dumps(RESTART_SPEC)])
        with patch("forgel.runtime_ops._run_task") as run_task:
            run_operation(
                self.settings,
                self.ledger,
                self.project,
                "task_restart",
                {"task_id": first["id"]},
                client=client,
            )
        started = run_task.call_args.args[4]
        self.assertEqual(started["id"], first["id"])

    def test_task_respec_rewrites_requirements_without_starting(self) -> None:
        task = self._task(status="done")
        update_task(
            self.layout,
            task["id"],
            result={"summary": "old result"},
        )
        client = ScriptedModelClient([json.dumps(RESTART_SPEC)])
        changes = "Add the deletion requirement."
        with patch("forgel.runtime_ops._run_task") as run_task:
            text = run_operation(
                self.settings,
                self.ledger,
                self.project,
                "task_respec",
                {"task_id": task["id"], "changes": changes},
                client=client,
            )
        run_task.assert_not_called()
        self.assertIn("requirements replaced", text)
        self.assertIn("queued", text)
        self.assertIn(RESTART_SPEC["requirements"][0], text)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertEqual(stored["result"]["summary"], "old result")
        self.assertEqual(
            stored["requirements"], RESTART_SPEC["requirements"]
        )
        self.assertNotIn("A", stored["requirements"])
        prompt = client.requests[0][-1].content
        self.assertIn("The current specification is", prompt)
        self.assertIn("replaces the task's functional requirements", prompt)
        self.assertIn(changes, prompt)
        stages = [
            event["stage"]
            for event in self.ledger.events(self.project["id"])
        ]
        self.assertIn("task_respec", stages)

    def test_task_respec_passes_a_long_issue_whole(self) -> None:
        task = self._task(status="done")
        client = ScriptedModelClient([json.dumps(RESTART_SPEC)])
        changes = (
            "RESPEC-ISSUE-" + "R" * 12_000 + "-RESPEC-TAIL-MARKER"
        )
        with patch("forgel.runtime_ops._run_task"):
            run_operation(
                self.settings,
                self.ledger,
                self.project,
                "task_respec",
                {"task_id": task["id"], "changes": changes},
                client=client,
            )
        prompt = client.requests[0][-1].content
        self.assertIn(changes, prompt)
        self.assertIn("RESPEC-TAIL-MARKER", prompt)

    def test_task_respec_resolves_a_task_by_title_or_description(self) -> None:
        task = create_task(
            self.layout,
            "Add the combined engine and client install mode",
            ["A"],
            ["B"],
            repo_id="main",
            summary="A combined installer for the engine and the client.",
        )
        update_task(self.layout, task["id"], status="done")
        client = ScriptedModelClient([json.dumps(RESTART_SPEC)])
        run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_respec",
            {
                "task_id": "combined installer",
                "changes": "Add the deletion requirement.",
            },
            client=client,
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(
            stored["requirements"], RESTART_SPEC["requirements"]
        )

    def test_task_respec_of_a_running_task_continues_it_and_changes_only_it(
        self,
    ) -> None:
        from forgel import product

        release_id = self._release(status="running")
        product.save(
            self.layout,
            {
                "goal": "A product.",
                "stacks": [],
                "repositories": [],
                "decisions": [],
                "roadmap": {
                    "milestones": [
                        {
                            "title": "Later release",
                            "status": product.RECORDED_RELEASE,
                            "functionality": "later work",
                        }
                    ]
                },
            },
        )
        target = create_task(
            self.layout,
            "Target task",
            ["Old requirement"],
            ["Old acceptance"],
            repo_id="main",
            order=1,
            release_id=release_id,
            task_id="20260101000010_target",
        )
        update_task(
            self.layout,
            target["id"],
            status="running",
            started_at="2026-12-01T00:00:00+00:00",
            result={"summary": "partial work kept"},
        )
        other = create_task(
            self.layout,
            "Other task",
            ["Other requirement"],
            ["Other acceptance"],
            repo_id="main",
            order=2,
            release_id=release_id,
            task_id="20260101000011_other",
        )
        before_other = get_task(self.layout, other["id"])
        before_release = load_release(self.layout, release_id)
        before_product = product.load(self.layout)
        before_ids = [item["id"] for item in listed_tasks(self.layout)]

        client = ScriptedModelClient([json.dumps(RESTART_SPEC)])
        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_respec",
            {
                "task_id": target["id"],
                "changes": "The new requirement.",
            },
            client=client,
        )

        self.assertIn("requirements replaced", text)
        self.assertIn("continues from the step it reached", text)
        self.assertIn(RESTART_SPEC["requirements"][0], text)
        stored = get_task(self.layout, target["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        self.assertEqual(
            stored["started_at"], "2026-12-01T00:00:00+00:00"
        )
        self.assertEqual(stored["result"]["summary"], "partial work kept")
        self.assertEqual(
            stored["requirements"], RESTART_SPEC["requirements"]
        )
        self.assertEqual(stored["acceptance"], RESTART_SPEC["acceptance"])
        self.assertNotIn("Old requirement", stored["requirements"])
        self.assertEqual(
            [item["status"] for item in stored["state_history"]].count(
                "running"
            ),
            1,
        )
        self.assertEqual(
            [item["id"] for item in listed_tasks(self.layout)], before_ids
        )
        self.assertEqual(get_task(self.layout, other["id"]), before_other)
        self.assertEqual(load_release(self.layout, release_id), before_release)
        self.assertEqual(product.load(self.layout), before_product)

    def test_task_respec_of_a_queued_task_keeps_it_queued_in_order(
        self,
    ) -> None:
        release_id = self._release(status="running")
        running = create_task(
            self.layout,
            "Running task",
            ["Running requirement"],
            ["Running acceptance"],
            repo_id="main",
            order=1,
            release_id=release_id,
            task_id="20260101000012_running",
        )
        update_task(
            self.layout,
            running["id"],
            status="running",
            started_at="2026-12-01T00:00:00+00:00",
        )
        queued = create_task(
            self.layout,
            "Queued task",
            ["Old requirement"],
            ["Old acceptance"],
            repo_id="main",
            order=2,
            release_id=release_id,
            task_id="20260101000013_queued",
        )
        later = create_task(
            self.layout,
            "Later queued task",
            ["Later requirement"],
            ["Later acceptance"],
            repo_id="main",
            order=3,
            release_id=release_id,
            task_id="20260101000014_later",
        )
        before_running = get_task(self.layout, running["id"])
        before_later = get_task(self.layout, later["id"])
        before_next = tasks.next_pending_task(
            self.layout, release_id=release_id
        )
        assert before_next is not None
        self.assertEqual(before_next["id"], queued["id"])

        client = ScriptedModelClient([json.dumps(RESTART_SPEC)])
        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_respec",
            {
                "task_id": queued["id"],
                "changes": "The new requirement.",
            },
            client=client,
        )

        self.assertIn("requirements replaced", text)
        self.assertIn("stays queued", text)
        stored = get_task(self.layout, queued["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertEqual(stored["order"], 2)
        self.assertEqual(stored["started_at"], "")
        self.assertEqual(
            stored["requirements"], RESTART_SPEC["requirements"]
        )
        self.assertEqual(stored["acceptance"], RESTART_SPEC["acceptance"])
        self.assertEqual(get_task(self.layout, running["id"]), before_running)
        self.assertEqual(get_task(self.layout, later["id"]), before_later)
        after_next = tasks.next_pending_task(
            self.layout, release_id=release_id
        )
        assert after_next is not None
        self.assertEqual(after_next["id"], queued["id"])
        self.assertEqual(
            tasks.schedule_key(after_next),
            tasks.schedule_key(before_next),
        )

    def test_an_unmatched_task_reference_changes_nothing(self) -> None:
        task = self._task(status="pending")
        before = get_task(self.layout, task["id"])
        with self.assertRaisesRegex(ValueError, "matches no task"):
            run_operation(
                self.settings,
                self.ledger,
                self.project,
                "task_respec",
                {
                    "task_id": "no such task",
                    "changes": "Add the change.",
                },
                client=ScriptedModelClient([]),
            )
        self.assertEqual(get_task(self.layout, task["id"]), before)
        self.assertEqual(
            [item["id"] for item in listed_tasks(self.layout)],
            [task["id"]],
        )

    def test_task_reference_rejects_ambiguous_matches(self) -> None:
        create_task(
            self.layout, "Build the client", ["A"], ["B"]
        )
        create_task(
            self.layout, "Build the engine", ["A"], ["B"]
        )
        before = [
            get_task(self.layout, item["id"])
            for item in listed_tasks(self.layout)
        ]
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            run_operation(
                self.settings,
                self.ledger,
                self.project,
                "task_respec",
                {"task_id": "build", "changes": "Add the change."},
                client=ScriptedModelClient([]),
            )
        self.assertEqual(
            [
                get_task(self.layout, item["id"])
                for item in listed_tasks(self.layout)
            ],
            before,
        )


    def test_task_cancel_stops_work_and_marks_the_document(self) -> None:
        task = self._task(status="running")
        update_task(
            self.layout,
            task["id"],
            result={"git": {"base": "a" * 40, "head": "b" * 40}},
        )
        spec = self.layout.artifact(specs.spec_path(task["id"]))
        write_text(spec, "# Task\n\nDo the work.\n")

        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_cancel",
            {"task_id": task["id"]},
        )

        self.assertIn("cancelled", text)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "cancelled")
        self.assertEqual(
            stored["result"].get("git", {}).get("head"), "b" * 40
        )
        document = spec.read_text(encoding="utf-8")
        self.assertTrue(document.startswith(specs.CANCEL_MARKER))
        self.assertIn("not accept", document)
        self.assertIn("Do the work.", document)
        self.assertEqual(listed_tasks(self.layout), [])

    def test_a_cancelled_task_stays_in_the_release_as_cancelled(self) -> None:
        release_id = self._release()
        task = create_task(
            self.layout,
            "Do work",
            ["A"],
            ["B"],
            repo_id="main",
            release_id=release_id,
        )

        run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_cancel",
            {"task_id": task["id"]},
        )

        stored = load_release(self.layout, release_id)
        assert stored is not None
        self.assertIn(task["id"], stored["tasks"])
        items = release_tasks(self.layout, release_id)
        self.assertEqual(
            [item["status"] for item in items], ["cancelled"]
        )
        plan = self.layout.artifact(
            f"docs/program/releases/{release_id}/plan.md"
        ).read_text(encoding="utf-8")
        self.assertIn("cancelled", plan)

    def test_cancelling_the_last_task_cancels_its_release(self) -> None:
        release_id = self._release()
        task = create_task(
            self.layout,
            "Do work",
            ["A"],
            ["B"],
            repo_id="main",
            release_id=release_id,
        )

        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_cancel",
            {"task_id": task["id"]},
        )

        stored = load_release(self.layout, release_id)
        assert stored is not None
        self.assertEqual(stored["status"], "cancelled")
        self.assertIn(release_id, text)

    def test_cancelling_one_of_two_tasks_keeps_the_release(self) -> None:
        release_id = self._release()
        first = create_task(
            self.layout,
            "First",
            ["A"],
            ["B"],
            repo_id="main",
            release_id=release_id,
        )
        create_task(
            self.layout,
            "Second",
            ["A"],
            ["B"],
            repo_id="main",
            release_id=release_id,
        )

        run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_cancel",
            {"task_id": first["id"]},
        )

        stored = load_release(self.layout, release_id)
        assert stored is not None
        self.assertEqual(stored["status"], "running")

    def test_a_cancelled_task_is_not_accepted_for_work(self) -> None:
        task = self._task(status="running")
        spec = self.layout.artifact(specs.spec_path(task["id"]))
        write_text(spec, "# Task\n")

        run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_cancel",
            {"task_id": task["id"]},
        )

        for operation in ("task_retry", "task_restart", "task_process"):
            with self.assertRaises(ValueError):
                run_operation(
                    self.settings,
                    self.ledger,
                    self.project,
                    operation,
                    {"task_id": task["id"]},
                )

    def test_a_marked_document_blocks_work_even_without_the_status(
        self,
    ) -> None:
        task = self._task(status="pending")
        spec = self.layout.artifact(specs.spec_path(task["id"]))
        write_text(spec, specs.CANCEL_NOTE + "\n# Task\n")

        self.assertTrue(specs.cancelled(self.layout, task))
        with self.assertRaises(ValueError):
            run_operation(
                self.settings,
                self.ledger,
                self.project,
                "task_process",
                {"task_id": task["id"]},
            )

    def test_an_implicit_operation_targets_the_running_task(self) -> None:
        running = self._task(status="running")
        newer = create_task(
            self.layout,
            "Newer work",
            ["A"],
            ["B"],
            repo_id="main",
            task_id="20260101000001_newer",
        )
        update_task(self.layout, newer["id"], status="review")

        run_operation(
            self.settings,
            self.ledger,
            self.project,
            "task_retry",
            {},
        )

        running_stored = get_task(self.layout, running["id"])
        newer_stored = get_task(self.layout, newer["id"])
        assert running_stored is not None
        assert newer_stored is not None
        self.assertEqual(running_stored["status"], "pending")
        self.assertEqual(newer_stored["status"], "review")

    def test_every_documented_operation_is_unique(self) -> None:
        self.assertEqual(len(OPERATIONS), len(set(OPERATIONS)))


if __name__ == "__main__":
    unittest.main()
