"""Parallel work on independent projects inside one synchronous daemon.

Every check starts from a fresh home, fresh projects and fresh tasks, and
waits on events rather than elapsed time, so the order of the checks and the
speed of the machine never decide an outcome.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from forgel import (
    api_requests,
    daemon_api,
    daemon_config,
    forwarding,
    pending,
    preemption,
    questions,
    runtime_ops,
)
from forgel.config import Settings
from forgel.daemon import run_daemon, run_once
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.release_train import plan_release, save_release
from forgel.tasks import create_task, get_task, list_tasks, update_task
from tests import http_support

REPO_ROOT = Path(__file__).resolve().parents[1]


def wait_for(predicate, timeout: float = 5.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return True
        time.sleep(0.005)
    return predicate()


class LocalClient:
    """A thread-safe local model stand-in shared by project workers."""

    answers_local = True

    def __init__(
        self,
        answer: str = "noted",
        *,
        answer_started: threading.Event | None = None,
        release_answer: threading.Event | None = None,
    ) -> None:
        self.answer = answer
        self.answer_started = answer_started
        self.release_answer = release_answer
        self.lock = threading.Lock()
        self.prompts: list[str] = []

    def complete(self, messages, model=None) -> str:
        system = str(messages[0].content) if messages else ""
        content = " ".join(
            str(getattr(message, "content", ""))
            for message in messages
            if getattr(message, "role", "") == "user"
        )
        with self.lock:
            self.prompts.append(content)
        if "You classify the owner's message" in system:
            return json.dumps({"kind": "question"})
        if self.answer_started is not None:
            self.answer_started.set()
        if self.release_answer is not None:
            if not self.release_answer.wait(10):
                raise RuntimeError("the test never released the answer")
        return self.answer


def agent_factory(hooks: dict[str, object]):
    """Fake coding agents that run one deterministic hook per project."""

    class FakeCodingAgent:
        def __init__(self, settings, ledger, model) -> None:
            pass

        def run(self, project, task, log):
            layout = ProjectLayout.detect(project["workspace"])
            hook = hooks.get(str(project["id"]))
            summary = f"completed {task['id']}"
            if hook is not None:
                outcome = hook(project, task, layout)
                if isinstance(outcome, dict) and outcome.get("summary"):
                    summary = str(outcome["summary"])
            update_task(
                layout,
                str(task["id"]),
                status="done",
                result={"summary": summary},
            )
            return SimpleNamespace(status="done", control=None)

    return FakeCodingAgent


class ParallelProjectsTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.settings = self._settings(self.home)
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)

    def _settings(self, home: Path, **overrides: object) -> Settings:
        return Settings(
            home=home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            task_qa=False,
            task_review=False,
            free_text_spec=False,
            peak_policy="always",
            **overrides,
        )

    def _project(
        self,
        name: str,
        *,
        settings: Settings | None = None,
        ledger: Ledger | None = None,
        with_task: bool = True,
    ):
        settings = settings or self.settings
        ledger = ledger or self.ledger
        project_id = create_project(
            settings, ledger, name, "A brief.", mode="brownfield"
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
        task = None
        if with_task:
            task = create_task(
                layout,
                f"Work for {name}",
                ["Do it"],
                ["It is done"],
                repo_id="main",
            )
        return project, layout, task

    def _start_cycle(self, client=None, server=None):
        errors: list[BaseException] = []
        log = lambda _message: None  # noqa: E731 - silent test log

        def run() -> None:
            try:
                if server is None:
                    run_once(
                        self.settings,
                        self.ledger,
                        log=log,
                        client=client,
                    )
                else:
                    with preemption.daemon_scope(
                        self.settings,
                        self.ledger,
                        log,
                        server=server,
                        client=client,
                    ):
                        run_once(
                            self.settings,
                            self.ledger,
                            log=log,
                            client=client,
                        )
            except BaseException as exc:  # noqa: BLE001 - surfaced by the test
                errors.append(exc)

        runner = threading.Thread(target=run, daemon=True)
        runner.start()
        return runner, errors

    # ------------------------------------------------ parallel progress

    def test_a_held_step_in_one_project_does_not_delay_another(self) -> None:
        alpha, layout_a, task_a = self._project("Alpha")
        beta, layout_b, task_b = self._project("Beta")
        alpha_started = threading.Event()
        release_alpha = threading.Event()
        beta_finished = threading.Event()
        threads: dict[str, str] = {}
        lock = threading.Lock()

        def alpha_hook(project, task, layout):
            with lock:
                threads["alpha"] = threading.current_thread().name
            alpha_started.set()
            if not release_alpha.wait(10):
                raise RuntimeError("the held step was never released")
            return {"summary": "alpha done"}

        def beta_hook(project, task, layout):
            with lock:
                threads["beta"] = threading.current_thread().name
            beta_finished.set()
            return {"summary": "beta done"}

        client = LocalClient()
        hooks = {
            str(alpha["id"]): alpha_hook,
            str(beta["id"]): beta_hook,
        }
        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch("forgel.daemon.handle_failure"),
        ):
            runner, errors = self._start_cycle(client)
            try:
                self.assertTrue(alpha_started.wait(5), "Alpha never started")
                self.assertTrue(
                    beta_finished.wait(5),
                    "Beta did not finish while Alpha's step was held",
                )
                self.assertTrue(
                    runner.is_alive(),
                    "the cycle ended while Alpha's step was held",
                )
            finally:
                release_alpha.set()
                runner.join(10)
        self.assertFalse(runner.is_alive())
        self.assertEqual(errors, [])
        self.assertEqual(
            get_task(layout_a, str(task_a["id"]))["status"], "done"
        )
        self.assertEqual(
            get_task(layout_b, str(task_b["id"]))["status"], "done"
        )
        self.assertNotEqual(threads["alpha"], threads["beta"])
        self.assertNotEqual(threads["alpha"], threading.main_thread().name)
        self.assertNotEqual(threads["beta"], threading.main_thread().name)

    def test_a_project_records_the_same_outcome_alone_and_alongside(
        self,
    ) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        alone_settings = self._settings(Path(tmp.name))
        alone_ledger = Ledger(alone_settings.db_path)
        self.addCleanup(alone_ledger.close)
        alone, alone_layout, alone_task = self._project(
            "Alpha",
            settings=alone_settings,
            ledger=alone_ledger,
        )

        def run_alone(project, task, layout):
            return {"summary": "alpha result"}

        with (
            patch(
                "forgel.daemon.CodingAgent",
                agent_factory({str(alone["id"]): run_alone}),
            ),
            patch("forgel.daemon.handle_failure"),
        ):
            run_once(
                alone_settings,
                alone_ledger,
                log=lambda _message: None,
                client=LocalClient(),
            )
        recorded_alone = get_task(alone_layout, str(alone_task["id"]))

        alpha, layout_a, task_a = self._project("Alpha parallel")
        beta, _layout_b, _task_b = self._project("Beta parallel")

        def run_alpha(project, task, layout):
            return {"summary": "alpha result"}

        def run_beta(project, task, layout):
            return {"summary": "beta result"}

        with (
            patch(
                "forgel.daemon.CodingAgent",
                agent_factory(
                    {
                        str(alpha["id"]): run_alpha,
                        str(beta["id"]): run_beta,
                    }
                ),
            ),
            patch("forgel.daemon.handle_failure"),
        ):
            run_once(
                self.settings,
                self.ledger,
                log=lambda _message: None,
                client=LocalClient(),
            )
        recorded_parallel = get_task(layout_a, str(task_a["id"]))
        assert recorded_alone is not None and recorded_parallel is not None
        self.assertEqual(recorded_parallel["status"], recorded_alone["status"])
        self.assertEqual(
            recorded_parallel["result"]["summary"],
            recorded_alone["result"]["summary"],
        )

    def test_a_projects_own_steps_never_overlap_and_keep_their_order(
        self,
    ) -> None:
        alpha, _layout_a, task_a = self._project("Order Alpha")
        beta, _layout_b, task_b = self._project("Order Beta")
        barrier = threading.Barrier(2)
        lock = threading.Lock()
        events: list[tuple[str, str, object, str]] = []

        def make_hook(project_id: str):
            def hook(project, task, layout):
                thread = threading.current_thread().name
                barrier.wait(timeout=5)
                for step in (1, 2, 3):
                    with lock:
                        events.append((project_id, "enter", step, thread))
                    with lock:
                        events.append((project_id, "exit", step, thread))
                return {"summary": f"{project_id} done"}

            return hook

        with (
            patch(
                "forgel.daemon.CodingAgent",
                agent_factory(
                    {
                        str(alpha["id"]): make_hook(str(alpha["id"])),
                        str(beta["id"]): make_hook(str(beta["id"])),
                    }
                ),
            ),
            patch("forgel.daemon.handle_failure"),
        ):
            run_once(
                self.settings,
                self.ledger,
                log=lambda _message: None,
                client=LocalClient(),
            )
        self.assertEqual(
            get_task(
                ProjectLayout.detect(alpha["workspace"]), str(task_a["id"])
            )["status"],
            "done",
        )
        self.assertEqual(
            get_task(
                ProjectLayout.detect(beta["workspace"]), str(task_b["id"])
            )["status"],
            "done",
        )
        for project in (alpha, beta):
            project_id = str(project["id"])
            own = [item for item in events if item[0] == project_id]
            self.assertEqual(
                [(item[1], item[2]) for item in own],
                [
                    ("enter", 1),
                    ("exit", 1),
                    ("enter", 2),
                    ("exit", 2),
                    ("enter", 3),
                    ("exit", 3),
                ],
            )
            thread_names = {item[3] for item in own}
            self.assertEqual(len(thread_names), 1, own)
        thread_a = {item[3] for item in events if item[0] == str(alpha["id"])}
        thread_b = {item[3] for item in events if item[0] == str(beta["id"])}
        self.assertNotEqual(thread_a, thread_b)

    # ---------------------------------------------- waiting and the limit

    def test_waiting_projects_hold_no_other_project_back(self) -> None:
        daemon_config.set_value(
            self.home, "daemon.max_projects", "1"
        )
        active, active_layout, active_task = self._project("Active")
        paused, paused_layout, paused_task = self._project("Paused")
        update_task(paused_layout, str(paused_task["id"]), status="paused")
        stopped, stopped_layout, stopped_task = self._project("Stopped")
        release = plan_release(
            stopped_layout,
            stopped,
            "20260101000000000000_stopped",
            "Stopped release",
            "run the stopped release",
            "minor",
            [],
        )
        release["status"] = "stopped"
        release["tasks"] = [str(stopped_task["id"])]
        save_release(stopped_layout, release)
        update_task(
            stopped_layout,
            str(stopped_task["id"]),
            status="pending",
            release_id=str(release["id"]),
        )
        awaiting, awaiting_layout, _ = self._project(
            "Awaiting", with_task=False
        )
        question = questions.ask(
            awaiting_layout,
            questions.PLANNER,
            "Which way?",
            ["Left", "Right"],
        )

        active_started = threading.Event()
        release_active = threading.Event()

        def hook(project, task, layout):
            active_started.set()
            if not release_active.wait(10):
                raise RuntimeError("the active project's step was never released")
            return {"summary": "active done"}

        logs: list[str] = []

        def run() -> None:
            run_once(
                self.settings,
                self.ledger,
                log=logs.append,
                client=LocalClient(),
            )

        runner = threading.Thread(target=run, daemon=True)
        with (
            patch.object(
                self.ledger,
                "list_projects",
                return_value=[active, paused, stopped, awaiting],
            ),
            patch(
                "forgel.daemon.CodingAgent",
                agent_factory({str(active["id"]): hook}),
            ),
            patch("forgel.daemon.handle_failure"),
        ):
            runner.start()
            try:
                self.assertTrue(
                    active_started.wait(5),
                    "the active project did not start beside waiting ones",
                )
                self.assertTrue(
                    wait_for(
                        lambda: any(
                            "task paused" in line
                            and str(paused["id"]) in line
                            for line in logs
                        )
                        and any(
                            "release stopped by the owner" in line
                            and str(stopped["id"]) in line
                            for line in logs
                        )
                    ),
                    "a waiting project waited behind the active one",
                )
                self.assertFalse(release_active.is_set())
            finally:
                release_active.set()
                runner.join(10)
        self.assertFalse(runner.is_alive())
        self.assertEqual(
            get_task(active_layout, str(active_task["id"]))["status"],
            "done",
        )
        self.assertEqual(
            get_task(paused_layout, str(paused_task["id"]))["status"],
            "paused",
        )
        self.assertEqual(
            get_task(stopped_layout, str(stopped_task["id"]))["status"],
            "pending",
        )
        self.assertEqual(
            [item.id for item in questions.pending(awaiting_layout)],
            [question.id],
        )
        self.assertEqual(list_tasks(awaiting_layout), [])
        self.assertNotEqual(str(awaiting["id"]), str(active["id"]))

    def test_the_limit_bounds_projects_in_progress_and_every_one_finishes(
        self,
    ) -> None:
        daemon_config.set_value(self.home, "daemon.max_projects", "2")
        projects = [self._project(f"Bound {index}") for index in range(5)]
        condition = threading.Condition()
        state = {
            "active": 0,
            "max_active": 0,
            "started": [],
            "finished": [],
        }
        gates = {
            str(project["id"]): threading.Event()
            for project, _layout, _task in projects
        }

        def hook(project, task, layout):
            project_id = str(project["id"])
            with condition:
                state["active"] += 1
                state["max_active"] = max(
                    state["max_active"], state["active"]
                )
                state["started"].append(project_id)
                condition.notify_all()
            if not gates[project_id].wait(10):
                raise RuntimeError("the test never released the project")
            with condition:
                state["active"] -= 1
                state["finished"].append(project_id)
                condition.notify_all()
            return {"summary": f"{project_id} done"}

        hooks = {
            str(project["id"]): hook for project, _layout, _task in projects
        }
        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch("forgel.daemon.handle_failure"),
        ):
            runner, errors = self._start_cycle(LocalClient())
            try:
                self.assertTrue(
                    wait_for(
                        lambda: len(state["started"]) >= 2, 5
                    )
                )
                self.assertEqual(
                    len(state["started"]),
                    2,
                    "more projects started than the configured limit",
                )
                self.assertEqual(state["max_active"], 2)
                first = state["started"][0]
                gates[first].set()
                self.assertTrue(
                    wait_for(lambda: len(state["started"]) >= 3, 5),
                    "a waiting project did not start when a place freed",
                )
                self.assertEqual(state["max_active"], 2)
                for event in gates.values():
                    event.set()
                runner.join(10)
            finally:
                for event in gates.values():
                    event.set()
                runner.join(10)
        self.assertFalse(runner.is_alive())
        self.assertEqual(errors, [])
        self.assertEqual(len(state["finished"]), 5)
        self.assertLessEqual(state["max_active"], 2)
        for project, layout, task in projects:
            self.assertEqual(
                get_task(layout, str(task["id"]))["status"], "done"
            )

    def test_a_limit_of_one_works_on_one_project_at_a_time(self) -> None:
        daemon_config.set_value(self.home, "daemon.max_projects", "1")
        projects = [
            self._project("Single First"),
            self._project("Single Second"),
        ]
        condition = threading.Condition()
        state = {"active": 0, "max_active": 0, "started": []}
        gates = {
            str(project["id"]): threading.Event()
            for project, _layout, _task in projects
        }

        def hook(project, task, layout):
            project_id = str(project["id"])
            with condition:
                state["active"] += 1
                state["max_active"] = max(
                    state["max_active"], state["active"]
                )
                state["started"].append(project_id)
                condition.notify_all()
            if not gates[project_id].wait(10):
                raise RuntimeError("the held project was never released")
            with condition:
                state["active"] -= 1
            return {"summary": f"{project_id} done"}

        hooks = {
            str(project["id"]): hook
            for project, _layout, _task in projects
        }
        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch("forgel.daemon.handle_failure"),
        ):
            runner, errors = self._start_cycle(LocalClient())
            try:
                self.assertTrue(
                    wait_for(lambda: len(state["started"]) >= 1, 5)
                )
                first = state["started"][0]
                other = next(
                    project_id for project_id in gates if project_id != first
                )
                self.assertFalse(
                    wait_for(lambda: other in state["started"], 0.5),
                    "a second project started while the limit was one",
                )
                self.assertEqual(state["max_active"], 1)
                gates[first].set()
                self.assertTrue(
                    wait_for(lambda: other in state["started"], 5),
                    "the waiting project never started when the place freed",
                )
                gates[other].set()
                runner.join(10)
            finally:
                for event in gates.values():
                    event.set()
                runner.join(10)
        self.assertFalse(runner.is_alive())
        self.assertEqual(errors, [])
        self.assertEqual(state["max_active"], 1)
        for _project, layout, task in projects:
            self.assertEqual(
                get_task(layout, str(task["id"]))["status"], "done"
            )

    # ------------------------------------------------ configurable limit

    def test_the_default_limit_is_more_than_one_and_bad_values_are_refused(
        self,
    ) -> None:
        self.assertGreater(daemon_config.max_projects(self.home), 1)
        self.assertEqual(
            daemon_config.get_value(self.home, "daemon.max_projects"),
            daemon_config.DEFAULT_MAX_PROJECTS,
        )
        daemon_config.set_value(self.home, "daemon.max_projects", "1")
        self.assertEqual(daemon_config.max_projects(self.home), 1)
        path = daemon_config.config_path(self.home)
        before = path.read_bytes()
        for value in ("0", "-3", "two", "1.5", ""):
            with self.subTest(value=value):
                with self.assertRaises(
                    daemon_config.DaemonConfigError
                ) as caught:
                    daemon_config.set_value(
                        self.home, "daemon.max_projects", value
                    )
                self.assertIn("daemon.max_projects", str(caught.exception))
                self.assertEqual(path.read_bytes(), before)

    def test_the_daemon_refuses_an_unusable_configured_limit(self) -> None:
        _project, layout, task = self._project("Refused")
        path = daemon_config.config_path(self.home)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("[daemon]\nmax_projects = 0\n", encoding="utf-8")
        logs: list[str] = []
        cycles = run_daemon(
            self.settings,
            self.ledger,
            once=True,
            log=logs.append,
        )
        self.assertEqual(cycles, 0)
        self.assertTrue(
            any("daemon.max_projects" in line for line in logs), logs
        )
        stored = get_task(layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "pending")

    # ---------------------------------------- unchanged intra-project work

    def test_an_owner_message_is_taken_up_for_its_project_only(self) -> None:
        alpha, layout_a, task_a = self._project("Message Alpha")
        beta, layout_b, task_b = self._project("Message Beta")
        message_started = threading.Event()
        release_answer = threading.Event()
        alpha_ready = threading.Event()
        queue_message = threading.Event()
        beta_finished = threading.Event()
        lock = threading.Lock()
        events: list[tuple[str, str]] = []
        answers = LocalClient(
            "answer for alpha",
            answer_started=message_started,
            release_answer=release_answer,
        )

        def alpha_hook(project, task, layout):
            with lock:
                events.append(("alpha", "step1"))
            alpha_ready.set()
            if not queue_message.wait(10):
                raise RuntimeError("the message was never queued")
            preemption.checkpoint()
            with lock:
                events.append(("alpha", "step2"))
            return {"summary": "alpha done"}

        def beta_hook(project, task, layout):
            if not message_started.wait(10):
                raise RuntimeError("alpha never handled its message")
            preemption.checkpoint()
            with lock:
                events.append(("beta", "step1"))
            preemption.checkpoint()
            with lock:
                events.append(("beta", "step2"))
            beta_finished.set()
            return {"summary": "beta done"}

        hooks = {
            str(alpha["id"]): alpha_hook,
            str(beta["id"]): beta_hook,
        }
        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch("forgel.daemon.handle_failure"),
        ):
            runner, errors = self._start_cycle(answers)
            try:
                self.assertTrue(alpha_ready.wait(5))
                pending.queue_message(
                    layout_a,
                    str(alpha["id"]),
                    "local",
                    "owner",
                    "status of alpha?",
                )
                queue_message.set()
                self.assertTrue(
                    message_started.wait(5),
                    "alpha did not take up its owner message at the step",
                )
                self.assertTrue(
                    beta_finished.wait(5),
                    "beta was suspended by alpha's owner message",
                )
                self.assertFalse(release_answer.is_set())
            finally:
                release_answer.set()
                queue_message.set()
                runner.join(10)
        self.assertFalse(runner.is_alive())
        self.assertEqual(errors, [])
        self.assertEqual(
            get_task(layout_a, str(task_a["id"]))["status"], "done"
        )
        self.assertEqual(
            get_task(layout_b, str(task_b["id"]))["status"], "done"
        )
        self.assertEqual(pending.waiting(layout_a), [])
        self.assertEqual(pending.waiting(layout_b), [])
        alpha_events = [name for pid, name in events if pid == "alpha"]
        beta_events = [name for pid, name in events if pid == "beta"]
        self.assertEqual(alpha_events, ["step1", "step2"])
        self.assertEqual(beta_events, ["step1", "step2"])
        taken_a = list(
            layout_a.artifact(pending.TAKEN_DIR).glob("*.json")
        )
        taken_b = list(
            layout_b.artifact(pending.TAKEN_DIR).glob("*.json")
        )
        self.assertEqual(len(taken_a), 1)
        self.assertEqual(taken_b, [])
        self.assertNotEqual(str(alpha["id"]), str(beta["id"]))

    def test_question_answers_stay_with_their_own_project(self) -> None:
        awaiting, layout_a, _ = self._project("Question Alpha", with_task=False)
        active, layout_b, task_b = self._project("Question Beta")
        question_a = questions.ask(
            layout_a, questions.PLANNER, "Pick a colour?", ["Red", "Blue"]
        )
        question_b = questions.ask(
            layout_b, questions.PLANNER, "Pick a colour?", ["Red", "Blue"]
        )
        done_b = threading.Event()

        def hook(project, task, layout):
            done_b.set()
            return {"summary": "beta done"}

        with (
            patch(
                "forgel.daemon.CodingAgent",
                agent_factory({str(active["id"]): hook}),
            ),
            patch("forgel.daemon.handle_failure"),
        ):
            run_once(
                self.settings,
                self.ledger,
                log=lambda _message: None,
                client=LocalClient(),
            )
        self.assertTrue(done_b.is_set())
        self.assertEqual(
            get_task(layout_b, str(task_b["id"]))["status"], "done"
        )
        self.assertEqual(
            [item.id for item in questions.pending(layout_a)],
            [question_a.id],
        )
        self.assertEqual(
            [item.id for item in questions.pending(layout_b)],
            [question_b.id],
        )

        questions.answer(layout_a, question_a.id, choices=["Red"])
        answered_a = questions.get(layout_a, question_a.id)
        untouched_b = questions.get(layout_b, question_b.id)
        self.assertEqual(answered_a.status, questions.ANSWERED)
        self.assertEqual(
            answered_a.answer["choices"][0]["label"], "Red"
        )
        self.assertEqual(untouched_b.status, questions.PENDING)
        self.assertIsNone(untouched_b.answer)
        self.assertEqual(
            [item.id for item in questions.pending(layout_b)],
            [question_b.id],
        )

        questions.answer(layout_b, question_b.id, choices=["Blue"])
        answered_b = questions.get(layout_b, question_b.id)
        self.assertEqual(answered_b.status, questions.ANSWERED)
        self.assertEqual(
            answered_b.answer["choices"][0]["label"], "Blue"
        )
        self.assertEqual(
            questions.get(layout_a, question_a.id).answer["choices"][0][
                "label"
            ],
            "Red",
        )
        self.assertNotEqual(str(awaiting["id"]), str(active["id"]))

    def test_interrupting_one_projects_request_leaves_another_untouched(
        self,
    ) -> None:
        alpha, layout_a, task_a = self._project("Interrupt Alpha")
        beta, layout_b, task_b = self._project("Interrupt Beta")
        registry = api_requests.Registry()
        handle_a = registry.begin(
            "request-alpha", "say", str(alpha["id"]), interruptible=True
        )
        handle_b = registry.begin(
            "request-beta", "say", str(beta["id"]), interruptible=True
        )
        alpha_step_started = threading.Event()
        allow_check = threading.Event()
        interrupted = threading.Event()
        beta_active = threading.Event()
        beta_done = threading.Event()
        beta_own_handle = threading.Event()
        alpha_later_ok = threading.Event()
        lock = threading.Lock()

        def alpha_hook(project, task, layout):
            with api_requests.active(handle_a):
                alpha_step_started.set()
                if not allow_check.wait(10):
                    raise RuntimeError("the interruption was never triggered")
                try:
                    preemption.check_interrupted()
                except preemption.RequestInterrupted:
                    pass
                else:
                    raise AssertionError("alpha's request was not interrupted")
            interrupted.set()
            later = api_requests.RequestHandle(
                "request-alpha-later", "say", str(alpha["id"])
            )
            with api_requests.active(later):
                preemption.check_interrupted()
            alpha_later_ok.set()
            return {"summary": "alpha done"}

        def beta_hook(project, task, layout):
            with api_requests.active(handle_b):
                if api_requests.current_request() is handle_b:
                    beta_own_handle.set()
                beta_active.set()
                if not interrupted.wait(10):
                    raise RuntimeError("alpha's request was not interrupted")
                preemption.check_interrupted()
                with lock:
                    preemption.check_interrupted()
            beta_done.set()
            return {"summary": "beta done"}

        hooks = {
            str(alpha["id"]): alpha_hook,
            str(beta["id"]): beta_hook,
        }
        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch("forgel.daemon.handle_failure"),
        ):
            runner, errors = self._start_cycle(LocalClient())
            try:
                self.assertTrue(alpha_step_started.wait(5))
                self.assertTrue(beta_active.wait(5))
                self.assertTrue(beta_own_handle.is_set())
                wrong_scope = registry.interrupt(
                    "request-alpha", str(beta["id"])
                )
                self.assertFalse(wrong_scope["interrupted"])
                self.assertEqual(wrong_scope["reason"], "unknown")
                self.assertFalse(handle_a.stop.is_set())
                outcome = registry.interrupt(
                    "request-alpha", str(alpha["id"])
                )
                self.assertTrue(outcome["interrupted"])
                allow_check.set()
                self.assertTrue(interrupted.wait(5))
                self.assertTrue(beta_done.wait(5))
                self.assertTrue(alpha_later_ok.wait(5))
                runner.join(10)
            finally:
                interrupted.set()
                allow_check.set()
                runner.join(10)
        self.assertFalse(runner.is_alive())
        self.assertEqual(errors, [])
        self.assertTrue(handle_a.interrupted)
        self.assertFalse(handle_b.interrupted)
        self.assertFalse(handle_b.stop.is_set())
        self.assertEqual(
            get_task(layout_a, str(task_a["id"]))["status"], "done"
        )
        self.assertEqual(
            get_task(layout_b, str(task_b["id"]))["status"], "done"
        )

    def test_a_failing_project_leaves_the_daemon_and_other_projects_working(
        self,
    ) -> None:
        failing, failing_layout, failing_task = self._project("Failing")
        healthy, healthy_layout, healthy_task = self._project("Healthy")
        failures: list[str] = []

        def failing_hook(project, task, layout):
            raise RuntimeError("step exploded")

        def healthy_hook(project, task, layout):
            return {"summary": "healthy done"}

        def record_failure(
            settings, ledger, project, layout, task_id, client, log
        ):
            stored = get_task(layout, task_id)
            if stored is not None and stored.get("status") == "failed":
                failures.append(str(project["id"]))

        logs: list[str] = []
        hooks = {
            str(failing["id"]): failing_hook,
            str(healthy["id"]): healthy_hook,
        }
        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch(
                "forgel.daemon.handle_failure", side_effect=record_failure
            ),
        ):
            run_once(
                self.settings,
                self.ledger,
                log=logs.append,
                client=LocalClient(),
            )
        stored = get_task(failing_layout, str(failing_task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "failed")
        self.assertIn("step exploded", stored["result"]["summary"])
        self.assertEqual(
            get_task(healthy_layout, str(healthy_task["id"]))["status"],
            "done",
        )
        self.assertEqual(failures, [str(failing["id"])])
        self.assertTrue(
            any(
                str(failing["id"]) in line and "crashed" in line
                for line in logs
            ),
            logs,
        )
        self.assertFalse(
            any(
                str(healthy["id"]) in line
                and ("crashed" in line or "failed" in line)
                for line in logs
            ),
            logs,
        )
        # The daemon keeps running its loop after one project's failure.
        cycles = run_daemon(
            self.settings,
            self.ledger,
            once=True,
            log=logs.append,
        )
        self.assertEqual(cycles, 1)

    def test_a_crashing_project_iteration_does_not_stop_the_daemon(self) -> None:
        alpha, _layout_a, task_a = self._project("Crash Alpha")
        beta, layout_b, task_b = self._project("Crash Beta")
        logs: list[str] = []

        def run_task(settings, ledger, project, layout, task, client, log):
            if str(project["id"]) == str(alpha["id"]):
                raise RuntimeError("iteration crashed")
            update_task(
                layout,
                str(task["id"]),
                status="done",
                result={"summary": "beta done"},
            )
            return True

        with patch("forgel.daemon._run_task", side_effect=run_task):
            processed = run_once(
                self.settings,
                self.ledger,
                log=logs.append,
                client=LocalClient(),
            )
        self.assertEqual(
            get_task(layout_b, str(task_b["id"]))["status"], "done"
        )
        stored_alpha = get_task(
            ProjectLayout.detect(alpha["workspace"]), str(task_a["id"])
        )
        assert stored_alpha is not None
        self.assertEqual(stored_alpha["status"], "pending")
        self.assertTrue(
            any(
                str(alpha["id"]) in line
                and "iteration failed" in line
                and "iteration crashed" in line
                for line in logs
            ),
            logs,
        )
        self.assertFalse(
            any(
                str(beta["id"]) in line and "iteration failed" in line
                for line in logs
            ),
            logs,
        )
        self.assertIn(str(beta["id"]), processed)

    # ----------------------------- requests beside running project workers

    def _request_frame(
        self,
        cwd: Path,
        env: dict[str, str],
        request_id: str,
    ) -> dict:
        return daemon_api.request_from_argv(
            ["status", "--json", "--home", str(self.home)],
            cwd=str(cwd),
            env=env,
            surface="json",
            stdin={"present": False, "isatty": False, "answerable": True},
            request_id=request_id,
        )

    def test_a_request_served_while_a_project_steps_stays_isolated(
        self,
    ) -> None:
        alpha, layout_a, task_a = self._project("Request Alpha")
        beta, layout_b, task_b = self._project("Request Beta")
        work = self.home / "client-work"
        work.mkdir()
        server = forwarding.DaemonRequestServer(
            self.home, lambda _message: None
        )
        self.addCleanup(server.close)
        serve_now = threading.Event()
        request_started = threading.Event()
        step_done = {
            str(alpha["id"]): threading.Event(),
            str(beta["id"]): threading.Event(),
        }
        observed: dict[str, dict[str, str]] = {}
        lock = threading.Lock()
        marker = "FORGEL_CLIENT_ONLY_MARKER"
        daemon_cwd = os.getcwd()

        def child_state() -> str:
            completed = subprocess.run(
                [
                    sys.executable,
                    "-c",
                    "import os, sys; sys.stdout.write("
                    "os.getcwd() + '|' + "
                    f"os.environ.get('{marker}', '') + '|' + {marker!r})",
                ],
                capture_output=True,
                text=True,
                timeout=30,
            )
            return completed.stdout.strip()

        def make_hook(project_id: str):
            def hook(project, task, layout):
                if not serve_now.wait(10):
                    raise RuntimeError("the request never reached the server")
                # The step boundary is where a waiting request is taken up.
                preemption.checkpoint()
                if not request_started.wait(10):
                    raise RuntimeError("the request was never served")
                if project_id == str(alpha["id"]):
                    print(f"PROJECT-OUTPUT-{project_id}")
                with lock:
                    observed[project_id] = {
                        "cwd": os.getcwd(),
                        "marker": os.environ.get(marker, ""),
                        "child": child_state(),
                    }
                step_done[project_id].set()
                return {"summary": f"{project_id} done"}

            return hook

        hooks = {
            str(alpha["id"]): make_hook(str(alpha["id"])),
            str(beta["id"]): make_hook(str(beta["id"])),
        }
        request_seen: dict[str, object] = {}
        exchanges: dict[str, object] = {}

        def execute(arguments):
            request_started.set()
            request_seen["cwd"] = os.getcwd()
            request_seen["marker"] = os.environ.get(marker, "")
            request_seen["child"] = child_state()
            (work / "relative.txt").write_text("relative", encoding="utf-8")
            request_seen["relative"] = Path("relative.txt").resolve().read_text(
                encoding="utf-8"
            )
            request_seen["resolved_cwd"] = str(Path(".").resolve(strict=True))
            print("REQUEST-OUTPUT")
            deadline = time.monotonic() + 10
            while time.monotonic() < deadline and not any(
                event.is_set() for event in step_done.values()
            ):
                time.sleep(0.005)
            request_seen["project_step_finished"] = any(
                event.is_set() for event in step_done.values()
            )
            return 0

        frame = self._request_frame(
            work,
            {
                "FORGEL_HOME": str(self.home),
                "PATH": os.environ.get("PATH", ""),
                marker: "client",
            },
            "request-isolation",
        )

        def deliver() -> None:
            result, output, frames = http_support.exchange(
                self.home, frame, timeout=30.0
            )
            exchanges["result"] = result
            exchanges["output"] = output
            exchanges["frames"] = frames

        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch("forgel.daemon.handle_failure"),
            patch("forgel.entry.execute", side_effect=execute),
        ):
            runner, errors = self._start_cycle(LocalClient(), server=server)
            client_thread = threading.Thread(target=deliver, daemon=True)
            client_thread.start()
            try:
                self.assertTrue(
                    server.wait(10),
                    "the request never reached the daemon server",
                )
                serve_now.set()
                client_thread.join(20)
                runner.join(20)
            finally:
                serve_now.set()
                client_thread.join(20)
                runner.join(20)
        self.assertFalse(runner.is_alive())
        self.assertFalse(client_thread.is_alive())
        self.assertEqual(errors, [])
        result = exchanges.get("result")
        self.assertIsInstance(result, dict)
        assert isinstance(result, dict)
        self.assertTrue(result.get("ok"), result)
        reply_output = "".join(
            str(data)
            for stream, data in exchanges.get("output", [])
            if stream in {"stdout", "stderr"}
        )
        self.assertIn("REQUEST-OUTPUT", reply_output)
        self.assertNotIn("PROJECT-OUTPUT", reply_output)
        self.assertEqual(
            Path(str(request_seen.get("cwd"))).resolve(), work.resolve()
        )
        self.assertEqual(request_seen.get("marker"), "client")
        request_child = str(request_seen.get("child") or "").split("|")
        self.assertEqual(Path(request_child[0]).resolve(), work.resolve())
        self.assertEqual(request_child[1:], ["client", marker])
        self.assertEqual(request_seen.get("relative"), "relative")
        self.assertEqual(
            Path(str(request_seen.get("resolved_cwd"))).resolve(),
            work.resolve(),
        )
        self.assertTrue(
            request_seen.get("project_step_finished"),
            "a project step was suspended by the served request",
        )
        for project, layout, task in (
            (alpha, layout_a, task_a),
            (beta, layout_b, task_b),
        ):
            project_id = str(project["id"])
            seen = observed.get(project_id)
            self.assertIsNotNone(seen, project_id)
            assert seen is not None
            self.assertEqual(
                Path(seen["cwd"]).resolve(), Path(daemon_cwd).resolve()
            )
            self.assertEqual(seen["marker"], "")
            seen_child = seen["child"].split("|")
            self.assertEqual(
                Path(seen_child[0]).resolve(), Path(daemon_cwd).resolve()
            )
            self.assertEqual(seen_child[1:], ["", marker])
            self.assertEqual(
                get_task(layout, str(task["id"]))["status"], "done"
            )

    def test_a_drive_request_served_in_a_cycle_does_not_rerun_projects(
        self,
    ) -> None:
        alpha, layout_a, task_a = self._project("Drive Alpha")
        beta, layout_b, task_b = self._project("Drive Beta")
        server = forwarding.DaemonRequestServer(
            self.home, lambda _message: None
        )
        self.addCleanup(server.close)
        serve_now = threading.Event()
        release = threading.Event()
        entries: dict[str, int] = {}
        current: dict[str, int] = {}
        highest: dict[str, int] = {}
        lock = threading.Lock()
        request_seen: dict[str, object] = {}
        exchanges: dict[str, object] = {}

        def make_hook(project_id: str):
            def hook(project, task, layout):
                with lock:
                    entries[project_id] = entries.get(project_id, 0) + 1
                    current[project_id] = current.get(project_id, 0) + 1
                    highest[project_id] = max(
                        highest.get(project_id, 0), current[project_id]
                    )
                if not serve_now.wait(10):
                    raise RuntimeError("the request never reached the server")
                preemption.checkpoint()
                if not release.wait(10):
                    raise RuntimeError("the held step was never released")
                with lock:
                    current[project_id] -= 1
                return {"summary": f"{project_id} done"}

            return hook

        hooks = {
            str(alpha["id"]): make_hook(str(alpha["id"])),
            str(beta["id"]): make_hook(str(beta["id"])),
        }

        def execute(arguments):
            request_seen["drive"] = runtime_ops.run_operation(
                self.settings,
                self.ledger,
                alpha,
                "drive",
                {},
                LocalClient(),
                lambda _message: None,
            )
            with lock:
                request_seen["entries"] = dict(entries)
                request_seen["highest"] = dict(highest)
                request_seen["current"] = dict(current)
            for project, layout, task in (
                (alpha, layout_a, task_a),
                (beta, layout_b, task_b),
            ):
                stored = get_task(layout, str(task["id"]))
                assert stored is not None
                request_seen[f"status:{project['id']}"] = str(
                    stored.get("status") or ""
                )
                request_seen[f"resume:{project['id']}"] = (
                    stored.get("result") or {}
                ).get("resume_count")
            return 0

        frame = self._request_frame(
            self.home,
            {
                "FORGEL_HOME": str(self.home),
                "PATH": os.environ.get("PATH", ""),
            },
            "request-drive",
        )

        def deliver() -> None:
            result, output, frames = http_support.exchange(
                self.home, frame, timeout=30.0
            )
            exchanges["result"] = result
            exchanges["output"] = output
            exchanges["frames"] = frames

        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch("forgel.daemon.handle_failure"),
            patch("forgel.entry.execute", side_effect=execute),
        ):
            runner, errors = self._start_cycle(LocalClient(), server=server)
            client_thread = threading.Thread(target=deliver, daemon=True)
            client_thread.start()
            try:
                self.assertTrue(
                    server.wait(10),
                    "the request never reached the daemon server",
                )
                serve_now.set()
                client_thread.join(20)
                release.set()
                runner.join(20)
            finally:
                serve_now.set()
                release.set()
                client_thread.join(20)
                runner.join(20)
        self.assertFalse(runner.is_alive())
        self.assertFalse(client_thread.is_alive())
        self.assertEqual(errors, [])
        result = exchanges.get("result")
        self.assertIsInstance(result, dict)
        assert isinstance(result, dict)
        self.assertTrue(result.get("ok"), result)
        self.assertIn("already advancing", str(request_seen.get("drive")))
        for project, layout, task in (
            (alpha, layout_a, task_a),
            (beta, layout_b, task_b),
        ):
            project_id = str(project["id"])
            self.assertEqual(entries.get(project_id), 1, request_seen)
            self.assertEqual(highest.get(project_id), 1, request_seen)
            self.assertEqual(request_seen[f"status:{project_id}"], "running")
            self.assertIsNone(request_seen[f"resume:{project_id}"])
            self.assertEqual(
                get_task(layout, str(task["id"]))["status"], "done"
            )

    def test_a_restart_from_a_served_request_leaves_the_task_queued(
        self,
    ) -> None:
        project, layout, task = self._project("Restart Guard")
        task_id = str(task["id"])
        spec = {
            "title": "Restart Guard",
            "requirements": ["Do it"],
            "acceptance": ["It is done"],
        }

        def restart() -> None:
            runtime_ops.run_operation(
                self.settings,
                self.ledger,
                project,
                "task_restart",
                {"task_id": task_id, "changes": "Do it again"},
                LocalClient(),
                lambda _message: None,
            )

        with (
            patch(
                "forgel.runtime_ops.specs.write_task_spec", return_value=spec
            ),
            patch("forgel.specs.render_spec", return_value="# Task Spec"),
            patch("forgel.tasks.commit_task"),
            patch(
                "forgel.runtime_ops.project_work_running", return_value=True
            ),
            patch("forgel.runtime_ops._run_task") as run_task,
        ):
            with preemption.request_execution():
                restart()
            run_task.assert_not_called()
            stored = get_task(layout, task_id)
            assert stored is not None
            self.assertEqual(stored["status"], "pending")
            # Outside a served request the restarted task runs as before.
            restart()
            self.assertGreaterEqual(run_task.call_count, 1)

    def test_a_project_request_accepted_before_closing_is_answered(self) -> None:
        project, layout, _task = self._project("Closing Alpha", with_task=False)
        project_id = str(project["id"])
        server = forwarding.DaemonRequestServer(
            self.home, lambda _message: None
        )
        stopped = threading.Event()

        def stop_server() -> None:
            server.close()
            stopped.set()

        self.addCleanup(
            lambda: None if stopped.is_set() else server.close()
        )
        seen: list[str] = []
        closer: threading.Thread | None = None

        def execute(arguments):
            seen.extend(str(item) for item in arguments)
            return 0

        frame = daemon_api.request_from_argv(
            [
                "say",
                "--json",
                "--text",
                "are you there?",
                "--actor",
                "owner",
                "--project",
                project_id,
                "--home",
                str(self.home),
            ],
            cwd=str(layout.repo_path("main")),
            env={
                "FORGEL_HOME": str(self.home),
                "PATH": os.environ.get("PATH", ""),
            },
            surface="json",
            stdin={"present": False, "isatty": False, "answerable": True},
            request_id="closing-request",
        )
        self.assertTrue(preemption.acquire_project(project_id))
        released = False
        reply: dict | None = None
        try:
            with patch("forgel.entry.execute", side_effect=execute):
                connection = http_support.open_operation(
                    self.home, frame, timeout=30
                )
                self.assertTrue(
                    wait_for(
                        lambda: bool(
                            server._project_incoming.get(project_id)
                        ),
                        timeout=5,
                    ),
                    "the request never reached the project's queue",
                )
                closer = threading.Thread(target=stop_server, daemon=True)
                closer.start()
                # The project is busy, so the accepted request waits in its
                # queue: closing waits for it instead of dropping it.
                self.assertFalse(stopped.wait(0.3))
                preemption.release_project(project_id)
                released = True
                reply = http_support.read_result(connection)
                connection.close()
                self.assertTrue(
                    stopped.wait(10),
                    "closing did not finish after answering the request",
                )
                closer.join(10)
        finally:
            if not released:
                preemption.release_project(project_id)
            if closer is not None:
                closer.join(10)
            if not stopped.is_set():
                server.close()
                stopped.set()
        self.assertIsNotNone(closer)
        assert closer is not None
        self.assertFalse(closer.is_alive())
        self.assertIsNotNone(reply)
        assert reply is not None
        self.assertEqual(reply.get("type"), "result")
        self.assertTrue(reply.get("ok"), reply)
        self.assertEqual(reply.get("operation"), "say")
        self.assertEqual(reply.get("request_id"), "closing-request")
        self.assertIn("--text", seen)

    def test_a_served_request_never_runs_another_projects_work(self) -> None:
        project, _layout, task = self._project("Busy Guard")
        with (
            patch(
                "forgel.daemon.project_worker_elsewhere", return_value=True
            ),
            patch("forgel.runtime_ops.process_task_result") as process,
        ):
            with preemption.request_execution():
                with self.assertRaises(ValueError) as caught:
                    runtime_ops.run_operation(
                        self.settings,
                        self.ledger,
                        project,
                        "task_process",
                        {"task_id": str(task["id"])},
                        LocalClient(),
                        lambda _message: None,
                    )
            self.assertIn("being worked on", str(caught.exception))
            process.assert_not_called()
            # Outside a served request the same operation runs as before.
            runtime_ops.run_operation(
                self.settings,
                self.ledger,
                project,
                "task_process",
                {"task_id": str(task["id"])},
                LocalClient(),
                lambda _message: None,
            )
            self.assertEqual(process.call_count, 1)

    # ------------------------------------- one synchronous daemon serves all

    def test_one_daemon_serves_both_projects_in_worker_threads(self) -> None:
        alpha, layout_a, task_a = self._project("One Daemon Alpha")
        beta, layout_b, task_b = self._project("One Daemon Beta")
        started = threading.Event()
        release = threading.Event()
        started_projects: list[str] = []
        thread_names: dict[str, str] = {}
        lock = threading.Lock()

        def make_hook(project_id: str):
            def hook(project, task, layout):
                with lock:
                    started_projects.append(project_id)
                    thread_names[project_id] = (
                        threading.current_thread().name
                    )
                    if len(started_projects) == 2:
                        started.set()
                if not release.wait(10):
                    raise RuntimeError("the daemon run was never released")
                return {"summary": f"{project_id} done"}

            return hook

        hooks = {
            str(alpha["id"]): make_hook(str(alpha["id"])),
            str(beta["id"]): make_hook(str(beta["id"])),
        }
        logs: list[str] = []
        result: dict[str, object] = {}

        def run() -> None:
            ledger = Ledger(self.settings.db_path)
            try:
                result["cycles"] = run_daemon(
                    self.settings,
                    ledger,
                    interval=0.02,
                    once=True,
                    log=logs.append,
                    client=LocalClient(),
                )
            except BaseException as exc:  # noqa: BLE001 - surfaced by test
                result["error"] = exc
            finally:
                ledger.close()

        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch("forgel.daemon.handle_failure"),
        ):
            runner = threading.Thread(target=run, daemon=True)
            runner.start()
            try:
                self.assertTrue(
                    started.wait(5),
                    "the two projects did not start in one daemon",
                )
                owner = self.ledger.daemon_lock_owner(3600)
                self.assertIsNotNone(owner)
                assert owner is not None
                self.assertEqual(int(owner["pid"]), os.getpid())
                second = run_daemon(
                    self.settings,
                    self.ledger,
                    once=True,
                    log=lambda _message: None,
                    client=LocalClient(),
                )
                self.assertEqual(second, 0)
                self.assertEqual(len(started_projects), 2)
            finally:
                release.set()
                runner.join(10)
        self.assertFalse(runner.is_alive())
        self.assertNotIn("error", result)
        self.assertEqual(result.get("cycles"), 1)
        self.assertEqual(
            get_task(layout_a, str(task_a["id"]))["status"], "done"
        )
        self.assertEqual(
            get_task(layout_b, str(task_b["id"]))["status"], "done"
        )
        self.assertNotEqual(
            thread_names[str(alpha["id"])],
            thread_names[str(beta["id"])],
        )
        for name in thread_names.values():
            self.assertTrue(name.startswith("forgel-project-"), name)


if __name__ == "__main__":
    unittest.main()
