from __future__ import annotations

import json
import subprocess
import tempfile
import threading
import time
import unittest
from pathlib import Path
from typing import Any, Callable
from unittest.mock import patch

from forgel import activity, release_train, tasks
from forgel.agent import ProjectAgent
from forgel.artifacts import write_text
from forgel.coding_agent import CodingAgent
from forgel.config import Settings
from forgel.environment import Environment, render_environment
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.live import LiveSession, open_session
from forgel.model import ModelError, ScriptedModelClient
from forgel.planner import plan_project
from forgel.prerelease import finalize_versions
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.progress import ProgressWatch
from forgel.release_train import (
    audit_release,
    list_releases,
    load_release,
    plan_release,
    save_release,
)
from forgel.task_qa import run_task_qa
from forgel.task_review import run_task_review

REPO_ROOT = Path(__file__).resolve().parents[1]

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

CRITIC = {"sufficient": True, "findings": []}


def _spec_for(intent: dict[str, Any]) -> dict[str, Any]:
    return {
        "problem": intent.get("summary") or intent["title"],
        "outcome": "The intended outcome is observable.",
        "scope": ["the change described by the intent"],
        "non_goals": [],
        "requirements": [f"Deliver: {intent['title']}"],
        "acceptance": ["The outcome is observable"],
        "constraints": [],
        "assumptions": [],
        "risks": [],
    }


PASS_AUDIT = json.dumps(
    {
        "verdict": "pass",
        "summary": "The change set is clean.",
        "findings": [],
        "coverage": [],
    }
)

GATE_AGREE = json.dumps(
    {
        "decision": "agree",
        "reason": "The audit result is correct.",
        "errors": [],
    }
)

PASS_REVIEW = json.dumps(
    {
        "verdict": "pass",
        "summary": "The change implements the requirements.",
        "requirements": [
            {"requirement": "It is done", "verdict": "pass", "note": ""}
        ],
        "blocking": [],
    }
)

ANSWER = json.dumps({"kind": "answer", "reply": "The answer."})


def _git(cwd: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=True,
    )
    return completed.stdout.strip()


class _FlakyClient:
    """Fail the first call, then answer the next one."""

    def __init__(self, reply: str) -> None:
        self.reply = reply
        self.calls = 0

    def complete(self, messages: Any, model: str | None = None) -> str:
        self.calls += 1
        if self.calls == 1:
            raise ModelError("transient transport failure")
        return self.reply


class _BlockingClient:
    """Hold the model call until a follower observed the earlier steps."""

    def __init__(
        self,
        client: Any,
        entered: threading.Event,
        proceed: threading.Event,
    ) -> None:
        self.client = client
        self.entered = entered
        self.proceed = proceed

    def complete(self, messages: Any, model: str | None = None) -> str:
        self.entered.set()
        if not self.proceed.wait(30):
            raise AssertionError("the follower never released the model call")
        return self.client.complete(messages, model=model)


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
            task_qa=True,
            task_review=True,
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        self.project_id = self._project("Activity")
        self.project = self.ledger.get_project(self.project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])
        self.repo = self.layout.repo_path("main")
        write_text(self.repo / "app.py", "value = 1\n")
        write_text(self.repo / ".gitignore", ".forgel/\n")
        _git(self.repo, "init", "-q", "-b", "main")
        _git(self.repo, "config", "user.name", "T")
        _git(self.repo, "config", "user.email", "t@example.com")
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "-m", "initial")
        write_text(
            self.layout.control / "environment.yaml",
            render_environment(Environment(image="python:3.12-slim")),
        )

    def _project(self, name: str) -> str:
        project_id = create_project(
            self.settings,
            self.ledger,
            name,
            "A demo project.",
            mode="brownfield",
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
        return project_id

    def _task(
        self,
        title: str = "A change",
        *,
        status: str = "pending",
        test_command: list[str] | None = None,
        release_id: str = "",
        release_class: str = "",
        result: dict[str, Any] | None = None,
        project_id: str = "",
    ) -> dict[str, Any]:
        layout = (
            ProjectLayout.detect(
                str(
                    (self.ledger.get_project(project_id) or self.project)[
                        "workspace"
                    ]
                )
            )
            if project_id
            else self.layout
        )
        task = tasks.create_task(
            layout,
            title,
            ["Do it"],
            ["It is done"],
            repo_id="main",
            test_command=list(test_command or []),
            release_id=release_id,
            release_class=release_class,
        )
        if status != "pending" or result is not None:
            tasks.update_task(
                layout,
                str(task["id"]),
                status=status,
                result=dict(result or {}),
            )
        stored = tasks.get_task(layout, str(task["id"]))
        assert stored is not None
        return stored

    def _release(
        self,
        release_id: str = "20261214000000_activity",
        title: str = "The activity release",
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        sha = _git(self.repo, "rev-parse", "HEAD")
        task = self._task(
            title,
            status="done",
            release_id=release_id,
            release_class="minor",
            result={
                "acceptance": {
                    "status": "accepted",
                    "actor": "auto",
                    "at": "2026-12-14T00:00:00+00:00",
                    "notes": "",
                },
                "files_changed": [],
                "git": {"base": sha, "head": sha},
                "qa": {"status": "pass"},
                "review": {"status": "pass"},
            },
        )
        release = plan_release(
            self.layout,
            self.project,
            release_id,
            title=title,
            request=title,
            release_class="minor",
            task_items=[task],
            ledger=self.ledger,
            settings=self.settings,
        )
        return release, task

    def _open(
        self,
        *,
        progress: bool = True,
        session: str = "local",
        client: Any = None,
    ) -> LiveSession:
        return open_session(
            self.settings,
            self.ledger,
            self.project_id,
            session=session,
            client=client if client is not None else ScriptedModelClient([]),
            progress=progress,
        )

    def _open_all(self, session: str = "all") -> LiveSession:
        return open_session(
            self.settings,
            self.ledger,
            "",
            session=session,
            client=ScriptedModelClient([]),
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

    def _collect(
        self,
        session: LiveSession,
        predicate: Callable[[list[dict[str, Any]]], bool],
        *,
        timeout: float = 20,
        journal: list[dict[str, Any]] | None = None,
    ) -> list[dict[str, Any]]:
        events: list[dict[str, Any]] = []
        deadline = time.time() + timeout
        while not predicate(events):
            remaining = max(0.05, deadline - time.time())
            try:
                event = session.next_event(timeout=min(0.5, remaining))
            except TimeoutError:
                if time.time() >= deadline:
                    self.fail(f"the stream stopped early: {events}")
                continue
            if event is None:
                self.fail(f"the session ended early: {events}")
            events.append(event)
        if journal is not None:
            journal.extend(events)
        return events


class LiveActivityTest(_Base):
    def test_planning_actions_and_release_stage_are_streamed_live(self) -> None:
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        client = ScriptedModelClient(
            [
                json.dumps(PLAN),
                json.dumps(_spec_for(PLAN["tasks"][0])),
                json.dumps(CRITIC),
            ]
        )
        plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
        )
        events = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "progress"
                and item.get("work") == "release"
                and item.get("stage") == "planned"
                for item in seen
            )
            and any(
                item.get("event") == "activity"
                and item.get("action") == "record the release plan"
                for item in seen
            ),
        )
        session.close()
        events += self._drain(session)

        self.assertTrue(all(item.get("project") == self.project_id for item in events))
        actions = [item for item in events if item["event"] == "activity"]
        planner_events = [
            item
            for item in actions
            if item["actor"] == "planner"
            and item["action"] == "plan the release tasks"
        ]
        self.assertEqual(
            [item["state"] for item in planner_events],
            ["running", "completed"],
        )
        self.assertEqual(
            planner_events[0]["id"], planner_events[1]["id"]
        )
        self.assertEqual(planner_events[0]["stage"], "planning")
        self.assertTrue(
            any(
                item["actor"] == "requirements writer"
                and item["action"] == "write the task specification"
                and item["state"] == "completed"
                for item in actions
            )
        )
        self.assertTrue(
            any(
                item["actor"] == "release requirements gate"
                and item["state"] == "completed"
                for item in actions
            )
        )
        self.assertTrue(
            any(
                item["actor"] == "runtime"
                and item["action"] == "queue the planned task"
                for item in actions
            )
        )
        transitions = [
            item
            for item in events
            if item["event"] == "progress" and item["work"] == "release"
        ]
        planned = next(
            item for item in transitions if item["stage"] == "planned"
        )
        release = list_releases(self.layout)[-1]
        self.assertEqual(planned["id"], release["id"])
        self.assertEqual(planned["title"], release["title"])
        self.assertEqual(planned["project"], self.project_id)
        order = {id(item): index for index, item in enumerate(events)}
        self.assertLess(
            order[id(planner_events[0])], order[id(planner_events[1])]
        )

    def test_request_actions_and_acceptance_arrive_without_asking(self) -> None:
        session = self._open(client=ScriptedModelClient([ANSWER]))
        self.assertEqual(self._next(session)["event"], "idle")
        request = session.send("what is this?")
        events = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "outcome"
                and item.get("request") == request
                for item in seen
            ),
        )
        session.close()
        events += self._drain(session)

        self.assertTrue(all(item.get("project") == self.project_id for item in events))
        accepted = [
            item
            for item in events
            if item["event"] == "activity"
            and item["actor"] == "runtime"
            and item["action"] == "accept the request"
        ]
        self.assertTrue(accepted)
        kinds = [(item["event"], item.get("action")) for item in events]
        self.assertIn(("request", None), kinds)
        self.assertIn(("activity", "accept the request"), kinds)
        self.assertIn(("activity", "classify the owner's message"), kinds)
        self.assertIn(("activity", "answer the owner"), kinds)
        self.assertIn(("outcome", None), kinds)
        request_index = kinds.index(("request", None))
        accept_index = kinds.index(("activity", "accept the request"))
        self.assertLess(request_index, accept_index)

    def test_failed_model_action_and_retry_are_reported(self) -> None:
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        client = _FlakyClient(ANSWER)
        agent = ProjectAgent(self.settings, self.ledger, client)
        with patch("forgel.agent.time.sleep"):
            reply = agent.narrate(
                self.project,
                "what is the status?",
                "the runtime state",
                action="status",
            )
        self.assertTrue(reply)
        events = self._collect(
            session,
            lambda seen: sum(
                1
                for item in seen
                if item.get("event") == "activity"
                and item.get("action") == "narrate the runtime result"
                and item.get("state") == "completed"
            )
            >= 1,
        )
        session.close()
        events += self._drain(session)

        self.assertEqual(client.calls, 2)
        attempts = [
            item
            for item in events
            if item.get("event") == "activity"
            and item.get("actor") == "project agent"
            and item.get("action") == "narrate the runtime result"
        ]
        self.assertEqual(
            [item["state"] for item in attempts],
            ["running", "failed", "running", "completed"],
        )
        first, failed, retry, completed = attempts
        self.assertEqual(first["id"], failed["id"])
        self.assertEqual(retry["id"], completed["id"])
        self.assertEqual(retry["retry_of"], failed["id"])
        self.assertTrue(retry.get("retry"))
        self.assertEqual(retry.get("attempt"), 2)
        self.assertIn("transient", failed.get("detail", ""))

    def test_long_running_action_keeps_reporting_progress(self) -> None:
        events: list[dict[str, Any]] = []
        lock = threading.Lock()

        def emit(event: dict[str, Any]) -> None:
            with lock:
                events.append(event)

        watch = ProgressWatch(
            self.layout,
            emit,
            project=self.project_id,
            interval=0.05,
            heartbeat=0.15,
        )
        watch.attach()
        watch.start()
        self.addCleanup(watch.stop)
        handle = activity.begin(
            self.layout,
            actor="coding agent",
            stage="execution",
            action="edit the code",
            target="app.py",
            work="task",
            work_id="t1",
            title="Edit app",
        )
        deadline = time.time() + 5
        while time.time() < deadline:
            with lock:
                updates = [
                    item
                    for item in events
                    if item["event"] == "activity_progress"
                    and item.get("id") == handle.id
                ]
            if len(updates) >= 2:
                break
            time.sleep(0.02)
        with lock:
            snap = list(events)
        updates = [
            item
            for item in snap
            if item["event"] == "activity_progress"
            and item.get("id") == handle.id
        ]
        self.assertGreaterEqual(len(updates), 2)
        for item in updates:
            self.assertEqual(item["state"], "running")
            self.assertEqual(item["project"], self.project_id)
            self.assertEqual(item["actor"], "coding agent")
            self.assertEqual(item["stage"], "execution")
            self.assertEqual(item["action"], "edit the code")
            self.assertGreaterEqual(item["elapsed"], 0)
        handle.finish(activity.STATE_COMPLETED, "changed app.py")
        deadline = time.time() + 5
        while time.time() < deadline:
            with lock:
                done = [
                    item
                    for item in events
                    if item["event"] == "activity"
                    and item.get("id") == handle.id
                    and item.get("state") == "completed"
                ]
            if done:
                break
            time.sleep(0.02)
        watch.stop()
        with lock:
            final = list(events)
        self.assertEqual(
            len(
                [
                    item
                    for item in final
                    if item["event"] == "activity"
                    and item.get("id") == handle.id
                    and item.get("state") == "completed"
                ]
            ),
            1,
        )
        starts = [
            item
            for item in final
            if item["event"] == "activity"
            and item.get("id") == handle.id
            and item.get("state") == "running"
        ]
        self.assertEqual(len(starts), 1)


class TransitionTest(_Base):
    def test_every_task_status_change_names_the_task_and_status(self) -> None:
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        task = self._task("Tracked task")
        task_id = str(task["id"])
        statuses = ["running", "review", "failed", "pending", "running", "done"]
        for status in statuses:
            tasks.update_task(self.layout, task_id, status=status)
        cancelled = self._task("Cancelled task")
        tasks.update_task(
            self.layout, str(cancelled["id"]), status="running"
        )
        tasks.update_task(
            self.layout, str(cancelled["id"]), status="cancelled"
        )
        expected = [(task_id, status) for status in statuses] + [
            (str(cancelled["id"]), "running"),
            (str(cancelled["id"]), "cancelled"),
        ]
        events = self._collect(
            session,
            lambda seen: len(
                [
                    item
                    for item in seen
                    if item["event"] == "progress"
                    and item["work"] == "task"
                ]
            )
            >= len(expected),
        )
        session.close()
        events += self._drain(session)

        reports = [
            item
            for item in events
            if item["event"] == "progress" and item["work"] == "task"
        ]
        self.assertEqual(
            [(item["id"], item["stage"]) for item in reports], expected
        )
        self.assertTrue(
            all(item["project"] == self.project_id for item in reports)
        )
        self.assertTrue(all(item.get("title") for item in reports))

    def test_every_release_stage_change_names_the_stage_entered(self) -> None:
        release = {
            "id": "20261214000001_stages",
            "project": self.project_id,
            "title": "Staged release",
            "request": "Staged release",
            "release_class": "minor",
            "plan_id": "",
            "created_at": "2026-12-14T00:00:00+00:00",
            "status": "planned",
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
        save_release(self.layout, release)
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        stages = ["running", "ready", "finalizing", "released"]
        for stage in stages:
            stored = load_release(self.layout, str(release["id"])) or release
            stored["status"] = stage
            save_release(self.layout, stored)
        events = self._collect(
            session,
            lambda seen: len(
                [
                    item
                    for item in seen
                    if item["event"] == "progress"
                    and item["work"] == "release"
                ]
            )
            >= len(stages),
        )
        session.close()
        events += self._drain(session)

        reports = [
            item
            for item in events
            if item["event"] == "progress" and item["work"] == "release"
        ]
        self.assertEqual([item["stage"] for item in reports], stages)
        self.assertEqual(
            {item["id"] for item in reports}, {release["id"]}
        )
        self.assertEqual(
            {item["title"] for item in reports}, {release["title"]}
        )
        self.assertEqual(
            {item["project"] for item in reports}, {self.project_id}
        )
        self.assertEqual(
            [item["final"] for item in reports],
            [False, False, False, True],
        )

    def test_actions_and_transitions_keep_their_order_without_duplicates(self) -> None:
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        task = self._task("Ordered task")
        task_id = str(task["id"])
        tasks.update_task(self.layout, task_id, status="running")
        activity.step(
            self.layout,
            actor="runtime",
            stage="execution",
            action="start the task",
            work="task",
            work_id=task_id,
        )
        handle = activity.begin(
            self.layout,
            actor="coding agent",
            stage="execution",
            action="write_file",
            target="app.py",
            work="task",
            work_id=task_id,
        )
        handle.finish(activity.STATE_COMPLETED)
        tasks.update_task(self.layout, task_id, status="review")
        activity.step(
            self.layout,
            actor="runtime",
            stage="review",
            action="read the change",
            work="task",
            work_id=task_id,
        )
        tasks.update_task(self.layout, task_id, status="done")
        release = {
            "id": "20261214000002_order",
            "project": self.project_id,
            "title": "Ordered release",
            "request": "Ordered release",
            "release_class": "minor",
            "plan_id": "",
            "created_at": "2026-12-14T00:00:00+00:00",
            "status": "planned",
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
        save_release(self.layout, release)
        expected = [
            ("progress", "running", "task"),
            ("activity", "start the task", "completed"),
            ("activity", "write_file", "running"),
            ("activity", "write_file", "completed"),
            ("progress", "review", "task"),
            ("activity", "read the change", "completed"),
            ("progress", "done", "task"),
            ("progress", "planned", "release"),
        ]
        events = self._collect(
            session,
            lambda seen: len(
                [
                    item
                    for item in seen
                    if item["event"] in {"activity", "progress"}
                ]
            )
            >= len(expected),
        )
        session.close()
        events += self._drain(session)

        reported = [
            item for item in events if item["event"] in {"activity", "progress"}
        ]
        actual = [
            (
                item["event"],
                item["stage"] if item["event"] == "progress" else item["action"],
                item["work"] if item["event"] == "progress" else item["state"],
            )
            for item in reported
        ]
        self.assertEqual(actual, expected)
        keys = [
            (
                item["event"],
                item.get("id"),
                item.get("stage")
                if item["event"] == "progress"
                else item.get("state"),
                item.get("at") or "",
            )
            for item in reported
        ]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertTrue(
            all(item.get("project") == self.project_id for item in reported)
        )


class AttributionTest(_Base):
    def test_project_scope_reports_only_its_own_work_as_its_own(self) -> None:
        other = self._project("Other project")
        other_layout = ProjectLayout.detect(
            str(self.ledger.get_project(other)["workspace"])
        )
        mine = self._task("My task")
        theirs = self._task("Their task", project_id=other)
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        tasks.update_task(self.layout, str(mine["id"]), status="running")
        tasks.update_task(other_layout, str(theirs["id"]), status="running")
        activity.step(
            self.layout,
            actor="runtime",
            stage="execution",
            action="work of mine",
            work="task",
            work_id=str(mine["id"]),
        )
        activity.step(
            other_layout,
            actor="runtime",
            stage="execution",
            action="work of another",
            work="task",
            work_id=str(theirs["id"]),
        )
        events = self._collect(
            session,
            lambda seen: any(
                item.get("action") == "work of mine" for item in seen
            ),
        )
        time.sleep(0.5)
        session.close()
        events += self._drain(session)

        self.assertTrue(
            all(item.get("project") == self.project_id for item in events)
        )
        encoded = json.dumps(events)
        self.assertNotIn(str(theirs["id"]), encoded)
        self.assertNotIn("work of another", encoded)
        self.assertNotIn(other, encoded)
        self.assertIn("work of mine", encoded)

    def test_unscoped_stream_reports_all_projects_unfiltered_and_attributed(
        self,
    ) -> None:
        other = self._project("Other project")
        other_layout = ProjectLayout.detect(
            str(self.ledger.get_project(other)["workspace"])
        )
        mine = self._task("My task")
        theirs = self._task("Their task", project_id=other)
        session = self._open_all()
        first = self._next(session)
        self.assertEqual(first["event"], "idle")
        self.assertEqual(first["project"], "")
        tasks.update_task(self.layout, str(mine["id"]), status="running")
        tasks.update_task(other_layout, str(theirs["id"]), status="running")
        activity.step(
            self.layout,
            actor="runtime",
            stage="execution",
            action="only mine",
            work="task",
            work_id=str(mine["id"]),
        )
        activity.step(
            other_layout,
            actor="runtime",
            stage="execution",
            action="only theirs",
            work="task",
            work_id=str(theirs["id"]),
        )
        events = self._collect(
            session,
            lambda seen: len(
                [
                    item
                    for item in seen
                    if item["event"] in {"activity", "progress"}
                ]
            )
            >= 4,
        )
        session.close()
        events += self._drain(session)

        progress = [
            item for item in events if item["event"] == "progress"
        ]
        self.assertEqual(
            {(item["id"], item["project"]) for item in progress},
            {
                (str(mine["id"]), self.project_id),
                (str(theirs["id"]), other),
            },
        )
        by_action = {
            item["action"]: item
            for item in events
            if item["event"] == "activity"
            and item.get("action") in {"only mine", "only theirs"}
        }
        self.assertEqual(by_action["only mine"]["project"], self.project_id)
        self.assertEqual(by_action["only theirs"]["project"], other)
        self.assertEqual(
            by_action["only mine"]["work_id"], str(mine["id"])
        )
        self.assertEqual(
            by_action["only theirs"]["work_id"], str(theirs["id"])
        )


class DeliveryTest(_Base):
    def test_attach_mid_run_shows_recent_actions_and_current_state(self) -> None:
        task = self._task("Running task")
        task_id = str(task["id"])
        tasks.update_task(self.layout, task_id, status="running")
        for action in ("first step", "second step", "third step"):
            activity.step(
                self.layout,
                actor="coding agent",
                stage="execution",
                action=action,
                work="task",
                work_id=task_id,
                title="Running task",
            )
        active = activity.begin(
            self.layout,
            actor="coding agent",
            stage="execution",
            action="long step",
            work="task",
            work_id=task_id,
            title="Running task",
        )
        first = self._open(session="first")
        events = self._collect(
            first,
            lambda seen: any(
                item.get("event") == "progress" for item in seen
            ),
        )
        first.close()
        events += self._drain(first)

        history = [
            item
            for item in events
            if item["event"] == "activity" and item.get("history")
        ]
        self.assertEqual(
            [item["action"] for item in history],
            ["first step", "second step", "third step", "long step"],
        )
        current = [
            item for item in events if item["event"] == "progress"
        ]
        self.assertTrue(current)
        self.assertEqual(current[-1]["id"], task_id)
        self.assertEqual(current[-1]["stage"], "running")
        self.assertEqual(current[-1]["project"], self.project_id)
        self.assertFalse(history[0].get("history") is None)

        active.finish(activity.STATE_COMPLETED)
        tasks.update_task(self.layout, task_id, status="review")
        activity.step(
            self.layout,
            actor="reviewer",
            stage="review",
            action="review the task change",
            work="task",
            work_id=task_id,
            title="Running task",
        )
        recorded = tasks.get_task(self.layout, task_id)
        assert recorded is not None
        second = self._open(session="second")
        reattached = self._collect(
            second,
            lambda seen: any(
                item.get("event") == "progress" for item in seen
            ),
        )
        second.close()
        reattached += self._drain(second)

        self.assertNotIn(
            "running",
            [
                item["stage"]
                for item in reattached
                if item["event"] == "progress"
            ],
        )
        latest = [
            item for item in reattached if item["event"] == "progress"
        ][-1]
        self.assertEqual(latest["stage"], recorded["status"])
        self.assertEqual(latest["stage"], "review")
        self.assertEqual(latest["id"], task_id)
        history_actions = [
            item["action"]
            for item in reattached
            if item["event"] == "activity" and item.get("history")
        ]
        self.assertIn("review the task change", history_actions)
        self.assertEqual(
            tasks.get_task(self.layout, task_id), recorded
        )

    def test_follower_stopping_never_changes_work_or_verdicts(self) -> None:
        followed = self._task(
            "Followed work",
            test_command=["python", "-c", "print('ok')"],
        )
        unfollowed = self._task(
            "Unfollowed work",
            test_command=["python", "-c", "print('ok')"],
        )
        tasks.update_task(self.layout, str(followed["id"]), status="done")
        tasks.update_task(self.layout, str(unfollowed["id"]), status="done")

        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        session.close()

        first = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            followed,
            log=lambda _m: None,
        )
        second = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            unfollowed,
            log=lambda _m: None,
        )
        self.assertEqual(first.status, "pass")
        self.assertEqual(first.status, second.status)
        for task in (followed, unfollowed):
            stored = tasks.get_task(self.layout, str(task["id"]))
            assert stored is not None
            self.assertEqual(stored["status"], "done")
            self.assertEqual(
                stored["result"]["qa"]["status"], first.status
            )

        review_followed = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            followed,
            ScriptedModelClient([PASS_REVIEW, GATE_AGREE]),
            log=lambda _m: None,
        )
        review_unfollowed = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            unfollowed,
            ScriptedModelClient([PASS_REVIEW, GATE_AGREE]),
            log=lambda _m: None,
        )
        self.assertEqual(review_followed.status, "pass")
        self.assertEqual(review_followed.status, review_unfollowed.status)


class StageActionsTest(_Base):
    def test_coding_agent_code_change_is_reported_as_it_happens(self) -> None:
        task = self._task("Change app")
        task_id = str(task["id"])
        tasks.update_task(self.layout, task_id, status="running")
        session = self._open()
        first = self._next(session)
        self.assertEqual(first["event"], "progress")
        self.assertEqual(first["stage"], "running")
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "feature.py",
                        "content": "value = 2\n",
                    }
                ),
                json.dumps(
                    {
                        "action": "done",
                        "summary": "added feature.py",
                        "files": ["feature.py"],
                        "test_command": [],
                    }
                ),
                json.dumps(
                    {
                        "commit": ["feature.py"],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ]
        )
        CodingAgent(self.settings, self.ledger, client).run(
            self.project,
            tasks.get_task(self.layout, task_id) or task,
            log=lambda _m: None,
        )
        events = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "progress"
                and item.get("work") == "task"
                and item.get("stage") == "done"
                for item in seen
            ),
        )
        session.close()
        events += self._drain(session)

        actions = [
            item for item in events if item["event"] == "activity"
        ]
        model = [
            item
            for item in actions
            if item["action"] == "decide the next implementation step"
        ]
        self.assertEqual(
            [item["state"] for item in model],
            ["running", "completed", "running", "completed"],
        )
        self.assertEqual(model[0]["id"], model[1]["id"])
        self.assertNotEqual(model[0]["id"], model[2]["id"])
        self.assertEqual(model[0]["actor"], "coding agent")
        self.assertEqual(model[0]["stage"], "execution")
        write = next(
            item
            for item in actions
            if item["action"] == "write_file"
            and item["state"] == "completed"
        )
        self.assertEqual(write["actor"], "coding agent")
        self.assertIn("feature.py", write.get("target", ""))
        self.assertEqual(write["work_id"], task_id)
        self.assertEqual(write["project"], self.project_id)
        self.assertIn("value = 2", (self.repo / "feature.py").read_text())

    def test_verification_action_is_reported_with_its_result(self) -> None:
        task = self._task(
            "Verification work",
            status="done",
            test_command=["python", "-c", "print('ok')"],
            result={"files_changed": ["app.py"], "summary": "done"},
        )
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass")
        events = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("action") == "run the verification checks"
                and item.get("state") == "completed"
                for item in seen
            ),
        )
        session.close()
        events += self._drain(session)

        qa = [
            item
            for item in events
            if item["event"] == "activity"
            and item["action"] == "run the verification checks"
        ]
        self.assertEqual([item["state"] for item in qa], ["running", "completed"])
        self.assertEqual(qa[0]["actor"], "runtime")
        self.assertEqual(qa[0]["stage"], "verification")
        self.assertEqual(qa[0]["work"], "task")
        self.assertEqual(qa[0]["work_id"], str(task["id"]))
        self.assertIn("pass", qa[1].get("detail", ""))

    def test_reviewer_action_is_reported_as_it_runs(self) -> None:
        sha = _git(self.repo, "rev-parse", "HEAD")
        task = self._task(
            "Review work",
            status="done",
            result={
                "summary": "done",
                "files_changed": ["app.py"],
                "git": {"base": sha, "head": sha},
            },
        )
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            ScriptedModelClient([PASS_REVIEW, GATE_AGREE]),
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass")
        events = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("action") == "review the task change"
                and item.get("state") == "completed"
                for item in seen
            ),
        )
        session.close()
        events += self._drain(session)

        reviewer = [
            item
            for item in events
            if item["event"] == "activity"
            and item["action"] == "review the task change"
        ]
        self.assertEqual(
            [item["state"] for item in reviewer],
            ["running", "completed"],
        )
        self.assertEqual(reviewer[0]["actor"], "reviewer")
        self.assertEqual(reviewer[0]["stage"], "review")
        self.assertEqual(reviewer[0]["work_id"], str(task["id"]))
        runtime = [
            item
            for item in events
            if item["event"] == "activity"
            and item["action"] == "run the independent review"
        ]
        self.assertEqual(
            [item["state"] for item in runtime],
            ["running", "completed"],
        )
        self.assertEqual(runtime[0]["actor"], "runtime")

    def test_release_audit_and_finalizer_steps_are_reported(self) -> None:
        release, task = self._release()
        write_text(
            self.repo / "pyproject.toml",
            '[project]\nname = "demo"\nversion = "0.9.0-alpha.1"\n',
        )
        _git(self.repo, "add", "pyproject.toml")
        _git(self.repo, "commit", "-q", "-m", "version")
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        auditor = ScriptedModelClient([PASS_AUDIT, GATE_AGREE])
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                auditor,
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertTrue(passed)
        events = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "progress"
                and item.get("work") == "release"
                and item.get("stage") == "ready"
                for item in seen
            )
            and any(
                item.get("event") == "activity"
                and item.get("actor") == "release auditor"
                and item.get("state") == "completed"
                for item in seen
            ),
        )
        session.close()
        events += self._drain(session)

        actions = [item for item in events if item["event"] == "activity"]
        audit = [
            item
            for item in actions
            if item["actor"] == "release auditor"
            and item["action"] == "audit the change set"
        ]
        self.assertEqual([item["state"] for item in audit], ["running", "completed"])
        self.assertEqual(audit[0]["stage"], "release")
        self.assertEqual(audit[0]["work_id"], str(release["id"]))
        self.assertEqual(audit[0]["project"], self.project_id)
        start = [
            item
            for item in actions
            if item["action"] == "start the release audit"
        ]
        self.assertEqual([item["state"] for item in start], ["completed"])
        examine = [
            item
            for item in actions
            if item["action"] == "examine the change set"
        ]
        self.assertEqual(
            [item["state"] for item in examine], ["running", "completed"]
        )
        self.assertIn("1 task(s)", examine[1].get("detail", ""))
        conclusion = [
            item
            for item in actions
            if item["action"] == "conclude the release audit"
        ]
        self.assertEqual([item["state"] for item in conclusion], ["completed"])
        self.assertIn("verdict pass", conclusion[0].get("detail", ""))
        order = [
            item["action"]
            for item in actions
            if item["action"]
            in {
                "start the release audit",
                "examine the change set",
                "audit the change set",
                "conclude the release audit",
            }
        ]
        self.assertEqual(
            order,
            [
                "start the release audit",
                "examine the change set",
                "examine the change set",
                "audit the change set",
                "audit the change set",
                "conclude the release audit",
            ],
        )
        self.assertTrue(
            any(
                item["actor"] == "runtime"
                and item["action"] == "run the project unit suite"
                and item["state"] == "completed"
                for item in actions
            )
        )
        self.assertTrue(
            any(
                item["actor"] == "runtime"
                and item["action"] == "run the project end-to-end checks"
                and item["state"] == "completed"
                for item in actions
            )
        )
        ready = next(
            item
            for item in events
            if item["event"] == "progress"
            and item["work"] == "release"
            and item["stage"] == "ready"
        )
        self.assertEqual(ready["id"], str(release["id"]))

        finalizer = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "replacements": [
                            {
                                "repo": "main",
                                "path": "pyproject.toml",
                                "from": "0.9.0-alpha.1",
                                "to": "0.9.0",
                            }
                        ]
                    }
                )
            ]
        )
        release["repos"] = {
            "main": {"planned_version": "0.9.0", "version": "0.9.0"}
        }
        finalize_versions(
            self.settings,
            self.layout,
            self.project,
            release,
            finalizer,
            log=lambda _m: None,
        )
        self.assertIn(
            'version = "0.9.0"',
            (self.repo / "pyproject.toml").read_text(encoding="utf-8"),
        )
        records = [
            json.loads(line)
            for line in activity.journal_path(self.layout)
            .read_text(encoding="utf-8")
            .splitlines()
            if line.strip()
        ]
        finisher = [
            record
            for record in records
            if record.get("actor") == "release finalizer"
            and record.get("action")
            == "replace the internal release versions"
        ]
        self.assertEqual(
            [record["state"] for record in finisher],
            ["running", "completed"],
        )
        self.assertEqual(finisher[0]["stage"], "release")
        self.assertEqual(finisher[0]["work_id"], str(release["id"]))
        inspect = [
            record
            for record in records
            if record.get("actor") == "release finalizer"
            and record.get("action") == "inspect the version files"
        ]
        self.assertEqual(
            [record["state"] for record in inspect],
            ["running", "completed"],
        )
        self.assertIn("1 internal version(s)", inspect[1].get("detail", ""))
        decisions = [
            record
            for record in records
            if record.get("actor") == "release finalizer"
            and record.get("action") == "decide the version replacement"
        ]
        self.assertEqual([record["state"] for record in decisions], ["completed"])
        self.assertEqual(decisions[0].get("target"), "main:pyproject.toml")
        self.assertIn("0.9.0-alpha.1 -> 0.9.0", decisions[0].get("detail", ""))
        applied = [
            record
            for record in records
            if record.get("actor") == "release finalizer"
            and record.get("action") == "apply the final release version"
        ]
        self.assertEqual([record["state"] for record in applied], ["completed"])
        self.assertEqual(applied[0].get("target"), "main:pyproject.toml")
        self.assertIn("0.9.0-alpha.1 -> 0.9.0", applied[0].get("detail", ""))
        conclude = [
            record
            for record in records
            if record.get("actor") == "release finalizer"
            and record.get("action") == "conclude the release finalization"
        ]
        self.assertEqual([record["state"] for record in conclude], ["completed"])
        self.assertIn(
            "replaced 1 internal version(s)", conclude[0].get("detail", "")
        )


class ReleaseStageStreamTest(_Base):
    AUDIT_ACTIONS = {
        "start the release audit",
        "examine the change set",
        "audit the change set",
        "split the change set for reviewer subagents",
        "review delegated change chunk",
        "re-verify the reviewer findings",
        "conclude the release audit",
    }
    FINALIZER_ACTIONS = {
        "inspect the version files",
        "replace the internal release versions",
        "decide the version replacement",
        "apply the final release version",
        "conclude the release finalization",
    }

    def _run_audit(self, client: Any, **patches: Any) -> Any:
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            return audit_release(
                self.settings,
                self.layout,
                self.project,
                patches["release"],
                patches["tasks"],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )

    def _alpha_release(self) -> dict[str, Any]:
        release, _task = self._release()
        write_text(
            self.repo / "pyproject.toml",
            '[project]\nname = "demo"\nversion = "0.9.0-alpha.1"\n',
        )
        _git(self.repo, "add", "pyproject.toml")
        _git(self.repo, "commit", "-q", "-m", "version")
        release["repos"] = {
            "main": {"planned_version": "0.9.0", "version": "0.9.0"}
        }
        return release

    def _finalizer_answers(self) -> list[str]:
        return [
            json.dumps(
                {
                    "replacements": [
                        {
                            "repo": "main",
                            "path": "pyproject.toml",
                            "from": "0.9.0-alpha.1",
                            "to": "0.9.0",
                        }
                    ]
                }
            )
        ]

    def test_audit_steps_reach_the_stream_while_the_audit_runs(self) -> None:
        release, task = self._release()
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        entered = threading.Event()
        proceed = threading.Event()
        client = _BlockingClient(
            ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            entered,
            proceed,
        )
        result: dict[str, Any] = {}

        def run() -> None:
            result["passed"] = self._run_audit(
                client, release=release, tasks=[task]
            )

        thread = threading.Thread(target=run, daemon=True)
        thread.start()
        self.assertTrue(entered.wait(20), "the auditor model was never asked")
        early = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("action") == "audit the change set"
                and item.get("state") == "running"
                for item in seen
            ),
            timeout=20,
        )
        self.assertTrue(thread.is_alive())
        self.assertFalse(
            any(
                item.get("action") == "conclude the release audit"
                for item in early
            ),
            "the audit concluded before its model call finished",
        )
        self.assertEqual(
            [
                item["action"]
                for item in early
                if item.get("event") == "activity"
                and item.get("action")
                in {
                    "start the release audit",
                    "examine the change set",
                    "audit the change set",
                }
            ],
            [
                "start the release audit",
                "examine the change set",
                "examine the change set",
                "audit the change set",
            ],
        )
        proceed.set()
        thread.join(timeout=30)
        self.assertFalse(thread.is_alive())
        self.assertTrue(result.get("passed"))
        rest = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("action") == "conclude the release audit"
                and item.get("state") == "completed"
                for item in seen
            ),
            timeout=20,
        )
        session.close()
        rest += self._drain(session)
        actions = [
            item
            for item in early + rest
            if item.get("event") == "activity"
            and item.get("action") in self.AUDIT_ACTIONS
        ]
        conclusion = [
            item
            for item in actions
            if item["action"] == "conclude the release audit"
        ]
        self.assertEqual(len(conclusion), 1)
        self.assertEqual(conclusion[0]["state"], "completed")
        self.assertIn("verdict pass", conclusion[0].get("detail", ""))
        self.assertTrue(
            all(item.get("project") == self.project_id for item in actions)
        )
        self.assertTrue(
            all(item.get("work") == "release" for item in actions)
        )
        self.assertTrue(
            all(
                item.get("work_id") == str(release["id"])
                for item in actions
            )
        )
        self.assertTrue(
            all(item.get("stage") == "release" for item in actions)
        )
        seen = [(item["id"], item["state"]) for item in actions]
        self.assertEqual(len(seen), len(set(seen)))

    def test_split_and_reverification_steps_are_reported(self) -> None:
        release, task = self._release()
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        client = ScriptedModelClient(
            [
                json.dumps({"findings": []}),
                PASS_AUDIT,
                GATE_AGREE,
            ]
        )
        chunks = [
            {
                "scope": "repository main; files: app.py",
                "text": "diff --git a/app.py b/app.py",
            }
        ]
        with patch(
            "forgel.release_train._audit_diff_fits", return_value=False
        ), patch(
            "forgel.release_train._split_audit_diff", return_value=chunks
        ):
            passed = self._run_audit(
                client, release=release, tasks=[task]
            )
        self.assertTrue(passed)
        events = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("action") == "conclude the release audit"
                and item.get("state") == "completed"
                for item in seen
            ),
            timeout=20,
        )
        session.close()
        events += self._drain(session)
        actions = [
            item
            for item in events
            if item.get("event") == "activity"
            and item.get("action") in self.AUDIT_ACTIONS
        ]
        split_step = [
            item
            for item in actions
            if item["action"]
            == "split the change set for reviewer subagents"
        ]
        self.assertEqual(
            [item["state"] for item in split_step],
            ["running", "completed"],
        )
        self.assertIn("1 chunk(s)", split_step[1].get("detail", ""))
        chunk_review = [
            item
            for item in actions
            if item["action"] == "review delegated change chunk"
        ]
        self.assertEqual(
            [item["state"] for item in chunk_review],
            ["running", "completed"],
        )
        reverify = [
            item
            for item in actions
            if item["action"] == "re-verify the reviewer findings"
        ]
        self.assertEqual(
            [item["state"] for item in reverify],
            ["running", "completed"],
        )
        self.assertEqual(reverify[0]["id"], reverify[1]["id"])
        self.assertIn(
            "0 finding(s) from 1 chunk review(s)",
            reverify[0].get("detail", ""),
        )
        self.assertEqual(
            [item["action"] for item in actions],
            [
                "start the release audit",
                "examine the change set",
                "examine the change set",
                "split the change set for reviewer subagents",
                "split the change set for reviewer subagents",
                "review delegated change chunk",
                "review delegated change chunk",
                "re-verify the reviewer findings",
                "audit the change set",
                "audit the change set",
                "re-verify the reviewer findings",
                "conclude the release audit",
            ],
        )

    def test_failed_audit_conclusion_is_reported_as_failure(self) -> None:
        release, task = self._release()
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        failed = json.dumps(
            {
                "verdict": "fail",
                "summary": "The feature is missing.",
                "findings": [
                    {
                        "kind": "requirement_gap",
                        "severity": "critical",
                        "repo_id": "main",
                        "issue": "The feature is missing.",
                        "suggestion": "Add the feature.",
                        "action": "new_task",
                        "task": {
                            "title": "Add the missing feature",
                            "request": "The feature exists.",
                            "acceptance": ["The feature works."],
                            "repo_id": "main",
                        },
                    }
                ],
            }
        )
        with patch(
            "forgel.release_train._route_findings", return_value=False
        ):
            passed = self._run_audit(
                ScriptedModelClient([failed, GATE_AGREE]),
                release=release,
                tasks=[task],
            )
        self.assertFalse(passed)
        events = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("action") == "conclude the release audit"
                for item in seen
            ),
            timeout=20,
        )
        session.close()
        events += self._drain(session)
        conclusion = [
            item
            for item in events
            if item.get("event") == "activity"
            and item.get("action") == "conclude the release audit"
        ]
        self.assertEqual(len(conclusion), 1)
        self.assertEqual(conclusion[0]["state"], "failed")
        detail = conclusion[0].get("detail", "")
        self.assertIn("verdict fail", detail)
        self.assertIn("The feature is missing.", detail)

    def test_audit_error_conclusion_is_reported_as_failure(self) -> None:
        release, task = self._release()
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        passed = self._run_audit(
            _FlakyClient(PASS_AUDIT),
            release=release,
            tasks=[task],
        )
        self.assertFalse(passed)
        events = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("action") == "conclude the release audit"
                for item in seen
            ),
            timeout=20,
        )
        session.close()
        events += self._drain(session)
        conclusion = [
            item
            for item in events
            if item.get("event") == "activity"
            and item.get("action") == "conclude the release audit"
        ]
        self.assertEqual(len(conclusion), 1)
        self.assertEqual(conclusion[0]["state"], "failed")
        detail = conclusion[0].get("detail", "")
        self.assertIn("error:", detail)
        self.assertIn("transient", detail)

    def test_finalizer_steps_reach_the_stream_while_it_runs(self) -> None:
        release = self._alpha_release()
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        entered = threading.Event()
        proceed = threading.Event()
        client = _BlockingClient(
            ScriptedModelClient(self._finalizer_answers()),
            entered,
            proceed,
        )
        errors: list[BaseException] = []

        def run() -> None:
            try:
                finalize_versions(
                    self.settings,
                    self.layout,
                    self.project,
                    release,
                    client,
                    log=lambda _m: None,
                )
            except BaseException as exc:  # noqa: BLE001
                errors.append(exc)

        thread = threading.Thread(target=run, daemon=True)
        thread.start()
        self.assertTrue(
            entered.wait(20), "the finalizer model was never asked"
        )
        early = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("action")
                == "replace the internal release versions"
                and item.get("state") == "running"
                for item in seen
            ),
            timeout=20,
        )
        self.assertTrue(thread.is_alive())
        self.assertFalse(
            any(
                item.get("action")
                == "conclude the release finalization"
                for item in early
            ),
            "the finalizer concluded before its model call finished",
        )
        self.assertTrue(
            any(
                item.get("action") == "inspect the version files"
                and item.get("state") == "completed"
                for item in early
            )
        )
        proceed.set()
        thread.join(timeout=30)
        self.assertFalse(thread.is_alive())
        self.assertEqual(errors, [])
        rest = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("action")
                == "conclude the release finalization"
                and item.get("state") == "completed"
                for item in seen
            ),
            timeout=20,
        )
        session.close()
        rest += self._drain(session)
        actions = [
            item
            for item in early + rest
            if item.get("event") == "activity"
            and item.get("action") in self.FINALIZER_ACTIONS
        ]
        self.assertEqual(
            [item["action"] for item in actions],
            [
                "inspect the version files",
                "inspect the version files",
                "replace the internal release versions",
                "replace the internal release versions",
                "decide the version replacement",
                "apply the final release version",
                "conclude the release finalization",
            ],
        )
        inspect = [
            item
            for item in actions
            if item["action"] == "inspect the version files"
        ]
        self.assertEqual(
            [item["state"] for item in inspect], ["running", "completed"]
        )
        self.assertIn("1 internal version(s)", inspect[1].get("detail", ""))
        decision = next(
            item
            for item in actions
            if item["action"] == "decide the version replacement"
        )
        self.assertEqual(decision["state"], "completed")
        self.assertEqual(decision.get("target"), "main:pyproject.toml")
        self.assertIn(
            "0.9.0-alpha.1 -> 0.9.0", decision.get("detail", "")
        )
        applied = next(
            item
            for item in actions
            if item["action"] == "apply the final release version"
        )
        self.assertEqual(applied["state"], "completed")
        self.assertIn("0.9.0-alpha.1 -> 0.9.0", applied.get("detail", ""))
        conclusion = next(
            item
            for item in actions
            if item["action"] == "conclude the release finalization"
        )
        self.assertEqual(conclusion["state"], "completed")
        self.assertIn(
            "replaced 1 internal version(s) in 1 file(s)",
            conclusion.get("detail", ""),
        )
        self.assertTrue(
            all(item.get("project") == self.project_id for item in actions)
        )
        self.assertTrue(
            all(
                item.get("work") == "release"
                and item.get("work_id") == str(release["id"])
                and item.get("stage") == "release"
                for item in actions
            )
        )
        seen = [(item["id"], item["state"]) for item in actions]
        self.assertEqual(len(seen), len(set(seen)))
        self.assertIn(
            'version = "0.9.0"',
            (self.repo / "pyproject.toml").read_text(encoding="utf-8"),
        )

    def test_finalizer_without_a_change_is_reported(self) -> None:
        release, _task = self._release()
        release["repos"] = {
            "main": {"planned_version": "0.9.0", "version": "0.9.0"}
        }
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        finalize_versions(
            self.settings,
            self.layout,
            self.project,
            release,
            ScriptedModelClient([]),
            log=lambda _m: None,
        )
        events = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("action")
                == "conclude the release finalization"
                for item in seen
            ),
            timeout=20,
        )
        session.close()
        events += self._drain(session)
        actions = [
            item
            for item in events
            if item.get("event") == "activity"
            and item.get("action") in self.FINALIZER_ACTIONS
        ]
        self.assertEqual(
            [item["action"] for item in actions],
            [
                "inspect the version files",
                "inspect the version files",
                "conclude the release finalization",
            ],
        )
        self.assertIn(
            "no internal pre-release versions",
            actions[1].get("detail", ""),
        )
        conclusion = actions[-1]
        self.assertEqual(conclusion["state"], "completed")
        self.assertIn("no change", conclusion.get("detail", ""))

    def test_finalizer_error_is_reported_as_failure(self) -> None:
        release = self._alpha_release()
        session = self._open()
        self.assertEqual(self._next(session)["event"], "idle")
        with self.assertRaises(RuntimeError):
            finalize_versions(
                self.settings,
                self.layout,
                self.project,
                release,
                ScriptedModelClient(["{}"]),
                log=lambda _m: None,
            )
        events = self._collect(
            session,
            lambda seen: any(
                item.get("event") == "activity"
                and item.get("action")
                == "conclude the release finalization"
                for item in seen
            ),
            timeout=20,
        )
        session.close()
        events += self._drain(session)
        conclusion = [
            item
            for item in events
            if item.get("event") == "activity"
            and item.get("action")
            == "conclude the release finalization"
        ]
        self.assertEqual(len(conclusion), 1)
        self.assertEqual(conclusion[0]["state"], "failed")
        detail = conclusion[0].get("detail", "")
        self.assertIn("error:", detail)
        self.assertIn("no replacements", detail)

    def test_audit_and_finalizer_events_reach_both_followers_in_order(
        self,
    ) -> None:
        release, task = self._release()
        write_text(
            self.repo / "pyproject.toml",
            '[project]\nname = "demo"\nversion = "0.9.0-alpha.1"\n',
        )
        _git(self.repo, "add", "pyproject.toml")
        _git(self.repo, "commit", "-q", "-m", "version")
        release["repos"] = {
            "main": {"planned_version": "0.9.0", "version": "0.9.0"}
        }
        scoped = self._open()
        unscoped = self._open_all()
        self.assertEqual(self._next(scoped)["event"], "idle")
        self.assertEqual(self._next(unscoped)["event"], "idle")
        self.assertTrue(
            self._run_audit(
                ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
                release=release,
                tasks=[task],
            )
        )
        finalize_versions(
            self.settings,
            self.layout,
            self.project,
            release,
            ScriptedModelClient(self._finalizer_answers()),
            log=lambda _m: None,
        )

        def done(seen: list[dict[str, Any]]) -> bool:
            return any(
                item.get("event") == "activity"
                and item.get("action")
                == "conclude the release finalization"
                and item.get("state") == "completed"
                for item in seen
            )

        scoped_events = self._collect(scoped, done, timeout=20)
        scoped.close()
        scoped_events += self._drain(scoped)
        unscoped_events = self._collect(unscoped, done, timeout=20)
        unscoped.close()
        unscoped_events += self._drain(unscoped)

        selected = self.AUDIT_ACTIONS | self.FINALIZER_ACTIONS
        expected = [
            ("start the release audit", "completed"),
            ("examine the change set", "running"),
            ("examine the change set", "completed"),
            ("audit the change set", "running"),
            ("audit the change set", "completed"),
            ("conclude the release audit", "completed"),
            ("inspect the version files", "running"),
            ("inspect the version files", "completed"),
            ("replace the internal release versions", "running"),
            ("replace the internal release versions", "completed"),
            ("decide the version replacement", "completed"),
            ("apply the final release version", "completed"),
            ("conclude the release finalization", "completed"),
        ]
        for name, events in (
            ("scoped", scoped_events),
            ("unscoped", unscoped_events),
        ):
            with self.subTest(follower=name):
                actions = [
                    item
                    for item in events
                    if item.get("event") == "activity"
                    and item.get("action") in selected
                ]
                self.assertEqual(
                    [(item["action"], item["state"]) for item in actions],
                    expected,
                )
                self.assertTrue(
                    all(
                        item.get("project") == self.project_id
                        for item in actions
                    )
                )
                self.assertTrue(
                    all(
                        item.get("work") == "release"
                        and item.get("work_id") == str(release["id"])
                        and item.get("stage") == "release"
                        for item in actions
                    )
                )
                seen = [(item["id"], item["state"]) for item in actions]
                self.assertEqual(len(seen), len(set(seen)))


if __name__ == "__main__":
    unittest.main()
