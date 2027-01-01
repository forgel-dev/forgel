"""A waiting owner message is taken up at the steps of every stage.

Each stage is driven inside the daemon's own processing scope with a queue
that holds one owner message for the next step boundary. The stage must take
the message up after the single step it has in progress - one model call or
one command - and before its next step, and then carry on to its own outcome.
"""

from __future__ import annotations

import contextlib
import json
import shlex
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any, Iterator

from unittest import mock

from forgel import (
    planner,
    preemption,
    prerelease,
    product,
    release_train,
    selection,
    specs,
    task_qa,
    task_review,
)
from forgel.artifacts import write_text
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ModelReply, ToolCall
from forgel.program_manifest import set_entries, write_program
from forgel.projects import create_project
from forgel.release_train import (
    audit_release,
    load_release,
    plan_release,
    process_releases,
    save_release,
)
from forgel.tasks import create_task, get_task, update_task

REPO_ROOT = Path(__file__).resolve().parents[1]

PASS_AUDIT = json.dumps(
    {
        "verdict": "pass",
        "summary": "The change set is coherent and tested.",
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
ROLE_MARKERS: tuple[tuple[str, str], ...] = (
    ("You are the product agent sizing one new product request", "sizing"),
    ("You are the product agent. You maintain the project's", "product"),
    ("You are Forgel's planner for exactly one project.", "planner"),
    ("You are Forgel's requirements writer for exactly one", "spec"),
    ("You are Forgel's release requirements gate", "gate"),
    ("You are an independent reviewer.", "review"),
    ("You review one returned task review verdict", "review_gate"),
    ("You audit a completed release before it is published.", "audit"),
    ("You review one release audit result before", "audit_gate"),
    ("You are the completion step, not the coding agent", "completion"),
    ("You are the selection agent.", "selection"),
    ("You are Forgel's release finalizer.", "finalizer"),
)


def _spec_answer(title: str) -> str:
    return json.dumps(
        {
            "title": title,
            "summary": "The feature exists",
            "problem": "Missing",
            "outcome": "Present",
            "scope": ["the feature"],
            "non_goals": [],
            "requirements": ["The feature exists"],
            "acceptance": ["The feature exists"],
            "constraints": [],
            "assumptions": [],
            "risks": [],
            "open_questions": [],
            "research": [],
            "external_dependencies": [],
            "goals": ["The feature exists"],
            "user_stories": [],
            "tests": [],
        }
    )


class _Connection:
    def close(self) -> None:
        return None


class QueueServer:
    """A daemon request queue that hands one owner message to the work.

    The message is available from the moment it is armed until a step
    boundary takes it up; serving it is recorded in the test's order.
    """

    def __init__(self, order: list[str] | None = None) -> None:
        self.order = order
        self.queued: list[dict[str, Any]] = []
        self.served: list[dict[str, Any]] = []
        self.ready_file: Path | None = None
        self.served_file: Path | None = None
        self.order_file: Path | None = None

    def arm(self, text: str = "where does the work stand?") -> None:
        self.queued.append(
            {"operation": "say", "params": {"text": text}}
        )

    def _armed_on_disk(self) -> None:
        if self.ready_file is None or self.queued:
            return
        if not self.ready_file.exists():
            return
        self.ready_file.unlink()
        self.arm()

    def take_deferred(self) -> Any:
        return None

    def take_pending_request(self) -> Any:
        return None

    def recent_connection(self) -> bool:
        return False

    def defer_request(self, connection: Any, reader: Any, request: Any) -> None:
        self.queued.append(request)

    def take_project_request(
        self, project_id: str, allow_say: bool = True
    ) -> tuple[Any, Any, dict[str, Any]] | None:
        self._armed_on_disk()
        if not self.queued:
            return None
        request = self.queued[0]
        if request.get("operation") == "say" and not allow_say:
            return None
        self.queued.pop(0)
        return _Connection(), None, request

    def execute_request(
        self, connection: Any, reader: Any, request: Any
    ) -> bool:
        self.served.append(dict(request))
        if self.order is not None:
            self.order.append("message")
        if self.order_file is not None:
            _append(self.order_file, "message")
        if self.served_file is not None:
            self.served_file.touch()
        return False


def _append(path: Path, line: str) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(line + "\n")


def _lines(path: Path) -> list[str]:
    if not path.is_file():
        return []
    return [
        line for line in path.read_text(encoding="utf-8").splitlines() if line
    ]


class StageClient:
    """Scripted answers per role; records each model step in the order."""

    answers_local = True

    def __init__(
        self,
        order: list[str],
        server: QueueServer,
        arm_role: str,
        answers: dict[str, list[str]],
        arm_after_call: int = 1,
    ) -> None:
        self.order = order
        self.server = server
        self.arm_role = arm_role
        self.arm_after_call = arm_after_call
        self.armed = False
        self.answers = {
            role: list(items) for role, items in answers.items()
        }
        self.calls: list[str] = []
        self.systems: list[str] = []

    @staticmethod
    def role_for(system: str) -> str:
        for marker, role in ROLE_MARKERS:
            if marker in system:
                return role
        return ""

    def _answer(self, messages: Any, model: str | None) -> str:
        system = str(messages[0].content) if messages else ""
        role = self.role_for(system)
        if not role:
            raise AssertionError(
                "unrecognized model role: " + system[:120]
            )
        self.calls.append(role)
        self.systems.append(system)
        self.order.append(f"model:{role}")
        queue = self.answers.get(role) or []
        if not queue:
            raise AssertionError(f"no {role} answer scripted")
        answer = queue.pop(0)
        if (
            role == self.arm_role
            and not self.armed
            and self.calls.count(role) >= self.arm_after_call
        ):
            self.armed = True
            self.server.arm()
        return answer

    def complete(self, messages: Any, model: str | None = None) -> str:
        return self._answer(messages, model)


class NativeStageClient(StageClient):
    """Scripted native tool replies per role; records each model step."""

    supports_tools = True

    def __init__(
        self,
        order: list[str],
        server: QueueServer,
        arm_role: str,
        replies: dict[str, list[Any]],
    ) -> None:
        super().__init__(order, server, arm_role, {})
        self.replies = {role: list(items) for role, items in replies.items()}

    def complete_with_tools(
        self, messages: Any, tools: Any, model: str | None = None
    ) -> Any:
        system = str(messages[0].content) if messages else ""
        role = self.role_for(system)
        if not role:
            raise AssertionError(
                "unrecognized model role: " + system[:120]
            )
        self.calls.append(role)
        self.systems.append(system)
        self.order.append(f"model:{role}")
        queue = self.replies.get(role) or []
        if not queue:
            raise AssertionError(f"no {role} reply scripted")
        reply = queue.pop(0)
        if role == self.arm_role and not self.armed:
            self.armed = True
            self.server.arm()
        return reply


class EveryStageUptakeTest(unittest.TestCase):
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
            sandbox="local",
            peak_policy="always",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        project_id = create_project(
            self.settings,
            self.ledger,
            "stage-uptake",
            "A small local tool.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        self.project = project
        self.layout = ProjectLayout.detect(project["workspace"])
        bare = self.home / "web.git"
        self._git(self.home, "init", "--bare", "-q", str(bare))
        self._git(bare, "symbolic-ref", "HEAD", "refs/heads/main")
        self.remote = bare
        set_entries(
            self.layout,
            [
                {
                    "id": "web",
                    "role": "application",
                    "provider": "local",
                    "url": str(bare),
                    "depends_on": [],
                }
            ],
        )
        write_program(self.layout, "stage-uptake", "")
        self.repo = self.layout.repo_path("web")
        self._git(self.home, "clone", "-q", str(bare), str(self.repo))
        write_text(self.repo / "README.md", "web\n")
        self._git(self.repo, "add", "-A")
        self._git(
            self.repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "initial",
        )
        self._git(self.repo, "push", "-q", "origin", "main")

    @staticmethod
    def _git(cwd: Path, *args: str) -> None:
        subprocess.run(
            ["git", *args],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            check=True,
        )

    @contextlib.contextmanager
    def working(
        self, client: StageClient, server: QueueServer
    ) -> Iterator["StageClient"]:
        """Run a stage on the daemon's own worker with its project slot."""

        logs: list[str] = []
        wrapped = preemption.wrap_model_client(client)
        with preemption.daemon_scope(
            self.settings, self.ledger, logs.append, server=server
        ) as controller:
            with preemption.worker_scope(
                controller, project_id=str(self.project["id"])
            ):
                with preemption.project_scope(
                    self.project,
                    self.layout,
                    settings=self.settings,
                    ledger=self.ledger,
                    client=wrapped,
                    log=logs.append,
                ):
                    self.logs = logs
                    yield wrapped

    def _release(self, release_id: str = "20261120120000_widget") -> tuple[dict, dict]:
        task = create_task(
            self.layout,
            "Add a widget",
            ["Add a widget"],
            ["The widget is rendered"],
            repo_id="web",
            release_id=release_id,
            release_class="minor",
            summary="Adds a widget to the page",
        )
        sha = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        update_task(
            self.layout,
            str(task["id"]),
            status="done",
            result={
                "acceptance": {
                    "status": "accepted",
                    "actor": "auto",
                    "at": "2026-11-20T00:00:00+00:00",
                    "notes": "",
                },
                "files_changed": [],
                "git": {"base": sha, "head": sha},
                "qa": {"status": "pass"},
                "review": {"status": "pass"},
            },
        )
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        release = plan_release(
            self.layout,
            self.project,
            release_id,
            title="Add a widget",
            request="Add a widget",
            release_class="minor",
            task_items=[stored],
            ledger=self.ledger,
            settings=self.settings,
        )
        return release, stored

    # ------------------------------------- product, sizing and planning

    def test_sizing_and_planning_take_a_message_between_their_steps(self) -> None:
        settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            sandbox="local",
            peak_policy="always",
            product_agent=True,
        )
        goal = "Add a widget to the tool."
        product.save(
            self.layout,
            {
                "goal": goal,
                "stacks": [],
                "repositories": [],
                "decisions": [],
                "roadmap": {"milestones": []},
                "sizing": {},
                "request_digest": product._digest(
                    goal, product._conversation(self.layout)
                ),
            },
        )
        order: list[str] = []
        server = QueueServer(order)
        client = StageClient(
            order,
            server,
            arm_role="sizing",
            answers={
                "sizing": [
                    json.dumps(
                        {
                            "sizing": {
                                "kind": "one_release",
                                "releases": [
                                    {
                                        "title": "Add a widget",
                                        "functionality": "The widget renders.",
                                    }
                                ],
                            },
                            "reason": "One small release.",
                        }
                    )
                ],
                "planner": [
                    json.dumps(
                        {
                            "notes": "one task",
                            "repositories": [],
                            "tasks": [
                                {
                                    "title": "Add a widget",
                                    "summary": "Render a widget.",
                                    "repo_id": "web",
                                }
                            ],
                        }
                    )
                ],
                "spec": [_spec_answer("Add a widget")],
                "gate": [
                    json.dumps(
                        {
                            "sufficient": True,
                            "findings": [],
                            "coverage": [],
                        }
                    )
                ],
            },
        )
        with self.working(client, server) as wrapped:
            result = planner.plan_project(
                settings,
                self.ledger,
                self.project,
                goal,
                client=wrapped,
                log=self.logs.append,
            )
        self.assertFalse(result.blocked, result.blockers)
        self.assertEqual(
            [item["title"] for item in result.tasks], ["Add a widget"]
        )
        self.assertEqual(order[:3], ["model:sizing", "message", "model:planner"])
        self.assertTrue(
            any(
                "an owner message was taken up at a step boundary" in line
                for line in self.logs
            ),
            self.logs,
        )
        self.assertTrue(
            any(
                "background work resumes from the step it reached" in line
                for line in self.logs
            ),
            self.logs,
        )

    def test_a_batch_of_tool_calls_takes_a_message_between_the_calls(
        self,
    ) -> None:
        goal = "Add a widget to the tool."
        product.save(
            self.layout,
            {
                "goal": goal,
                "stacks": [],
                "repositories": [],
                "decisions": [],
                "roadmap": {"milestones": []},
                "sizing": {},
                "request_digest": product._digest(
                    goal, product._conversation(self.layout)
                ),
            },
        )
        plan = {
            "notes": "one task",
            "repositories": [],
            "tasks": [
                {
                    "title": "Add a widget",
                    "summary": "Render a widget.",
                    "repo_id": "web",
                }
            ],
        }
        order: list[str] = []
        server = QueueServer(order)
        client = NativeStageClient(
            order,
            server,
            arm_role="",
            replies={
                "planner": [
                    ModelReply(
                        "",
                        tool_calls=(
                            ToolCall(
                                "c1",
                                "list_files",
                                json.dumps({"repo_id": "web", "path": "."}),
                            ),
                            ToolCall(
                                "c2",
                                "list_files",
                                json.dumps({"repo_id": "web", "path": "."}),
                            ),
                        ),
                    ),
                    ModelReply(
                        "",
                        tool_calls=(
                            ToolCall(
                                "p1",
                                planner.PRODUCE_PLAN,
                                json.dumps(plan),
                            ),
                        ),
                    ),
                ],
                "spec": [ModelReply(_spec_answer("Add a widget"))],
                "gate": [
                    ModelReply(
                        "",
                        tool_calls=(
                            ToolCall(
                                "g1",
                                specs.RELEASE_REVIEW_CAPABILITY,
                                json.dumps(
                                    {
                                        "sufficient": True,
                                        "findings": [],
                                        "coverage": [],
                                    }
                                ),
                            ),
                        ),
                    )
                ],
            },
        )

        armed = {"once": False}

        def execute(layout, repos, action, research, **kwargs):
            order.append("tool")
            if not armed["once"]:
                armed["once"] = True
                server.arm()
            return "README.md"

        with mock.patch(
            "forgel.planner.execute_repo_action", side_effect=execute
        ):
            with self.working(client, server) as wrapped:
                result = planner.plan_project(
                    self.settings,
                    self.ledger,
                    self.project,
                    goal,
                    client=wrapped,
                    log=self.logs.append,
                )
        self.assertFalse(result.blocked, result.blockers)
        self.assertEqual(
            order[:5],
            ["model:planner", "tool", "message", "tool", "model:planner"],
        )

    # -------------------------------------------- quality verification

    def test_quality_verification_takes_a_message_between_its_commands(self) -> None:
        workdir = self.home
        order_file = workdir / "order.txt"
        ready_file = workdir / "ready"
        served_file = workdir / "served"
        order_file.write_text("", encoding="utf-8")
        server = QueueServer()
        server.order_file = order_file
        server.ready_file = ready_file
        server.served_file = served_file
        first = shlex.join(
            [
                sys.executable,
                "-c",
                "import pathlib, sys; "
                f"pathlib.Path({str(order_file)!r}).open('a').write('command1\\n'); "
                f"pathlib.Path({str(ready_file)!r}).touch()",
            ]
        )
        second = shlex.join(
            [
                sys.executable,
                "-c",
                "import pathlib; "
                f"p = pathlib.Path({str(order_file)!r}); "
                "served = pathlib.Path("
                f"{str(served_file)!r}).exists(); "
                "p.open('a').write("
                "('message-before-command2' if served else 'no-message')"
                " + '\\ncommand2\\n')",
            ]
        )
        checks = [
            {
                "criterion": "first check",
                "command": first,
                "scope": "task",
                "repo": "web",
                "workdir": str(self.repo),
            },
            {
                "criterion": "second check",
                "command": second,
                "scope": "task",
                "repo": "web",
                "workdir": str(self.repo),
            },
        ]
        client = StageClient([], server, arm_role="", answers={})
        with self.working(client, server):
            results = task_qa._run_local(
                self.layout,
                None,
                "web",
                checks,
                diagnoser=None,
            )
        self.assertEqual([code for _check, code, _text in results], [0, 0])
        self.assertEqual(
            _lines(order_file),
            ["command1", "message", "message-before-command2", "command2"],
        )
        self.assertEqual(len(server.served), 1)

    # ------------------------------------------------- release audit

    def test_release_audit_takes_a_message_between_its_steps(self) -> None:
        release, task = self._release()
        order: list[str] = []
        server = QueueServer(order)
        client = StageClient(
            order,
            server,
            arm_role="audit",
            answers={"audit": [PASS_AUDIT], "audit_gate": [GATE_AGREE]},
        )
        with self.working(client, server) as wrapped:
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                wrapped,
                log=self.logs.append,
                ledger=self.ledger,
            )
        self.assertTrue(passed)
        self.assertEqual(
            order, ["model:audit", "message", "model:audit_gate"]
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "pass")
        self.assertEqual(
            stored["audit"]["verdict_gate"]["decision"], "agree"
        )

    def test_the_release_audit_takes_a_message_between_its_review_parts(
        self,
    ) -> None:
        release, task = self._release()
        order: list[str] = []
        server = QueueServer(order)
        client = StageClient(
            order,
            server,
            arm_role="audit",
            arm_after_call=2,
            answers={
                "audit": [
                    json.dumps(
                        {
                            "action": "review_chunk",
                            "files": ["web:README.md"],
                        }
                    ),
                    json.dumps({"findings": []}),
                    PASS_AUDIT,
                ],
                "audit_gate": [GATE_AGREE],
            },
        )
        with self.working(client, server) as wrapped:
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                wrapped,
                log=self.logs.append,
                ledger=self.ledger,
            )
        self.assertTrue(passed)
        self.assertEqual(
            order,
            [
                "model:audit",
                "model:audit",
                "message",
                "model:audit",
                "model:audit_gate",
            ],
        )

    # ---------------------------------------------- release finalization

    def test_release_finalization_takes_a_message_between_its_steps(self) -> None:
        release, task = self._release()
        items = release_train.release_tasks(
            self.layout, str(release["id"])
        )
        release["audit"] = {
            "verdict": "pass",
            "summary": "The change set is coherent and tested.",
            "findings": [],
            "task_ids": [str(item["id"]) for item in items],
            "revisions": {
                str(item["id"]): release_train._task_revision(item)
                for item in items
            },
            "verdict_gate": {
                "decision": "agree",
                "reason": "The audit result is correct.",
                "errors": [],
                "at": "2026-11-20T00:00:00+00:00",
            },
        }
        save_release(self.layout, release)
        write_text(self.repo / "product.py", "value = 1\n")
        order: list[str] = []
        server = QueueServer(order)
        client = StageClient(
            order,
            server,
            arm_role="completion",
            answers={
                "completion": [
                    json.dumps(
                        {
                            "commit": ["product.py"],
                            "revert": [],
                            "ignore": [],
                        }
                    )
                ]
            },
        )
        with self.working(client, server) as wrapped:
            actions = process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                wrapped,
                log=self.logs.append,
            )
        self.assertIn(f"released:{release['id']}", actions)
        self.assertEqual(order, ["model:completion", "message"])
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "tagged")
        self.assertEqual(stored["repos"]["web"]["version"], "0.1.0")
        tracked = subprocess.run(
            ["git", "ls-files", "--error-unmatch", "product.py"],
            cwd=self.repo,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(tracked.returncode, 0, tracked.stderr)

    # ------------------------------------------- next-release selection

    def test_next_release_selection_takes_a_message_between_its_steps(self) -> None:
        product.save(
            self.layout,
            {
                "goal": "A small local tool.",
                "stacks": [],
                "repositories": [],
                "decisions": [],
                "roadmap": {
                    "milestones": [
                        {
                            "title": "Later release",
                            "status": product.RECORDED_RELEASE,
                            "release": "",
                            "functionality": "Later functionality.",
                            "request_digest": "",
                        }
                    ]
                },
                "sizing": {},
                "request_digest": "",
            },
        )
        plan_release(
            self.layout,
            self.project,
            "20261120120000_pending",
            title="First release",
            request="First functionality.",
            release_class="minor",
            task_items=[],
            ledger=self.ledger,
            settings=self.settings,
        )
        order: list[str] = []
        server = QueueServer(order)
        client = StageClient(
            order,
            server,
            arm_role="selection",
            answers={
                "selection": [
                    json.dumps(
                        {
                            "candidate": "Later release",
                            "criterion": "importance",
                            "reason": "It matters more.",
                        }
                    )
                ],
                "planner": [
                    json.dumps(
                        {
                            "notes": "one task",
                            "repositories": [],
                            "tasks": [
                                {
                                    "title": "Later work",
                                    "summary": "Do the later work.",
                                    "repo_id": "web",
                                }
                            ],
                        }
                    )
                ],
                "spec": [_spec_answer("Later work")],
                "gate": [
                    json.dumps(
                        {
                            "sufficient": True,
                            "findings": [],
                            "coverage": [],
                        }
                    )
                ],
            },
        )
        with self.working(client, server) as wrapped:
            outcome = selection.run_selection(
                self.layout,
                client=wrapped,
                log=self.logs.append,
                ledger=self.ledger,
                project=self.project,
                settings=self.settings,
            )
        self.assertTrue(outcome["changed"], outcome)
        self.assertEqual(order[:3], ["model:selection", "message", "model:planner"])
        self.assertIn("release_id", outcome["chosen"])

    # ------------------------------------------- product description upkeep

    def _product_state(self, goal: str) -> None:
        product.save(
            self.layout,
            {
                "goal": goal,
                "stacks": [],
                "repositories": [],
                "decisions": [],
                "roadmap": {"milestones": []},
                "sizing": {},
                "request_digest": product._digest(
                    goal, product._conversation(self.layout)
                ),
            },
        )

    def test_product_description_upkeep_takes_a_message_between_its_steps(
        self,
    ) -> None:
        goal = "Add a widget to the tool."
        self._product_state(goal)
        order: list[str] = []
        server = QueueServer(order)
        client = StageClient(
            order,
            server,
            arm_role="product",
            answers={
                "product": [
                    json.dumps(
                        {
                            "action": "list_files",
                            "repo_id": "web",
                            "path": ".",
                        }
                    ),
                    json.dumps(
                        {
                            "goal": goal,
                            "stacks": [{"name": "Python", "parts": ["web"]}],
                            "repositories": [
                                {
                                    "id": "web",
                                    "role": "application",
                                    "function": "the tool",
                                }
                            ],
                            "decisions": [
                                {
                                    "id": "D-001",
                                    "decision": "The tool stays local.",
                                    "source": "owner message",
                                }
                            ],
                            "roadmap": {"milestones": []},
                            "question": None,
                            "reason": "recorded",
                        }
                    ),
                ]
            },
        )
        with self.working(client, server) as wrapped:
            updated = product.refresh(
                self.settings,
                self.ledger,
                self.project,
                goal,
                wrapped,
                log=self.logs.append,
            )
        self.assertEqual(
            [item["id"] for item in updated.get("decisions") or []], ["D-001"]
        )
        self.assertEqual(order[:2], ["model:product", "message"])
        self.assertEqual(order.count("model:product"), 2)
        self.assertTrue(
            any(
                "an owner message was taken up at a step boundary" in line
                for line in self.logs
            ),
            self.logs,
        )

    # ------------------------------------------- work a message itself starts

    def test_work_a_message_starts_yields_to_a_waiting_message(self) -> None:
        class WorkServer(QueueServer):
            def execute_request(
                self, connection: Any, reader: Any, request: Any
            ) -> bool:
                self.served.append(dict(request))
                text = str((request.get("params") or {}).get("text") or "")
                self.order.append(f"handle:{text}")
                if text == "start the work":
                    with preemption.background_work():
                        preemption.checkpoint()
                    self.order.append("end:start the work")
                return False

        order: list[str] = []
        server = WorkServer(order)
        server.arm("start the work")
        server.arm("where does the work stand?")
        logs: list[str] = []
        with preemption.daemon_scope(
            self.settings, self.ledger, logs.append, server=server
        ) as controller:
            with preemption.worker_scope(
                controller, project_id=str(self.project["id"])
            ):
                preemption.checkpoint()
        self.assertEqual(
            order,
            [
                "handle:start the work",
                "handle:where does the work stand?",
                "end:start the work",
            ],
        )
        self.assertEqual(len(server.served), 2)

    # ------------------------------------------------------- review gate

    def test_the_review_verdict_gate_takes_a_message_between_its_steps(
        self,
    ) -> None:
        settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            sandbox="local",
            task_qa=False,
            task_review=True,
            peak_policy="always",
        )
        task = create_task(
            self.layout,
            "Add a widget",
            ["The widget exists"],
            ["The widget is rendered"],
            repo_id="web",
        )
        sha = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        update_task(
            self.layout,
            str(task["id"]),
            status="done",
            result={
                "summary": "implemented",
                "files_changed": ["README.md"],
                "git": {"base": sha, "head": sha},
            },
        )
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        order: list[str] = []
        server = QueueServer(order)
        client = StageClient(
            order,
            server,
            arm_role="review_gate",
            answers={
                "review": [
                    json.dumps(
                        {
                            "verdict": "pass",
                            "summary": "The change implements the requirements.",
                            "requirements": [
                                {
                                    "requirement": "The widget is rendered",
                                    "verdict": "pass",
                                    "note": "",
                                }
                            ],
                            "blocking": [],
                        }
                    )
                ],
                "review_gate": [
                    json.dumps(
                        {
                            "decision": "agree",
                            "reason": "The review verdict is correct.",
                            "findings": [],
                            "errors": [],
                        }
                    )
                ],
            },
        )
        with self.working(client, server) as wrapped:
            result = task_review.run_task_review(
                settings,
                self.ledger,
                self.project,
                stored,
                wrapped,
                log=self.logs.append,
            )
        self.assertEqual(result.status, "pass")
        self.assertEqual(
            order, ["model:review", "model:review_gate", "message"]
        )
        stored_after = get_task(self.layout, str(task["id"]))
        assert stored_after is not None
        self.assertEqual(stored_after["status"], "done")
        self.assertEqual(
            (stored_after["result"].get("review") or {}).get("status"), "pass"
        )

    # ------------------------------------------------- release finalizer

    def test_the_release_finalizer_takes_a_message_between_its_steps(
        self,
    ) -> None:
        write_text(
            self.repo / "pyproject.toml",
            '[project]\nversion = "0.27.0-alpha.8"\n',
        )
        self._git(self.repo, "add", "-A")
        self._git(
            self.repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "alpha",
        )
        release = {
            "id": "20261120120000_widget",
            "title": "Add a widget",
            "repos": {"web": {"version": "0.27.0-alpha.8"}},
        }
        order: list[str] = []
        server = QueueServer(order)
        client = StageClient(
            order,
            server,
            arm_role="finalizer",
            answers={
                "finalizer": [
                    json.dumps(
                        {
                            "replacements": [
                                {
                                    "repo": "web",
                                    "path": "pyproject.toml",
                                    "from": "0.27.0-alpha.8",
                                    "to": "0.27.0",
                                }
                            ]
                        }
                    )
                ]
            },
        )
        with self.working(client, server) as wrapped:
            prerelease.finalize_versions(
                self.settings,
                self.layout,
                self.project,
                release,
                wrapped,
                log=self.logs.append,
            )
        self.assertEqual(order, ["model:finalizer", "message"])
        self.assertTrue(release.get("versions_finalized"))
        text = (self.repo / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn("0.27.0", text)
        self.assertNotIn("alpha", text)


if __name__ == "__main__":
    unittest.main()
