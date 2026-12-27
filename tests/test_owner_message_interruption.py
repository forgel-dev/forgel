"""Owner messages interrupt daemon work at a step boundary."""

from __future__ import annotations

import json
import os
import socket
import subprocess
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

from forgel import daemon_api, daemon_http, forwarding, pending, transcripts
from forgel.adopt import adopt_repository
from forgel.config import Settings
from forgel.daemon import run_daemon
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.tasks import (
    create_task,
    get_task,
    listed_tasks,
    next_pending_task,
    update_task,
)
from tests import github_support, http_support, pin_peak_always

REPO_ROOT = Path(__file__).resolve().parents[1]


def _run(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, check=True
    )


class StepClient:
    """Scripted answers split by the role that asks for them."""

    answers_local = True

    def __init__(
        self,
        coding: list[str],
        agent: list[str] | None = None,
        specs: list[str] | None = None,
        plans: list[str] | None = None,
        gates: list[str] | None = None,
        requests: list[str] | None = None,
        reviews: list[str] | None = None,
        review_gates: list[str] | None = None,
        hold_role: str = "coding",
        hold_first_agent: bool = False,
        hold_planner: bool = False,
        order: list[str] | None = None,
    ) -> None:
        self.coding = list(coding)
        self.agent = list(agent or [])
        self.specs = list(specs or [])
        self.plans = list(plans or [])
        self.gates = list(gates or [])
        self.requests = list(requests or [])
        self.reviews = list(reviews or [])
        self.review_gates = list(review_gates or [])
        self.calls: list[str] = []
        self.prompts: list[tuple[str, str]] = []
        self.full_prompts: list[tuple[str, str]] = []
        self.started = threading.Event()
        self.message_sent = threading.Event()
        self.agent_started = threading.Event()
        self.continue_agent = threading.Event()
        self.planner_started = threading.Event()
        self.continue_planner = threading.Event()
        self.classifications: list[str] = []
        self._held = False
        self._held_agent = False
        self._held_planner = False
        self.hold_role = hold_role
        self.hold_first_agent = hold_first_agent
        self.hold_planner = hold_planner
        self.order = order

    def complete(self, messages, model=None) -> str:
        system = str(messages[0].content) if messages else ""
        if "You classify the owner's message" in system:
            self.classifications.append(system)
            return json.dumps({"kind": "question"})
        if "You are Forgel's planner" in system:
            role = "planner"
            answers = self.plans
        elif "You are Forgel's release requirements gate" in system:
            role = "gate"
            answers = self.gates
        elif "You are Forgel's requirements writer" in system:
            role = "spec"
            answers = self.specs
        elif "You are Forgel's project agent" in system:
            role = "agent"
            answers = self.agent
        elif "You maintain the recorded product request" in system:
            role = "request"
            answers = self.requests
        elif "You are an independent reviewer." in system:
            role = "review"
            answers = self.reviews
        elif "You review one returned task review verdict" in system:
            role = "review_gate"
            answers = self.review_gates
        else:
            role = "coding"
            answers = self.coding
        content = ""
        user_contents: list[str] = []
        for message in messages or []:
            if getattr(message, "role", "") == "user":
                content = str(getattr(message, "content", ""))
                user_contents.append(content)
        self.prompts.append((role, content))
        self.full_prompts.append((role, "\n\n".join(user_contents)))
        self.calls.append(role)
        if self.order is not None:
            self.order.append(f"model:{role}")
        if role == self.hold_role and not self._held:
            self._held = True
            self.started.set()
            self.message_sent.wait(10)
        if role == "agent" and self.hold_first_agent and not self._held_agent:
            self._held_agent = True
            self.agent_started.set()
            self.continue_agent.wait(10)
        if (
            role == "planner"
            and self.hold_planner
            and not self._held_planner
        ):
            self._held_planner = True
            self.planner_started.set()
            self.continue_planner.wait(10)
        if not answers:
            raise AssertionError(f"no {role} answer scripted")
        return answers.pop(0)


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


class OwnerMessageInterruptionTest(unittest.TestCase):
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
            task_qa=False,
            task_review=False,
            peak_policy="always",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        github_support.isolate_github(self)
        source = self.home / "source"
        source.mkdir()
        (source / "README.md").write_text("source\n", encoding="utf-8")
        _run(source, "init", "-q")
        _run(source, "add", "-A")
        _run(
            source,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "initial",
        )
        origin = self.home / "source-origin.git"
        _run(
            self.home,
            "init",
            "--bare",
            "-q",
            "-b",
            "main",
            str(origin),
        )
        _run(source, "remote", "add", "origin", str(origin))
        adopted = adopt_repository(
            self.settings,
            self.ledger,
            str(source),
            brief="A project",
            name="owner-messages",
        )
        self.project_id = adopted.project_id
        self.project = self.ledger.get_project(self.project_id)
        assert self.project is not None
        pin_peak_always(self.project["workspace"])
        self.layout = ProjectLayout.detect(self.project["workspace"])
        self.repo = self.layout.repo_path("main")

    def _open_say(self, text: str) -> socket.socket:
        frame = daemon_api.request_from_argv(
            [
                "say",
                "--json",
                "--text",
                text,
                "--actor",
                "owner",
                "--project",
                self.project_id,
                "--home",
                str(self.home),
            ],
            cwd=str(self.repo),
            env=dict(os.environ),
            surface="json",
            stdin={"present": False, "isatty": False, "answerable": True},
        )
        return http_support.open_operation(self.home, frame, timeout=30)

    def _read_say(self, connection: socket.socket) -> dict:
        output: list[str] = []
        result: dict | None = None
        connection.settimeout(30)
        try:
            reader = daemon_http.HttpResponseReader(connection)
            while True:
                line = reader.read_line()
                if line is None:
                    break
                if not line.strip():
                    continue
                try:
                    reply = json.loads(line.decode("utf-8"))
                except (UnicodeDecodeError, ValueError):
                    break
                if not isinstance(reply, dict):
                    break
                if reply.get("type") == "output":
                    output.append(str(reply.get("data") or ""))
                elif reply.get("type") == "result":
                    if isinstance(reply.get("result"), dict):
                        result = reply["result"]
                    break
        finally:
            connection.close()
        if result is not None:
            return result
        lines = [line for line in "".join(output).splitlines() if line.strip()]
        self.assertTrue(lines, "no reply arrived")
        try:
            return json.loads(lines[-1])
        except json.JSONDecodeError as exc:
            raise AssertionError(
                f"unreadable reply: {' '.join(lines)[:500]}"
            ) from exc

    def _send_say(self, text: str) -> dict:
        return self._read_say(self._open_say(text))

    def _open_plan(self, goal: str) -> socket.socket:
        frame = daemon_api.request_from_argv(
            [
                "plan",
                "--json",
                "--goal",
                goal,
                "--dry-run",
                "--project",
                self.project_id,
                "--home",
                str(self.home),
            ],
            cwd=str(self.repo),
            env=dict(os.environ),
            surface="json",
            stdin={"present": False, "isatty": False, "answerable": True},
        )
        return http_support.open_operation(self.home, frame, timeout=30)

    def _start_daemon(self, client, logs: list[str], log=None):
        errors: list[BaseException] = []
        sink = log if log is not None else logs.append

        def loop() -> None:
            ledger = Ledger(self.settings.db_path)
            try:
                run_daemon(
                    self.settings,
                    ledger,
                    interval=0.02,
                    once=True,
                    log=sink,
                    client=client,
                )
            except BaseException as exc:  # noqa: BLE001 - surfaced by test
                errors.append(exc)
            finally:
                ledger.close()

        thread = threading.Thread(target=loop, daemon=True)
        thread.start()
        deadline = __import__("time").monotonic() + 10
        while __import__("time").monotonic() < deadline:
            if forwarding.endpoint_record_path(self.home).exists():
                break
            __import__("time").sleep(0.01)
        return thread, errors

    def _running_release(
        self, release_id: str, title: str
    ) -> dict:
        from forgel import release_train

        release = release_train.plan_release(
            self.layout,
            self.project,
            release_id,
            title,
            f"run {title}",
            "minor",
            [],
        )
        release["status"] = "running"
        release_train.save_release(self.layout, release)
        return release

    def _roadmap(self, items: list[tuple[str, str]]) -> None:
        from forgel import product

        product.save(
            self.layout,
            {
                "goal": "A live product.",
                "stacks": [],
                "repositories": [],
                "decisions": [],
                "roadmap": {
                    "milestones": [
                        {
                            "title": title,
                            "status": product.RECORDED_RELEASE,
                            "functionality": functionality,
                        }
                        for title, functionality in items
                    ]
                },
            },
        )

    def _handle_prompts(self, client: StepClient) -> list[str]:
        return [
            content
            for role, content in client.prompts
            if role == "agent" and "New message:" in content
        ]

    def _work_records(self, task_id: str) -> dict[str, bytes]:
        paths: list[Path] = []
        for relative in ("docs/program/releases", "docs/program/tasks"):
            directory = self.layout.artifact(relative)
            if directory.is_dir():
                paths.extend(
                    sorted(
                        path
                        for path in directory.rglob("*.json")
                        if path.is_file()
                    )
                )
        for relative in (
            "docs/program/product.json",
            "docs/program/product.md",
        ):
            path = self.layout.artifact(relative)
            if path.is_file():
                paths.append(path)
        transcript = transcripts.transcript_path(
            self.layout, task_id
        )
        if transcript.is_file():
            paths.append(transcript)
        return {
            path.relative_to(self.layout.root).as_posix(): path.read_bytes()
            for path in paths
        }

    def test_a_question_is_handled_after_one_step_and_work_continues(
        self,
    ) -> None:
        task = create_task(
            self.layout,
            "Add a feature module",
            ["The feature module exists"],
            ["The feature module can be imported"],
            repo_id="main",
        )
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "read the readme"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {"kind": "answer", "reply": "The task is running."}
                )
            ],
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10), "coding step did not start")

        reply_box: dict = {}

        def ask() -> None:
            reply_box["reply"] = self._send_say("what is happening?")

        ask_thread = threading.Thread(target=ask, daemon=True)
        ask_thread.start()
        client.message_sent.set()
        ask_thread.join(20)
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertIn("reply", reply_box)
        reply = reply_box["reply"]
        self.assertEqual(reply.get("kind"), "answer", reply)
        self.assertIn("The task is running.", reply.get("text", ""))
        calls = client.calls
        self.assertGreaterEqual(len(calls), 2, calls)
        self.assertEqual(calls[0], "coding")
        self.assertEqual(calls[1], "agent")
        self.assertEqual(calls[2], "coding")
        started_index = next(
            i for i, line in enumerate(logs) if "step boundary" in line
        )
        resumed_index = next(
            i
            for i, line in enumerate(logs)
            if "background work resumes" in line
        )
        self.assertLess(started_index, resumed_index)
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "done", stored)
        self.assertEqual(
            [entry["action"] for entry in self._transcript(task)[:1]],
            ["read_file"],
        )

    def test_another_agent_yields_after_its_step_and_continues(self) -> None:
        self.settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            task_qa=False,
            task_review=False,
            free_text_spec=True,
            peak_policy="always",
        )
        task = create_task(
            self.layout,
            "Specified task",
            ["The feature exists"],
            ["The feature exists"],
            repo_id="main",
            task_id="20260101000003_spec",
        )
        spec = json.dumps(
            {
                "title": "Specified task",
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
        client = StepClient(
            coding=[
                json.dumps({"action": "done", "summary": "done"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {"kind": "answer", "reply": "Writing the spec."}
                )
            ],
            specs=[
                json.dumps({"action": "list_files", "path": "."}),
                spec,
            ],
            hold_role="spec",
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10), "spec step did not start")
        reply_box: dict = {}

        def ask() -> None:
            reply_box["reply"] = self._send_say("how is it going?")

        ask_thread = threading.Thread(target=ask, daemon=True)
        ask_thread.start()
        client.message_sent.set()
        ask_thread.join(20)
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(reply_box["reply"].get("ok"), True, reply_box)
        self.assertEqual(client.calls[:4], ["spec", "agent", "spec", "coding"])
        self.assertEqual(client.calls.count("spec"), 2)
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "done", stored)
        self.assertTrue(stored["spec"].endswith("docs/program/specs/20260101000003_spec.md"))

    def test_the_reviewer_yields_after_its_step_and_continues(self) -> None:
        self.settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            task_qa=False,
            task_review=True,
            peak_policy="always",
        )
        task = create_task(
            self.layout,
            "Add a feature module",
            ["The feature module exists"],
            ["The feature module can be imported"],
            repo_id="main",
        )
        client = StepClient(
            coding=[json.dumps({"action": "done", "summary": "done"})],
            agent=[
                json.dumps({"kind": "answer", "reply": "Reviewing the work."})
            ],
            reviews=[
                json.dumps(
                    {
                        "verdict": "pass",
                        "summary": "The change implements the requirements.",
                        "requirements": [
                            {
                                "requirement": "The feature module can be "
                                "imported",
                                "verdict": "pass",
                                "note": "",
                            }
                        ],
                        "blocking": [],
                    }
                )
            ],
            review_gates=[
                json.dumps(
                    {
                        "decision": "agree",
                        "reason": "The review verdict is correct.",
                        "findings": [],
                        "errors": [],
                    }
                )
            ],
            hold_role="review",
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10), "review step did not start")
        pending.queue_message(
            self.layout,
            self.project_id,
            "0",
            "owner",
            "how is the review going?",
        )
        client.message_sent.set()
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(
            client.calls[:4], ["coding", "review", "agent", "review_gate"]
        )
        self.assertEqual(pending.waiting(self.layout), [])
        taken = [
            pending.read_message(path)
            for path in sorted(
                self.layout.artifact(pending.TAKEN_DIR).glob("*.json")
            )
        ]
        self.assertEqual([item["status"] for item in taken], ["acted"])
        started_index = next(
            i for i, line in enumerate(logs) if "step boundary" in line
        )
        resumed_index = next(
            i
            for i, line in enumerate(logs)
            if "background work resumes" in line
        )
        self.assertLess(started_index, resumed_index)
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "done", stored)

    def test_a_command_agent_yields_after_its_step_and_continues(
        self,
    ) -> None:
        task = create_task(
            self.layout,
            "Add a feature module",
            ["The feature module exists"],
            ["The feature module can be imported"],
            repo_id="main",
        )
        plan = json.dumps(
            {
                "notes": "One small step.",
                "tasks": [
                    {
                        "title": "Add a widget",
                        "summary": "Expose the widget.",
                        "repo_id": "main",
                    }
                ],
            }
        )
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "read the readme"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[json.dumps({"kind": "answer", "reply": "Planning."})],
            specs=[_spec_answer("Add a widget")],
            plans=[plan],
            gates=[json.dumps({"sufficient": True, "findings": []})],
            hold_role="coding",
            hold_planner=True,
        )
        logs: list[str] = []
        with mock.patch(
            "forgel.model._build_model_client", return_value=client
        ), mock.patch.dict(os.environ, {"FORGEL_PRODUCT_AGENT": "0"}):
            thread, errors = self._start_daemon(client, logs)
            self.assertTrue(
                client.started.wait(10), "coding step did not start"
            )
            plan_reply: dict = {}

            def run_plan() -> None:
                plan_reply["reply"] = self._read_say(
                    self._open_plan("Add a widget")
                )

            plan_thread = threading.Thread(target=run_plan, daemon=True)
            plan_thread.start()
            # The command is taken up at the step boundary of the coding
            # agent; its own role then holds its first step.
            client.message_sent.set()
            self.assertTrue(
                client.planner_started.wait(10),
                "the command's agent step did not start",
            )
            connection = self._open_say("how is the plan going?")
            client.continue_planner.set()
            message_reply = self._read_say(connection)
            plan_thread.join(20)
            thread.join(30)
        self.assertFalse(errors, errors)
        self.assertIn("reply", plan_reply)
        self.assertEqual(plan_reply["reply"].get("ok"), True, plan_reply)
        self.assertEqual(message_reply.get("kind"), "answer", message_reply)
        self.assertIn("Planning.", message_reply.get("text", ""))
        # The message is handled after the command's completed step and
        # before that agent's next step.
        self.assertEqual(
            client.calls[:4], ["coding", "planner", "agent", "spec"]
        )
        started_index = next(
            i for i, line in enumerate(logs) if "step boundary" in line
        )
        resumed_index = next(
            i
            for i, line in enumerate(logs)
            if "background work resumes" in line
        )
        self.assertLess(started_index, resumed_index)
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "done", stored)

    def test_a_tool_call_step_finishes_before_the_message_is_handled(
        self,
    ) -> None:
        from forgel.coding_agent import CodingAgent

        task = create_task(
            self.layout,
            "Add a feature module",
            ["The feature module exists"],
            ["The feature module can be imported"],
            repo_id="main",
        )
        order: list[str] = []
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "read the readme"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {"kind": "answer", "reply": "One step at a time."}
                )
            ],
            hold_role="",
            order=order,
        )
        tool_started = threading.Event()
        tool_release = threading.Event()
        original = CodingAgent._execute

        def held_execute(
            agent_self,
            layout,
            repo,
            action,
            touched,
            runner=None,
            extra_env=None,
            log=None,
        ):
            order.append("tool:start")
            tool_started.set()
            tool_release.wait(10)
            result = original(
                agent_self,
                layout,
                repo,
                action,
                touched,
                runner,
                extra_env,
                log=log,
            )
            order.append("tool:end")
            return result

        logs: list[str] = []

        def record_log(message: str) -> None:
            logs.append(message)
            order.append("log:" + message)

        with mock.patch.object(CodingAgent, "_execute", held_execute):
            thread, errors = self._start_daemon(
                client, logs, log=record_log
            )
            self.assertTrue(
                tool_started.wait(10), "the tool call did not start"
            )
            connection = self._open_say("what is happening?")
            tool_release.set()
            reply = self._read_say(connection)
            thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(reply.get("kind"), "answer", reply)
        self.assertIn("One step at a time.", reply.get("text", ""))
        self.assertEqual(
            client.calls[:3], ["coding", "agent", "coding"], client.calls
        )

        def position(marker: str) -> int:
            return next(
                index for index, item in enumerate(order) if marker in item
            )

        coding_steps = [
            index for index, item in enumerate(order) if item == "model:coding"
        ]
        self.assertEqual(len(coding_steps), 2, order)
        self.assertLess(coding_steps[0], position("tool:start"))
        self.assertLess(position("tool:start"), position("tool:end"))
        self.assertLess(position("tool:end"), position("step boundary"))
        self.assertLess(position("step boundary"), position("model:agent"))
        self.assertLess(position("model:agent"), position("resumes"))
        self.assertLess(position("resumes"), coding_steps[1])
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "done", stored)
        self.assertEqual(
            [entry["action"] for entry in self._transcript(task)],
            ["read_file"],
        )

    def test_a_release_change_message_replans_the_running_release_at_the_boundary(
        self,
    ) -> None:
        from forgel import product, release_train
        from forgel.coding_agent import CodingAgent

        release = release_train.plan_release(
            self.layout,
            self.project,
            "20260101000000000000_replan-release",
            "The replan release",
            "Run the replan release",
            "minor",
            [],
        )
        release["status"] = "running"
        release_train.save_release(self.layout, release)
        task = create_task(
            self.layout,
            "The running task",
            ["It runs"],
            ["It runs"],
            repo_id="main",
            order=1,
            release_id=str(release["id"]),
            task_id="20260101000020_running",
        )
        self._roadmap([("Later release", "Later functionality.")])
        added = "add a status line to the output"
        planned_tasks = [
            {
                "title": "Keep the release work",
                "summary": "Deliver the release work.",
                "repo_id": "main",
            },
            {
                "title": "Add the status line",
                "summary": f"Deliver: {added}.",
                "repo_id": "main",
            },
        ]
        client = StepClient(
            coding=[
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "produced.py",
                        "content": "VALUE = 1\n",
                    }
                )
            ],
            agent=[
                json.dumps(
                    {
                        "kind": "action",
                        "action": "release_replan",
                        "action_args": {"changes": added},
                    }
                ),
                "The release was replanned with the added requirement.",
            ],
            specs=[
                _spec_answer("Keep the release work"),
                _spec_answer("Add the status line"),
            ],
            plans=[
                json.dumps(
                    {
                        "notes": "Replan the release around the added requirement.",
                        "repositories": [],
                        "tasks": planned_tasks,
                    }
                )
            ],
            gates=[json.dumps({"sufficient": True, "findings": []})],
            requests=[
                json.dumps(
                    {
                        "title": "The replan release",
                        "summary": "The release with the added requirement.",
                        "requirements": [added],
                        "acceptance": [added],
                    }
                )
            ],
            hold_role="",
        )
        order: list[str] = []
        tool_started = threading.Event()
        tool_release = threading.Event()
        original = CodingAgent._execute

        def held_execute(
            agent_self,
            layout,
            repo,
            action,
            touched,
            runner=None,
            extra_env=None,
            log=None,
        ):
            order.append("tool:start")
            tool_started.set()
            tool_release.wait(10)
            result = original(
                agent_self,
                layout,
                repo,
                action,
                touched,
                runner,
                extra_env,
                log=log,
            )
            order.append("tool:end")
            return result

        logs: list[str] = []

        def record_log(message: str) -> None:
            logs.append(message)
            order.append("log:" + message)

        product_before = product.load(self.layout)
        with mock.patch.object(CodingAgent, "_execute", held_execute):
            thread, errors = self._start_daemon(
                client, logs, log=record_log
            )
            self.assertTrue(
                tool_started.wait(10), "the tool call did not start"
            )
            connection = self._open_say("change the current release")
            tool_release.set()
            reply = self._read_say(connection)
            thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(reply.get("ok"), True, reply)
        self.assertIn("replanned", reply.get("text", ""))
        self.assertEqual(client.calls.count("coding"), 1, client.calls)
        old = get_task(self.layout, str(task["id"]))
        assert old is not None
        self.assertEqual(old["status"], "cancelled", old)
        self.assertEqual(
            (old.get("result") or {}).get("superseded_by"), "release_replan"
        )
        self.assertEqual(
            [entry["action"] for entry in self._transcript(old)],
            ["write_file"],
        )
        produced = self.repo / "produced.py"
        self.assertTrue(produced.is_file())
        refreshed = release_train.load_release(
            self.layout, str(release["id"])
        )
        assert refreshed is not None
        self.assertEqual(refreshed["id"], release["id"])
        self.assertEqual(refreshed["status"], "planned")
        self.assertIn(str(task["id"]), refreshed["superseded_tasks"])
        self.assertIn(added, refreshed["request"])
        new_tasks = [
            item
            for item in listed_tasks(self.layout)
            if str(item.get("release_id") or "") == str(release["id"])
            and str(item["id"]) != str(task["id"])
        ]
        self.assertEqual(len(new_tasks), 2)
        self.assertEqual(
            {item["plan_id"] for item in new_tasks},
            {refreshed["plan_id"]},
        )
        carried = next(
            item for item in new_tasks if item.get("carry_over")
        )
        self.assertEqual(
            carried["carry_over"]["from_tasks"], [str(task["id"])]
        )
        self.assertIn("produced.py", carried["carry_over"]["files"])
        self.assertEqual(product.load(self.layout), product_before)
        next_task = release_train.eligible_pending_task(self.layout)
        assert next_task is not None
        self.assertEqual(next_task["release_id"], release["id"])
        self.assertIn(
            next_task["id"], {item["id"] for item in new_tasks}
        )
        self.assertIn("step boundary", "".join(logs))
        tool_end = order.index("tool:end")
        boundary = next(
            index
            for index, item in enumerate(order)
            if "step boundary" in item
        )
        self.assertLess(tool_end, boundary)
        self.assertEqual(
            [item["status"] for item in old["state_history"]].count(
                "cancelled"
            ),
            1,
        )

    def test_a_message_sent_while_nothing_runs_is_handled_at_once(
        self,
    ) -> None:
        from forgel import daemon as daemon_module

        client = StepClient(
            coding=[],
            agent=[
                json.dumps(
                    {"kind": "answer", "reply": "Nothing is running."}
                )
            ],
            hold_role="",
        )
        stop = threading.Event()
        errors: list[BaseException] = []

        def idle_cycle(*_args, **_kwargs):
            if stop.wait(0.02):
                raise daemon_module._DaemonStopped()
            return []

        def loop() -> None:
            ledger = Ledger(self.settings.db_path)
            try:
                run_daemon(
                    self.settings,
                    ledger,
                    interval=0.02,
                    log=lambda _message: None,
                    client=client,
                )
            except BaseException as exc:  # noqa: BLE001 - surfaced by test
                errors.append(exc)
            finally:
                ledger.close()

        with mock.patch("forgel.daemon.run_once", side_effect=idle_cycle):
            thread = threading.Thread(target=loop, daemon=True)
            thread.start()
            deadline = time.monotonic() + 10
            while time.monotonic() < deadline:
                if forwarding.endpoint_record_path(self.home).exists():
                    break
                time.sleep(0.02)
            try:
                reply = self._send_say("are you there?")
            finally:
                stop.set()
                thread.join(20)
        self.assertFalse(errors, errors)
        self.assertEqual(reply.get("kind"), "answer", reply)
        self.assertIn("Nothing is running.", reply.get("text", ""))
        self.assertEqual(client.calls, ["agent"])

    def test_current_task_requirements_change_continues_the_same_task(
        self,
    ) -> None:
        from forgel import product, release_train, specs
        from forgel.artifacts import write_text

        release = self._running_release(
            "20260101000000000000_current-release", "The current release"
        )
        task = create_task(
            self.layout,
            "The running task",
            ["Old requirement"],
            ["Old acceptance"],
            repo_id="main",
            order=1,
            release_id=str(release["id"]),
            task_id="20260101000004_current",
        )
        queued = create_task(
            self.layout,
            "The queued task",
            ["Queued requirement"],
            ["Queued acceptance"],
            repo_id="main",
            order=2,
            release_id=str(release["id"]),
            task_id="20260101000004_queued",
        )
        self._roadmap([("Later release", "Later functionality.")])
        write_text(
            self.layout.artifact(specs.spec_path(str(task["id"]))),
            "# Task\n\nOld requirement\n",
        )
        spec = json.dumps(
            {
                "title": "The running task",
                "summary": "Changed",
                "problem": "Old",
                "outcome": "New",
                "scope": ["the feature"],
                "non_goals": [],
                "requirements": ["The new requirement"],
                "acceptance": ["The new acceptance"],
                "constraints": [],
                "assumptions": [],
                "risks": [],
                "open_questions": [],
                "research": [],
                "external_dependencies": [],
                "goals": ["The new goal"],
                "user_stories": [],
                "tests": [],
            }
        )
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "continued"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {
                        "kind": "action",
                        "action": "runtime",
                        "action_args": {
                            "operation": "task_respec",
                            "task_id": str(task["id"]),
                            "changes": "The new requirement",
                        },
                    }
                ),
                "The requirements were updated.",
            ],
            specs=[spec],
            hold_role="coding",
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10))
        started_before = str(
            (get_task(self.layout, str(task["id"])) or {}).get(
                "started_at", ""
            )
        )
        queued_before = get_task(self.layout, str(queued["id"]))
        product_before = product.load(self.layout)
        release_before = release_train.load_release(
            self.layout, str(release["id"])
        )
        ids_before = sorted(
            str(item["id"]) for item in listed_tasks(self.layout)
        )
        reply_box: dict = {}

        def ask() -> None:
            reply_box["reply"] = self._send_say(
                "change this task's requirements"
            )

        ask_thread = threading.Thread(target=ask, daemon=True)
        ask_thread.start()
        client.message_sent.set()
        ask_thread.join(20)
        running_during = get_task(self.layout, str(task["id"]))
        assert running_during is not None
        self.assertEqual(running_during["status"], "running")
        self.assertEqual(
            running_during["started_at"], started_before
        )
        self.assertEqual(
            [
                item["status"]
                for item in running_during.get("state_history") or []
            ].count("running"),
            1,
        )
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(reply_box["reply"].get("ok"), True, reply_box)
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "done", stored)
        self.assertEqual(stored["started_at"], started_before)
        self.assertIn("The new requirement", stored["requirements"])
        self.assertEqual(stored["requirements"], ["The new requirement"])
        self.assertEqual(stored["acceptance"], ["The new acceptance"])
        self.assertNotIn("Old requirement", stored["requirements"])
        self.assertEqual(client.calls.count("coding"), 2)
        self.assertEqual(
            [entry["action"] for entry in self._transcript(task)],
            ["read_file"],
        )
        coding_prompts = [
            content
            for role, content in client.full_prompts
            if role == "coding"
        ]
        self.assertEqual(len(coding_prompts), 2, client.full_prompts)
        self.assertIn("The new requirement", coding_prompts[-1])
        self.assertIn("The new acceptance", coding_prompts[-1])
        self.assertIn("no longer govern", coding_prompts[-1])
        self.assertIn("Continue from the step you reached", coding_prompts[-1])
        narration_prompts = [
            content
            for role, content in client.prompts
            if role == "agent" and "Runtime observation:" in content
        ]
        self.assertEqual(len(narration_prompts), 1, client.prompts)
        report = narration_prompts[0]
        self.assertIn(str(task["id"]), report)
        self.assertIn("requirements replaced", report)
        self.assertIn("continues from the step it reached", report)
        self.assertIn("The new requirement", report)
        self.assertEqual(
            get_task(self.layout, str(queued["id"])), queued_before
        )
        self.assertEqual(product.load(self.layout), product_before)
        self.assertEqual(
            release_train.load_release(self.layout, str(release["id"])),
            release_before,
        )
        self.assertEqual(
            sorted(str(item["id"]) for item in listed_tasks(self.layout)),
            ids_before,
        )

    def test_a_new_request_during_a_release_is_recorded_on_the_roadmap(
        self,
    ) -> None:
        from forgel import product, release_train

        release = release_train.plan_release(
            self.layout,
            self.project,
            "20260101000000000000_owner-release",
            "the owner release",
            "run the owner release",
            "minor",
            [],
        )
        release["status"] = "running"
        release_train.save_release(self.layout, release)
        task = create_task(
            self.layout,
            "The running task",
            ["It runs"],
            ["It runs"],
            repo_id="main",
            task_id="20260101000005_running",
        )
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "finished"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {
                        "kind": "action",
                        "action": "plan",
                        "action_args": {"goal": "Add billing exports"},
                    }
                ),
                "Recorded on the roadmap.",
            ],
            hold_role="coding",
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10))
        reply_box: dict = {}

        def ask() -> None:
            reply_box["reply"] = self._send_say(
                "also add billing exports later"
            )

        ask_thread = threading.Thread(target=ask, daemon=True)
        ask_thread.start()
        client.message_sent.set()
        ask_thread.join(20)
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(reply_box["reply"].get("ok"), True, reply_box)
        milestones = product.load(self.layout)["roadmap"]["milestones"]
        self.assertTrue(
            any(
                item["functionality"] == "Add billing exports"
                for item in milestones
            ),
            milestones,
        )
        after = release_train.load_release(self.layout, release["id"])
        assert after is not None
        self.assertEqual(after["status"], "running")
        self.assertEqual(after["tasks"], release["tasks"])
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "done", stored)

    def test_cancelling_the_current_task_is_carried_out_and_not_finished(
        self,
    ) -> None:
        task = create_task(
            self.layout,
            "The running task",
            ["It runs"],
            ["It runs"],
            repo_id="main",
            task_id="20260101000007_cancel",
        )
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "should not run"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {
                        "kind": "action",
                        "action": "runtime",
                        "action_args": {
                            "operation": "task_cancel",
                            "task_id": str(task["id"]),
                        },
                    }
                ),
                "The task is cancelled.",
            ],
            hold_role="coding",
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10))
        reply_box: dict = {}
        asked = threading.Event()

        def ask() -> None:
            connection = self._open_say("cancel this task")
            asked.set()
            reply_box["reply"] = self._read_say(connection)

        ask_thread = threading.Thread(target=ask, daemon=True)
        ask_thread.start()
        self.assertTrue(asked.wait(10))
        client.message_sent.set()
        ask_thread.join(20)
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(reply_box["reply"].get("ok"), True, reply_box)
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "cancelled", stored)
        self.assertEqual(
            client.calls.count("coding"),
            1,
            (client.calls, self._transcript(task), logs),
        )
        self.assertEqual(self._transcript(task), [])

    def test_messages_are_handled_one_at_a_time_in_arrival_order(
        self,
    ) -> None:
        from forgel.agent import load_history

        task = create_task(
            self.layout,
            "The running task",
            ["It runs"],
            ["It runs"],
            repo_id="main",
            task_id="20260101000006_running",
        )
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "finished"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps({"kind": "answer", "reply": "First answer."}),
                json.dumps({"kind": "answer", "reply": "Second answer."}),
            ],
            hold_role="coding",
            hold_first_agent=True,
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10))
        replies: dict[str, dict] = {}
        connections: dict[str, socket.socket] = {}

        def first() -> None:
            connections["first"] = self._open_say("first message")
            client.message_sent.set()
            self.assertTrue(client.agent_started.wait(10))
            connections["second"] = self._open_say("second message")
            client.continue_agent.set()
            replies["first"] = self._read_say(connections["first"])
            replies["second"] = self._read_say(connections["second"])

        ask_thread = threading.Thread(target=first, daemon=True)
        ask_thread.start()
        ask_thread.join(30)
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(replies["first"].get("text"), "First answer.")
        self.assertEqual(replies["second"].get("text"), "Second answer.")
        self.assertEqual(
            client.calls[:4], ["coding", "agent", "agent", "coding"]
        )
        users = [
            str(turn["text"])
            for turn in load_history(self.layout)
            if turn["role"] == "user"
        ]
        self.assertEqual(users[-2:], ["first message", "second message"])
        self.assertEqual(users.count("first message"), 1)
        self.assertEqual(users.count("second message"), 1)
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "done", stored)

    def test_a_question_taken_up_mid_work_is_answered_from_live_state(
        self,
    ) -> None:
        from forgel import product, release_train
        from forgel.runtime_model import PROCESS

        release = self._running_release(
            "20260101000000000000_live-release", "The live release"
        )
        task = create_task(
            self.layout,
            "The live task",
            ["The live task runs"],
            ["The live task is verified"],
            repo_id="main",
            task_id="20260101000009_live",
            release_id=str(release["id"]),
        )
        self._roadmap([("Later release", "Later release functionality.")])
        client = StepClient(
            coding=[
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "feature.py",
                        "content": "value = 1\n",
                    }
                ),
                json.dumps({"action": "done", "summary": "wrote the feature"}),
                json.dumps(
                    {
                        "commit": ["feature.py"],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "The live release runs the live task.",
                    }
                )
            ],
            hold_role="coding",
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10), "coding step did not start")
        connection = self._open_say("Where does the work stand?")
        client.message_sent.set()
        reply = self._read_say(connection)
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(reply.get("kind"), "answer", reply)
        self.assertIn(
            "The live release runs the live task.", reply.get("text", "")
        )
        prompts = self._handle_prompts(client)
        self.assertEqual(len(prompts), 1, client.prompts)
        prompt = prompts[0]
        owners = {stage: owner for stage, owner, _detail in PROCESS}
        wanted = [
            "Live work state (read from the project's records",
            f"Current release: {release['id']} — The live release",
            "Release stage: execution",
            f"Current task: {task['id']} — The live task",
            "Task status: running",
            "Task stage: execution (developer)",
            "Later release — Later release functionality.",
            "Control flow, in order:",
            f"Current stage: execution — owner: {owners['execution']}",
            f"Next stage: verification — owner: {owners['verification']}",
        ]
        for item in wanted:
            self.assertIn(item, prompt)
        positions = [
            prompt.index(f"- {stage}: {owner}")
            for stage, owner, _detail in PROCESS
        ]
        self.assertEqual(positions, sorted(positions), prompt)
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "done", stored)
        self.assertEqual(
            [entry["action"] for entry in self._transcript(task)],
            ["write_file"],
        )
        written = self.repo / "feature.py"
        self.assertTrue(written.is_file())
        self.assertEqual(written.read_text(encoding="utf-8"), "value = 1\n")
        # Two coding steps and the completion decision; no step was repeated.
        self.assertEqual(client.calls.count("coding"), 3, client.calls)
        self.assertEqual(
            [item["status"] for item in stored["state_history"]].count(
                "running"
            ),
            1,
        )
        release_after = release_train.load_release(
            self.layout, str(release["id"])
        )
        assert release_after is not None
        self.assertEqual(release_after.get("status"), "running")
        milestones = product.load(self.layout)["roadmap"]["milestones"]
        self.assertEqual(
            [
                (item["title"], item["functionality"])
                for item in milestones
            ],
            [("Later release", "Later release functionality.")],
        )

    def test_the_suspended_work_stays_suspended_while_the_chat_agent_handles(
        self,
    ) -> None:
        task = create_task(
            self.layout,
            "Add a feature module",
            ["The feature module exists"],
            ["The feature module can be imported"],
            repo_id="main",
            task_id="20260101000010_suspended",
        )
        client = StepClient(
            coding=[
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "feature.py",
                        "content": "value = 1\n",
                    }
                ),
                json.dumps({"action": "done", "summary": "wrote the feature"}),
                json.dumps(
                    {
                        "commit": ["feature.py"],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "Still working on the feature.",
                    }
                )
            ],
            hold_role="coding",
            hold_first_agent=True,
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10))
        before = self._work_records(str(task["id"]))
        connection = self._open_say("what is the current step?")
        client.message_sent.set()
        self.assertTrue(
            client.agent_started.wait(10), "the chat agent did not start"
        )
        self.assertEqual(client.calls, ["coding", "agent"], client.calls)
        self.assertEqual(
            self._work_records(str(task["id"])), before
        )
        self.assertFalse((self.repo / "feature.py").exists())
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        started_at = str(stored.get("started_at") or "")
        client.continue_agent.set()
        reply = self._read_say(connection)
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(reply.get("kind"), "answer", reply)
        self.assertIn(
            "Still working on the feature.", reply.get("text", "")
        )
        self.assertEqual(
            client.calls[:3], ["coding", "agent", "coding"], client.calls
        )
        finished = get_task(self.layout, str(task["id"]))
        assert finished is not None
        self.assertEqual(finished["status"], "done", finished)
        self.assertEqual(str(finished.get("started_at") or ""), started_at)
        self.assertEqual(
            [entry["action"] for entry in self._transcript(task)],
            ["write_file"],
        )
        self.assertEqual(
            (self.repo / "feature.py").read_text(encoding="utf-8"),
            "value = 1\n",
        )
        # Two coding steps and the completion decision; no step was repeated.
        self.assertEqual(client.calls.count("coding"), 3, client.calls)

    def test_the_next_message_is_answered_from_the_changed_work_state(
        self,
    ) -> None:
        from forgel import release_train

        release_id = "20260101000000000000_changing-release"
        release = self._running_release(release_id, "The first release title")
        task = create_task(
            self.layout,
            "The first task title",
            ["It runs"],
            ["It is verified"],
            repo_id="main",
            task_id="20260101000011_changing",
            release_id=str(release["id"]),
        )
        self._roadmap([("Old later release", "old functionality")])
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "read the readme"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps({"kind": "answer", "reply": "First answer."}),
                json.dumps({"kind": "answer", "reply": "Second answer."}),
            ],
            hold_role="coding",
            hold_first_agent=True,
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10))
        first = self._open_say("first question")
        client.message_sent.set()
        self.assertTrue(
            client.agent_started.wait(10), "the chat agent did not start"
        )
        second = self._open_say("second question")
        update_task(self.layout, str(task["id"]), title="The renamed task")
        loaded = release_train.load_release(self.layout, release_id)
        assert loaded is not None
        loaded["title"] = "The renamed release"
        release_train.save_release(self.layout, loaded)
        self._roadmap([("New later release", "new functionality")])
        client.continue_agent.set()
        first_reply = self._read_say(first)
        second_reply = self._read_say(second)
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(first_reply.get("text"), "First answer.")
        self.assertEqual(second_reply.get("text"), "Second answer.")
        prompts = self._handle_prompts(client)
        self.assertEqual(len(prompts), 2, prompts)
        first_prompt, second_prompt = prompts
        self.assertIn(
            f"Current release: {release_id} — The first release title",
            first_prompt,
        )
        self.assertIn(
            "Current task: 20260101000011_changing — The first task title",
            first_prompt,
        )
        self.assertIn(
            "Old later release — old functionality", first_prompt
        )
        self.assertNotIn("New later release", first_prompt)
        self.assertIn(
            f"Current release: {release_id} — The renamed release",
            second_prompt,
        )
        self.assertIn(
            "Current task: 20260101000011_changing — The renamed task",
            second_prompt,
        )
        self.assertIn(
            "New later release — new functionality", second_prompt
        )
        self.assertNotIn("Old later release", second_prompt)
        self.assertNotIn("The first release title", second_prompt)
        self.assertNotIn("The first task title", second_prompt)
        self.assertEqual(
            client.calls[:4],
            ["coding", "agent", "agent", "coding"],
            client.calls,
        )
        finished = get_task(self.layout, str(task["id"]))
        assert finished is not None
        self.assertEqual(finished["status"], "done", finished)

    def test_a_non_question_message_carries_out_only_the_decided_action(
        self,
    ) -> None:
        from forgel import product, release_train

        release = self._running_release(
            "20260101000000000000_action-release", "The action release"
        )
        running = create_task(
            self.layout,
            "The running task",
            ["It runs"],
            ["It is verified"],
            repo_id="main",
            task_id="20260101000012_running",
            release_id=str(release["id"]),
        )
        queued = create_task(
            self.layout,
            "The queued task",
            ["It waits"],
            ["It is verified later"],
            repo_id="main",
            task_id="20260101000013_queued",
            release_id=str(release["id"]),
        )
        self._roadmap([("Later release", "later functionality")])
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "read the readme"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {
                        "kind": "action",
                        "action": "runtime",
                        "action_args": {
                            "operation": "task_pause",
                            "task_id": str(queued["id"]),
                            "reason": "held for now",
                        },
                    }
                ),
                "The queued task is paused.",
            ],
            hold_role="coding",
            hold_first_agent=True,
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10))
        connection = self._open_say("pause the queued task")
        client.message_sent.set()
        self.assertTrue(
            client.agent_started.wait(10), "the chat agent did not start"
        )
        self.assertEqual(client.calls, ["coding", "agent"], client.calls)
        held = get_task(self.layout, str(queued["id"]))
        assert held is not None
        self.assertEqual(held["status"], "pending")
        client.continue_agent.set()
        reply = self._read_say(connection)
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(reply.get("ok"), True, reply)
        self.assertIn("The queued task is paused.", reply.get("text", ""))
        paused = get_task(self.layout, str(queued["id"]))
        assert paused is not None
        self.assertEqual(paused["status"], "paused", paused)
        finished = get_task(self.layout, str(running["id"]))
        assert finished is not None
        self.assertEqual(finished["status"], "done", finished)
        self.assertEqual(
            [entry["action"] for entry in self._transcript(running)],
            ["read_file"],
        )
        self.assertEqual(client.calls.count("coding"), 2, client.calls)
        release_after = release_train.load_release(
            self.layout, str(release["id"])
        )
        assert release_after is not None
        self.assertEqual(release_after.get("status"), "running")
        milestones = product.load(self.layout)["roadmap"]["milestones"]
        self.assertEqual(
            [
                (item["title"], item["functionality"])
                for item in milestones
            ],
            [("Later release", "later functionality")],
        )
        prompts = self._handle_prompts(client)
        self.assertEqual(len(prompts), 1, prompts)
        prompt = prompts[0]
        for item in (
            f"Current release: {release['id']} — The action release",
            "Release stage: execution",
            f"Current task: {running['id']} — The running task",
            "Task status: running",
            "Task stage: execution (developer)",
            "Control flow, in order:",
            "Current stage: execution",
            "Next stage: verification",
        ):
            self.assertIn(item, prompt)

    def test_a_non_question_message_that_needs_no_operation_changes_nothing(
        self,
    ) -> None:
        running = create_task(
            self.layout,
            "The running task",
            ["It runs"],
            ["It is verified"],
            repo_id="main",
            task_id="20260101000014_running",
        )
        queued = create_task(
            self.layout,
            "The queued task",
            ["It waits"],
            ["It is verified later"],
            repo_id="main",
            task_id="20260101000015_queued",
        )
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "read the readme"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": "Nothing needs to be done.",
                    }
                )
            ],
            hold_role="coding",
            hold_first_agent=True,
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10))
        before = self._work_records(str(running["id"]))
        connection = self._open_say("just checking in")
        client.message_sent.set()
        self.assertTrue(
            client.agent_started.wait(10), "the chat agent did not start"
        )
        self.assertEqual(client.calls, ["coding", "agent"], client.calls)
        self.assertEqual(
            self._work_records(str(running["id"])), before
        )
        client.continue_agent.set()
        reply = self._read_say(connection)
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(reply.get("kind"), "answer", reply)
        self.assertIn("Nothing needs to be done.", reply.get("text", ""))
        finished = get_task(self.layout, str(running["id"]))
        assert finished is not None
        self.assertEqual(finished["status"], "done", finished)
        waiting = get_task(self.layout, str(queued["id"]))
        assert waiting is not None
        self.assertEqual(waiting["status"], "pending", waiting)
        self.assertEqual(
            [entry["action"] for entry in self._transcript(running)],
            ["read_file"],
        )
        self.assertEqual(client.calls.count("coding"), 2, client.calls)

    def _transcript(self, task: dict) -> list[dict]:
        path = transcripts.transcript_path(
            self.layout, task['id']
        )
        if not path.is_file():
            return []
        return [
            json.loads(line)
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]

    def test_queued_task_requirements_change_leaves_it_queued_and_resumes(
        self,
    ) -> None:
        from forgel import product, release_train, specs
        from forgel.artifacts import write_text

        release = self._running_release(
            "20260101000000000000_queued-release",
            "The queued release",
        )
        running = create_task(
            self.layout,
            "The running task",
            ["It runs"],
            ["It runs"],
            repo_id="main",
            order=1,
            release_id=str(release["id"]),
            task_id="20260101000001_running",
        )
        queued = create_task(
            self.layout,
            "The queued task",
            ["Old requirement"],
            ["Old acceptance"],
            repo_id="main",
            order=2,
            release_id=str(release["id"]),
            task_id="20260101000002_queued",
        )
        later = create_task(
            self.layout,
            "The later queued task",
            ["Later requirement"],
            ["Later acceptance"],
            repo_id="main",
            order=3,
            release_id=str(release["id"]),
            task_id="20260101000003_later",
        )
        self._roadmap([("Later release", "Later functionality.")])
        write_text(
            self.layout.artifact(specs.spec_path(str(queued["id"]))),
            "# Task\n\nOld requirement\n",
        )
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "resumed"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {
                        "kind": "action",
                        "action": "runtime",
                        "action_args": {
                            "operation": "task_respec",
                            "task_id": str(queued["id"]),
                            "changes": "The new requirement",
                        },
                    }
                ),
                "The queued task changed.",
            ],
            specs=[
                json.dumps(
                    {
                        "title": "The queued task",
                        "summary": "Changed",
                        "problem": "Old",
                        "outcome": "New",
                        "scope": ["the feature"],
                        "non_goals": [],
                        "requirements": ["The new requirement"],
                        "acceptance": ["The new acceptance"],
                        "constraints": [],
                        "assumptions": [],
                        "risks": [],
                        "open_questions": [],
                        "research": [],
                        "external_dependencies": [],
                        "goals": ["The new goal"],
                        "user_stories": [],
                        "tests": [],
                    }
                )
            ],
        )
        logs: list[str] = []
        later_before = get_task(self.layout, str(later["id"]))
        product_before = product.load(self.layout)
        release_before = release_train.load_release(
            self.layout, str(release["id"])
        )
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10))
        started_before = str(
            (get_task(self.layout, str(running["id"])) or {}).get(
                "started_at", ""
            )
        )
        first_pending = next_pending_task(
            self.layout, release_id=str(release["id"])
        )
        assert first_pending is not None
        self.assertEqual(first_pending["id"], queued["id"])
        reply_box: dict = {}

        def ask() -> None:
            reply_box["reply"] = self._send_say(
                f"change task {queued['id']} requirements"
            )

        ask_thread = threading.Thread(target=ask, daemon=True)
        ask_thread.start()
        client.message_sent.set()
        ask_thread.join(20)
        during_running = get_task(self.layout, str(running["id"]))
        assert during_running is not None
        self.assertEqual(during_running["status"], "running")
        during_queued = get_task(self.layout, str(queued["id"]))
        assert during_queued is not None
        self.assertEqual(during_queued["status"], "pending")
        self.assertEqual(during_queued["order"], 2)
        self.assertEqual(
            during_queued["requirements"], ["The new requirement"]
        )
        self.assertEqual(
            during_queued["acceptance"], ["The new acceptance"]
        )
        self.assertNotIn("Old requirement", during_queued["requirements"])
        self.assertEqual(during_queued["started_at"], "")
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(reply_box["reply"].get("ok"), True, reply_box)
        stored = get_task(self.layout, str(queued["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertEqual(stored["order"], 2)
        self.assertIn("The new requirement", stored["requirements"])
        self.assertNotIn("Old requirement", stored["requirements"])
        self.assertIn(
            "The new requirement",
            self.layout.artifact(
                specs.spec_path(str(queued["id"]))
            ).read_text(encoding="utf-8"),
        )
        after_pending = next_pending_task(
            self.layout, release_id=str(release["id"])
        )
        assert after_pending is not None
        self.assertEqual(after_pending["id"], queued["id"])
        self.assertEqual(
            (after_pending["order"], after_pending["created_at"]),
            (first_pending["order"], first_pending["created_at"]),
        )
        running_stored = get_task(self.layout, str(running["id"]))
        assert running_stored is not None
        self.assertEqual(running_stored["status"], "done", running_stored)
        self.assertEqual(
            str(running_stored.get("started_at") or ""), started_before
        )
        self.assertEqual(
            [entry["action"] for entry in self._transcript(running)],
            ["read_file"],
        )
        self.assertEqual(client.calls.count("coding"), 2)
        coding_prompts = [
            content
            for role, content in client.full_prompts
            if role == "coding"
        ]
        self.assertEqual(len(coding_prompts), 2, client.full_prompts)
        self.assertNotIn("The new requirement", coding_prompts[-1])
        narration_prompts = [
            content
            for role, content in client.prompts
            if role == "agent" and "Runtime observation:" in content
        ]
        self.assertEqual(len(narration_prompts), 1, client.prompts)
        report = narration_prompts[0]
        self.assertIn(str(queued["id"]), report)
        self.assertIn("requirements replaced", report)
        self.assertIn("stays queued", report)
        self.assertIn("The new requirement", report)
        self.assertEqual(get_task(self.layout, str(later["id"])), later_before)
        self.assertEqual(product.load(self.layout), product_before)
        release_after = release_train.load_release(
            self.layout, str(release["id"])
        )
        assert release_after is not None and release_before is not None
        self.assertEqual(
            release_after.get("status"), release_before.get("status")
        )
        self.assertEqual(
            release_after.get("title"), release_before.get("title")
        )
        self.assertEqual(
            release_after.get("plan_id"), release_before.get("plan_id")
        )
        self.assertEqual(
            sorted(str(item["id"]) for item in listed_tasks(self.layout)),
            sorted(
                [
                    str(running["id"]),
                    str(queued["id"]),
                    str(later["id"]),
                ]
            ),
        )

    def test_a_respecified_queued_task_runs_under_its_new_requirements(
        self,
    ) -> None:
        from forgel import specs
        from forgel.artifacts import write_text

        running = create_task(
            self.layout,
            "The running task",
            ["It runs"],
            ["It runs"],
            repo_id="main",
            order=1,
            task_id="20260101000020_running",
        )
        queued = create_task(
            self.layout,
            "The queued task",
            ["Old requirement"],
            ["Old acceptance"],
            repo_id="main",
            order=2,
            task_id="20260101000021_queued",
        )
        update_task(
            self.layout,
            running["id"],
            status="running",
            started_at="2026-12-01T00:00:00+00:00",
        )
        write_text(
            self.layout.artifact(specs.spec_path(str(queued["id"]))),
            "# Task\n\nOld requirement\n",
        )
        new_spec = json.dumps(
            {
                "title": "The queued task",
                "summary": "Changed",
                "problem": "Old",
                "outcome": "New",
                "scope": ["the feature"],
                "non_goals": [],
                "requirements": ["The new requirement"],
                "acceptance": ["The new acceptance"],
                "constraints": [],
                "assumptions": [],
                "risks": [],
                "open_questions": [],
                "research": [],
                "external_dependencies": [],
                "goals": ["The new goal"],
                "user_stories": [],
                "tests": [],
            }
        )
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "resumed"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {
                        "kind": "action",
                        "action": "runtime",
                        "action_args": {
                            "operation": "task_respec",
                            "task_id": str(queued["id"]),
                            "changes": "The new requirement",
                        },
                    }
                ),
                "The queued task changed.",
            ],
            specs=[new_spec],
            hold_role="coding",
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10))
        reply_box: dict = {}

        def ask() -> None:
            reply_box["reply"] = self._send_say(
                f"change task {queued['id']} requirements"
            )

        ask_thread = threading.Thread(target=ask, daemon=True)
        ask_thread.start()
        client.message_sent.set()
        ask_thread.join(20)
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertEqual(reply_box["reply"].get("ok"), True, reply_box)
        waiting = get_task(self.layout, str(queued["id"]))
        assert waiting is not None
        self.assertEqual(waiting["status"], "pending")
        self.assertEqual(waiting["requirements"], ["The new requirement"])
        running_done = get_task(self.layout, str(running["id"]))
        assert running_done is not None
        self.assertEqual(running_done["status"], "done", running_done)

        next_client = StepClient(
            coding=[
                json.dumps({"action": "done", "summary": "new terms met"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            hold_role="",
        )
        next_logs: list[str] = []
        next_thread, next_errors = self._start_daemon(
            next_client, next_logs
        )
        next_thread.join(30)
        self.assertFalse(next_errors, next_errors)
        finished = get_task(self.layout, str(queued["id"]))
        assert finished is not None
        self.assertEqual(finished["status"], "done", finished)
        coding_prompts = [
            content
            for role, content in next_client.prompts
            if role == "coding"
        ]
        self.assertTrue(coding_prompts, next_client.prompts)
        self.assertIn("The new requirement", coding_prompts[0])
        self.assertIn("The new acceptance", coding_prompts[0])
        self.assertNotIn("Old requirement", coding_prompts[0])

    def test_an_ambiguous_task_reference_changes_nothing_and_is_reported(
        self,
    ) -> None:
        from forgel import specs

        running = create_task(
            self.layout,
            "Build the client",
            ["Client requirement"],
            ["Client acceptance"],
            repo_id="main",
            order=1,
            task_id="20260101000030_client",
        )
        queued = create_task(
            self.layout,
            "Build the engine",
            ["Engine requirement"],
            ["Engine acceptance"],
            repo_id="main",
            order=2,
            task_id="20260101000031_engine",
        )
        queued_before = get_task(self.layout, str(queued["id"]))
        spec_path = self.layout.artifact(
            specs.spec_path(str(running["id"]))
        )
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "resumed"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {
                        "kind": "action",
                        "action": "runtime",
                        "action_args": {
                            "operation": "task_respec",
                            "task_id": "build",
                            "changes": "The new requirement",
                        },
                    }
                )
            ],
            hold_role="coding",
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10))
        reply_box: dict = {}

        def ask() -> None:
            reply_box["reply"] = self._send_say(
                "change the build task's requirements"
            )

        ask_thread = threading.Thread(target=ask, daemon=True)
        ask_thread.start()
        client.message_sent.set()
        ask_thread.join(20)
        reply = reply_box["reply"]
        answer = str(reply.get("text") or "")
        self.assertIn("could not be completed", answer)
        self.assertIn("ambiguous", answer)
        self.assertIn("Build the client", answer)
        self.assertIn("Build the engine", answer)
        thread.join(30)
        self.assertFalse(errors, errors)
        self.assertFalse(spec_path.exists())
        running_after = get_task(self.layout, str(running["id"]))
        assert running_after is not None
        self.assertEqual(running_after["requirements"], ["Client requirement"])
        self.assertEqual(running_after["status"], "done", running_after)
        self.assertEqual(
            get_task(self.layout, str(queued["id"])), queued_before
        )
        self.assertEqual(
            sorted(str(item["id"]) for item in listed_tasks(self.layout)),
            sorted([str(running["id"]), str(queued["id"])]),
        )

    def test_an_unmatched_task_reference_changes_nothing_and_is_reported(
        self,
    ) -> None:
        running = create_task(
            self.layout,
            "The running task",
            ["Original requirement"],
            ["Original acceptance"],
            repo_id="main",
            task_id="20260101000040_running",
        )
        client = StepClient(
            coding=[
                json.dumps({"action": "read_file", "path": "README.md"}),
                json.dumps({"action": "done", "summary": "resumed"}),
                json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ],
            agent=[
                json.dumps(
                    {
                        "kind": "action",
                        "action": "runtime",
                        "action_args": {
                            "operation": "task_respec",
                            "task_id": "missing task",
                            "changes": "The new requirement",
                        },
                    }
                )
            ],
            hold_role="coding",
        )
        logs: list[str] = []
        thread, errors = self._start_daemon(client, logs)
        self.assertTrue(client.started.wait(10))
        reply_box: dict = {}

        def ask() -> None:
            reply_box["reply"] = self._send_say(
                "change the missing task's requirements"
            )

        ask_thread = threading.Thread(target=ask, daemon=True)
        ask_thread.start()
        client.message_sent.set()
        ask_thread.join(20)
        reply = reply_box["reply"]
        answer = str(reply.get("text") or "")
        self.assertIn("could not be completed", answer)
        self.assertIn("matches no task", answer)
        thread.join(30)
        self.assertFalse(errors, errors)
        after = get_task(self.layout, str(running["id"]))
        assert after is not None
        self.assertEqual(after["requirements"], ["Original requirement"])
        self.assertEqual(after["status"], "done", after)
        self.assertEqual(
            [str(item["id"]) for item in listed_tasks(self.layout)],
            [str(running["id"])],
        )


if __name__ == "__main__":
    unittest.main()
