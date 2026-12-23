from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from forgel import git_ops, tasks
from forgel.artifacts import write_text
from forgel.config import Settings
from forgel.daemon import project_state
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.projects import create_project

REPO_ROOT = Path(__file__).resolve().parents[1]


class TasksTest(unittest.TestCase):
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
            self.settings,
            self.ledger,
            "demo",
            "A demo project.",
            mode="brownfield",
        )
        self.project = self.ledger.get_project(self.project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])

    def test_attempt_number_reads_the_rework_count(self) -> None:
        self.assertEqual(tasks.attempt_number({}), 0)
        self.assertEqual(
            tasks.attempt_number({"result": {"rework_count": 2}}), 2
        )
        self.assertEqual(
            tasks.attempt_number({"result": {"rework_count": "bad"}}), 0
        )

    def test_create_list_and_update(self) -> None:
        task = tasks.create_task(
            self.layout,
            "Build a blog",
            ["List posts", "Create posts"],
            ["POST /posts creates a post"],
            constraints=["stdlib only"],
            work_packages=[
                {
                    "title": "Posts",
                    "requirements": [0, 1],
                    "acceptance": [0],
                }
            ],
            test_command=["python", "-m", "unittest"],
            assumptions=["SQLite is the storage"],
        )
        self.assertEqual(task["assumptions"], ["SQLite is the storage"])
        self.assertEqual(
            task["work_packages"][0]["title"], "Posts"
        )
        self.assertEqual(task["status"], "pending")
        self.assertEqual(len(tasks.list_tasks(self.layout)), 1)
        self.assertEqual(
            tasks.next_pending_task(self.layout)["id"], task["id"]
        )
        updated = tasks.update_task(
            self.layout, task["id"], status="done", result={"summary": "ok"}
        )
        self.assertEqual(updated["status"], "done")
        self.assertIsNone(tasks.next_pending_task(self.layout))
        self.assertEqual(tasks.latest_task(self.layout)["id"], task["id"])
        self.assertTrue(
            tasks.task_path(self.layout, task["id"]).exists()
        )

    def test_tasks_run_in_creation_order(self) -> None:
        first = tasks.create_task(
            self.layout, "First", ["A"], ["B"], repo_id="main"
        )
        second = tasks.create_task(
            self.layout, "Second", ["A"], ["B"], repo_id="main"
        )
        self.assertEqual(
            tasks.next_pending_task(self.layout)["id"], first["id"]
        )
        tasks.update_task(self.layout, first["id"], status="done")
        self.assertEqual(
            tasks.next_pending_task(self.layout)["id"], second["id"]
        )
        self.assertNotIn("depends_on", first)
        self.assertNotIn("depends_on", second)

    def test_commit_control_commits_only_the_given_artifacts(self) -> None:
        task = tasks.create_task(
            self.layout, "Own work", ["A"], ["B"], repo_id="main"
        )
        task_rel = f"docs/program/tasks/{task['id']}.json"
        foreign_rel = "docs/program/tasks/foreign.json"
        write_text(
            self.layout.artifact(foreign_rel), "{}\n"
        )
        subprocess.run(
            ["git", "init", "-q"],
            cwd=self.layout.control,
            check=True,
        )
        tasks.commit_control(
            self.layout,
            "Task: result",
            tasks.task_control_paths(self.layout, task),
        )
        dirty = set(git_ops.status_paths(self.layout.control))
        self.assertNotIn(task_rel, dirty)
        self.assertIn(foreign_rel, dirty)

    def test_an_accepted_task_left_in_review_settles_to_done(self) -> None:
        task = tasks.create_task(
            self.layout, "Accepted", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            self.layout,
            task["id"],
            status="review",
            result={
                "acceptance": {
                    "status": "accepted",
                    "actor": "auto",
                    "at": "2026-12-09T00:00:00+00:00",
                    "notes": "",
                },
                "review": {"status": "pass"},
            },
        )
        settled = tasks.reconcile_accepted(self.layout)
        self.assertEqual(
            [item["id"] for item in settled], [task["id"]]
        )
        stored = tasks.get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "done")

    def test_a_retry_releases_a_legacy_blocked_task(
        self,
    ) -> None:
        first = tasks.create_task(
            self.layout, "First", ["A"], ["B"], repo_id="main",
            plan_id="p1", order=1,
        )
        second = tasks.create_task(
            self.layout, "Second", ["A"], ["B"], repo_id="main",
            plan_id="p1", order=2,
        )
        tasks.update_task(
            self.layout,
            first["id"],
            status="failed",
            result={"failure": {"kind": "qa", "message": "red"}},
        )
        tasks.update_task(
            self.layout,
            second["id"],
            status="blocked",
            result={"blocked_by": first["id"]},
        )
        retried = tasks.retry_task(self.layout, first["id"])
        self.assertEqual(retried["status"], "pending")
        self.assertEqual(retried["result"]["manual_retries"], 1)
        released = tasks.get_task(self.layout, second["id"])
        assert released is not None
        self.assertEqual(released["status"], "pending")
        self.assertNotIn("blocked_by", released["result"])

    def test_retry_resumes_at_the_stage_that_stopped(self) -> None:
        qa_task = tasks.create_task(
            self.layout, "QA stopped", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            self.layout,
            qa_task["id"],
            status="failed",
            result={
                "failure": {"kind": "check", "message": "red"},
                "qa": {"status": "fail"},
            },
        )
        retried = tasks.retry_task(self.layout, qa_task["id"])
        self.assertEqual(retried["status"], "pending")
        self.assertEqual(retried["result"]["resume_stage"], "qa")

        review_task = tasks.create_task(
            self.layout, "Review stopped", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            self.layout,
            review_task["id"],
            status="failed",
            result={
                "failure": {"kind": "external", "message": "no verdict"},
                "qa": {"status": "pass"},
                "review": {"status": "error"},
            },
        )
        retried = tasks.retry_task(self.layout, review_task["id"])
        self.assertEqual(retried["status"], "pending")
        self.assertEqual(
            retried["result"]["resume_stage"], "review"
        )

        agent_task = tasks.create_task(
            self.layout, "Agent stopped", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            self.layout,
            agent_task["id"],
            status="failed",
            result={"failure": {"kind": "agent", "message": "x"}},
        )
        retried = tasks.retry_task(self.layout, agent_task["id"])
        self.assertEqual(retried["status"], "pending")
        self.assertNotIn("resume_stage", retried["result"])

    def test_a_retry_of_a_green_review_never_leaves_it_waiting(self) -> None:
        task = tasks.create_task(
            self.layout, "Reviewed work", ["A"], ["B"],
            repo_id="main",
        )
        tasks.update_task(
            self.layout,
            task["id"],
            status="review",
            result={"review": {"status": "pass"}},
        )
        retried = tasks.retry_task(self.layout, task["id"])
        self.assertEqual(retried["status"], "pending")
        self.assertNotIn("resume_stage", retried["result"])

    def test_no_task_stage_waits_for_an_acceptance(self) -> None:
        for status in ("pending", "running", "review", "paused", "failed"):
            task = tasks.create_task(
                self.layout, f"Reviewed {status}", ["A"], ["B"],
                repo_id="main",
            )
            tasks.update_task(
                self.layout,
                task["id"],
                status=status,
                result={"review": {"status": "pass"}},
            )
            stored = tasks.get_task(self.layout, task["id"])
            assert stored is not None
            self.assertIn(
                tasks.task_stage(stored), {"developer", "qa", "review"}
            )

    def test_a_delayed_retry_is_not_picked_until_its_time(self) -> None:
        from datetime import datetime, timezone

        task = tasks.create_task(
            self.layout, "Retry later", ["A"], ["B"], repo_id="main"
        )
        now = datetime(2026, 11, 16, 10, 0, tzinfo=timezone.utc)
        data = dict(task.get("result") or {})
        data["retry_after"] = "2026-11-16T10:05:00+00:00"
        tasks.update_task(self.layout, task["id"], result=data)
        self.assertIsNone(tasks.next_pending_task(self.layout, now))
        self.assertEqual(len(tasks.waiting_pending(self.layout, now)), 1)
        later = datetime(2026, 11, 16, 10, 5, 1, tzinfo=timezone.utc)
        self.assertEqual(
            tasks.next_pending_task(self.layout, later)["id"],
            task["id"],
        )
        self.assertEqual(tasks.waiting_pending(self.layout, later), [])

    def test_manual_retry_clears_the_backoff(self) -> None:
        task = tasks.create_task(
            self.layout, "Retry me", ["A"], ["B"], repo_id="main"
        )
        data = {
            "attempts": 2,
            "retry_after": "2026-11-16T10:05:00+00:00",
            "failure": {"kind": "infrastructure", "message": "x"},
        }
        tasks.update_task(
            self.layout, task["id"], status="failed", result=data
        )
        retried = tasks.retry_task(self.layout, task["id"])
        self.assertEqual(retried["status"], "pending")
        self.assertNotIn("retry_after", retried["result"])
        self.assertEqual(retried["result"]["attempts"], 0)

    def test_interrupted_tasks_are_requeued(self) -> None:
        task = tasks.create_task(
            self.layout,
            "Resume me",
            ["Do work"],
            ["Work is done"],
            repo_id="main",
        )
        tasks.update_task(self.layout, task["id"], status="running")
        recovered = tasks.recover_running(self.layout)
        self.assertEqual(len(recovered), 1)
        self.assertEqual(recovered[0]["status"], "pending")
        self.assertEqual(recovered[0]["result"]["resume_count"], 1)

        for _ in range(4):
            tasks.update_task(self.layout, task["id"], status="running")
            recovered = tasks.recover_running(self.layout)
        stored = tasks.get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "failed")
        self.assertIn("interrupted", stored["result"]["summary"])

    def test_task_requires_requirements_and_acceptance(self) -> None:
        with self.assertRaises(ValueError):
            tasks.create_task(self.layout, "x", [], ["a"])
        with self.assertRaises(ValueError):
            tasks.create_task(self.layout, "x", ["a"], [])
        with self.assertRaises(ValueError):
            tasks.create_task(self.layout, "", ["a"], ["b"])

    def test_cancel_a_pending_task(self) -> None:
        task = tasks.create_task(
            self.layout, "Build", ["a"], ["b"]
        )
        cancelled = tasks.cancel_task(self.layout, task["id"])
        self.assertEqual(cancelled["status"], "cancelled")
        self.assertIsNone(tasks.next_pending_task(self.layout))
        self.assertEqual(tasks.listed_tasks(self.layout), [])
        again = tasks.cancel_task(self.layout, task["id"])
        self.assertEqual(again["status"], "cancelled")

    def test_a_running_task_can_be_cancelled_and_keeps_its_result(
        self,
    ) -> None:
        task = tasks.create_task(
            self.layout, "Build", ["a"], ["b"]
        )
        tasks.update_task(
            self.layout,
            task["id"],
            status="running",
            result={"git": {"head": "a" * 40}},
        )

        cancelled = tasks.cancel_task(
            self.layout, task["id"], notes="not needed"
        )

        self.assertEqual(cancelled["status"], "cancelled")
        self.assertEqual(
            cancelled["result"]["git"]["head"], "a" * 40
        )
        self.assertIn("not needed", cancelled["result"]["summary"])
        with self.assertRaises(ValueError):
            tasks.retry_task(self.layout, task["id"])
        with self.assertRaises(ValueError):
            tasks.restart_task(self.layout, task["id"])

    def test_a_paused_task_resumes_explicitly_at_its_stage(self) -> None:
        qa_task = tasks.create_task(
            self.layout, "QA hold", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            self.layout,
            qa_task["id"],
            status="failed",
            result={
                "qa": {"status": "fail"},
                "failure": {"kind": "check", "message": "red"},
            },
        )
        paused = tasks.pause_task(self.layout, qa_task["id"], "wait")
        self.assertEqual(paused["status"], "paused")
        self.assertEqual(paused["result"]["paused_from"], "failed")
        retried = tasks.retry_task(self.layout, qa_task["id"])
        self.assertEqual(retried["status"], "pending")
        self.assertEqual(retried["result"]["resume_stage"], "qa")
        self.assertNotIn("pause_reason", retried["result"])

        review_task = tasks.create_task(
            self.layout, "Review hold", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            self.layout,
            review_task["id"],
            status="review",
            result={"review": {"status": "pass"}},
        )
        tasks.pause_task(self.layout, review_task["id"], "wait")
        resumed = tasks.retry_task(self.layout, review_task["id"])
        # Review is the last stage: a parked task returns to work instead of
        # waiting for a decision that no longer exists.
        self.assertEqual(resumed["status"], "pending")
        self.assertEqual(resumed["result"]["resume_stage"], "review")

        queued_task = tasks.create_task(
            self.layout, "Queued hold", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            self.layout,
            queued_task["id"],
            status="pending",
            result={"resume_stage": "review"},
        )
        tasks.pause_task(self.layout, queued_task["id"], "wait")
        resumed = tasks.retry_task(self.layout, queued_task["id"])
        self.assertEqual(resumed["result"]["resume_stage"], "review")

        running_task = tasks.create_task(
            self.layout, "Running hold", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            self.layout, running_task["id"], status="running"
        )
        tasks.pause_task(self.layout, running_task["id"], "wait")
        resumed = tasks.retry_task(self.layout, running_task["id"])
        self.assertEqual(resumed["status"], "pending")
        self.assertNotIn("resume_stage", resumed["result"])

        done_task = tasks.create_task(
            self.layout, "Done hold", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            self.layout, done_task["id"], status="done"
        )
        with self.assertRaises(ValueError):
            tasks.pause_task(self.layout, done_task["id"], "wait")

    def test_a_review_error_resumes_at_review_not_acceptance(self) -> None:
        task = tasks.create_task(
            self.layout, "Review error", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            self.layout,
            task["id"],
            status="review",
            result={
                "qa": {"status": "pass"},
                "review": {"status": "error", "summary": "no verdict"},
            },
        )
        retried = tasks.retry_task(self.layout, task["id"])
        self.assertEqual(retried["status"], "pending")
        self.assertEqual(retried["result"]["resume_stage"], "review")

    def test_a_review_verdict_resumes_at_implementation(self) -> None:
        task = tasks.create_task(
            self.layout, "Review verdict", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            self.layout,
            task["id"],
            status="failed",
            result={
                "qa": {"status": "pass"},
                "review": {
                    "status": "fail",
                    "summary": "tests were removed",
                    "blocking": ["restore the test"],
                },
                "failure": {
                    "kind": "review",
                    "message": "tests were removed",
                },
                "feedback": ["restore the test"],
            },
        )
        retried = tasks.retry_task(self.layout, task["id"])
        self.assertEqual(retried["status"], "pending")
        self.assertNotIn("resume_stage", retried["result"])

    def test_an_accepted_handover_does_not_lift_the_paused_source(
        self,
    ) -> None:
        source = tasks.create_task(
            self.layout, "Blocked work", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            self.layout,
            source["id"],
            status="paused",
            result={
                "paused_from": "failed",
                "qa": {"status": "fail"},
                "failure": {"kind": "check", "message": "red"},
            },
        )
        handover = tasks.create_task(
            self.layout,
            "Fix the blocker",
            ["A"],
            ["B"],
            repo_id="main",
            carry_over={"from_tasks": [source["id"]], "files": []},
        )
        tasks.update_task(
            self.layout, handover["id"], status="done"
        )
        # Only an explicit retry lifts a pause. The accepted handover
        # leaves the source as it is, so the controller decides when it
        # runs again.
        stored = tasks.get_task(self.layout, source["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "paused")
        retried = tasks.retry_task(self.layout, source["id"])
        self.assertEqual(retried["status"], "pending")
        self.assertEqual(retried["result"]["resume_stage"], "qa")

    def test_a_paused_task_is_not_runnable_and_is_reported(self) -> None:
        task = tasks.create_task(
            self.layout, "Hold", ["A"], ["B"], repo_id="main"
        )
        tasks.update_task(
            self.layout, task["id"], status="running"
        )
        tasks.pause_task(self.layout, task["id"], "wait")
        self.assertIsNone(tasks.next_pending_task(self.layout))
        self.assertEqual(
            project_state(self.ledger, self.project), "task paused"
        )

    def test_project_state_tracks_tasks(self) -> None:
        self.assertEqual(
            project_state(self.ledger, self.project), "adopted"
        )
        task = tasks.create_task(
            self.layout, "Build", ["a"], ["b"]
        )
        self.assertEqual(
            project_state(self.ledger, self.project), "task pending"
        )
        tasks.update_task(self.layout, task["id"], status="running")
        self.assertEqual(
            project_state(self.ledger, self.project), "task running"
        )
        tasks.update_task(
            self.layout, task["id"], status="failed",
            result={"summary": "boom"},
        )
        self.assertEqual(
            project_state(self.ledger, self.project), "task failed"
        )
        tasks.update_task(self.layout, task["id"], status="done")
        self.assertEqual(
            project_state(self.ledger, self.project), "task done"
        )

    def test_project_state_says_when_work_is_blocked(self) -> None:
        task = tasks.create_task(
            self.layout, "Build", ["a"], ["b"]
        )
        tasks.update_task(
            self.layout,
            task["id"],
            status="blocked",
            result={"blocked_by": "owner"},
        )
        self.assertEqual(
            project_state(self.ledger, self.project),
            "task blocked: owner",
        )
        blocked = tasks.blocked_pending(self.layout)
        self.assertEqual([item["id"] for item in blocked], [task["id"]])

    def test_the_project_state_states_the_reason_work_is_held_back(
        self,
    ) -> None:
        first = tasks.create_task(
            self.layout, "Held back", ["a"], ["b"],
            task_id="20260101000000_held",
        )
        tasks.update_task(
            self.layout,
            first["id"],
            status="blocked",
            result={"summary": "blocked: the owner must decide the schema"},
        )
        state = project_state(self.ledger, self.project)
        self.assertEqual(
            state, "task blocked: the owner must decide the schema"
        )

        tasks.update_task(self.layout, first["id"], status="done")
        later = tasks.create_task(
            self.layout, "Also held", ["a"], ["b"],
            task_id="20260101000001_also",
        )
        tasks.update_task(
            self.layout,
            later["id"],
            status="blocked",
            result={"summary": "needs the owner: choose a provider"},
        )
        self.assertEqual(
            project_state(self.ledger, self.project),
            "task blocked: needs the owner: choose a provider",
        )

    def test_the_states_a_task_passed_through_stay_readable(self) -> None:
        task = tasks.create_task(
            self.layout, "Walk through states", ["a"], ["b"],
            task_id="20260101000000_walk",
        )
        tasks.update_task(self.layout, task["id"], status="running")
        tasks.update_task(self.layout, task["id"], status="failed")
        tasks.update_task(self.layout, task["id"], status="pending")
        tasks.update_task(self.layout, task["id"], status="review")
        tasks.update_task(self.layout, task["id"], status="done")

        stored = tasks.get_task(self.layout, task["id"])
        assert stored is not None
        history = tasks.state_history(stored)
        self.assertEqual(
            [item["status"] for item in history],
            ["pending", "running", "failed", "pending", "review", "done"],
        )
        self.assertEqual(history[-1]["status"], stored["status"])
        self.assertEqual(len(history), 6)
        self.assertTrue(all(item["at"] for item in history))

    def test_a_status_is_one_current_state_and_a_pause_is_a_hold(
        self,
    ) -> None:
        task = tasks.create_task(
            self.layout, "Held", ["a"], ["b"],
            task_id="20260101000000_held",
        )
        paused = tasks.pause_task(self.layout, task["id"], "waiting")
        self.assertEqual(paused["status"], "paused")
        self.assertEqual(tasks.state_history(paused)[-1]["status"], "paused")
        self.assertEqual(paused["result"]["paused_from"], "pending")
        lifted = tasks.retry_task(self.layout, task["id"])
        self.assertEqual(lifted["status"], "pending")
        self.assertEqual(tasks.state_history(lifted)[-1]["status"], "pending")
        finished = tasks.update_task(
            self.layout, task["id"], status="done"
        )
        self.assertEqual(finished["status"], "done")
        self.assertEqual(tasks.state_history(finished)[-1]["status"], "done")
        with self.assertRaises(ValueError):
            tasks.update_task(
                self.layout, task["id"], status="waiting"
            )

    def test_a_cancelled_task_does_not_hold_the_next_waiting_task(
        self,
    ) -> None:
        first = tasks.create_task(
            self.layout, "Interrupted", ["a"], ["b"],
            task_id="20260101000000_first",
        )
        second = tasks.create_task(
            self.layout, "Waiting", ["a"], ["b"],
            task_id="20260101000001_second",
        )
        tasks.update_task(self.layout, first["id"], status="running")
        tasks.cancel_task(self.layout, first["id"])
        self.assertEqual(
            tasks.next_pending_task(self.layout)["id"], second["id"]
        )
        self.assertEqual(
            [item["id"] for item in tasks.listed_tasks(self.layout)],
            [second["id"]],
        )

    def test_a_pause_holds_only_its_own_task(self) -> None:
        from forgel.release_train import eligible_pending_task

        held = tasks.create_task(
            self.layout, "Held", ["a"], ["b"],
            repo_id="main",
            task_id="20260101000000_held",
        )
        waiting = tasks.create_task(
            self.layout, "Waits behind the pause", ["a"], ["b"],
            repo_id="main",
            task_id="20260101000001_waits",
        )
        tasks.update_task(self.layout, held["id"], status="running")
        tasks.pause_task(self.layout, held["id"], "waiting")
        # The paused task is never started, and it no longer holds the
        # project's other pending work.
        eligible = eligible_pending_task(self.layout)
        assert eligible is not None
        self.assertEqual(eligible["id"], waiting["id"])
        self.assertEqual(
            project_state(self.ledger, self.project), "task paused"
        )
        tasks.retry_task(self.layout, held["id"])
        eligible = eligible_pending_task(self.layout)
        assert eligible is not None
        self.assertEqual(eligible["id"], held["id"])
        self.assertEqual(
            tasks.next_pending_task(self.layout)["id"], held["id"]
        )

    def test_rework_and_restart_lift_a_pause(self) -> None:
        reworked = tasks.create_task(
            self.layout, "Reworked hold", ["a"], ["b"], repo_id="main",
            task_id="20260101000000_reworked",
        )
        tasks.update_task(
            self.layout,
            reworked["id"],
            status="review",
            result={"review": {"status": "fail", "summary": "red"}},
        )
        tasks.pause_task(self.layout, reworked["id"], "wait")
        updated = tasks.rework_task(
            self.layout, reworked["id"], ["restore the test"]
        )
        self.assertEqual(updated["status"], "pending")
        self.assertEqual(updated["result"]["feedback"], ["restore the test"])

        restarted = tasks.create_task(
            self.layout, "Restarted hold", ["a"], ["b"], repo_id="main",
            task_id="20260101000001_restarted",
        )
        tasks.update_task(
            self.layout, restarted["id"], status="failed"
        )
        tasks.pause_task(self.layout, restarted["id"], "wait")
        updated = tasks.restart_task(self.layout, restarted["id"])
        self.assertEqual(updated["status"], "pending")
        self.assertNotIn("pause_reason", updated["result"])

    def test_a_paused_task_stays_listed_while_other_work_is_reported(
        self,
    ) -> None:
        held = tasks.create_task(
            self.layout, "Held", ["a"], ["b"], repo_id="main",
            task_id="20260101000000_held",
        )
        running = tasks.create_task(
            self.layout, "Running", ["a"], ["b"], repo_id="main",
            task_id="20260101000001_running",
        )
        in_review = tasks.create_task(
            self.layout, "In review", ["a"], ["b"], repo_id="main",
            task_id="20260101000002_review",
        )
        finished = tasks.create_task(
            self.layout, "Finished", ["a"], ["b"], repo_id="main",
            task_id="20260101000003_done",
        )
        tasks.update_task(self.layout, held["id"], status="running")
        tasks.pause_task(self.layout, held["id"], "waiting")
        tasks.update_task(self.layout, running["id"], status="running")
        tasks.update_task(self.layout, in_review["id"], status="review")
        tasks.update_task(self.layout, finished["id"], status="done")
        # The paused task stays in the project's task list, and running,
        # in-review and finished work is reported in those states.
        self.assertEqual(
            {
                str(task["id"]): str(task["status"])
                for task in tasks.listed_tasks(self.layout)
            },
            {
                held["id"]: "paused",
                running["id"]: "running",
                in_review["id"]: "review",
                finished["id"]: "done",
            },
        )
        # Work actually running is reported as running, as it is without a
        # pause, and the pause is read from the task list.
        self.assertEqual(
            project_state(self.ledger, self.project), "task running"
        )
        tasks.update_task(self.layout, running["id"], status="done")
        self.assertEqual(
            project_state(self.ledger, self.project), "task paused"
        )

    def test_the_automatic_retry_schedule_never_lifts_a_pause(self) -> None:
        from forgel.release_train import eligible_pending_task

        task = tasks.create_task(
            self.layout, "Held", ["a"], ["b"], repo_id="main",
            task_id="20260101000000_held",
        )
        tasks.update_task(
            self.layout,
            task["id"],
            status="failed",
            result={
                "failure": {"kind": "check", "message": "red"},
                "qa": {"status": "fail"},
                # The recorded backoff elapsed long ago; the automatic
                # schedule still does not lift the pause.
                "retry_after": "2026-01-01T00:00:00+00:00",
            },
        )
        tasks.pause_task(self.layout, task["id"], "waiting")
        self.assertIsNone(tasks.next_pending_task(self.layout))
        self.assertIsNone(eligible_pending_task(self.layout))
        stored = tasks.get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "paused")
        # Only an explicit retry lifts it, and it continues at the recorded
        # stage.
        retried = tasks.retry_task(self.layout, task["id"])
        self.assertEqual(retried["status"], "pending")
        self.assertEqual(retried["result"]["resume_stage"], "qa")

    def test_pending_tasks_follow_the_plan_order(self) -> None:
        later = tasks.create_task(
            self.layout,
            "Later in plan",
            ["A"],
            ["B"],
            task_id="20260101000000_alpha",
            order=2,
        )
        earlier = tasks.create_task(
            self.layout,
            "Earlier in plan",
            ["A"],
            ["B"],
            task_id="20260101000001_zulu",
            order=1,
        )
        self.assertEqual(
            tasks.next_pending_task(self.layout)["id"], earlier["id"]
        )
        from forgel.release_train import eligible_pending_task

        self.assertEqual(
            eligible_pending_task(self.layout)["id"], earlier["id"]
        )
        tasks.update_task(self.layout, earlier["id"], status="done")
        self.assertEqual(
            tasks.next_pending_task(self.layout)["id"], later["id"]
        )

    def test_current_task_prefers_the_running_task(self) -> None:
        running = tasks.create_task(
            self.layout,
            "Running work",
            ["A"],
            ["B"],
            repo_id="main",
            task_id="20260101000000_running",
        )
        tasks.update_task(
            self.layout, running["id"], status="running"
        )
        newer = tasks.create_task(
            self.layout,
            "Newer work",
            ["A"],
            ["B"],
            repo_id="main",
            task_id="20260101000001_newer",
        )
        tasks.update_task(self.layout, newer["id"], status="review")

        current = tasks.current_task(self.layout)

        assert current is not None
        self.assertEqual(current["id"], running["id"])

    def test_current_task_uses_the_last_launch_not_the_file_name(self) -> None:
        earlier = tasks.create_task(
            self.layout,
            "Earlier file name",
            ["A"],
            ["B"],
            task_id="20260101000000_alpha",
        )
        later = tasks.create_task(
            self.layout,
            "Later file name",
            ["A"],
            ["B"],
            task_id="20260101000001_zulu",
        )
        tasks.update_task(
            self.layout,
            earlier["id"],
            started_at="2026-01-01T10:00:00+00:00",
        )
        tasks.update_task(
            self.layout,
            later["id"],
            started_at="2026-01-01T09:00:00+00:00",
        )

        current = tasks.current_task(self.layout)
        latest = tasks.latest_task(self.layout)

        assert current is not None
        assert latest is not None
        self.assertEqual(current["id"], earlier["id"])
        self.assertEqual(latest["id"], earlier["id"])

    def test_current_task_prefers_a_recently_restarted_task(self) -> None:
        restarted = tasks.create_task(
            self.layout,
            "Restarted work",
            ["A"],
            ["B"],
            task_id="20260101000000_alpha",
        )
        other = tasks.create_task(
            self.layout,
            "Other work",
            ["A"],
            ["B"],
            task_id="20260101000001_zulu",
        )
        tasks.update_task(
            self.layout,
            other["id"],
            started_at="2026-01-01T09:00:00+00:00",
        )
        tasks.restart_task(self.layout, restarted["id"])

        current = tasks.current_task(self.layout)

        assert current is not None
        self.assertEqual(current["id"], restarted["id"])

    def test_resolve_task_by_id_title_and_description(self) -> None:
        by_id = tasks.create_task(
            self.layout,
            "Alpha",
            ["A"],
            ["B"],
            task_id="20260101000000_alpha",
        )
        by_title = tasks.create_task(
            self.layout,
            "Build the client",
            ["A"],
            ["B"],
            task_id="20260101000001_client",
        )
        by_description = tasks.create_task(
            self.layout,
            "Unrelated title",
            ["A"],
            ["B"],
            task_id="20260101000002_installer",
            summary="A combined installer for the engine and the client.",
        )

        resolved_id = tasks.resolve_task(
            self.layout, "20260101000000_alpha"
        )
        resolved_title = tasks.resolve_task(
            self.layout, "Build the client"
        )
        resolved_description = tasks.resolve_task(
            self.layout, "combined installer"
        )

        assert resolved_id is not None
        assert resolved_title is not None
        assert resolved_description is not None
        self.assertEqual(resolved_id["id"], by_id["id"])
        self.assertEqual(resolved_title["id"], by_title["id"])
        self.assertEqual(
            resolved_description["id"], by_description["id"]
        )

    def test_resolve_task_by_requirement_or_specification_content(self) -> None:
        by_requirement = tasks.create_task(
            self.layout,
            "Unrelated heading",
            ["The export must also emit CSV"],
            ["The CSV export is verified"],
            task_id="20260101000003_export",
        )
        spec_task = tasks.create_task(
            self.layout,
            "Another heading",
            ["General work"],
            ["General acceptance"],
            task_id="20260101000004_specified",
            spec="docs/program/specs/20260101000004_specified.md",
        )
        write_text(
            self.layout.artifact(
                "docs/program/specs/20260101000004_specified.md"
            ),
            "# Task\n\nThe report must name the release.\n",
        )

        resolved_requirement = tasks.resolve_task(
            self.layout, "emit CSV"
        )
        resolved_spec = tasks.resolve_task(
            self.layout, "name the release"
        )

        assert resolved_requirement is not None
        assert resolved_spec is not None
        self.assertEqual(resolved_requirement["id"], by_requirement["id"])
        self.assertEqual(resolved_spec["id"], spec_task["id"])

    def test_resolve_task_reports_ambiguous_content_matches(self) -> None:
        tasks.create_task(
            self.layout,
            "First heading",
            ["Both emit CSV exports"],
            ["Verified"],
            task_id="20260101000005_first",
        )
        tasks.create_task(
            self.layout,
            "Second heading",
            ["Both emit CSV reports"],
            ["Verified"],
            task_id="20260101000006_second",
        )
        with self.assertRaises(ValueError):
            tasks.resolve_task(self.layout, "emit CSV")

    def test_resolve_task_rejects_an_ambiguous_reference(self) -> None:
        tasks.create_task(
            self.layout,
            "Build the client",
            ["A"],
            ["B"],
            task_id="20260101000000_client",
        )
        tasks.create_task(
            self.layout,
            "Build the engine",
            ["A"],
            ["B"],
            task_id="20260101000001_engine",
        )
        with self.assertRaises(ValueError):
            tasks.resolve_task(self.layout, "build")

    def test_resolve_task_empty_uses_the_current_task(self) -> None:
        tasks.create_task(
            self.layout,
            "Earlier work",
            ["A"],
            ["B"],
            task_id="20260101000000_alpha",
        )
        later = tasks.create_task(
            self.layout,
            "Later work",
            ["A"],
            ["B"],
            task_id="20260101000001_zulu",
        )
        tasks.update_task(
            self.layout,
            later["id"],
            started_at="2026-01-01T10:00:00+00:00",
        )

        resolved = tasks.resolve_task(self.layout, "")

        assert resolved is not None
        self.assertEqual(resolved["id"], later["id"])

    def test_restart_task_records_the_restart_time(self) -> None:
        task = tasks.create_task(
            self.layout, "Restart", ["A"], ["B"]
        )
        tasks.restart_task(self.layout, task["id"])
        stored = tasks.get_task(self.layout, task["id"])
        assert stored is not None
        self.assertIn("restarted_at", stored["result"])
        self.assertEqual(stored["result"]["manual_restarts"], 1)

    def test_a_later_release_task_is_kept_pending_before_checks_and_review(
        self,
    ) -> None:
        first = tasks.create_task(
            self.layout,
            "First",
            ["A"],
            ["B"],
            repo_id="main",
            release_id="release-1",
            order=1,
        )
        second = tasks.create_task(
            self.layout,
            "Second",
            ["A"],
            ["B"],
            repo_id="main",
            release_id="release-1",
            order=2,
        )
        tasks.update_task(
            self.layout,
            first["id"],
            status="done",
            result={
                "qa": {"status": "pass"},
                "review": {"status": "pass"},
            },
        )
        updated = tasks.update_task(
            self.layout,
            second["id"],
            status="failed",
            result={
                "summary": "agent failed",
                "failure": {"kind": "agent", "message": "agent failed"},
            },
        )
        self.assertEqual(updated["status"], "pending")
        self.assertEqual(updated["started_at"], "")
        self.assertEqual(updated["finished_at"], "")
        self.assertNotIn("failure", updated["result"])
        self.assertEqual(
            updated["result"]["last_failure"]["message"], "agent failed"
        )
        self.assertNotIn(
            "failed",
            [item["status"] for item in tasks.state_history(updated)],
        )

    def test_a_failure_from_its_own_checks_or_review_is_recorded(self) -> None:
        first = tasks.create_task(
            self.layout,
            "First",
            ["A"],
            ["B"],
            repo_id="main",
            release_id="release-1",
            order=1,
        )
        second = tasks.create_task(
            self.layout,
            "Second",
            ["A"],
            ["B"],
            repo_id="main",
            release_id="release-1",
            order=2,
        )
        tasks.update_task(self.layout, first["id"], status="done")
        failed_checks = tasks.update_task(
            self.layout,
            second["id"],
            status="failed",
            result={
                "summary": "task QA failed",
                "qa": {"status": "fail"},
                "failure": {"kind": "check", "message": "task QA failed"},
            },
        )
        self.assertEqual(failed_checks["status"], "failed")

        failed_review = tasks.update_task(
            self.layout,
            second["id"],
            status="failed",
            result={
                "summary": "task review failed",
                "qa": {"status": "pass"},
                "review": {"status": "fail"},
                "failure": {"kind": "review", "message": "task review failed"},
            },
        )
        self.assertEqual(failed_review["status"], "failed")

    def test_a_single_task_release_failure_is_recorded_as_failed(self) -> None:
        task = tasks.create_task(
            self.layout,
            "Only task",
            ["A"],
            ["B"],
            repo_id="main",
            release_id="release-1",
            order=1,
        )
        updated = tasks.update_task(
            self.layout,
            task["id"],
            status="failed",
            result={"summary": "agent failed"},
        )
        self.assertEqual(updated["status"], "failed")

    def test_the_first_release_task_failure_is_recorded_as_failed(self) -> None:
        first = tasks.create_task(
            self.layout,
            "First",
            ["A"],
            ["B"],
            repo_id="main",
            release_id="release-2",
            order=1,
        )
        tasks.create_task(
            self.layout,
            "Second",
            ["A"],
            ["B"],
            repo_id="main",
            release_id="release-2",
            order=2,
        )
        updated = tasks.update_task(
            self.layout,
            first["id"],
            status="failed",
            result={
                "summary": "agent failed",
                "failure": {"kind": "agent", "message": "agent failed"},
            },
        )
        self.assertEqual(updated["status"], "failed")

    def test_a_later_release_task_stays_failed_before_its_earlier_tasks(
        self,
    ) -> None:
        first = tasks.create_task(
            self.layout,
            "First",
            ["A"],
            ["B"],
            repo_id="main",
            release_id="release-3",
            order=1,
        )
        second = tasks.create_task(
            self.layout,
            "Second",
            ["A"],
            ["B"],
            repo_id="main",
            release_id="release-3",
            order=2,
        )
        tasks.update_task(self.layout, first["id"], status="failed")
        updated = tasks.update_task(
            self.layout,
            second["id"],
            status="failed",
            result={
                "summary": "agent failed",
                "failure": {"kind": "agent", "message": "agent failed"},
            },
        )
        self.assertEqual(updated["status"], "failed")


if __name__ == "__main__":
    unittest.main()


class CarryOverTaskTest(unittest.TestCase):
    def test_create_task_keeps_the_carry_over(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            layout = ProjectLayout.detect(tmp)
            task = tasks.create_task(
                layout,
                "New",
                ["N"],
                ["N"],
                carry_over={"from_tasks": ["old"], "files": ["a.py"]},
            )
            self.assertEqual(
                task["carry_over"]["from_tasks"], ["old"]
            )
            self.assertEqual(task["carry_over"]["files"], ["a.py"])
