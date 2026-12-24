from __future__ import annotations

import os
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from forgel import runtime_model, test_wrapper, watchdog
from forgel.config import Settings
from forgel.coding_agent import CodingAgent
from forgel.controller import _tool_observation
from forgel.environment import Environment, load_environment
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.orchestrator import Orchestrator
from forgel.release_train import _run_program_units
from forgel.runtime_model import TEST_PROGRESS_RULES, process_model
from forgel.task_qa import _run_local

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"


def _env(extra: dict[str, str] | None = None) -> dict[str, str]:
    env = dict(os.environ)
    current = env.get("PYTHONPATH", "")
    parts = [item for item in current.split(os.pathsep) if item]
    if str(SRC_ROOT) not in parts:
        parts.insert(0, str(SRC_ROOT))
    env["PYTHONPATH"] = os.pathsep.join(parts)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    if extra:
        env.update(extra)
    return env


def _write_module(root: Path, name: str, content: str) -> None:
    tests = root / "tests"
    tests.mkdir(parents=True, exist_ok=True)
    if not (tests / "__init__.py").exists():
        (tests / "__init__.py").write_text("", encoding="utf-8")
    (tests / f"{name}.py").write_text(content, encoding="utf-8")


def _events(text: str) -> list[dict]:
    return [
        event
        for line in text.splitlines()
        if (event := test_wrapper.parse_event(line)) is not None
    ]


def _run_wrapper(
    root: Path,
    command: list[str],
    *,
    adapter: str = "unittest",
    timeout: float | None = None,
    env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    argv = [
        sys.executable,
        "-m",
        "forgel.test_wrapper",
        "--adapter",
        adapter,
    ]
    if timeout is not None:
        argv.extend(["--timeout", str(timeout)])
    argv.extend(["--", *command])
    return subprocess.run(
        argv,
        cwd=root,
        env=env or _env(),
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )


def _unittest_command(*args: str) -> list[str]:
    return [sys.executable, "-m", "unittest", *args]


def _alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    result = subprocess.run(
        ["ps", "-o", "stat=", "-p", str(pid)],
        capture_output=True,
        text=True,
        check=False,
    )
    state = result.stdout.strip()
    return bool(state) and not state.startswith("Z")


def _wait_gone(pid: int, seconds: float = 3.0) -> bool:
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if not _alive(pid):
            return True
        time.sleep(0.05)
    return not _alive(pid)


class TestProgressStreamTest(unittest.TestCase):
    def test_a_run_reports_start_finish_and_summary_for_each_test(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_mix",
                "import unittest\n"
                "\n"
                "class Mix(unittest.TestCase):\n"
                "    def test_pass(self):\n"
                "        self.assertTrue(True)\n"
                "\n"
                "    def test_fail(self):\n"
                "        self.assertEqual(1, 2)\n"
                "\n"
                "    @unittest.skip('not now')\n"
                "    def test_skip(self):\n"
                "        pass\n",
            )
            result = _run_wrapper(
                root, _unittest_command("tests.test_mix")
            )
            self.assertEqual(result.returncode, 1)
            events = _events(result.stdout)
            starts = [
                event
                for event in events
                if event["type"] == "test_start"
            ]
            finishes = [
                event
                for event in events
                if event["type"] == "test_finish"
            ]
            summaries = [
                event for event in events if event["type"] == "summary"
            ]
            expected = {
                "tests.test_mix.Mix.test_pass",
                "tests.test_mix.Mix.test_fail",
                "tests.test_mix.Mix.test_skip",
            }
            self.assertEqual({event["test"] for event in starts}, expected)
            self.assertEqual(
                {event["test"] for event in finishes}, expected
            )
            for event in starts + finishes:
                self.assertIn("status", event)
                self.assertIn("duration", event)
                self.assertGreaterEqual(event["duration"], 0.0)
            by_test = {event["test"]: event for event in finishes}
            self.assertEqual(
                by_test["tests.test_mix.Mix.test_pass"]["status"], "passed"
            )
            self.assertEqual(
                by_test["tests.test_mix.Mix.test_fail"]["status"], "failed"
            )
            self.assertEqual(
                by_test["tests.test_mix.Mix.test_skip"]["status"], "skipped"
            )
            self.assertEqual(len(summaries), 1)
            summary = summaries[-1]
            self.assertEqual(summary["status"], "failed")
            self.assertEqual(summary["passed"], 1)
            self.assertEqual(summary["failed"], 1)
            self.assertEqual(summary["skipped"], 1)
            self.assertIn("FAILED", result.stderr)

    def test_finish_entries_arrive_while_the_run_is_still_going(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_slow",
                "import time, unittest\n"
                "\n"
                "class Slow(unittest.TestCase):\n"
                "    def test_first(self):\n"
                "        self.assertTrue(True)\n"
                "\n"
                "    def test_second(self):\n"
                "        time.sleep(1.2)\n"
                "        self.assertTrue(True)\n",
            )
            argv = [
                sys.executable,
                "-m",
                "forgel.test_wrapper",
                "--adapter",
                "unittest",
                "--",
                *_unittest_command("tests.test_slow"),
            ]
            proc = subprocess.Popen(
                argv,
                cwd=root,
                env=_env(),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
            )
            assert proc.stdout is not None
            seen_first = False
            lines: list[str] = []
            while True:
                line = proc.stdout.readline()
                if not line:
                    break
                lines.append(line)
                event = test_wrapper.parse_event(line.rstrip("\n"))
                if (
                    event is not None
                    and event["type"] == "test_finish"
                    and event["test"].endswith("test_first")
                ):
                    seen_first = True
                    self.assertIsNone(
                        proc.poll(),
                        "the first finish arrived only after the run ended",
                    )
                    break
            rest, _err = proc.communicate(timeout=15)
            lines.append(rest)
            self.assertTrue(seen_first)
            self.assertEqual(proc.returncode, 0)
            finishes = [
                event
                for event in _events("".join(lines))
                if event["type"] == "test_finish"
            ]
            self.assertEqual(len(finishes), 2)

    def test_two_wrapped_environments_share_the_same_event_shape(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_ok",
                "import unittest\n"
                "\n"
                "class Ok(unittest.TestCase):\n"
                "    def test_ok(self):\n"
                "        self.assertTrue(True)\n",
            )
            per_test = _run_wrapper(
                root, _unittest_command("tests.test_ok")
            )
            overall = _run_wrapper(
                root,
                [sys.executable, "-c", "print('done')"],
                adapter="overall",
            )
            self.assertEqual(per_test.returncode, 0)
            self.assertEqual(overall.returncode, 0)
            per_events = _events(per_test.stdout)
            overall_events = _events(overall.stdout)
            for events in (per_events, overall_events):
                kinds = [event["type"] for event in events]
                self.assertEqual(kinds[0], "test_start")
                self.assertEqual(kinds[-1], "summary")
                self.assertIn("test_finish", kinds)
                for event in events:
                    if event["type"] in {"test_start", "test_finish"}:
                        self.assertTrue(event["test"])
                        self.assertIn("status", event)
                        self.assertIn("duration", event)
            self.assertEqual(
                {event["type"] for event in per_events},
                {event["type"] for event in overall_events},
            )
            self.assertEqual(overall_events[-1]["status"], "passed")
            self.assertEqual(overall_events[-1]["passed"], 1)
            failing = _run_wrapper(
                root,
                [sys.executable, "-c", "import sys; sys.exit(4)"],
                adapter="overall",
            )
            self.assertEqual(failing.returncode, 4)
            failing_events = _events(failing.stdout)
            finish = next(
                event
                for event in failing_events
                if event["type"] == "test_finish"
            )
            self.assertEqual(finish["status"], "failed")
            self.assertEqual(failing_events[-1]["status"], "failed")

    def test_abnormal_runs_report_their_real_status(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_fail",
                "import unittest\n"
                "\n"
                "class Fail(unittest.TestCase):\n"
                "    def test_fail(self):\n"
                "        self.fail('red')\n",
            )
            failing = _run_wrapper(
                root, _unittest_command("tests.test_fail")
            )
            self.assertNotEqual(failing.returncode, 0)
            self.assertEqual(
                _events(failing.stdout)[-1]["status"], "failed"
            )

            empty = root / "empty"
            (empty / "tests").mkdir(parents=True)
            (empty / "tests" / "__init__.py").write_text(
                "", encoding="utf-8"
            )
            no_tests = _run_wrapper(
                empty, _unittest_command("discover", "-s", "tests")
            )
            self.assertNotEqual(no_tests.returncode, 0)
            summary = _events(no_tests.stdout)[-1]
            self.assertEqual(summary["status"], "no_tests")
            self.assertEqual(summary["passed"], 0)
            self.assertEqual(summary["failed"], 0)
            self.assertEqual(summary["skipped"], 0)

            _write_module(
                root,
                "test_interrupt",
                "import time, unittest\n"
                "\n"
                "class Interrupt(unittest.TestCase):\n"
                "    def test_loop(self):\n"
                "        time.sleep(30)\n",
            )
            argv = [
                sys.executable,
                "-m",
                "forgel.test_wrapper",
                "--adapter",
                "unittest",
                "--",
                *_unittest_command("tests.test_interrupt"),
            ]
            proc = subprocess.Popen(
                argv,
                cwd=root,
                env=_env(),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
            )
            assert proc.stdout is not None
            lines: list[str] = []
            while True:
                line = proc.stdout.readline()
                if not line:
                    break
                lines.append(line)
                event = test_wrapper.parse_event(line.rstrip("\n"))
                if event is not None and event["type"] == "test_start":
                    proc.send_signal(signal.SIGTERM)
                    break
            rest, _err = proc.communicate(timeout=15)
            lines.append(rest)
            self.assertNotEqual(proc.returncode, 0)
            summary = _events("".join(lines))[-1]
            self.assertEqual(summary["status"], "terminated")


class WrapperOutcomeTest(unittest.TestCase):
    def _slow_pid_fixture(self, root: Path, pid_file: Path) -> None:
        _write_module(
            root,
            "test_slow",
            "import os, subprocess, sys, time, unittest\n"
            "\n"
            "class Slow(unittest.TestCase):\n"
            "    def test_spawn(self):\n"
            "        child = subprocess.Popen(\n"
            "            [sys.executable, '-c',\n"
            "             'import time; time.sleep(60)']\n"
            "        )\n"
            "        with open(os.environ['FORGEL_TEST_PID_FILE'], 'w') as h:\n"
            "            h.write(f'{os.getpid()} {child.pid}\\n')\n"
            "        time.sleep(60)\n",
        )

    def _snapshot(self, root: Path) -> list[str]:
        return sorted(
            path.relative_to(root).as_posix()
            for path in root.rglob("*")
        )

    def test_timeout_and_cancellation_end_as_terminated_without_residue(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            root = base / "project"
            root.mkdir()
            pid_dir = base / "pids"
            pid_dir.mkdir()
            self._slow_pid_fixture(root, pid_dir / "timeout.pid")
            before = self._snapshot(root)
            timeout_env = _env(
                {"FORGEL_TEST_PID_FILE": str(pid_dir / "timeout.pid")}
            )
            timed_out = _run_wrapper(
                root,
                _unittest_command("tests.test_slow"),
                timeout=1.2,
                env=timeout_env,
            )
            self.assertEqual(timed_out.returncode, 124)
            summary = _events(timed_out.stdout)[-1]
            self.assertEqual(summary["status"], "terminated")
            self.assertGreaterEqual(summary["terminated"], 1)
            self.assertEqual(self._snapshot(root), before)
            recorded = (pid_dir / "timeout.pid").read_text(
                encoding="utf-8"
            ).split()
            for pid in recorded:
                self.assertTrue(
                    _wait_gone(int(pid)),
                    f"process {pid} survived the timeout",
                )

            self._slow_pid_fixture(root, pid_dir / "cancel.pid")
            before = self._snapshot(root)
            cancel_env = _env(
                {"FORGEL_TEST_PID_FILE": str(pid_dir / "cancel.pid")}
            )
            argv = [
                sys.executable,
                "-m",
                "forgel.test_wrapper",
                "--adapter",
                "unittest",
                "--",
                *_unittest_command("tests.test_slow"),
            ]
            proc = subprocess.Popen(
                argv,
                cwd=root,
                env=cancel_env,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
            )
            assert proc.stdout is not None
            lines: list[str] = []
            while True:
                line = proc.stdout.readline()
                if not line:
                    break
                lines.append(line)
                event = test_wrapper.parse_event(line.rstrip("\n"))
                if event is not None and event["type"] == "test_start":
                    pid_file = pid_dir / "cancel.pid"
                    deadline = time.monotonic() + 5
                    while (
                        not pid_file.exists()
                        and time.monotonic() < deadline
                    ):
                        time.sleep(0.05)
                    proc.send_signal(signal.SIGTERM)
                    break
            rest, _err = proc.communicate(timeout=15)
            lines.append(rest)
            self.assertEqual(proc.returncode, 130)
            summary = _events("".join(lines))[-1]
            self.assertEqual(summary["status"], "terminated")
            self.assertEqual(self._snapshot(root), before)
            recorded = (pid_dir / "cancel.pid").read_text(
                encoding="utf-8"
            ).split()
            for pid in recorded:
                self.assertTrue(
                    _wait_gone(int(pid)),
                    f"process {pid} survived the cancellation",
                )

    def test_repeated_runs_are_independent_and_leave_no_residue(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_pass",
                "import unittest\n"
                "\n"
                "class Pass(unittest.TestCase):\n"
                "    def test_pass(self):\n"
                "        self.assertTrue(True)\n",
            )
            _write_module(
                root,
                "test_fail",
                "import unittest\n"
                "\n"
                "class Fail(unittest.TestCase):\n"
                "    def test_fail(self):\n"
                "        self.fail('red')\n",
            )
            before = sorted(
                path.relative_to(root).as_posix()
                for path in root.rglob("*")
            )
            first = _run_wrapper(
                root, _unittest_command("tests.test_pass")
            )
            second = _run_wrapper(
                root, _unittest_command("tests.test_fail")
            )
            third = _run_wrapper(
                root, _unittest_command("tests.test_pass")
            )
            self.assertEqual(first.returncode, 0)
            self.assertNotEqual(second.returncode, 0)
            self.assertEqual(third.returncode, 0)
            self.assertEqual(
                _events(first.stdout)[-1]["status"], "passed"
            )
            self.assertEqual(
                _events(second.stdout)[-1]["status"], "failed"
            )
            self.assertEqual(
                _events(third.stdout)[-1]["status"], "passed"
            )
            after = sorted(
                path.relative_to(root).as_posix()
                for path in root.rglob("*")
            )
            self.assertEqual(after, before)

    def test_live_progress_reaches_the_liveness_judgement_before_the_end(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_progress",
                "import time, unittest\n"
                "\n"
                "class Progress(unittest.TestCase):\n"
                "    def test_first(self):\n"
                "        self.assertTrue(True)\n"
                "\n"
                "    def test_second(self):\n"
                "        time.sleep(2.0)\n"
                "        self.assertTrue(True)\n",
            )
            argv, env = test_wrapper.wrap_local(
                _unittest_command("discover", "-s", "tests"), _env()
            )
            seen: list[dict] = []

            def diagnoser(context, evidence):  # type: ignore[no-untyped-def]
                seen.append(dict(evidence))
                return watchdog.Verdict(hung=False, reason="alive")

            with patch.dict(
                os.environ,
                {
                    "FORGEL_WATCHDOG_AFTER": "0.25",
                    "FORGEL_WATCHDOG_INTERVAL": "0.25",
                },
                clear=False,
            ):
                code, output = watchdog.run_command(
                    argv,
                    cwd=root,
                    env=env,
                    context=watchdog.CallContext(
                        kind="command",
                        caller="test",
                        detail="wrapped progress run",
                        cwd=str(root),
                    ),
                    diagnoser=diagnoser,
                )
            self.assertEqual(code, 0, output)
            live = [
                item["test_progress"]
                for item in seen
                if isinstance(item.get("test_progress"), dict)
            ]
            self.assertTrue(live, "no live test progress reached the judge")
            before_end = [
                item
                for item in live
                if item.get("status") == "running"
                and item.get("finished", 0) >= 1
            ]
            self.assertTrue(
                before_end,
                "the judge never saw a finished test while the run went on",
            )

    def test_sandbox_wrapper_is_self_contained(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_ok",
                "import unittest\n"
                "\n"
                "class Ok(unittest.TestCase):\n"
                "    def test_ok(self):\n"
                "        self.assertTrue(True)\n",
            )
            argv = test_wrapper.sandbox_argv(
                _unittest_command("tests.test_ok")
            )
            self.assertEqual(argv[0], "python3")
            argv[0] = sys.executable
            result = subprocess.run(
                argv,
                cwd=root,
                env=_env(),
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(
                _events(result.stdout)[-1]["status"], "passed"
            )

    def test_a_test_that_reaches_an_external_host_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_external",
                "import socket, unittest\n"
                "\n"
                "class External(unittest.TestCase):\n"
                "    def test_github(self):\n"
                "        socket.create_connection(('github.com', 443), timeout=1)\n",
            )
            result = _run_wrapper(
                root, _unittest_command("tests.test_external")
            )
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertIn(
                "external network call is forbidden in tests",
                result.stderr,
            )
            finishes = [
                event
                for event in _events(result.stdout)
                if event["type"] == "test_finish"
            ]
            self.assertEqual(
                [event["status"] for event in finishes], ["failed"]
            )

    def test_local_loopback_calls_are_allowed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_local",
                "import socket, unittest\n"
                "\n"
                "class Local(unittest.TestCase):\n"
                "    def test_localhost(self):\n"
                "        self.assertTrue(socket.getaddrinfo('localhost', 80))\n",
            )
            result = _run_wrapper(
                root, _unittest_command("tests.test_local")
            )
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_external_guard_applies_when_a_command_sets_pythonpath(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            command = [
                "env",
                f"PYTHONPATH={SRC_ROOT}",
                sys.executable,
                "-c",
                "import socket; "
                "socket.create_connection(('github.com', 443), timeout=1)",
            ]
            result = _run_wrapper(root, command, adapter="overall")
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertIn(
                "external network call is forbidden in tests",
                result.stderr,
            )


class ProcessRuleDeliveryTest(unittest.TestCase):
    def test_every_listed_role_receives_the_test_progress_rule(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            layout = ProjectLayout.detect(tmp)
            for role in (
                "planner",
                "requirements writer",
                "coding agent",
                "qa",
                "reviewer",
                "release audit",
                "controlling agent",
            ):
                text = process_model(
                    layout, {"id": "demo"}, role=role
                )
                self.assertIn("Test progress rules", text, role)
                for fragment in (
                    "first creating an adapter",
                    "translates that environment's own reporting into "
                    "the structured progress event stream",
                    "single place where that environment's output is "
                    "translated",
                    "as it happens",
                    "without accumulated buffering",
                    "No ready-made per-environment adapters or presets",
                    "task is created to build one in the required form",
                ):
                    self.assertIn(fragment, text, role)

    def test_removing_the_rule_fails_the_process_rule_check_for_every_role(
        self,
    ) -> None:
        roles = (
            "planner",
            "requirements writer",
            "coding agent",
            "qa",
            "reviewer",
            "release audit",
            "controlling agent",
        )
        shipped = runtime_model.TEST_PROGRESS_RULES
        with tempfile.TemporaryDirectory() as tmp:
            layout = ProjectLayout.detect(tmp)

            def problems(role: str) -> list[str]:
                text = process_model(
                    layout, {"id": "demo"}, role=role
                )
                found = []
                if "Test progress rules" not in text:
                    found.append("heading")
                for rule in shipped:
                    if rule not in text:
                        found.append(rule)
                return found

            for role in roles:
                self.assertEqual(problems(role), [], role)
            scenarios = [()] + [
                shipped[:index] + shipped[index + 1:]
                for index in range(len(shipped))
            ]
            for remaining in scenarios:
                with patch.object(
                    runtime_model, "TEST_PROGRESS_RULES", remaining
                ):
                    for role in roles:
                        self.assertTrue(
                            problems(role),
                            f"{role} passed with rule set {remaining!r}",
                        )

    def test_the_delivered_rule_names_no_environment_tool_or_example(
        self,
    ) -> None:
        rules = " ".join(TEST_PROGRESS_RULES).lower()
        for name in (
            "unittest",
            "pytest",
            "python",
            "node",
            "npm",
            "docker",
            "forgel",
            "make",
            "example",
            "incident",
        ):
            self.assertNotIn(name, rules)


class ProjectEnvironmentSwitchTest(unittest.TestCase):
    def test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests(
        self,
    ) -> None:
        layout = ProjectLayout.detect(REPO_ROOT)
        environment = load_environment(layout)
        self.assertIsNotNone(environment)
        assert environment is not None
        self.assertTrue(environment.e2e)
        for command in environment.e2e:
            self.assertIn("forgel.test_wrapper", command)
            self.assertIn("--adapter", command)
            self.assertIn(test_wrapper.ADAPTER_FORGEL_E2E, command)
        scripts = {
            Path(item).name
            for command in environment.e2e
            for item in shlex.split(command)
            if item.endswith(".py")
        }
        for name in (
            "run_self_hosting_e2e.py",
            "run_client_e2e.py",
            "run_session_e2e.py",
            "run_control_e2e.py",
            "run_release_session_e2e.py",
            "run_client_terminal_e2e.py",
            "run_daemon_api_e2e.py",
        ):
            self.assertIn(name, scripts)
        for command, names in environment.e2e_scenarios:
            self.assertIn(command, environment.e2e)
            self.assertTrue(names)


class StageWrapperTest(unittest.TestCase):
    def _unit_fixture(self, root: Path) -> Path:
        repo = root / "main"
        _write_module(
            repo,
            "test_ok",
            "import unittest\n"
            "\n"
            "class Ok(unittest.TestCase):\n"
            "    def test_ok(self):\n"
            "        self.assertTrue(True)\n",
        )
        return repo

    def test_qa_local_runs_checks_through_the_wrapper(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = self._unit_fixture(root)
            check = {
                "command": shlex.join(
                    _unittest_command("discover", "-s", "tests")
                ),
                "workdir": str(repo),
            }
            _check, code, output = _run_local(
                ProjectLayout(root=root, kind="legacy"),
                None,
                "",
                [check],
            )[0]
            self.assertEqual(code, 0, output)
            self.assertIn("FORGEL_TEST_EVENT ", output)
            self.assertEqual(_events(output)[-1]["status"], "passed")

    def test_the_release_audit_runs_the_unit_suite_through_the_wrapper(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = self._unit_fixture(root)
            (root / "project.json").write_text(
                '{"repos": [{"id": "main", "role": "application", '
                '"provider": "local", "url": "", "depends_on": [], '
                '"test": ["python3 -m unittest discover -s tests"]}]}',
                encoding="utf-8",
            )
            layout = ProjectLayout(root=root, kind="legacy")
            text, failures = _run_program_units(
                layout, ScriptedModelClient([]), lambda _m: None
            )
            self.assertEqual(failures, [], text)
            self.assertIn("FORGEL_TEST_EVENT ", text)
            self.assertEqual(_events(text)[-1]["status"], "passed")
            self.assertTrue((repo / "tests" / "test_ok.py").exists())

    def test_the_coder_runs_test_commands_through_the_wrapper(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = self._unit_fixture(root)
            home = root / "home"
            home.mkdir()
            settings = Settings(
                home=home,
                registry_path=REPO_ROOT / "registry" / "recipes.json",
                templates_path=REPO_ROOT / "src" / "forgel" / "templates",
                jurisdiction_path=REPO_ROOT / "jurisdiction",
                qa_runtime="local",
            )
            layout = ProjectLayout(root=root, kind="legacy")
            agent = CodingAgent(
                settings,
                Ledger(settings.db_path),
                ScriptedModelClient([]),
            )
            try:
                code, output = agent._run_command(
                    layout,
                    repo,
                    _unittest_command("discover", "-s", "tests"),
                    log=lambda _m: None,
                )
            finally:
                agent.ledger.close()
            self.assertEqual(code, 0, output)
            self.assertIn("FORGEL_TEST_EVENT ", output)
            self.assertEqual(_events(output)[-1]["status"], "passed")

    def test_the_controller_runs_test_commands_through_the_wrapper(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._unit_fixture(root)
            layout = ProjectLayout(root=root, kind="legacy")
            output = _tool_observation(
                layout,
                {
                    "action": "run",
                    "command": ["python3", "-m", "unittest",
                                "discover", "-s", "tests"],
                },
                "main",
                None,
            )
            self.assertIn("exit code 0", output)
            self.assertIn("FORGEL_TEST_EVENT ", output)
            self.assertEqual(_events(output)[-1]["status"], "passed")

    def test_orchestrator_e2e_environment_runs_through_the_wrapper(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._unit_fixture(root)
            home = root / "home"
            home.mkdir()
            settings = Settings(
                home=home,
                registry_path=REPO_ROOT / "registry" / "recipes.json",
                templates_path=REPO_ROOT / "src" / "forgel" / "templates",
                jurisdiction_path=REPO_ROOT / "jurisdiction",
                qa_runtime="local",
            )
            ledger = Ledger(settings.db_path)
            try:
                orchestrator = Orchestrator(settings, ledger)
                environment = Environment(
                    image="python:3.12-slim",
                    e2e=("python3 -m unittest discover -s tests",),
                )
                code, output = orchestrator._run_qa_environment(
                    {"workspace": str(root / "main")}, environment
                )
            finally:
                ledger.close()
            self.assertEqual(code, 0, output)
            self.assertIn("FORGEL_TEST_EVENT ", output)
            self.assertEqual(_events(output)[-1]["status"], "passed")


if __name__ == "__main__":
    unittest.main()
