from __future__ import annotations

import tempfile
import threading
import time
import unittest
from pathlib import Path
from typing import Any, Callable

from forgel import (
    activity,
    client_cli,
    event_stream,
    progress,
    release_train,
    tasks,
    work_state,
)
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.program_manifest import set_entries
from forgel.progress import ProgressWatch
from forgel.projects import create_project

REPO_ROOT = Path(__file__).resolve().parents[1]


class _Base(unittest.TestCase):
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
        self.project_id = self._project("Live reporting")
        self.layout = self._layout(self.project_id)
        self._events: list[dict[str, Any]] = []
        self._lock = threading.Lock()

    def _project(self, name: str) -> str:
        project_id = create_project(
            self.settings, self.ledger, name, "A brief.", mode="brownfield"
        )
        record = self.ledger.get_project(project_id)
        assert record is not None
        layout = ProjectLayout.detect(record["workspace"])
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
        (repo / "README.md").write_text("# app\n", encoding="utf-8")
        return project_id

    def _layout(self, project_id: str) -> ProjectLayout:
        record = self.ledger.get_project(project_id)
        assert record is not None
        return ProjectLayout.detect(record["workspace"])

    def _task(
        self,
        title: str,
        release_id: str,
        order: int,
        project_id: str = "",
    ) -> str:
        layout = self._layout(project_id or self.project_id)
        task = tasks.create_task(
            layout,
            title,
            ["The change is made"],
            ["The change is visible"],
            repo_id="main",
            release_id=release_id,
            release_class="minor",
            order=order,
            task_id=f"T{order}-{release_id}",
        )
        return str(task["id"])

    def _release(
        self,
        status: str = "planned",
        release_id: str = "20261227000000_release",
        title: str = "A release",
        project_id: str = "",
    ) -> dict[str, Any]:
        return {
            "id": release_id,
            "project": project_id or self.project_id,
            "title": title,
            "request": title,
            "release_class": "minor",
            "plan_id": "",
            "created_at": "2026-12-27T00:00:00+00:00",
            "status": status,
            "tasks": [],
            "repos": {},
            "audit": {
                "rounds": 0,
                "verdict": "",
                "summary": "",
                "report": "",
                "task_ids": [],
            },
            "control_push": {},
            "finalized_at": "",
            "detail": "",
        }

    def _save_release(
        self, release: dict[str, Any], project_id: str = ""
    ) -> None:
        release_train.save_release(
            self._layout(project_id or self.project_id), release
        )

    def _move(
        self,
        task_id: str,
        status: str,
        project_id: str = "",
        **extra: Any,
    ) -> None:
        tasks.update_task(
            self._layout(project_id or self.project_id),
            task_id,
            status=status,
            **extra,
        )

    def _watch(self, heartbeat: float = 0.0) -> ProgressWatch:
        watch = ProgressWatch(
            self.layout,
            self._emit,
            project=self.project_id,
            interval=0.02,
            heartbeat=heartbeat,
        )
        watch.attach()
        watch.start()
        self.addCleanup(watch.stop)
        return watch

    def _emit(self, event: dict[str, Any]) -> None:
        with self._lock:
            self._events.append(event)

    def _seen(self) -> list[dict[str, Any]]:
        with self._lock:
            return list(self._events)

    def _wait(
        self,
        predicate: Callable[[list[dict[str, Any]]], bool],
        timeout: float = 10.0,
    ) -> list[dict[str, Any]]:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            events = self._seen()
            if predicate(events):
                return events
            time.sleep(0.02)
        self.fail(f"the awaited report never arrived: {self._seen()}")

    @staticmethod
    def _progress(
        events: list[dict[str, Any]], work: str = ""
    ) -> list[dict[str, Any]]:
        return [
            item
            for item in events
            if item.get("event") == "progress"
            and (not work or item.get("work") == work)
        ]

    def _counts(self, release_id: str) -> tuple[int, int]:
        items = [
            task
            for task in tasks.list_tasks(self.layout)
            if str(task.get("release_id") or "") == release_id
        ]
        return (
            sum(
                1
                for task in items
                if str(task.get("status") or "") == "done"
            ),
            len(items),
        )


class ReleaseStageAndCountsTest(_Base):
    def test_release_stage_and_counts_arrive_across_the_release_life(self) -> None:
        release_id = "20261227000001_life"
        release = self._release("planned", release_id=release_id)
        one = self._task("First change", release_id, 1)
        two = self._task("Second change", release_id, 2)
        self._watch()

        self._save_release(release)
        events = self._wait(
            lambda seen: any(
                item.get("work") == "release"
                and item.get("stage") == "planned"
                and item.get("release_stage") == "planning"
                for item in self._progress(seen, "release")
            )
        )
        planned = self._progress(events, "release")[-1]
        self.assertEqual(planned["release_stage"], "planning")
        self.assertEqual(
            (planned["tasks_finished"], planned["tasks_total"]), (0, 2)
        )
        self.assertEqual(planned["project"], self.project_id)

        release["status"] = "running"
        self._save_release(release)
        events = self._wait(
            lambda seen: any(
                item.get("work") == "release"
                and item.get("stage") == "running"
                and item.get("release_stage") == "execution"
                for item in self._progress(seen, "release")
            )
        )
        running_planned = self._progress(events, "release")[-1]
        self.assertEqual(
            (running_planned["tasks_finished"], running_planned["tasks_total"]),
            (0, 2),
        )

        self._move(one, "running")
        events = self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == one
                and item.get("stage") == "running"
                and item.get("task_stage") == "execution"
                for item in self._progress(seen, "task")
            )
        )
        started = self._progress(events, "task")[-1]
        self.assertEqual(
            (started["tasks_finished"], started["tasks_total"]), (0, 2)
        )
        self.assertNotEqual(started["task_stage"], "running")

        with activity.action(
            self.layout,
            actor="coding agent",
            stage="execution",
            action="edit the code",
            target="app.py",
            work="task",
            work_id=one,
            title="First change",
        ):
            pass
        with activity.action(
            self.layout,
            actor=activity.ACTOR_RUNTIME,
            stage="verification",
            action="run the verification checks",
            target="First change",
            work="task",
            work_id=one,
            title="First change",
        ):
            pass
        events = self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == one
                and item.get("stage") == "running"
                and item.get("task_stage") == "verification"
                for item in self._progress(seen, "task")
            )
            and any(
                item.get("work") == "release"
                and item.get("release_stage") == "verification"
                for item in self._progress(seen, "release")
            )
        )
        verification = [
            item
            for item in self._progress(events, "task")
            if item.get("id") == one
            and item.get("task_stage") == "verification"
        ][0]
        self.assertEqual(verification["stage"], "running")
        self.assertEqual(
            self._records_task(one)["status"], "running"
        )
        release_event = [
            item
            for item in self._progress(events, "release")
            if item.get("release_stage") == "verification"
        ][-1]
        self.assertEqual(
            (release_event["tasks_finished"], release_event["tasks_total"]),
            (0, 2),
        )
        self.assertEqual(
            release_event["project"], self.project_id
        )

        with activity.action(
            self.layout,
            actor="reviewer",
            stage="review",
            action="review the task change",
            target="First change",
            work="task",
            work_id=one,
            title="First change",
        ):
            pass
        events = self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == one
                and item.get("task_stage") == "review"
                for item in self._progress(seen, "task")
            )
        )
        review_event = [
            item
            for item in self._progress(events, "task")
            if item.get("id") == one
            and item.get("task_stage") == "review"
        ][-1]
        self.assertEqual(review_event["activity"], "in independent review")
        self.assertEqual(
            self._records_task(one)["status"], "running"
        )

        self._move(
            one,
            "done",
            result={"summary": "done", "review": {"status": "pass"}},
        )
        events = self._wait(
            lambda seen: any(
                item.get("work") == "release"
                and item.get("tasks_finished") == 1
                and item.get("tasks_total") == 2
                for item in self._progress(seen, "release")
            )
        )
        finished = [
            item
            for item in self._progress(events, "release")
            if item.get("tasks_finished") == 1
        ][-1]
        self.assertEqual(finished["stage"], "running")
        self.assertEqual(self._counts(release_id), (1, 2))

        self._move(two, "running")
        self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == two
                and item.get("task_stage") == "execution"
                and item.get("tasks_finished") == 1
                for item in self._progress(seen, "task")
            )
        )
        with activity.action(
            self.layout,
            actor=activity.ACTOR_RUNTIME,
            stage="verification",
            action="run the verification checks",
            target="Second change",
            work="task",
            work_id=two,
            title="Second change",
        ):
            pass
        with activity.action(
            self.layout,
            actor="reviewer",
            stage="review",
            action="review the task change",
            target="Second change",
            work="task",
            work_id=two,
            title="Second change",
        ):
            pass
        self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == two
                and item.get("task_stage") == "review"
                and item.get("tasks_finished") == 1
                for item in self._progress(seen, "task")
            )
        )
        self._move(
            two,
            "done",
            result={"summary": "done", "review": {"status": "pass"}},
        )
        events = self._wait(
            lambda seen: any(
                item.get("work") == "release"
                and item.get("tasks_finished") == 2
                and item.get("tasks_total") == 2
                for item in self._progress(seen, "release")
            )
        )
        self.assertEqual(self._counts(release_id), (2, 2))
        self.assertNotIn(
            "audit",
            [
                item.get("release_stage")
                for item in self._progress(events, "release")
            ],
        )

        with activity.action(
            self.layout,
            actor="release auditor",
            stage="release",
            action="audit the change set",
            target="A release",
            work="release",
            work_id=release_id,
            title="A release",
        ):
            pass
        events = self._wait(
            lambda seen: any(
                item.get("work") == "release"
                and item.get("release_stage") == "audit"
                for item in self._progress(seen, "release")
            )
        )
        audit = [
            item
            for item in self._progress(events, "release")
            if item.get("release_stage") == "audit"
        ][-1]
        self.assertEqual(audit["stage"], "running")
        self.assertEqual(
            (audit["tasks_finished"], audit["tasks_total"]), (2, 2)
        )
        self.assertEqual(
            release_train.load_release(self.layout, release_id)["status"],
            "running",
        )

        release["status"] = "ready"
        self._save_release(release)
        events = self._wait(
            lambda seen: any(
                item.get("work") == "release"
                and item.get("stage") == "ready"
                for item in self._progress(seen, "release")
            )
        )
        ready = [
            item
            for item in self._progress(events, "release")
            if item.get("stage") == "ready"
        ][-1]
        self.assertEqual(ready["release_stage"], "finalization")
        self.assertEqual(
            (ready["tasks_finished"], ready["tasks_total"]), (2, 2)
        )

        release["status"] = "finalizing"
        self._save_release(release)
        events = self._wait(
            lambda seen: any(
                item.get("work") == "release"
                and item.get("stage") == "finalizing"
                for item in self._progress(seen, "release")
            )
        )
        finalizing = [
            item
            for item in self._progress(events, "release")
            if item.get("stage") == "finalizing"
        ][-1]
        self.assertEqual(finalizing["release_stage"], "finalization")

        release["status"] = "released"
        self._save_release(release)
        events = self._wait(
            lambda seen: any(
                item.get("work") == "release"
                and item.get("stage") == "released"
                and item.get("final") is True
                for item in self._progress(seen, "release")
            )
        )
        released = [
            item
            for item in self._progress(events, "release")
            if item.get("stage") == "released"
        ][-1]
        self.assertEqual(released["release_stage"], "released")

    def _records_task(self, task_id: str) -> dict[str, Any]:
        record = tasks.get_task(self.layout, task_id)
        assert record is not None
        return record


class ConcreteTaskStageTest(_Base):
    def test_task_stage_names_the_role_and_returns_after_rework(self) -> None:
        release_id = "20261227000002_stage"
        release = self._release("running", release_id=release_id)
        task_id = self._task("Change the app", release_id, 1)
        self._save_release(release)
        self._move(task_id, "running")
        self._watch()
        self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == task_id
                and item.get("stage") == "running"
                and item.get("task_stage") == "execution"
                for item in self._progress(seen, "task")
            )
        )

        with activity.action(
            self.layout,
            actor="requirements writer",
            stage="planning",
            action="write the task specification",
            target="Change the app",
        ):
            pass
        events = self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == task_id
                and item.get("task_stage") == "planning"
                for item in self._progress(seen, "task")
            )
        )
        self.assertEqual(
            self._progress(events, "task")[-1]["stage"], "running"
        )

        with activity.action(
            self.layout,
            actor="coding agent",
            stage="execution",
            action="edit the code",
            target="app.py",
            work="task",
            work_id=task_id,
            title="Change the app",
        ):
            pass
        events = self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == task_id
                and item.get("task_stage") == "execution"
                and item.get("stage") == "running"
                and item is not self._progress(seen, "task")[0]
                for item in self._progress(seen, "task")
            )
        )
        self.assertNotEqual(
            self._progress(events, "task")[-1].get("task_stage"),
            "running",
        )

        with activity.action(
            self.layout,
            actor="reviewer",
            stage="review",
            action="review the task change",
            target="Change the app",
            work="task",
            work_id=task_id,
            title="Change the app",
        ):
            pass
        self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == task_id
                and item.get("task_stage") == "review"
                for item in self._progress(seen, "task")
            )
        )

        self._move(
            task_id,
            "failed",
            result={
                "summary": "review failed",
                "review": {"status": "fail"},
                "failure": {"kind": "review", "message": "fix it"},
            },
        )
        self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == task_id
                and item.get("stage") == "failed"
                and item.get("task_stage") == "failed"
                for item in self._progress(seen, "task")
            )
        )
        self._move(task_id, "pending")
        self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == task_id
                and item.get("stage") == "pending"
                for item in self._progress(seen, "task")
            )
        )
        self._move(task_id, "running")
        events = self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == task_id
                and item.get("stage") == "running"
                and item.get("task_stage") == "execution"
                for item in self._progress(seen, "task")
            )
            and [
                item.get("task_stage")
                for item in self._progress(seen, "task")
                if item.get("id") == task_id
                and item.get("stage") == "running"
            ].count("execution")
            >= 2
        )
        active_stages = [
            item.get("task_stage")
            for item in self._progress(events, "task")
            if item.get("id") == task_id
            and item.get("stage") in {"running", "review"}
        ]
        self.assertTrue(
            all(
                stage in {"planning", "execution", "verification", "review"}
                for stage in active_stages
            ),
            active_stages,
        )
        self.assertNotIn("running", active_stages)


class ResumedTaskStageTest(_Base):
    def test_a_task_resumed_at_qa_or_review_is_reported_at_that_stage(self) -> None:
        release_id = "20261227000004_resume"
        release = self._release("running", release_id=release_id)
        task_id = self._task("Resumed change", release_id, 1)
        self._save_release(release)
        self._move(
            task_id,
            "running",
            result={
                "summary": "resumed",
                "resume_stage": "qa",
                "qa": {"status": "pending"},
            },
        )
        self._watch()
        events = self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == task_id
                and item.get("stage") == "running"
                and item.get("task_stage") == "verification"
                for item in self._progress(seen, "task")
            )
        )
        running = [
            item
            for item in self._progress(events, "task")
            if item.get("id") == task_id
            and item.get("stage") == "running"
        ][-1]
        self.assertEqual(running["task_stage"], "verification")
        self.assertNotIn("executing", running.get("activity", "").lower())

        review_id = "20261227000005_resume_review"
        review_release = self._release("running", release_id=review_id)
        review_task = self._task("Review resumed change", review_id, 1)
        self._save_release(review_release)
        self._move(
            review_task,
            "running",
            result={
                "summary": "resumed review",
                "resume_stage": "review",
                "qa": {"status": "pass"},
            },
        )
        events = self._wait(
            lambda seen: any(
                item.get("work") == "task"
                and item.get("id") == review_task
                and item.get("stage") == "running"
                and item.get("task_stage") == "review"
                for item in self._progress(seen, "task")
            )
        )
        resumed_review = [
            item
            for item in self._progress(events, "task")
            if item.get("id") == review_task
            and item.get("stage") == "running"
        ][-1]
        self.assertEqual(resumed_review["task_stage"], "review")


class SnapshotAndHistoryTest(_Base):
    def _build_release_history(self) -> tuple[str, str, str]:
        release_id = "20261227000003_history"
        release = self._release("planned", release_id=release_id)
        first = self._task("First change", release_id, 1)
        second = self._task("Second change", release_id, 2)
        self._save_release(release)
        release["status"] = "running"
        self._save_release(release)
        self._move(first, "running")
        with activity.action(
            self.layout,
            actor="coding agent",
            stage="execution",
            action="edit the code",
            target="app.py",
            work="task",
            work_id=first,
            title="First change",
        ):
            pass
        with activity.action(
            self.layout,
            actor=activity.ACTOR_RUNTIME,
            stage="verification",
            action="run the verification checks",
            target="First change",
            work="task",
            work_id=first,
            title="First change",
        ):
            pass
        self._move(
            first,
            "done",
            result={"summary": "done", "review": {"status": "pass"}},
        )
        self._move(second, "running")
        with activity.action(
            self.layout,
            actor="coding agent",
            stage="execution",
            action="edit the second change",
            target="app.py",
            work="task",
            work_id=second,
            title="Second change",
        ):
            pass
        with activity.action(
            self.layout,
            actor=activity.ACTOR_RUNTIME,
            stage="verification",
            action="check the second change",
            target="Second change",
            work="task",
            work_id=second,
            title="Second change",
        ):
            pass
        return release_id, first, second

    def test_joining_midway_receives_current_state_counts_and_history(
        self,
    ) -> None:
        release_id, first, second = self._build_release_history()
        snapshot = event_stream._snapshot_frame(
            self.project_id, self.layout
        )
        self.assertEqual(snapshot["event"], "snapshot")
        self.assertEqual(snapshot["project"], self.project_id)
        self.assertEqual(snapshot["release"], release_id)
        self.assertEqual(snapshot["task"], second)
        self.assertEqual(snapshot["work"], "task")
        self.assertEqual(snapshot["stage"], "running")
        self.assertEqual(snapshot["release_stage"], "verification")
        self.assertEqual(snapshot["task_stage"], "verification")
        self.assertEqual(snapshot["tasks_finished"], 1)
        self.assertEqual(snapshot["tasks_total"], 2)
        self.assertEqual(self._counts(release_id), (1, 2))
        task_items = {
            item["id"]: item for item in snapshot["tasks"]
        }
        self.assertEqual(task_items[first]["stage"], "done")
        self.assertEqual(task_items[second]["stage"], "verification")
        release_items = {
            item["id"]: item for item in snapshot["releases"]
        }
        self.assertEqual(release_items[release_id]["stage"], "verification")
        self.assertEqual(release_items[release_id]["finished"], 1)
        self.assertEqual(release_items[release_id]["total"], 2)

        history = snapshot["history"]
        self.assertTrue(history)
        self.assertTrue(
            any(
                item.get("event") == "activity"
                and item.get("action") == "edit the code"
                for item in history
            )
        )
        release_entries = [
            item
            for item in history
            if item.get("event") == "progress"
            and item.get("work") == "release"
        ]
        release_stages = [
            item.get("release_stage") for item in release_entries
        ]
        self.assertEqual(
            release_stages[:3], ["planning", "execution", "verification"]
        )
        self.assertIn("verification", release_stages)
        task_entries = [
            item
            for item in history
            if item.get("event") == "progress"
            and item.get("work") == "task"
        ]
        self.assertTrue(
            {first, second}.issubset(
                {str(item.get("id") or "") for item in task_entries}
            )
        )
        markers = [
            ("activity", "edit the code"),
            ("activity", "run the verification checks"),
            ("activity", "edit the second change"),
            ("activity", "check the second change"),
        ]
        positions = []
        for kind, action in markers:
            index = next(
                index
                for index, item in enumerate(history)
                if item.get("event") == kind
                and item.get("action") == action
            )
            positions.append(index)
        self.assertEqual(positions, sorted(positions))
        self.assertTrue(
            any(
                item.get("history") is True
                and item.get("event") == "progress"
                for item in history
            )
        )
        # The snapshot describes the records at the moment it was made; a
        # later change does not appear in the already-built history.
        self._move(
            second,
            "done",
            result={"summary": "done", "review": {"status": "pass"}},
        )
        later = event_stream._snapshot_frame(self.project_id, self.layout)
        self.assertEqual(later["tasks_finished"], 2)
        self.assertEqual(len(later["history"]), len(history) + 2)

    def test_a_session_stream_joining_midway_receives_release_history(
        self,
    ) -> None:
        release_id, first, second = self._build_release_history()
        events: list[dict[str, Any]] = []
        watch = ProgressWatch(
            self.layout,
            events.append,
            project=self.project_id,
            interval=0.02,
            heartbeat=0.0,
            history_event=True,
        )
        watch.attach()
        history = [
            item for item in events if item.get("event") == "history"
        ]
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["project"], self.project_id)
        self.assertEqual(history[0]["release"], release_id)
        entries = history[0]["entries"]
        self.assertTrue(entries)
        self.assertTrue(
            any(
                item.get("event") == "progress"
                and item.get("work") == "release"
                and item.get("release_stage") == "verification"
                for item in entries
            )
        )
        self.assertTrue(
            any(
                item.get("event") == "activity"
                for item in entries
            )
        )
        self.assertTrue(
            {
                item.get("id")
                for item in entries
                if item.get("event") == "progress"
                and item.get("work") == "task"
            }.issuperset({first, second})
        )

    def test_one_projects_snapshot_carries_no_other_projects_work(self) -> None:
        release_id, _first, second = self._build_release_history()
        other_id = self._project("Elsewhere")
        other_layout = self._layout(other_id)
        other_release_id = "20261227000004_other"
        other_release = self._release(
            "running",
            release_id=other_release_id,
            project_id=other_id,
        )
        release_train.save_release(other_layout, other_release)
        other_task = tasks.create_task(
            other_layout,
            "Their change",
            ["Do it"],
            ["Done"],
            repo_id="main",
            release_id=other_release_id,
            release_class="minor",
            order=1,
            task_id="T-OTHER",
        )
        tasks.update_task(
            other_layout, str(other_task["id"]), status="running"
        )
        snapshot = event_stream._snapshot_frame(
            self.project_id, self.layout
        )
        self.assertEqual(snapshot["release"], release_id)
        self.assertEqual(snapshot["task"], second)
        encoded = str(snapshot)
        self.assertNotIn(other_release_id, encoded)
        self.assertNotIn("T-OTHER", encoded)
        self.assertEqual(snapshot["project"], self.project_id)


class ActionsDuringAuditAndFinalizationTest(_Base):
    def test_actions_begin_end_progress_and_failure_are_reported_live(
        self,
    ) -> None:
        release_id = "20261227000005_actions"
        release = self._release("running", release_id=release_id)
        task_id = self._task("Finished work", release_id, 1)
        self._move(
            task_id,
            "done",
            result={"summary": "done", "review": {"status": "pass"}},
        )
        self._save_release(release)
        self._watch(heartbeat=0.1)

        audit = activity.begin(
            self.layout,
            actor="release auditor",
            stage="release",
            action="audit the change set",
            target="A release",
            work="release",
            work_id=release_id,
            title="A release",
        )
        events = self._wait(
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("id") == audit.id
                and item.get("state") == "running"
                and item.get("actor") == "release auditor"
                and item.get("target") == "A release"
                for item in seen
            )
            and any(
                item.get("event") == "progress"
                and item.get("work") == "release"
                and item.get("release_stage") == "audit"
                for item in seen
            )
            and any(
                item.get("event") == "activity_progress"
                and item.get("id") == audit.id
                and item.get("state") == "running"
                for item in seen
            )
        )
        self.assertTrue(
            any(
                item.get("event") == "activity"
                and item.get("id") == audit.id
                and item.get("state") == "running"
                for item in events
            )
        )
        audit.finish(activity.STATE_COMPLETED, "the change set passed")
        self._wait(
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("id") == audit.id
                and item.get("state") == "completed"
                for item in seen
            )
        )

        failing = activity.begin(
            self.layout,
            actor="coding agent",
            stage="execution",
            action="run a command",
            target="tests",
            work="task",
            work_id=task_id,
            title="Finished work",
        )
        failing.fail("command exited with status 1")
        self._wait(
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("id") == failing.id
                and item.get("state") == "failed"
                and "status 1" in str(item.get("detail") or "")
                for item in seen
            )
        )

        release["status"] = "ready"
        self._save_release(release)
        activity.step(
            self.layout,
            actor=activity.ACTOR_RUNTIME,
            stage="release",
            action="finalize the release versions",
            target="A release",
            work="release",
            work_id=release_id,
            title="A release",
        )
        events = self._wait(
            lambda seen: any(
                item.get("event") == "progress"
                and item.get("work") == "release"
                and item.get("stage") == "ready"
                and item.get("release_stage") == "finalization"
                for item in seen
            )
            and any(
                item.get("event") == "activity"
                and item.get("action") == "finalize the release versions"
                and item.get("actor") == activity.ACTOR_RUNTIME
                for item in seen
            )
        )
        self.assertTrue(
            all(
                item.get("project") == self.project_id
                for item in events
                if item.get("project")
            )
        )


class ClientStatusStagesTest(_Base):
    """The status result the client's block reads states the real stages."""

    def _project_view(self) -> dict[str, Any]:
        project = self.ledger.get_project(self.project_id)
        assert project is not None
        return client_cli.project_view(self.ledger, project)

    def test_a_working_task_reports_its_concrete_stage_and_an_idle_task_none(
        self,
    ) -> None:
        release_id = "20261227000002_status"
        release = self._release("planned", release_id=release_id)
        task = self._task("First change", release_id, 1)
        self._save_release(release)
        view = self._project_view()
        self.assertEqual(view["tasks"][0]["stage"], "")
        self.assertEqual(view["task"]["stage"], "")
        self._move(
            task, "running", started_at="2026-12-27T01:00:00+00:00"
        )
        view = self._project_view()
        self.assertEqual(view["task"]["id"], task)
        self.assertEqual(view["task"]["stage"], "implementing the change")
        self._move(task, "running", result={"resume_stage": "qa"})
        self.assertEqual(
            self._project_view()["task"]["stage"],
            "running the quality checks",
        )
        self._move(task, "review", result={"resume_stage": "review"})
        self.assertEqual(
            self._project_view()["task"]["stage"], "in independent review"
        )
        self._move(
            task, "done", finished_at="2026-12-27T02:00:00+00:00"
        )
        view = self._project_view()
        self.assertEqual(view["task"]["stage"], "")
        self.assertEqual(view["tasks"][0]["stage"], "")

    def test_the_release_reports_each_concrete_stage_from_planning_to_finalization(
        self,
    ) -> None:
        release_id = "20261227000003_stages"
        release = self._release("planned", release_id=release_id)
        task = self._task("First change", release_id, 1)
        self._save_release(release)
        self.assertEqual(
            client_cli.release_view(self.layout)["stage"],
            "planning the release",
        )
        release["status"] = "running"
        self._save_release(release)
        self.assertEqual(
            client_cli.release_view(self.layout)["stage"],
            "working on the release tasks",
        )
        self._move(
            task, "running", started_at="2026-12-27T01:00:00+00:00"
        )
        self.assertEqual(
            client_cli.release_view(self.layout)["stage"],
            "working on the release tasks",
        )
        self._move(task, "running", result={"resume_stage": "qa"})
        self.assertEqual(
            client_cli.release_view(self.layout)["stage"],
            "verifying the release tasks",
        )
        self._move(
            task, "done", finished_at="2026-12-27T02:00:00+00:00"
        )
        activity.step(
            self.layout,
            actor="release auditor",
            stage="audit",
            action="audit the change set",
            target=release_id,
            work="release",
            work_id=release_id,
            title=release["title"],
        )
        self.assertEqual(
            client_cli.release_view(self.layout)["stage"],
            "auditing the change set",
        )
        release["status"] = "finalizing"
        self._save_release(release)
        self.assertEqual(
            client_cli.release_view(self.layout)["stage"],
            "finalizing and publishing the release",
        )


    def test_the_release_reports_its_own_finished_and_total_task_counts(
        self,
    ) -> None:
        release_id = "20261227000004_counts"
        release = self._release("running", release_id=release_id)
        first = self._task("First change", release_id, 1)
        self._task("Second change", release_id, 2)
        self._save_release(release)
        view = client_cli.release_view(self.layout)
        assert view is not None
        self.assertEqual((view["finished"], view["total"]), (0, 2))
        self._move(
            first,
            "done",
            finished_at="2026-12-27T02:00:00+00:00",
            result={"summary": "done", "review": {"status": "pass"}},
        )
        view = client_cli.release_view(self.layout)
        assert view is not None
        self.assertEqual((view["finished"], view["total"]), (1, 2))


class StreamProjectNameTest(_Base):
    """Every stream frame names the project so the block shows its name."""

    def test_every_stream_frame_names_its_project(self) -> None:
        attribution = event_stream._Attribution(
            {self.project_id: self.layout},
            {self.project_id: "Live reporting"},
        )
        activity_frame = attribution.frame(
            {
                "event": "activity",
                "project": self.project_id,
                "actor": "runtime",
                "action": "do the work",
                "state": "completed",
            }
        )
        self.assertEqual(activity_frame["project"], self.project_id)
        self.assertEqual(activity_frame["name"], "Live reporting")
        snapshot = attribution.frame(
            event_stream._snapshot_frame(self.project_id, self.layout)
        )
        self.assertEqual(snapshot["project"], self.project_id)
        self.assertEqual(snapshot["name"], "Live reporting")


class SharedOrdinaryWordingTest(_Base):
    """One ordinary wording per stage and role is shared by the screen and the answers."""

    def _screen_task_stage(self) -> str:
        project = self.ledger.get_project(self.project_id)
        assert project is not None
        view = client_cli.project_view(self.ledger, project)
        task = view.get("task") or {}
        return str(task.get("stage") or "")

    def _assert_task_stage(self, stage: str, expected: str) -> None:
        state = work_state.state(self.layout)
        self.assertEqual(state["task_stage"], stage)
        self.assertEqual(state["task_stage_words"], expected)
        self.assertEqual(self._screen_task_stage(), expected)
        self.assertIn(
            f"Task stage: {stage} — {expected}",
            work_state.render(self.layout),
        )
        self.assertNotEqual(expected, stage)
        self.assertNotIn("_", expected)
        self.assertNotIn("acceptance", expected.casefold())
        self.assertNotIn("quality review", expected.casefold())

    def test_every_concrete_task_stage_reads_one_shared_ordinary_word(
        self,
    ) -> None:
        release_id = "20261227000005_task_words"
        release = self._release("running", release_id=release_id)
        task_title = "First change"
        task = self._task(task_title, release_id, 1)
        self._save_release(release)
        self._move(task, "running", result={})
        self._assert_task_stage("execution", "implementing the change")
        self._move(task, "running", result={"resume_stage": "qa"})
        self._assert_task_stage("verification", "running the quality checks")
        self._move(task, "review", result={})
        self._assert_task_stage("review", "in independent review")
        self._move(task, "running", result={})
        activity.step(
            self.layout,
            actor="requirements writer",
            stage="planning",
            action="write the task requirements",
            target=task_title,
            work="task",
            work_id=task,
            title=task_title,
        )
        self._assert_task_stage("planning", "writing the task requirements")

    def _assert_release_stage(self, stage: str, expected: str) -> None:
        state = work_state.state(self.layout)
        self.assertEqual(state["release_stage"], stage)
        self.assertEqual(state["release_stage_words"], expected)
        view = client_cli.release_view(self.layout)
        assert view is not None
        self.assertEqual(view["stage"], expected)
        self.assertIn(
            f"Release stage: {stage} — {expected}",
            work_state.render(self.layout),
        )
        self.assertNotEqual(expected, stage)
        self.assertNotIn("_", expected)

    def test_every_concrete_release_stage_reads_one_shared_ordinary_word(
        self,
    ) -> None:
        release_id = "20261227000006_release_words"
        release = self._release("planned", release_id=release_id)
        task = self._task("First change", release_id, 1)
        self._save_release(release)
        self._assert_release_stage("planning", "planning the release")
        release["status"] = "running"
        self._save_release(release)
        self._move(task, "running", result={})
        self._assert_release_stage("execution", "working on the release tasks")
        self._move(task, "running", result={"resume_stage": "qa"})
        self._assert_release_stage(
            "verification", "verifying the release tasks"
        )
        self._move(
            task,
            "done",
            finished_at="2026-12-27T02:00:00+00:00",
            result={"summary": "done", "review": {"status": "pass"}},
        )
        activity.step(
            self.layout,
            actor="release auditor",
            stage="release",
            action="audit the change set",
            target=release_id,
            work="release",
            work_id=release_id,
            title=release["title"],
        )
        self._assert_release_stage("audit", "auditing the change set")
        release["status"] = "finalizing"
        self._save_release(release)
        self._assert_release_stage(
            "finalization", "finalizing and publishing the release"
        )

    def test_every_working_role_reads_in_ordinary_words(self) -> None:
        self._save_release(self._release("running"))
        roles = {
            "coding agent": ("execution", "the coder"),
            "reviewer": ("review", "the reviewer"),
            "planner": ("planning", "the planner"),
            "requirements writer": ("planning", "the requirements writer"),
            "release auditor": ("release", "the release auditor"),
            "release finalizer": ("release", "the release finalizer"),
            "product agent": ("product", "the product planner"),
            activity.ACTOR_RUNTIME: ("verification", "the engine"),
        }
        for actor, (stage, ordinary) in roles.items():
            with self.subTest(actor=actor):
                with activity.action(
                    self.layout,
                    actor=actor,
                    stage=stage,
                    action="check the app.py change",
                    target="app.py",
                    work="task",
                    work_id="t1",
                    title="The task",
                ):
                    state = work_state.state(self.layout)
                    working = state["working"]
                    assert working is not None
                    self.assertEqual(working["actor_words"], ordinary)
                    line = next(
                        row
                        for row in work_state.render(self.layout).splitlines()
                        if row.startswith("Working now:")
                    )
                    self.assertEqual(
                        line,
                        f"Working now: {ordinary} — check the app.py change",
                    )
                    self.assertNotEqual(ordinary.casefold(), actor.casefold())
                    self.assertNotIn("_", ordinary)
                    if actor not in ordinary:
                        self.assertNotIn(actor, line)


if __name__ == "__main__":
    unittest.main()
