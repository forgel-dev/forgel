from __future__ import annotations

import http.client
import json
import subprocess
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

from unittest.mock import patch

from forgel import specs, tasks
from forgel.approvals import awaits_approval, record_approval
from forgel.artifacts import write_text
from forgel.config import Settings
from forgel.controller import decision_operations
from forgel.control import set_paused
from forgel.daemon import (
    _apply_controller_decision,
    _apply_progress_decision,
    _classify_crash,
    _feedback_from,
    _run_task,
    handle_failure,
    next_retry_wait,
    project_is_done,
    project_state,
    run_daemon,
    run_once,
)
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger, new_project_id
from forgel.model import ModelUnavailable, ScriptedModelClient
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.release_train import save_release
from forgel.tasks import create_task, get_task

REPO_ROOT = Path(__file__).resolve().parents[1]

SPEC = {
    "problem": "The work is missing.",
    "outcome": "The work exists.",
    "scope": ["the work"],
    "non_goals": [],
    "requirements": ["Do the work"],
    "acceptance": ["The work is present"],
    "constraints": [],
    "assumptions": [],
    "risks": [],
    "goals": ["The work is present"],
    "user_decisions": [],
    "user_stories": [],
    "open_questions": [],
    "affected_files": ["work.py"],
    "related_documents": [],
    "revision_history": ["1.0.0 — initial"],
    "checks": [
        {"criterion": "The work is present", "verification": "review"}
    ],
    "test_command": [],
    "external_dependencies": [],
}


class DaemonTest(unittest.TestCase):
    def _settings(self, tmp: str) -> Settings:
        return Settings(
            home=Path(tmp),
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
        )

    def _failed_task(self, tmp: str):
        base = self._settings(tmp)
        settings = Settings(
            home=base.home,
            registry_path=base.registry_path,
            templates_path=base.templates_path,
            jurisdiction_path=base.jurisdiction_path,
            qa_runtime="local",
        )
        ledger = Ledger(settings.db_path)
        self.addCleanup(ledger.close)
        project_id = create_project(
            settings, ledger, "Controller", "A brief.", mode="brownfield"
        )
        project = ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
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
        task = create_task(
            layout, "Do work", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            layout,
            task["id"],
            status="failed",
            result={
                "summary": "task QA failed",
                "qa": {"status": "fail"},
                "failure": {
                    "kind": "code",
                    "message": "the test failed",
                    "retryable": False,
                },
            },
        )
        return settings, ledger, project, layout, task

    def test_once_processes_a_pending_project(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)

            project_id = new_project_id("hello-web")
            workspace = settings.projects_dir / project_id
            ledger.create_project(
                project_id, "hello-web", "A minimal web app.", str(workspace)
            )

            cycles = run_daemon(
                settings, ledger, once=True, log=lambda message: None
            )

            self.assertEqual(cycles, 1)
            self.assertFalse(project_is_done(ledger, project_id))
            self.assertTrue(awaits_approval(ledger, project_id))

            record_approval(
                ledger, project_id, scope="staging", actor="test"
            )
            run_daemon(settings, ledger, once=True, log=lambda message: None)

            self.assertTrue(project_is_done(ledger, project_id))
            self.assertTrue(
                (workspace / "docs/program/iterations/1/close.md").exists()
            )

    def test_a_task_of_a_stopped_release_is_not_started(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings, ledger, project, layout, task = self._failed_task(tmp)
            tasks.update_task(
                layout,
                str(task["id"]),
                status="pending",
                release_id="r1",
            )
            save_release(
                layout,
                {
                    "id": "r1",
                    "title": "A release",
                    "status": "stopped",
                    "tasks": [str(task["id"])],
                    "repos": {},
                },
            )
            with patch("forgel.daemon.CodingAgent") as agent:
                started = _run_task(
                    settings,
                    ledger,
                    project,
                    layout,
                    get_task(layout, str(task["id"])) or task,
                    None,
                    lambda _message: None,
                )
            self.assertTrue(started)
            agent.assert_not_called()
            stored = get_task(layout, str(task["id"]))
            assert stored is not None
            self.assertEqual(stored["status"], "pending")

    def test_a_retried_task_resumes_at_the_stage_that_stopped(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings, ledger, project, layout, task = self._failed_task(tmp)
            tasks.retry_task(layout, task["id"])
            with patch(
                "forgel.daemon.process_task_result"
            ) as pipeline, patch(
                "forgel.daemon.CodingAgent"
            ) as agent:
                run_daemon(
                    settings,
                    ledger,
                    once=True,
                    log=lambda _m: None,
                    client=ScriptedModelClient([]),
                )
            pipeline.assert_called_once()
            self.assertFalse(pipeline.call_args.kwargs.get("skip_qa"))
            agent.assert_not_called()

    def test_a_review_stopped_task_resumes_at_review(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings, ledger, project, layout, task = self._failed_task(tmp)
            tasks.update_task(
                layout,
                task["id"],
                result={
                    "qa": {"status": "pass"},
                    "review": {"status": "error"},
                    "failure": {"kind": "external", "message": "no verdict"},
                },
            )
            tasks.retry_task(layout, task["id"])
            with patch(
                "forgel.daemon.process_task_result"
            ) as pipeline, patch(
                "forgel.daemon.CodingAgent"
            ) as agent:
                run_daemon(
                    settings,
                    ledger,
                    once=True,
                    log=lambda _m: None,
                    client=ScriptedModelClient([]),
                )
            pipeline.assert_called_once()
            self.assertTrue(pipeline.call_args.kwargs.get("skip_qa"))
            agent.assert_not_called()

    def test_an_infrastructure_failure_goes_to_the_controller(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings, ledger, project, layout, task = self._failed_task(tmp)
            data = dict(task.get("result") or {})
            data["failure"] = {
                "kind": "infrastructure",
                "message": "the command could not run",
                "retryable": None,
            }
            tasks.update_task(
                layout, str(task["id"]), status="failed", result=data
            )
            from forgel.controller import Decision

            decision = Decision(operation="stop", reason="not retryable")
            with patch(
                "forgel.controller.decide", return_value=decision
            ) as decide:
                handle_failure(
                    settings,
                    ledger,
                    project,
                    layout,
                    str(task["id"]),
                    ScriptedModelClient([]),
                    lambda _m: None,
                )
            decide.assert_called_once()
            stored = get_task(layout, str(task["id"]))
            assert stored is not None
            self.assertEqual(stored["status"], "blocked")

    def test_an_incomplete_read_is_an_infrastructure_failure(self) -> None:
        failure = _classify_crash(http.client.IncompleteRead(b""))
        self.assertEqual(failure["kind"], "infrastructure")

    def test_a_failed_task_is_retried_with_increasing_waits(self) -> None:
        from forgel.controller import Decision

        with tempfile.TemporaryDirectory() as tmp:
            settings, ledger, project, layout, task = self._failed_task(tmp)
            task_id = str(task["id"])
            decision = Decision(operation="retry", reason="transient")
            with patch("forgel.controller.decide", return_value=decision):
                handle_failure(
                    settings,
                    ledger,
                    project,
                    layout,
                    task_id,
                    ScriptedModelClient([]),
                    lambda _m: None,
                )

            stored = get_task(layout, task_id)
            assert stored is not None
            self.assertEqual(stored["status"], "pending")
            self.assertEqual(stored["result"]["attempts"], 1)
            first_at = datetime.fromisoformat(
                stored["result"]["retry_after"]
            )
            self.assertGreater(first_at, datetime.now(timezone.utc))
            self.assertTrue(
                project_state(ledger, project).startswith(
                    "task retry at "
                )
            )

            data = dict(stored["result"])
            data["failure"] = {
                "kind": "infrastructure",
                "message": "the connection dropped",
                "retryable": True,
            }
            tasks.update_task(
                layout, task_id, status="failed", result=data
            )
            with patch("forgel.controller.decide", return_value=decision):
                handle_failure(
                    settings,
                    ledger,
                    project,
                    layout,
                    task_id,
                    ScriptedModelClient([]),
                    lambda _m: None,
                )

            again = get_task(layout, task_id)
            assert again is not None
            self.assertEqual(again["status"], "pending")
            self.assertEqual(again["result"]["attempts"], 2)
            second_at = datetime.fromisoformat(
                again["result"]["retry_after"]
            )
            self.assertGreater(second_at, first_at)

    def test_qa_feedback_carries_the_command_workdir_and_output(
        self,
    ) -> None:
        feedback = "\n".join(
            _feedback_from(
                {
                    "qa": {
                        "failure_kind": "code",
                        "checks": [
                            {
                                "criterion": "The client tests pass",
                                "verdict": "fail",
                                "command": (
                                    "python -m unittest tests.test_cli"
                                ),
                                "exit_code": 1,
                                "repo": "code",
                                "workdir": "/project/repos/code",
                                "output": (
                                    "ModuleNotFoundError: No module "
                                    "named 'tests.test_cli'"
                                ),
                            }
                        ],
                    }
                }
            )
        )
        self.assertIn("python -m unittest tests.test_cli", feedback)
        self.assertIn("/project/repos/code", feedback)
        self.assertIn("ModuleNotFoundError", feedback)
        self.assertIn("repository: code", feedback)

    def test_a_spec_failure_rewrites_the_spec_without_a_coder_rework(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = self._settings(tmp)
            settings = Settings(
                home=base.home,
                registry_path=base.registry_path,
                templates_path=base.templates_path,
                jurisdiction_path=base.jurisdiction_path,
                qa_runtime="local",
            )
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings,
                ledger,
                "Spec rewrite",
                "A demo brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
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
            repo = layout.repo_path("main")
            repo.mkdir(parents=True, exist_ok=True)
            (repo / "README.md").write_text("demo\n", encoding="utf-8")
            task = create_task(
                layout, "Do work", ["A"], ["B"], repo_id="main"
            )
            tasks.update_task(
                layout,
                task["id"],
                status="failed",
                result={
                    "summary": "task QA failed: bad check",
                    "spec_rework_count": 100,
                    "failure": {
                        "kind": "spec",
                        "message": (
                            "check command references 'tests.test_cli', "
                            "which exists in repository 'main' but not in "
                            "the task repository 'code'"
                        ),
                    },
                },
            )
            client = ScriptedModelClient(
                [
                    json.dumps(
                        {
                            "operation": "respec",
                            "issue": "the check references another repository",
                            "reason": "the specification is the defect",
                        }
                    ),
                    json.dumps(SPEC),
                ]
            )
            handle_failure(
                settings,
                ledger,
                project,
                layout,
                task["id"],
                client,
                lambda _m: None,
            )
            stored = get_task(layout, task["id"])
            assert stored is not None
            self.assertEqual(stored["status"], "pending")
            self.assertEqual(stored["result"]["spec_rework_count"], 101)
            self.assertFalse(stored["result"].get("rework_count"))
            self.assertTrue(
                layout.artifact(stored["spec"]).exists()
            )

    def test_the_controller_reworks_a_failed_task(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings, ledger, project, layout, task = (
                self._failed_task(tmp)
            )
            client = ScriptedModelClient(
                [
                    json.dumps(
                        {
                            "operation": "rework",
                            "reason": "the test is missing",
                            "feedback": ["Add the test"],
                        }
                    )
                ]
            )

            handle_failure(
                settings,
                ledger,
                project,
                layout,
                task["id"],
                client,
                lambda _m: None,
            )

            stored = get_task(layout, task["id"])
            assert stored is not None
            self.assertEqual(stored["status"], "pending")
            self.assertEqual(
                stored["result"]["feedback"], ["Add the test"]
            )

    def test_a_model_that_never_answers_is_unavailable(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings, ledger, project, layout, task = (
                self._failed_task(tmp)
            )
            client = ScriptedModelClient([])

            # A model that never answers is unavailable, not a decision
            # outcome: the daemon stops with that reason instead of asking
            # the same decision again.
            with self.assertRaises(ModelUnavailable):
                handle_failure(
                    settings,
                    ledger,
                    project,
                    layout,
                    task["id"],
                    client,
                    lambda _m: None,
                )

            stored = get_task(layout, task["id"])
            assert stored is not None
            self.assertEqual(stored["status"], "failed")
            self.assertEqual(len(client.requests), 3)

    def test_the_controller_stops_when_the_answer_is_unreadable(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings, ledger, project, layout, task = (
                self._failed_task(tmp)
            )
            client = ScriptedModelClient(
                [
                    "I cannot decide.",
                    json.dumps(
                        {"operation": "rework", "reason": "would repeat"}
                    ),
                ]
            )

            handle_failure(
                settings,
                ledger,
                project,
                layout,
                task["id"],
                client,
                lambda _m: None,
            )

            stored = get_task(layout, task["id"])
            assert stored is not None
            self.assertEqual(stored["status"], "failed")
            self.assertIn(
                "no answer could be obtained", stored["result"]["summary"]
            )
            self.assertIn(
                "no answer could be obtained",
                stored["result"]["failure"]["message"],
            )
            self.assertEqual(len(client.requests), 1)

    def test_the_controller_runs_the_task_after_a_spec_rewrite(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings, ledger, project, layout, task = (
                self._failed_task(tmp)
            )
            client = ScriptedModelClient(
                [
                    json.dumps(
                        {
                            "operation": "run_task",
                            "reason": "the specification was rewritten",
                        }
                    )
                ]
            )

            handle_failure(
                settings,
                ledger,
                project,
                layout,
                task["id"],
                client,
                lambda _m: None,
            )

            stored = get_task(layout, task["id"])
            assert stored is not None
            self.assertEqual(stored["status"], "pending")
            self.assertIn(
                "specification was rewritten",
                " ".join(stored["result"]["feedback"]),
            )

    def test_every_operation_leaves_a_valid_task_state(self) -> None:
        valid = {
            "pending",
            "blocked",
            "cancelled",
            "done",
            "review",
            "failed",
        }
        for operation in decision_operations("task_failure"):
            with tempfile.TemporaryDirectory() as tmp:
                settings, ledger, project, layout, task = (
                    self._failed_task(tmp)
                )
                data = dict(task.get("result") or {})
                failure = dict(data.get("failure") or {})
                decision = SimpleNamespace(
                    operation=operation,
                    reason="a reason",
                    summary="a summary",
                    feedback=["a hint"],
                    issue="a spec issue",
                    question="a question",
                    args={},
                )
                with patch(
                    "forgel.runtime_ops.run_operation",
                    return_value="ran",
                ), patch(
                    "forgel.task_review.process_task_result"
                ), patch(
                    "forgel.daemon._rewrite_spec_from_failure",
                    return_value=False,
                ):
                    applied = _apply_controller_decision(
                        settings,
                        ledger,
                        project,
                        layout,
                        task,
                        str(task["id"]),
                        data,
                        failure,
                        0,
                        ScriptedModelClient([]),
                        decision,
                        lambda _m: None,
                    )
                stored = get_task(layout, str(task["id"]))
                assert stored is not None
                self.assertTrue(
                    applied,
                    f"{operation} did not apply",
                )
                self.assertIn(
                    stored["status"],
                    valid,
                    f"{operation} left {stored['status']}",
                )

    def test_an_unoffered_controller_operation_changes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings, ledger, project, layout, task = (
                self._failed_task(tmp)
            )
            before = get_task(layout, str(task["id"]))
            assert before is not None
            events = list(ledger.events(project["id"]))
            logs: list[str] = []
            handle_failure(
                settings,
                ledger,
                project,
                layout,
                task["id"],
                ScriptedModelClient(
                    [
                        json.dumps(
                            {
                                "operation": "accept",
                                "reason": "the task is done",
                            }
                        )
                    ]
                ),
                logs.append,
            )
            stored = get_task(layout, str(task["id"]))
            assert stored is not None
            self.assertEqual(stored["status"], "failed")
            self.assertEqual(
                stored.get("result") or {}, before.get("result") or {}
            )
            self.assertEqual(list(ledger.events(project["id"])), events)
            self.assertTrue(
                any("accept" in line and "refused" in line for line in logs),
                logs,
            )

            data = dict(before.get("result") or {})
            failure = dict(data.get("failure") or {})
            decision = SimpleNamespace(
                operation="accept",
                reason="a reason",
                summary="a summary",
                feedback=[],
                issue="",
                question="",
                args={},
            )
            applied = _apply_controller_decision(
                settings,
                ledger,
                project,
                layout,
                before,
                str(before["id"]),
                data,
                failure,
                0,
                ScriptedModelClient([]),
                decision,
                logs.append,
            )
            self.assertFalse(applied)
            again = get_task(layout, str(task["id"]))
            assert again is not None
            self.assertEqual(again["status"], "failed")
            self.assertEqual(
                again.get("result") or {}, before.get("result") or {}
            )

    def test_an_unoffered_progress_decision_changes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings,
                ledger,
                "Progress refusal",
                "A demo brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            task = create_task(
                layout,
                "Do the work",
                ["Do it"],
                ["It is done"],
                repo_id="main",
            )
            tasks.update_task(layout, task["id"], status="running")
            before = get_task(layout, task["id"])
            assert before is not None
            logs: list[str] = []
            _apply_progress_decision(
                settings,
                ledger,
                project,
                layout,
                task,
                task["id"],
                {"operation": "accept", "reason": "done"},
                None,
                logs.append,
            )
            stored = get_task(layout, task["id"])
            assert stored is not None
            self.assertEqual(stored["status"], "running")
            self.assertEqual(
                stored.get("result") or {}, before.get("result") or {}
            )
            self.assertTrue(
                any("accept" in line and "refused" in line for line in logs),
                logs,
            )

    def test_an_ineffective_step_returns_to_the_controller(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings, ledger, project, layout, task = (
                self._failed_task(tmp)
            )
            client = ScriptedModelClient(
                [
                    json.dumps(
                        {
                            "operation": "task_qa",
                            "reason": "check the failure",
                        }
                    ),
                    json.dumps(
                        {
                            "operation": "rework",
                            "reason": "the test is missing",
                            "feedback": ["Add the test"],
                        }
                    ),
                ]
            )
            with patch(
                "forgel.runtime_ops.run_task_qa",
                return_value=SimpleNamespace(status="pass"),
            ):
                handle_failure(
                    settings,
                    ledger,
                    project,
                    layout,
                    task["id"],
                    client,
                    lambda _m: None,
                )

            stored = get_task(layout, task["id"])
            assert stored is not None
            self.assertEqual(stored["status"], "pending")
            self.assertEqual(
                stored["result"]["feedback"], ["Add the test"]
            )


    def test_the_controller_asks_the_owner_as_the_last_resort(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings, ledger, project, layout, task = (
                self._failed_task(tmp)
            )
            question = "Which behavior is wanted when the profile is unreadable?"
            client = ScriptedModelClient(
                [
                    json.dumps(
                        {
                            "operation": "ask_user",
                            "question": question,
                        }
                    )
                ]
            )

            handle_failure(
                settings,
                ledger,
                project,
                layout,
                task["id"],
                client,
                lambda _m: None,
            )

            stored = get_task(layout, task["id"])
            assert stored is not None
            self.assertEqual(stored["status"], "blocked")
            self.assertIn("needs the owner", stored["result"]["summary"])
            self.assertIn(question, stored["result"]["summary"])

    def test_a_marked_document_is_never_started(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings,
                ledger,
                "Cancelled demo",
                "A brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            task = create_task(
                layout,
                "Do the work",
                ["Do it"],
                ["It is done"],
                repo_id="main",
            )
            write_text(
                layout.artifact(specs.spec_path(task["id"])),
                specs.CANCEL_NOTE + "\n# Task\n",
            )
            logs: list[str] = []

            run_once(settings, ledger, log=logs.append)

            stored = get_task(layout, task["id"])
            assert stored is not None
            self.assertEqual(stored["status"], "cancelled")
            self.assertTrue(
                any("cancelled" in line for line in logs)
            )

    def test_peak_hours_defer_model_work(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings,
                ledger,
                "Peak demo",
                "A demo brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            task = create_task(
                layout,
                "Do the work",
                ["Do it"],
                ["It is done"],
                repo_id="main",
            )
            logs: list[str] = []
            with patch(
                "forgel.model_adapters.DeepSeekAdapter.defer", return_value=True
            ):
                processed = run_once(
                    settings, ledger, log=logs.append
                )
            self.assertEqual(processed, [])
            stored = get_task(layout, task["id"])
            assert stored is not None
            self.assertEqual(stored["status"], "pending")
            self.assertTrue(any("paused" in line for line in logs))

    def test_locally_answered_work_runs_while_the_pause_holds(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings,
                ledger,
                "Local answers",
                "A demo brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            task = create_task(
                layout,
                "Do the work",
                ["Do it"],
                ["It is done"],
                repo_id="main",
            )
            logs: list[str] = []
            # Every answer comes from the scripted client, outside the
            # product, so the pause must not hold the task before its steps.
            with (
                patch(
                    "forgel.model_adapters.DeepSeekAdapter.defer",
                    return_value=True,
                ),
                patch("forgel.daemon.handle_failure") as failed,
            ):
                processed = run_once(
                    settings,
                    ledger,
                    log=logs.append,
                    client=ScriptedModelClient([]),
                )
            self.assertEqual(processed, [project_id])
            # The task was started instead of being held before its steps.
            self.assertTrue(failed.called)
            stored = get_task(layout, task["id"])
            assert stored is not None
            self.assertNotEqual(stored["status"], "pending")
            self.assertFalse(any("paused" in line for line in logs))

    def test_a_paused_engine_starts_no_new_work(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings,
                ledger,
                "Pause demo",
                "A demo brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            task = create_task(
                layout,
                "Do the work",
                ["Do it"],
                ["It is done"],
                repo_id="main",
            )

            set_paused(settings.home, True)
            logs: list[str] = []
            with patch("forgel.daemon._run_task") as run_task:
                run_daemon(settings, ledger, once=True, log=logs.append)
            run_task.assert_not_called()
            self.assertTrue(any("paused" in line for line in logs))
            stored = get_task(layout, task["id"])
            assert stored is not None
            self.assertEqual(stored["status"], "pending")

            set_paused(settings.home, False)
            with patch(
                "forgel.daemon._run_task", return_value=True
            ) as run_task:
                run_daemon(settings, ledger, once=True, log=logs.append)
            run_task.assert_called_once()

    def test_a_pause_holds_only_its_own_task(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings,
                ledger,
                "Hold demo",
                "A demo brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            held = create_task(
                layout,
                "The held task",
                ["Do it"],
                ["It is done"],
                repo_id="main",
                task_id="20260101000001_held",
            )
            waiting = create_task(
                layout,
                "The next task",
                ["Do it"],
                ["It is done"],
                repo_id="main",
                task_id="20260101000002_waiting",
            )
            tasks.update_task(
                layout,
                str(held["id"]),
                status="failed",
                result={
                    "pause_reason": "waiting for another task",
                    "failure": {"kind": "check", "message": "red"},
                    # The recorded backoff elapsed long ago: the automatic
                    # retry schedule must not lift the pause either.
                    "retry_after": "2026-01-01T00:00:00+00:00",
                },
            )
            tasks.pause_task(
                layout, str(held["id"]), "waiting for another task"
            )
            before = get_task(layout, str(waiting["id"]))
            assert before is not None
            logs: list[str] = []

            with patch(
                "forgel.daemon._run_task", return_value=False
            ) as run_task:
                processed = run_once(settings, ledger, log=logs.append)

            # The paused task is never started, and the project's other
            # pending work runs instead of waiting behind it.
            run_task.assert_called_once()
            self.assertEqual(run_task.call_args.args[4]["id"], waiting["id"])
            self.assertEqual(processed, [])
            stored_held = get_task(layout, str(held["id"]))
            assert stored_held is not None
            self.assertEqual(stored_held["status"], "paused")
            # The pause changes nothing about the other task's record.
            after = get_task(layout, str(waiting["id"]))
            self.assertEqual(after, before)
            # The paused task stays in the task list with its paused state.
            self.assertEqual(
                {
                    str(item["id"]): str(item["status"])
                    for item in tasks.listed_tasks(layout)
                },
                {held["id"]: "paused", waiting["id"]: "pending"},
            )
            # The project's state says the work is paused, never that the
            # project is blocked or idle because of it.
            self.assertEqual(
                project_state(ledger, ledger.get_project(project_id)),
                "task paused",
            )

    def test_a_paused_task_is_reported_when_nothing_else_is_runnable(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings,
                ledger,
                "Quiet hold demo",
                "A demo brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            held = create_task(
                layout,
                "The held task",
                ["Do it"],
                ["It is done"],
                repo_id="main",
                task_id="20260101000001_held",
            )
            tasks.pause_task(layout, str(held["id"]), "waiting")
            logs: list[str] = []

            with patch("forgel.daemon._run_task") as run_task:
                processed = run_once(settings, ledger, log=logs.append)

            run_task.assert_not_called()
            self.assertEqual(processed, [])
            self.assertTrue(any("paused" in line for line in logs))
            self.assertEqual(
                project_state(ledger, ledger.get_project(project_id)),
                "task paused",
            )

    def test_a_finished_handover_does_not_start_its_paused_source(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings,
                ledger,
                "Handover demo",
                "A demo brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            source = create_task(
                layout,
                "The held task",
                ["Do it"],
                ["It is done"],
                repo_id="main",
                task_id="20260101000001_source",
            )
            tasks.update_task(
                layout,
                str(source["id"]),
                status="failed",
                result={
                    "qa": {"status": "fail"},
                    "failure": {"kind": "check", "message": "red"},
                },
            )
            tasks.pause_task(layout, str(source["id"]), "handed over")
            handover = create_task(
                layout,
                "Fix the blocker",
                ["Do it"],
                ["It is done"],
                repo_id="main",
                carry_over={"from_tasks": [str(source["id"])], "files": []},
                task_id="20260101000002_handover",
            )
            logs: list[str] = []

            with patch(
                "forgel.daemon._run_task", return_value=False
            ) as run_task:
                run_once(settings, ledger, log=logs.append)

            # While the handed-over task is not finished its source stays
            # paused and is never started.
            stored_source = get_task(layout, str(source["id"]))
            assert stored_source is not None
            self.assertEqual(stored_source["status"], "paused")
            self.assertEqual(
                run_task.call_args.args[4]["id"], handover["id"]
            )

            tasks.update_task(layout, str(handover["id"]), status="done")
            with patch(
                "forgel.daemon._run_task", return_value=False
            ) as run_task:
                run_once(settings, ledger, log=logs.append)

            # Finishing the handover does not return the source to work:
            # the pause stays until the controller retries it explicitly.
            stored_source = get_task(layout, str(source["id"]))
            assert stored_source is not None
            self.assertEqual(stored_source["status"], "paused")
            run_task.assert_not_called()

            tasks.retry_task(layout, str(source["id"]))
            with patch(
                "forgel.daemon._run_task", return_value=False
            ) as run_task:
                run_once(settings, ledger, log=logs.append)
            self.assertEqual(
                run_task.call_args.args[4]["id"], source["id"]
            )

    def test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings,
                ledger,
                "Queue demo",
                "A demo brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            first = create_task(
                layout,
                "First work",
                ["Do it"],
                ["It is done"],
                repo_id="main",
                task_id="20260101000001_first",
            )
            second = create_task(
                layout,
                "Second work",
                ["Do it"],
                ["It is done"],
                repo_id="main",
                task_id="20260101000002_second",
            )
            picked: list[str] = []

            def run_task(_settings, _ledger, _project, layout, task, _client, _log):
                picked.append(str(task["id"]))
                tasks.update_task(
                    layout, str(task["id"]), status="done"
                )
                return True

            with patch("forgel.daemon._run_task", side_effect=run_task):
                first_cycle = run_once(
                    settings, ledger, log=lambda _m: None
                )
                second_cycle = run_once(
                    settings, ledger, log=lambda _m: None
                )
                third_cycle = run_once(
                    settings, ledger, log=lambda _m: None
                )

            self.assertEqual(first_cycle, [project_id])
            self.assertEqual(second_cycle, [project_id])
            self.assertEqual(third_cycle, [])
            self.assertEqual(picked, [first["id"], second["id"]])

    def test_release_work_keeps_the_project_processed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings,
                ledger,
                "Release demo",
                "A demo brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            task = create_task(
                layout,
                "Do the work",
                ["Do it"],
                ["It is done"],
                repo_id="main",
            )
            tasks.update_task(layout, task["id"], status="blocked")
            working = (
                f"task_restart:{task['id']}",
                f"task_retry:{task['id']}",
                f"retry:{task['id']}",
                f"respec:{task['id']}",
            )
            terminal = ("blocked:release", "failed:release")
            for action in working:
                with patch(
                    "forgel.daemon.process_releases",
                    return_value=[action],
                ):
                    processed = run_once(
                        settings, ledger, log=lambda _message: None
                    )
                self.assertEqual(processed, [project_id], action)
            for action in terminal:
                with patch(
                    "forgel.daemon.process_releases",
                    return_value=[action],
                ):
                    processed = run_once(
                        settings, ledger, log=lambda _message: None
                    )
                self.assertEqual(processed, [], action)

    def test_a_progress_decision_changes_the_task_without_failing_it(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings,
                ledger,
                "Progress demo",
                "A demo brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            task = create_task(
                layout,
                "Do the work",
                ["Do it"],
                ["It is done"],
                repo_id="main",
            )
            tasks.update_task(layout, task["id"], status="running")
            _apply_progress_decision(
                settings,
                ledger,
                project,
                layout,
                task,
                task["id"],
                {
                    "operation": "task_rework",
                    "feedback": ["Fix the parser"],
                },
                None,
                lambda _message: None,
            )
            stored = get_task(layout, task["id"])
            assert stored is not None
            self.assertEqual(stored["status"], "pending")
            self.assertEqual(
                stored["result"].get("feedback"), ["Fix the parser"]
            )
            self.assertNotIn("failure", stored["result"])

            other = create_task(
                layout,
                "Other work",
                ["Do it"],
                ["It is done"],
                repo_id="main",
            )
            tasks.update_task(layout, other["id"], status="running")
            _apply_progress_decision(
                settings,
                ledger,
                project,
                layout,
                other,
                other["id"],
                {"operation": "block", "reason": "no progress"},
                None,
                lambda _message: None,
            )
            blocked = get_task(layout, other["id"])
            assert blocked is not None
            self.assertEqual(blocked["status"], "blocked")
            self.assertIn("no progress", blocked["result"]["summary"])

    def test_next_retry_wait_includes_a_release_retry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings,
                ledger,
                "Retry demo",
                "A demo brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            moment = (
                datetime.now(timezone.utc) + timedelta(seconds=120)
            ).isoformat(timespec="seconds")
            write_text(
                layout.artifact(
                    "docs/program/releases/20260101000000_demo/"
                    "release.json"
                ),
                json.dumps(
                    {
                        "id": "20260101000000_demo",
                        "status": "failed",
                        "next_at": moment,
                    }
                ),
            )
            wait = next_retry_wait(ledger)
            self.assertIsNotNone(wait)
            assert wait is not None
            self.assertGreater(wait, 1)

    def test_duplicate_workspaces_are_skipped(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            workspace = settings.projects_dir / "shared"
            (workspace / ".forgel").mkdir(parents=True)
            (workspace / ".forgel" / "project.json").write_text(
                '{"mode": "brownfield", "repos": []}',
                encoding="utf-8",
            )
            ledger.create_project(
                "newer", "Newer", "A newer project.", str(workspace)
            )
            ledger.create_project(
                "older", "Older", "An older project.", str(workspace)
            )
            newer = ledger.get_project("newer")
            older = ledger.get_project("older")
            assert newer is not None and older is not None
            logs: list[str] = []
            with patch.object(
                ledger, "list_projects", return_value=[newer, older]
            ):
                processed = run_once(settings, ledger, log=logs.append)
            self.assertEqual(processed, [])
            self.assertTrue(
                any(
                    "duplicate workspace" in line and "older" in line
                    for line in logs
                )
            )

    def test_done_project_is_not_rerun(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)

            project_id = new_project_id("hello-web")
            workspace = settings.projects_dir / project_id
            ledger.create_project(
                project_id, "hello-web", "A minimal web app.", str(workspace)
            )

            run_daemon(settings, ledger, once=True, log=lambda message: None)
            record_approval(
                ledger, project_id, scope="staging", actor="test"
            )
            run_daemon(settings, ledger, once=True, log=lambda message: None)
            events = len(ledger.events(project_id))
            run_daemon(settings, ledger, once=True, log=lambda message: None)

            self.assertEqual(len(ledger.events(project_id)), events)


if __name__ == "__main__":
    unittest.main()
