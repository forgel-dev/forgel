from __future__ import annotations

import io
import json
import os
import tempfile
import threading
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from typing import Any, Sequence
from unittest.mock import patch

from forgel import entry, project_resolution, release_train, tasks
from forgel.agent import load_history
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.live import LiveSession, LiveSessionError, open_session
from forgel.model import ModelMessage, ScriptedModelClient
from forgel.program_manifest import set_entries
from forgel.projects import create_project

REPO_ROOT = Path(__file__).resolve().parents[1]
CLASSIFY_MARKER = "You classify the owner's message"


def _answer(text: str) -> str:
    return json.dumps({"kind": "answer", "reply": text})


def _classifying(messages: Sequence[ModelMessage]) -> bool:
    return bool(
        messages
        and messages[0].role == "system"
        and CLASSIFY_MARKER in messages[0].content
    )


class _GatedClient:
    """Hold the first answer until the test lets it go on."""

    def __init__(self, answer: str) -> None:
        self.answer = answer
        self.release = threading.Event()

    def complete(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ) -> str:
        if _classifying(messages):
            return json.dumps({"kind": "question"})
        self.release.wait(timeout=30)
        return self.answer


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
        self.project_id = self._project("Live")

    # ----------------------------------------------------------- test setup

    def _project(self, name: str) -> str:
        project_id = create_project(
            self.settings, self.ledger, name, "A brief.", mode="brownfield"
        )
        project = self.ledger.get_project(project_id)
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
        (repo / "README.md").write_text("# app\n", encoding="utf-8")
        return project_id

    def _layout(self, project_id: str = "") -> ProjectLayout:
        project = self.ledger.get_project(project_id or self.project_id)
        assert project is not None
        return ProjectLayout.detect(project["workspace"])

    def _task(self, title: str = "A change", project_id: str = "") -> str:
        layout = self._layout(project_id)
        task = tasks.create_task(
            layout,
            title,
            ["The change is made"],
            ["The change is visible"],
        )
        return str(task["id"])

    def _move(
        self, task_id: str, status: str, project_id: str = "", **extra: Any
    ) -> None:
        tasks.update_task(
            self._layout(project_id), task_id, status=status, **extra
        )

    def _accept(self, task_id: str, project_id: str = "") -> None:
        self._move(
            task_id,
            "done",
            project_id,
            result={
                "summary": "the change is made",
                "acceptance": {
                    "status": "accepted",
                    "actor": "owner",
                    "at": "2026-12-07T00:00:00+00:00",
                    "notes": "",
                },
            },
        )

    def _release(
        self,
        status: str = "planned",
        title: str = "A release",
        project_id: str = "",
    ) -> dict[str, Any]:
        return {
            "id": "20261207000000000000_a-release",
            "project": project_id or self.project_id,
            "title": title,
            "request": title,
            "release_class": "minor",
            "plan_id": "",
            "created_at": "2026-12-07T00:00:00+00:00",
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

    def _stage_release(self, release: dict[str, Any], status: str) -> None:
        release["status"] = status
        release_train.save_release(
            self._layout(str(release["project"])), release
        )

    # ------------------------------------------------------- session helpers

    def _open(
        self,
        project_id: str = "",
        client: Any = None,
        progress: bool = True,
        session: str = "local",
    ) -> LiveSession:
        return open_session(
            self.settings,
            self.ledger,
            project_id or self.project_id,
            session=session,
            client=client if client is not None else ScriptedModelClient([]),
            progress=progress,
        )

    def _next(self, session: LiveSession) -> dict[str, Any]:
        event = session.next_event(timeout=30)
        self.assertIsNotNone(event, "the session ended before the work did")
        return event

    def _drain(self, session: LiveSession) -> list[dict[str, Any]]:
        events: list[dict[str, Any]] = []
        while True:
            event = session.next_event(timeout=30)
            if event is None:
                return events
            events.append(event)

    def _until(
        self,
        session: LiveSession,
        *expected: str,
        journal: list[dict[str, Any]] | None = None,
    ) -> list[dict[str, Any]]:
        """Read until an event of each expected kind arrived, in that order."""

        events: list[dict[str, Any]] = []
        remaining = list(expected)
        while remaining:
            event = self._next(session)
            events.append(event)
            if event["event"] == remaining[0]:
                remaining.pop(0)
        if journal is not None:
            journal.extend(events)
        return events

    def _quiet(self, session: LiveSession, seconds: float = 0.8) -> None:
        with self.assertRaises(TimeoutError):
            session.next_event(timeout=seconds)

    def _finish(self, session: LiveSession) -> list[dict[str, Any]]:
        session.close()
        return self._drain(session)

    @staticmethod
    def _progress(events: list[dict[str, Any]]) -> list[dict[str, Any]]:
        return [item for item in events if item["event"] == "progress"]

    def _stages(self, events: list[dict[str, Any]]) -> list[str]:
        return [item["stage"] for item in self._progress(events)]


class TaskProgressTest(_Base):
    def test_a_running_task_reports_its_stage_before_the_work_finishes(
        self,
    ) -> None:
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        task_id = self._task("Write the report")

        self._move(task_id, "running")
        report = self._until(session, "progress")[-1]
        self.assertEqual(report["work"], "task")
        self.assertEqual(report["id"], task_id)
        self.assertEqual(report["project"], self.project_id)
        self.assertEqual(report["stage"], "running")
        self.assertEqual(report["activity"], "implementing the change")
        self.assertFalse(report["final"])
        self.assertIn("Write the report", report["text"])

        self._move(task_id, "review")
        reviewed = self._until(session, "progress")[-1]
        self.assertEqual(reviewed["stage"], "review")
        self.assertFalse(reviewed["final"])
        self._finish(session)

    def test_the_recorded_final_state_is_reported_once_and_ends_the_task(
        self,
    ) -> None:
        session = self._open()
        self._next(session)
        task_id = self._task()
        self._move(task_id, "running")
        self._until(session, "progress")
        self._accept(task_id)

        ended = self._until(session, "progress")[-1]
        self.assertEqual(ended["stage"], "done")
        self.assertTrue(ended["final"])
        # Nothing further is said about the task, and the work is idle again.
        after = self._until(session, "idle")
        self.assertEqual(self._progress(after), [])
        self._quiet(session)
        self.assertEqual(
            [
                item
                for item in self._finish(session)
                if item["event"] == "progress"
            ],
            [],
        )

    def test_every_reported_stage_is_a_state_the_task_recorded(self) -> None:
        session = self._open()
        self._next(session)
        layout = self._layout()
        task_id = self._task()
        for status in ("running", "review"):
            self._move(task_id, status)
            reported = self._until(session, "progress")[-1]
            record = tasks.get_task(layout, task_id)
            assert record is not None
            recorded = [item["status"] for item in tasks.state_history(record)]
            self.assertEqual(reported["stage"], status)
            self.assertIn(reported["stage"], recorded)
            self.assertEqual(record["status"], reported["stage"])
        self._accept(task_id)
        ended = self._until(session, "progress")[-1]
        record = tasks.get_task(layout, task_id)
        assert record is not None
        self.assertEqual(ended["stage"], record["status"])
        self.assertTrue(ended["final"])
        self._until(session, "idle")
        self._finish(session)

    def test_a_task_that_was_already_running_is_reported_at_the_stage_reached(
        self,
    ) -> None:
        task_id = self._task()
        self._move(task_id, "running")
        self._move(task_id, "review")

        session = self._open()
        first = self._next(session)
        self.assertEqual(first["event"], "progress")
        self.assertEqual(first["stage"], "review")
        self.assertFalse(first["final"])

        self._accept(task_id)
        ended = self._until(session, "progress")[-1]
        self.assertEqual(ended["stage"], "done")
        self.assertTrue(ended["final"])
        self._until(session, "idle")
        events = [first, ended] + self._finish(session)
        self.assertNotIn("running", self._stages(events))
        self.assertEqual(self._stages(events), ["review", "done"])

    def test_a_failed_task_is_reported_as_failed(self) -> None:
        session = self._open()
        self._next(session)
        task_id = self._task()
        self._move(task_id, "running")
        self._until(session, "progress")
        self._move(task_id, "failed", result={"summary": "the change failed"})

        ended = self._until(session, "progress")[-1]
        self.assertEqual(ended["stage"], "failed")
        self.assertTrue(ended["final"])
        self._until(session, "idle")
        self._finish(session)


class ReleaseProgressTest(_Base):
    def test_every_stage_of_a_running_release_is_reported(self) -> None:
        release = self._release("running")
        release_train.save_release(self._layout(), release)

        session = self._open()
        first = self._next(session)
        self.assertEqual(first["event"], "progress")
        self.assertEqual(first["work"], "release")
        self.assertEqual(first["id"], release["id"])
        self.assertEqual(first["stage"], "running")
        self.assertFalse(first["final"])

        for status in ("ready", "finalizing"):
            self._stage_release(release, status)
            report = self._until(session, "progress")[-1]
            self.assertEqual(report["stage"], status)
            self.assertFalse(report["final"])
        self._stage_release(release, "released")
        ended = self._until(session, "progress")[-1]
        self.assertEqual(ended["stage"], "released")
        self.assertEqual(ended["activity"], "published")
        self.assertTrue(ended["final"])

        after = self._until(session, "idle")
        self.assertEqual(self._progress(after), [])
        self._quiet(session)
        self.assertEqual(
            [
                item
                for item in self._finish(session)
                if item["event"] == "progress"
            ],
            [],
        )

    def test_a_release_that_is_not_published_reports_that_state(self) -> None:
        release = self._release("running")
        release_train.save_release(self._layout(), release)
        session = self._open()
        self._next(session)
        self._stage_release(release, "failed")

        failed = self._until(session, "progress")[-1]
        self.assertEqual(failed["stage"], "failed")
        self.assertEqual(failed["activity"], "not published")
        self.assertFalse(failed["final"])
        self.assertEqual(self._next(session)["event"], "idle")
        self._finish(session)

    def test_no_release_stage_is_reported_when_no_release_runs(self) -> None:
        release = self._release("planned")
        release_train.save_release(self._layout(), release)

        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        self._quiet(session)
        self.assertEqual(self._progress(self._finish(session)), [])

    def test_a_task_and_its_release_share_one_order(self) -> None:
        task_id = self._task()
        release = self._release("planned")
        release_train.save_release(self._layout(), release)

        session = self._open()
        events = self._until(session, "idle")
        self._move(task_id, "running")
        events += self._until(session, "progress")
        self._accept(task_id)
        events += self._until(session, "idle")
        self._stage_release(release, "running")
        events += self._until(session, "progress")
        self._stage_release(release, "released")
        events += self._until(session, "progress")
        self._until(session, "idle")
        events += self._finish(session)

        self.assertEqual(
            [
                (item["work"], item["stage"], item["final"])
                for item in self._progress(events)
            ],
            [
                ("task", "running", False),
                ("task", "done", True),
                ("release", "running", False),
                ("release", "released", True),
            ],
        )


class IdleProgressTest(_Base):
    def test_a_follower_that_starts_with_nothing_running_is_told_it_is_idle(
        self,
    ) -> None:
        session = self._open()
        first = self._next(session)
        self.assertEqual(first["event"], "idle")
        self.assertEqual(first["project"], self.project_id)
        self.assertTrue(first["text"])
        self._finish(session)

    def test_the_last_work_finishing_is_followed_by_idleness_again(self) -> None:
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        task_id = self._task()
        self._move(task_id, "running")
        self._until(session, "progress")
        self._accept(task_id)
        self._until(session, "progress")
        self.assertEqual(self._next(session)["event"], "idle")
        self._finish(session)


class ProjectScopeTest(_Base):
    def test_another_projects_work_is_never_reported(self) -> None:
        other = self._project("Elsewhere")
        other_task = self._task("Their change", project_id=other)
        other_layout = self._layout(other)
        tasks.update_task(other_layout, other_task, status="running")
        other_release = self._release("running", project_id=other)
        release_train.save_release(other_layout, other_release)

        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        mine = self._task()
        self._move(mine, "running")
        events = self._until(session, "progress")
        self._quiet(session)
        events += self._finish(session)

        reports = self._progress(events)
        self.assertTrue(reports)
        self.assertEqual(
            {item["project"] for item in reports}, {self.project_id}
        )
        self.assertEqual({item["id"] for item in reports}, {mine})
        self.assertNotIn(other_task, json.dumps(events))
        self.assertNotIn(other_release["id"], json.dumps(events))


class ReaderIndependenceTest(_Base):
    def _work(
        self, progress: bool, follow: bool, name: str, project_id: str = ""
    ) -> dict[str, Any]:
        """Send one request and work one task while a caller follows or not.

        A project keeps one conversation stream for every run in it, so a run
        reads the turns from where its own run began: what a run that ran
        before it produced belongs to that run, never to this one.
        """

        layout = self._layout(project_id)
        began = len(load_history(layout))
        session = self._open(
            project_id=project_id,
            client=ScriptedModelClient([_answer("The answer.")]),
            progress=progress,
            session=name,
        )
        task_id = self._task("A change", project_id=project_id)
        request = session.send("what is this?")
        events: list[dict[str, Any]] = []
        if follow:
            while True:
                event = self._next(session)
                events.append(event)
                if event["event"] == "text":
                    break
        self._move(task_id, "running", project_id)
        if follow:
            self._until(session, "progress", journal=events)
        self._accept(task_id, project_id)
        if follow:
            self._until(session, "idle", journal=events)
        events += self._finish(session)

        record = tasks.get_task(layout, task_id)
        assert record is not None
        history = load_history(layout)[began:]
        return {
            "request": request,
            "states": [item["status"] for item in tasks.state_history(record)],
            "result": record.get("result"),
            "answer": [
                turn["text"] for turn in history if turn["role"] == "assistant"
            ],
            "asked": [
                turn["text"] for turn in history if turn["role"] == "user"
            ],
            "outcomes": [
                item["outcome"]
                for item in events
                if item["event"] == "outcome"
            ],
        }

    def test_the_same_work_is_recorded_whether_or_not_progress_was_followed(
        self,
    ) -> None:
        followed = self._work(progress=True, follow=True, name="followed")
        unfollowed = self._work(progress=False, follow=False, name="unfollowed")
        self.assertEqual(followed["states"], ["pending", "running", "done"])
        self.assertEqual(followed["states"], unfollowed["states"])
        self.assertEqual(followed["result"], unfollowed["result"])
        self.assertEqual(followed["answer"], unfollowed["answer"])
        self.assertEqual(followed["asked"], unfollowed["asked"])
        self.assertEqual(followed["outcomes"], ["completed"])

    def test_neither_run_reads_a_duplicate_or_a_missing_turn(self) -> None:
        # Both runs work in the one project, one after the other, and each of
        # them produced exactly one question and one answer of its own.
        followed = self._work(progress=True, follow=True, name="read-first")
        unfollowed = self._work(
            progress=False, follow=False, name="read-second"
        )
        for run in (followed, unfollowed):
            self.assertEqual(run["asked"], ["what is this?"])
            self.assertEqual(run["answer"], ["The answer."])
            self.assertEqual(run["outcomes"], ["completed"])
        self.assertEqual(followed["asked"], unfollowed["asked"])
        self.assertEqual(followed["answer"], unfollowed["answer"])

    def test_a_caller_that_stops_following_does_not_change_the_work(self) -> None:
        followed = self._work(progress=True, follow=True, name="kept")
        stopped = self._work(progress=True, follow=False, name="stopped")
        self.assertEqual(followed["states"], stopped["states"])
        self.assertEqual(followed["result"], stopped["result"])
        self.assertEqual(followed["answer"], stopped["answer"])
        self.assertEqual(followed["asked"], stopped["asked"])
        self.assertEqual(followed["outcomes"], stopped["outcomes"])

    def test_a_message_sent_while_work_runs_keeps_the_progress_order(self) -> None:
        client = _GatedClient(_answer("The first answer."))
        session = self._open(client=client, progress=True)
        self.assertEqual(self._next(session)["event"], "idle")
        task_id = self._task()
        first = session.send("the first question")
        events = [self._next(session)]
        self.assertEqual(events[0]["event"], "request")
        self._move(task_id, "running")
        self.assertEqual(
            self._until(session, "progress", journal=events)[-1]["stage"],
            "running",
        )

        second = session.send("a message sent while the work runs")
        queued = self._until(session, "request", journal=events)[-1]
        self.assertEqual(queued["request"], second)

        self._accept(task_id)
        self._until(session, "progress", journal=events)
        self._until(session, "idle", journal=events)
        client.release.set()
        self._until(session, "outcome", journal=events)
        self._until(session, "outcome", journal=events)
        events += self._finish(session)

        ended = [item for item in events if item["event"] == "progress"][-1]
        self.assertEqual(ended["stage"], "done")
        self.assertTrue(ended["final"])
        outcomes = [item for item in events if item["event"] == "outcome"]
        self.assertEqual(
            [item["request"] for item in outcomes], [first, second]
        )
        self.assertEqual(
            [
                item["stage"]
                for item in self._progress(events)
                if item["id"] == task_id
            ],
            ["running", "done"],
        )


class LiveCommandProgressTest(_Base):
    def _live(self, *flags: str, stdin: str) -> list[dict[str, Any]]:
        (self.home / "model-script.json").write_text(
            json.dumps({"responses": [_answer("It is an app.")]}),
            encoding="utf-8",
        )
        out = io.StringIO()
        environment = {
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_MODEL_API_KEY": "",
            "FORGEL_PEAK_POLICY": "always",
        }
        with patch.dict(os.environ, environment, clear=False):
            with patch("sys.stdin", io.StringIO(stdin)):
                with redirect_stdout(out):
                    code = entry.main(
                        [
                            "live",
                            "--project",
                            self.project_id,
                            "--home",
                            str(self.home),
                            *flags,
                        ]
                    )
        self.assertEqual(code, 0)
        return [
            json.loads(line)
            for line in out.getvalue().splitlines()
            if line.strip()
        ]

    def test_the_following_stream_opens_with_the_stage_reached(self) -> None:
        task_id = self._task("A change")
        self._move(task_id, "running")
        self._move(task_id, "review")
        events = self._live(
            "--progress",
            stdin='{"action": "send", "text": "what is this?"}\n',
        )
        self.assertEqual(events[0]["event"], "progress")
        self.assertEqual(events[0]["stage"], "review")
        self.assertEqual(events[0]["project"], self.project_id)
        kinds = [item["event"] for item in events]
        self.assertIn("request", kinds)
        self.assertIn("text", kinds)
        self.assertIn("outcome", kinds)

    def test_the_stream_without_following_keeps_its_events(self) -> None:
        events = self._live(
            stdin='{"action": "send", "text": "what is this?"}\n'
        )
        kinds = [item["event"] for item in events]
        self.assertEqual(kinds[0], "request")
        self.assertNotIn("progress", kinds)
        self.assertNotIn("idle", kinds)
        self.assertEqual(kinds[-1], "outcome")


class AllProjectsStreamTest(_Base):
    """A reader asks for every project's messages, each stating its project."""

    def _open_all(self, session: str = "all") -> LiveSession:
        return open_session(
            self.settings,
            self.ledger,
            "",
            session=session,
            client=ScriptedModelClient([]),
        )

    def _move_in(
        self, project_id: str, task_id: str, status: str
    ) -> None:
        tasks.update_task(self._layout(project_id), task_id, status=status)

    def _running_task(self, title: str, project_id: str = "") -> str:
        task_id = self._task(title, project_id=project_id)
        self._move_in(project_id or self.project_id, task_id, "running")
        return task_id

    def test_all_projects_carries_more_than_one_project_s_work(self) -> None:
        other = self._project("Elsewhere")
        mine = self._running_task("My change")
        theirs = self._running_task("Their change", project_id=other)

        session = self._open_all()
        events = [self._next(session), self._next(session)]
        session.close()
        events += self._drain(session)

        reports = self._progress(events)
        self.assertEqual(
            {item["project"] for item in reports},
            {self.project_id, other},
        )
        self.assertEqual({item["id"] for item in reports}, {mine, theirs})
        self.assertTrue(all("project" in item for item in events))

    def test_one_named_project_carries_no_other_project_s_work(self) -> None:
        other = self._project("Elsewhere")
        theirs = self._running_task("Their change", project_id=other)
        mine = self._running_task("My change")

        session = self._open()
        events = self._until(session, "progress")
        self._quiet(session)
        session.close()
        events += self._drain(session)

        reports = self._progress(events)
        self.assertEqual(
            {item["project"] for item in reports}, {self.project_id}
        )
        self.assertEqual({item["id"] for item in reports}, {mine})
        self.assertNotIn(theirs, json.dumps(events))

    def test_all_projects_is_not_only_the_engine_s_active_project(self) -> None:
        other = self._project("Elsewhere")
        self._running_task("My change")
        self._running_task("Their change", project_id=other)
        active = project_resolution.active_project(self.ledger)
        self.assertIsNotNone(active)
        assert active is not None

        session = self._open_all()
        events = [self._next(session), self._next(session)]
        session.close()
        events += self._drain(session)

        projects = {item["project"] for item in self._progress(events)}
        self.assertIn(active["id"], projects)
        self.assertTrue(
            projects - {active["id"]},
            "the stream named only the project the engine is working on",
        )

    def test_nothing_runs_is_stated_before_any_work_and_after_the_last(
        self,
    ) -> None:
        other = self._project("Elsewhere")
        session = self._open_all()
        first = self._next(session)
        self.assertEqual(first["event"], "idle")
        self.assertEqual(first["project"], "")
        self.assertTrue(first["text"])
        self._quiet(session)

        mine = self._running_task("My change")
        self._until(session, "progress")
        theirs = self._running_task("Their change", project_id=other)
        self._until(session, "progress")

        self._accept(mine)
        self._until(session, "progress")
        # The other project still works, so nothing is said about idleness.
        self._quiet(session)

        self._move_in(other, theirs, "done")
        ended = self._until(session, "progress")[-1]
        self.assertTrue(ended["final"])
        self.assertEqual(ended["project"], other)
        last = self._next(session)
        self.assertEqual(last["event"], "idle")
        self.assertEqual(last["project"], "")
        session.close()
        self._drain(session)

    def test_reading_all_projects_changes_nothing(self) -> None:
        other = self._project("Elsewhere")
        mine = self._running_task("My change")
        self.ledger.set_session(0, other)
        before_active = project_resolution.active_project(self.ledger)
        before_task = tasks.get_task(self._layout(), mine)
        before_session = self.ledger.get_session(0)

        session = self._open_all()
        report = self._until(session, "progress")[-1]
        self.assertEqual(report["project"], self.project_id)
        session.close()
        self._drain(session)

        after_active = project_resolution.active_project(self.ledger)
        self.assertEqual(
            (before_active or {}).get("id"),
            (after_active or {}).get("id"),
        )
        self.assertEqual(self.ledger.get_session(0), before_session)
        self.assertEqual(self.ledger.get_session(0), other)
        self.assertEqual(tasks.get_task(self._layout(), mine), before_task)

    def test_an_all_projects_stream_takes_no_message_of_its_own(self) -> None:
        session = self._open_all()
        self._next(session)
        with self.assertRaises(LiveSessionError):
            session.send("what is this?")
        with self.assertRaises(LiveSessionError):
            session.decide("p1")
        session.close()
        self._drain(session)


class AllProjectsCommandTest(_Base):
    """The command with no project names every project and states its own."""

    def _live_all(self) -> list[dict[str, Any]]:
        out = io.StringIO()
        environment = {
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_MODEL_API_KEY": "",
            "FORGEL_PEAK_POLICY": "always",
        }
        with patch.dict(os.environ, environment, clear=False):
            with patch("sys.stdin", io.StringIO("")):
                with redirect_stdout(out):
                    code = entry.main(
                        ["live", "--home", str(self.home)]
                    )
        self.assertEqual(code, 0)
        return [
            json.loads(line)
            for line in out.getvalue().splitlines()
            if line.strip()
        ]

    def test_the_command_without_a_project_streams_every_project(self) -> None:
        other = self._project("Elsewhere")
        mine = self._task("My change")
        self._move(mine, "running")
        theirs = self._task("Their change", project_id=other)
        tasks.update_task(self._layout(other), theirs, status="running")

        events = self._live_all()
        self.assertEqual(
            [item["event"] for item in events], ["progress", "progress"]
        )
        self.assertEqual(
            {item["project"] for item in events},
            {self.project_id, other},
        )
        self.assertEqual({item["id"] for item in events}, {mine, theirs})

    def test_the_command_without_a_project_states_that_nothing_runs(self) -> None:
        events = self._live_all()
        self.assertEqual([item["event"] for item in events], ["idle"])
        self.assertEqual(events[0]["project"], "")
        self.assertTrue(events[0]["text"])

    def test_the_command_reports_an_unknown_project_and_writes_no_event(
        self,
    ) -> None:
        out = io.StringIO()
        errors = io.StringIO()
        environment = {
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_MODEL_API_KEY": "",
            "FORGEL_PEAK_POLICY": "always",
        }
        with patch.dict(os.environ, environment, clear=False):
            with patch("sys.stdin", io.StringIO("")):
                with redirect_stdout(out), redirect_stderr(errors):
                    code = entry.main(
                        [
                            "live",
                            "--project",
                            "missing-project",
                            "--home",
                            str(self.home),
                        ]
                    )
        self.assertNotEqual(code, 0)
        events = [
            json.loads(line)
            for line in out.getvalue().splitlines()
            if line.strip()
        ]
        self.assertEqual(len(events), 1)
        self.assertFalse(events[0]["ok"])
        self.assertIn("unknown project", events[0]["error"])
        self.assertNotIn("event", events[0])
        self.assertIn("unknown project", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
