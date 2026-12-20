"""Forgel's own test environment on its project-specific wrapper translations.

The unit suite and the declared end-to-end scenario scripts report live
progress in both readable prose and structured events; the translation only
converts the progress the environment itself reports.
"""

from __future__ import annotations

import contextlib
import io
import os
import re
import select
import shlex
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from typing import Any
from unittest import mock

from forgel import test_wrapper
from forgel.environment import load_environment
from forgel.layout import ProjectLayout

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"
E2E_ROOT = REPO_ROOT / "tests" / "e2e"
if str(E2E_ROOT) not in sys.path:
    sys.path.insert(0, str(E2E_ROOT))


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


def _events(lines: list[str]) -> list[dict]:
    found = []
    for line in lines:
        event = test_wrapper.parse_event(line)
        if event is not None:
            found.append(event)
    return found


class _LiveReader:
    """Read a child's combined output line by line as it arrives."""

    def __init__(self, proc: subprocess.Popen[bytes]) -> None:
        self.proc = proc
        self.buffer = b""
        self.lines: list[str] = []

    def next_line(self, timeout: float = 5.0) -> str | None:
        deadline = time.monotonic() + timeout
        while True:
            if b"\n" in self.buffer:
                raw, self.buffer = self.buffer.split(b"\n", 1)
                line = raw.decode("utf-8", "replace")
                self.lines.append(line)
                return line
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                return None
            ready, _, _ = select.select(
                [self.proc.stdout], [], [], remaining
            )
            if not ready:
                return None
            chunk = os.read(self.proc.stdout.fileno(), 4096)
            if not chunk:
                if self.buffer:
                    line = self.buffer.decode("utf-8", "replace")
                    self.buffer = b""
                    self.lines.append(line)
                    return line
                return None
            self.buffer += chunk


def _start_wrapper(
    root: Path, argv: list[str], adapter: str
) -> subprocess.Popen[bytes]:
    return subprocess.Popen(
        [
            sys.executable,
            "-m",
            "forgel.test_wrapper",
            "--adapter",
            adapter,
            "--",
            *argv,
        ],
        cwd=root,
        env=_env(),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )


class _ProcessTest(unittest.TestCase):
    def _close(self, proc: subprocess.Popen[bytes]) -> None:
        if proc.stdout is not None:
            proc.stdout.close()


class UnitSuiteProgressTest(_ProcessTest):
    def test_a_running_test_shows_readable_and_structured_progress(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_slow",
                "import time, unittest\n"
                "\n"
                "class Slow(unittest.TestCase):\n"
                "    def test_runs(self):\n"
                "        time.sleep(0.8)\n"
                "        self.assertTrue(True)\n",
            )
            proc = _start_wrapper(
                root,
                [
                    sys.executable,
                    "-m",
                    "unittest",
                    "tests.test_slow",
                ],
                test_wrapper.ADAPTER_UNITTEST,
            )
            reader = _LiveReader(proc)
            key = "tests.test_slow.Slow.test_runs"
            human_seen = False
            start_seen = False
            finish_seen = False
            deadline = time.monotonic() + 10
            while time.monotonic() < deadline and not (
                human_seen and start_seen
            ):
                line = reader.next_line(timeout=2.0)
                if line is None:
                    break
                if line == f"running {key}":
                    human_seen = True
                    self.assertIsNone(
                        proc.poll(),
                        "the readable progress arrived only after the run ended",
                    )
                event = test_wrapper.parse_event(line)
                if event is not None:
                    if event["type"] == "test_start" and event["test"] == key:
                        start_seen = True
                    if event["type"] == "test_finish":
                        finish_seen = True
            self.assertTrue(human_seen, "no readable progress for the test")
            self.assertTrue(start_seen, "no structured start for the test")
            self.assertFalse(finish_seen)
            self.assertIsNone(
                proc.poll(),
                "the progress arrived only after the test run had ended",
            )
            while True:
                line = reader.next_line(timeout=5.0)
                if line is None:
                    break
            self.assertEqual(proc.wait(timeout=10), 0)
            self._close(proc)
            events = _events(reader.lines)
            finishes = [
                event
                for event in events
                if event["type"] == "test_finish" and event["test"] == key
            ]
            self.assertEqual(len(finishes), 1)
            self.assertEqual(finishes[0]["status"], "passed")
            self.assertGreaterEqual(finishes[0]["duration"], 0.5)
            self.assertIn(f"passed {key}", "\n".join(reader.lines))
            self.assertEqual(events[-1]["status"], "passed")

    def test_a_failing_test_reports_failed_and_keeps_its_detail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_fail",
                "import unittest\n"
                "\n"
                "class Fail(unittest.TestCase):\n"
                "    def test_red(self):\n"
                "        self.fail('detail-marker-731')\n",
            )
            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "forgel.test_wrapper",
                    "--adapter",
                    test_wrapper.ADAPTER_UNITTEST,
                    "--",
                    sys.executable,
                    "-m",
                    "unittest",
                    "tests.test_fail",
                ],
                cwd=root,
                env=_env(),
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            events = _events(result.stdout.splitlines())
            key = "tests.test_fail.Fail.test_red"
            finish = next(
                event
                for event in events
                if event["type"] == "test_finish" and event["test"] == key
            )
            self.assertEqual(finish["status"], "failed")
            self.assertEqual(events[-1]["status"], "failed")
            self.assertIn("detail-marker-731", result.stderr)
            self.assertIn(f"failed {key}", result.stderr)

    def test_the_unit_suite_reports_ordered_pairs_that_match_its_result(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_order",
                "import unittest\n"
                "\n"
                "class Order(unittest.TestCase):\n"
                "    def test_first(self):\n"
                "        self.assertTrue(True)\n"
                "\n"
                "    def test_second(self):\n"
                "        self.assertEqual(1, 2)\n"
                "\n"
                "    @unittest.skip('not now')\n"
                "    def test_third(self):\n"
                "        pass\n",
            )
            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "forgel.test_wrapper",
                    "--adapter",
                    test_wrapper.ADAPTER_UNITTEST,
                    "--",
                    sys.executable,
                    "-m",
                    "unittest",
                    "-v",
                    "tests.test_order",
                ],
                cwd=root,
                env=_env(),
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            self.assertEqual(result.returncode, 1)
            events = _events(result.stdout.splitlines())
            starts = [
                event for event in events if event["type"] == "test_start"
            ]
            finishes = [
                event for event in events if event["type"] == "test_finish"
            ]
            self.assertEqual(len(starts), 3)
            self.assertEqual(len(finishes), 3)
            for index, event in enumerate(events):
                if event["type"] == "test_finish":
                    earlier = [
                        item
                        for item in events[:index]
                        if item["type"] == "test_start"
                        and item["test"] == event["test"]
                    ]
                    self.assertEqual(len(earlier), 1)
            self.assertEqual(
                [event["test"] for event in starts],
                [event["test"] for event in finishes],
            )
            for event in starts + finishes:
                self.assertTrue(event["test"])
                self.assertIn(
                    event["status"],
                    {"running", "passed", "failed", "skipped"},
                )
                self.assertGreaterEqual(event["duration"], 0.0)
            by_test = {event["test"]: event for event in finishes}
            self.assertEqual(
                by_test["tests.test_order.Order.test_first"]["status"],
                "passed",
            )
            self.assertEqual(
                by_test["tests.test_order.Order.test_second"]["status"],
                "failed",
            )
            self.assertEqual(
                by_test["tests.test_order.Order.test_third"]["status"],
                "skipped",
            )
            summary = events[-1]
            self.assertEqual(summary["type"], "summary")
            self.assertEqual(summary["status"], "failed")
            self.assertEqual(summary["passed"], 1)
            self.assertEqual(summary["failed"], 1)
            self.assertEqual(summary["skipped"], 1)
            for key in (
                "tests.test_order.Order.test_first",
                "tests.test_order.Order.test_second",
                "tests.test_order.Order.test_third",
            ):
                self.assertIn(f"running {key}", result.stderr)
            self.assertIn(
                "passed tests.test_order.Order.test_first", result.stderr
            )
            self.assertIn(
                "failed tests.test_order.Order.test_second", result.stderr
            )
            self.assertIn(
                "skipped tests.test_order.Order.test_third", result.stderr
            )
            ran = re.search(r"Ran (\d+) tests?", result.stderr)
            self.assertIsNotNone(ran)
            assert ran is not None
            self.assertEqual(int(ran.group(1)), len(finishes))
            self.assertEqual(
                summary["passed"]
                + summary["failed"]
                + summary["skipped"]
                + summary["terminated"],
                int(ran.group(1)),
            )

    def test_a_unit_suite_env_prefix_reaches_the_runner(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_env",
                "import os, unittest\n"
                "\n"
                "class Env(unittest.TestCase):\n"
                "    def test_marker(self):\n"
                "        self.assertEqual(\n"
                "            os.environ.get('FORGEL_TEST_MARKER'), 'kept'\n"
                "        )\n",
            )
            env = _env()
            env.pop("FORGEL_TEST_MARKER", None)
            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "forgel.test_wrapper",
                    "--",
                    "env",
                    "FORGEL_TEST_MARKER=kept",
                    sys.executable,
                    "-m",
                    "unittest",
                    "tests.test_env",
                ],
                cwd=root,
                env=env,
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(
                _events(result.stdout.splitlines())[-1]["status"], "passed"
            )

    def test_live_progress_lists_finished_tests_before_the_summary(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_module(
                root,
                "test_live",
                "import time, unittest\n"
                "\n"
                "class Live(unittest.TestCase):\n"
                "    def test_alpha(self):\n"
                "        self.assertTrue(True)\n"
                "\n"
                "    def test_beta(self):\n"
                "        time.sleep(0.8)\n"
                "        self.assertTrue(True)\n",
            )
            proc = _start_wrapper(
                root,
                [
                    sys.executable,
                    "-m",
                    "unittest",
                    "tests.test_live",
                ],
                test_wrapper.ADAPTER_UNITTEST,
            )
            reader = _LiveReader(proc)
            first = "tests.test_live.Live.test_alpha"
            second = "tests.test_live.Live.test_beta"
            first_finished = False
            second_started = False
            deadline = time.monotonic() + 10
            while time.monotonic() < deadline and not (
                first_finished and second_started
            ):
                line = reader.next_line(timeout=2.0)
                if line is None:
                    break
                event = test_wrapper.parse_event(line)
                if event is None:
                    continue
                if (
                    event["type"] == "test_finish"
                    and event["test"] == first
                ):
                    first_finished = True
                if (
                    event["type"] == "test_start"
                    and event["test"] == second
                ):
                    second_started = True
            self.assertTrue(first_finished)
            self.assertTrue(second_started)
            self.assertIsNone(
                proc.poll(),
                "the progress reports arrived only after the run ended",
            )
            live = test_wrapper.live_progress("\n".join(reader.lines))
            self.assertIsNotNone(live)
            assert live is not None
            self.assertEqual(live["status"], "running")
            self.assertIsNone(live["summary"])
            self.assertEqual(live["finished"], 1)
            recent = [event["test"] for event in live["recent"]]
            self.assertIn(first, recent)
            self.assertIn(second, recent)
            while reader.next_line(timeout=5.0) is not None:
                pass
            self.assertEqual(proc.wait(timeout=10), 0)
            self._close(proc)
            final = test_wrapper.live_progress("\n".join(reader.lines))
            self.assertIsNotNone(final)
            assert final is not None
            self.assertEqual(final["status"], "finished")
            summary = final["summary"]
            self.assertIsNotNone(summary)
            assert summary is not None
            self.assertEqual(summary["status"], "passed")
            self.assertEqual(summary["passed"], 2)
            self.assertEqual(summary["failed"], 0)
            self.assertEqual(summary["skipped"], 0)


class AdapterFidelityTest(unittest.TestCase):
    def test_each_project_environment_reports_through_its_own_adapter(
        self,
    ) -> None:
        unit_adapter = test_wrapper.adapter_for(
            test_wrapper.ADAPTER_UNITTEST
        )
        e2e_adapter = test_wrapper.adapter_for(
            test_wrapper.ADAPTER_FORGEL_E2E
        )
        self.assertIsInstance(unit_adapter, test_wrapper.UnittestAdapter)
        self.assertIsInstance(e2e_adapter, test_wrapper.ForgelE2EAdapter)
        self.assertIsNot(unit_adapter, e2e_adapter)
        self.assertEqual(unit_adapter.name, test_wrapper.ADAPTER_UNITTEST)
        self.assertEqual(e2e_adapter.name, test_wrapper.ADAPTER_FORGEL_E2E)
        self.assertIsNone(
            unit_adapter.collect_line("FORGEL_SCENARIO_START probe.py::one")
        )
        self.assertIsNone(
            e2e_adapter.collect_line(
                "FORGEL_TEST_EVENT "
                '{"type": "test_start", "test": "inner", '
                '"status": "running", "duration": 0.0}'
            )
        )

    def test_a_broken_adapter_start_fails_the_run(self) -> None:
        class BrokenStart:
            def child_command(self, argv):  # type: ignore[no-untyped-def]
                raise RuntimeError("cannot translate")

            def collect_line(self, line):  # type: ignore[no-untyped-def]
                return None

        out, err = io.StringIO(), io.StringIO()
        with mock.patch.dict(
            test_wrapper.ADAPTER_OBJECTS,
            {test_wrapper.ADAPTER_UNITTEST: BrokenStart()},
        ):
            code = test_wrapper.run_wrapped(
                [sys.executable, "-m", "unittest", "tests.demo"],
                adapter=test_wrapper.ADAPTER_UNITTEST,
                stream=test_wrapper.EventStream(out),
                stderr=err,
            )
        self.assertNotEqual(code, 0)
        events = _events(out.getvalue().splitlines())
        self.assertEqual(events[0]["type"], "test_start")
        self.assertEqual(events[-1]["type"], "summary")
        self.assertEqual(events[-1]["status"], "failed")
        self.assertIn("adapter failure", err.getvalue())

    def test_a_broken_adapter_translation_fails_a_successful_child(
        self,
    ) -> None:
        class BrokenLine:
            def child_command(self, argv):  # type: ignore[no-untyped-def]
                return list(argv), True

            def collect_line(self, line):  # type: ignore[no-untyped-def]
                raise RuntimeError("cannot translate output")

        out, err = io.StringIO(), io.StringIO()
        with mock.patch.dict(
            test_wrapper.ADAPTER_OBJECTS,
            {test_wrapper.ADAPTER_FORGEL_E2E: BrokenLine()},
        ):
            code = test_wrapper.run_wrapped(
                [
                    sys.executable,
                    "-c",
                    "print('FORGEL_SCENARIO_START x'); "
                    "print('FORGEL_SCENARIO_FINISH x passed 0.1')",
                ],
                adapter=test_wrapper.ADAPTER_FORGEL_E2E,
                stream=test_wrapper.EventStream(out),
                stderr=err,
            )
        self.assertNotEqual(code, 0)
        events = _events(out.getvalue().splitlines())
        self.assertEqual(events[-1]["type"], "summary")
        self.assertEqual(events[-1]["status"], "failed")
        self.assertIn("adapter failure", err.getvalue())


class DeclaredProjectEnvironmentTest(unittest.TestCase):
    def test_the_declared_runs_use_the_wrapper_and_their_own_adapter(
        self,
    ) -> None:
        environment = load_environment(ProjectLayout.detect(REPO_ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        self.assertEqual(
            len(environment.e2e), len(test_wrapper.PROJECT_E2E_SCRIPTS)
        )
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
        self.assertEqual(scripts, set(test_wrapper.PROJECT_E2E_SCRIPTS))
        self.assertEqual(len(environment.e2e_scenarios), 4)
        for command, names in environment.e2e_scenarios:
            self.assertIn(command, environment.e2e)
            self.assertTrue(names)


class ProjectE2ETranslationTest(_ProcessTest):
    def _probe(self, root: Path, source: str) -> Path:
        probe = root / "probe_e2e.py"
        probe.write_text(source, encoding="utf-8")
        return probe

    def test_scenario_reports_become_live_structured_events(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            probe = self._probe(
                root,
                "import sys, time\n"
                f"sys.path.insert(0, {str(E2E_ROOT)!r})\n"
                "import scenario_progress\n"
                "scenario_progress.start('probe_e2e.py::first')\n"
                "scenario_progress.finish('probe_e2e.py::first', True)\n"
                "scenario_progress.start('probe_e2e.py::second')\n"
                "time.sleep(0.8)\n"
                "scenario_progress.finish('probe_e2e.py::second', False)\n",
            )
            proc = _start_wrapper(
                root, [sys.executable, str(probe)], "forgel-e2e"
            )
            reader = _LiveReader(proc)
            first = "probe_e2e.py::first"
            human_finish_seen = False
            finish_seen = False
            deadline = time.monotonic() + 10
            while time.monotonic() < deadline and not (
                human_finish_seen and finish_seen
            ):
                line = reader.next_line(timeout=2.0)
                if line is None:
                    break
                if line.startswith(f"SCENARIO {first} ... passed in"):
                    human_finish_seen = True
                    self.assertIsNone(
                        proc.poll(),
                        "the readable scenario finish arrived only after the "
                        "run ended",
                    )
                event = test_wrapper.parse_event(line)
                if (
                    event is not None
                    and event["type"] == "test_finish"
                    and event["test"] == first
                ):
                    finish_seen = True
                    self.assertIsNone(
                        proc.poll(),
                        "the structured scenario finish arrived only after the "
                        "run ended",
                    )
            self.assertTrue(
                human_finish_seen, "no readable scenario finish while running"
            )
            self.assertTrue(
                finish_seen, "no structured scenario finish while running"
            )
            while reader.next_line(timeout=5.0) is not None:
                pass
            self.assertEqual(proc.wait(timeout=10), 1)
            self._close(proc)
            events = _events(reader.lines)
            finishes = {
                event["test"]: event
                for event in events
                if event["type"] == "test_finish"
            }
            self.assertEqual(finishes[first]["status"], "passed")
            second = "probe_e2e.py::second"
            self.assertEqual(finishes[second]["status"], "failed")
            self.assertGreaterEqual(finishes[second]["duration"], 0.5)
            self.assertEqual(events[-1]["status"], "failed")
            self.assertEqual(events[-1]["passed"], 1)
            self.assertEqual(events[-1]["failed"], 1)
            combined = "\n".join(reader.lines)
            self.assertIn(f"SCENARIO {first} ... started", combined)
            self.assertIn(f"SCENARIO {first} ... passed in", combined)
            self.assertIn(f"SCENARIO {second} ... started", combined)
            self.assertIn(f"SCENARIO {second} ... failed in", combined)

    def test_nested_wrapper_events_in_scenario_output_are_not_translated(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            probe = self._probe(
                root,
                "import sys\n"
                f"sys.path.insert(0, {str(E2E_ROOT)!r})\n"
                "import scenario_progress\n"
                "scenario_progress.start('probe_e2e.py::only')\n"
                "print('FORGEL_TEST_EVENT {\"type\": \"test_finish\", "
                "\"test\": \"inner\", \"status\": \"failed\", "
                "\"duration\": 0.1}', flush=True)\n"
                "print('FORGEL_TEST_EVENT {\"type\": \"summary\", "
                "\"status\": \"failed\", \"passed\": 0, \"failed\": 1, "
                "\"skipped\": 0, \"terminated\": 0}', flush=True)\n"
                "scenario_progress.finish('probe_e2e.py::only', True)\n",
            )
            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "forgel.test_wrapper",
                    "--adapter",
                    "forgel-e2e",
                    "--",
                    sys.executable,
                    str(probe),
                ],
                cwd=root,
                env=_env(),
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            events = _events(result.stdout.splitlines())
            self.assertEqual(
                [event["type"] for event in events],
                ["test_start", "test_finish", "summary"],
            )
            self.assertEqual(events[0]["test"], "probe_e2e.py::only")
            self.assertEqual(events[1]["test"], "probe_e2e.py::only")
            self.assertEqual(events[1]["status"], "passed")
            self.assertEqual(events[-1]["status"], "passed")
            self.assertEqual(events[-1]["passed"], 1)
            self.assertEqual(events[-1]["failed"], 0)
            self.assertIn("FORGEL_TEST_EVENT", result.stderr)

    def test_no_new_events_appear_while_a_scenario_produces_none(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            probe = self._probe(
                root,
                "import sys, time\n"
                f"sys.path.insert(0, {str(E2E_ROOT)!r})\n"
                "import scenario_progress\n"
                "scenario_progress.start('probe_e2e.py::stalled')\n"
                "time.sleep(1.5)\n"
                "scenario_progress.finish('probe_e2e.py::stalled', True)\n",
            )
            proc = _start_wrapper(
                root, [sys.executable, str(probe)], "forgel-e2e"
            )
            reader = _LiveReader(proc)
            while True:
                line = reader.next_line(timeout=5.0)
                self.assertIsNotNone(line)
                event = test_wrapper.parse_event(line)
                if event is not None and event["type"] == "test_start":
                    break
            while True:
                line = reader.next_line(timeout=0.4)
                if line is None:
                    break
                event = test_wrapper.parse_event(line)
                self.assertNotEqual(
                    (event or {}).get("type"),
                    "test_finish",
                    "a finish event appeared while the scenario was silent",
                )
            self.assertIsNone(proc.poll())
            while reader.next_line(timeout=5.0) is not None:
                pass
            self.assertEqual(proc.wait(timeout=10), 0)
            self._close(proc)
            events = _events(reader.lines)
            self.assertEqual(events[-1]["status"], "passed")

    def test_the_translation_starts_no_test_on_its_own(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "forgel.test_wrapper",
                    "--adapter",
                    "forgel-e2e",
                    "--",
                    sys.executable,
                    "-c",
                    "print('quiet command')",
                ],
                cwd=root,
                env=_env(),
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            events = _events(result.stdout.splitlines())
            self.assertFalse(
                [e for e in events if e["type"] in {"test_start", "test_finish"}]
            )
            self.assertEqual(events[-1]["status"], "no_tests")
            self.assertEqual(result.returncode, test_wrapper.EXIT_NO_TESTS)
            self.assertIn("quiet command", result.stderr)

    def test_a_project_e2e_command_is_detected_for_its_own_translation(
        self,
    ) -> None:
        argv, _env_out = test_wrapper.wrap_local(
            [sys.executable, "tests/e2e/run_control_e2e.py"], _env()
        )
        self.assertIn("--adapter", argv)
        self.assertIn(test_wrapper.ADAPTER_FORGEL_E2E, argv)

    def test_e2e_progress_reaches_the_liveness_judgement_before_the_end(
        self,
    ) -> None:
        from forgel import watchdog

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            script = root / "tests" / "e2e" / "run_control_e2e.py"
            script.parent.mkdir(parents=True)
            script.write_text(
                "import sys, time\n"
                f"sys.path.insert(0, {str(E2E_ROOT)!r})\n"
                "import scenario_progress\n"
                "scenario_progress.start('first')\n"
                "time.sleep(0.2)\n"
                "scenario_progress.finish('first', True)\n"
                "scenario_progress.start('second')\n"
                "time.sleep(1.5)\n"
                "scenario_progress.finish('second', True)\n",
                encoding="utf-8",
            )
            argv, env = test_wrapper.wrap_local(
                [sys.executable, "tests/e2e/run_control_e2e.py"], _env()
            )
            self.assertIn(test_wrapper.ADAPTER_FORGEL_E2E, argv)
            seen: list[dict] = []

            def diagnoser(context, evidence):  # type: ignore[no-untyped-def]
                seen.append(dict(evidence))
                return watchdog.Verdict(hung=False, reason="alive")

            with mock.patch.dict(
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
                        detail="wrapped e2e progress run",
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
            self.assertTrue(live, "no live e2e progress reached the judge")
            self.assertTrue(
                any(
                    item.get("status") == "running"
                    and item.get("finished", 0) >= 1
                    for item in live
                ),
                "the judge never saw a finished scenario while the run went on",
            )

    def test_a_declared_driver_reports_a_scenario_live_through_the_wrapper(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            code = (
                "import sys, tempfile, time\n"
                f"sys.path.insert(0, {str(E2E_ROOT)!r})\n"
                "import run_control_e2e as driver\n"
                f"base = {str(root)!r}\n"
                "real_mkdtemp = tempfile.mkdtemp\n"
                "driver.tempfile.mkdtemp = lambda **kw: real_mkdtemp(\n"
                "    dir=base, prefix='control-'\n"
                ")\n"
                "driver.SCENARIO_RUNNERS = {\n"
                "    'acceptance_e2e': lambda _root: (\n"
                "        time.sleep(0.8),\n"
                "        [('the scenario holds', True, '')],\n"
                "    )[1]\n"
                "}\n"
                "raise SystemExit(driver.main())\n"
            )
            proc = subprocess.Popen(
                [
                    sys.executable,
                    "-m",
                    "forgel.test_wrapper",
                    "--adapter",
                    "forgel-e2e",
                    "--",
                    sys.executable,
                    "-c",
                    code,
                ],
                cwd=root,
                env=_env({"FORGEL_E2E_SCENARIOS": "acceptance_e2e"}),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
            )
            reader = _LiveReader(proc)
            test = "run_control_e2e.py::acceptance_e2e"
            start_seen = False
            finish_seen = False
            deadline = time.monotonic() + 10
            while time.monotonic() < deadline and not start_seen:
                line = reader.next_line(timeout=2.0)
                if line is None:
                    break
                event = test_wrapper.parse_event(line)
                if event is None:
                    continue
                if event["type"] == "test_start" and event["test"] == test:
                    start_seen = True
                    self.assertIsNone(
                        proc.poll(),
                        "the scenario start arrived only after the run ended",
                    )
                if event["type"] == "test_finish" and event["test"] == test:
                    finish_seen = True
            self.assertTrue(
                start_seen, "no live start for the declared scenario"
            )
            self.assertFalse(
                finish_seen, "the finish arrived before the scenario ran"
            )
            while reader.next_line(timeout=5.0) is not None:
                pass
            self.assertEqual(proc.wait(timeout=10), 0)
            self._close(proc)
            events = _events(reader.lines)
            finishes = [
                event
                for event in events
                if event["type"] == "test_finish"
                and event["test"] == test
            ]
            self.assertEqual(len(finishes), 1)
            self.assertEqual(finishes[0]["status"], "passed")
            self.assertGreaterEqual(finishes[0]["duration"], 0.5)
            self.assertEqual(events[-1]["type"], "summary")
            self.assertEqual(events[-1]["status"], "passed")
            self.assertLess(
                next(
                    index
                    for index, event in enumerate(events)
                    if event["type"] == "test_start"
                ),
                next(
                    index
                    for index, event in enumerate(events)
                    if event["type"] == "test_finish"
                ),
            )

    def test_a_declared_driver_failure_is_reported_through_the_wrapper(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            code = (
                "import sys, tempfile\n"
                f"sys.path.insert(0, {str(E2E_ROOT)!r})\n"
                "import run_control_e2e as driver\n"
                f"base = {str(root)!r}\n"
                "real_mkdtemp = tempfile.mkdtemp\n"
                "driver.tempfile.mkdtemp = lambda **kw: real_mkdtemp(\n"
                "    dir=base, prefix='control-'\n"
                ")\n"
                "driver.SCENARIO_RUNNERS = {\n"
                "    'acceptance_e2e': lambda _root: [\n"
                "        ('the scenario fails', False, 'red')\n"
                "    ]\n"
                "}\n"
                "raise SystemExit(driver.main())\n"
            )
            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "forgel.test_wrapper",
                    "--adapter",
                    "forgel-e2e",
                    "--",
                    sys.executable,
                    "-c",
                    code,
                ],
                cwd=root,
                env=_env({"FORGEL_E2E_SCENARIOS": "acceptance_e2e"}),
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            self.assertEqual(result.returncode, 1)
            events = _events(result.stdout.splitlines())
            test = "run_control_e2e.py::acceptance_e2e"
            finish = next(
                event
                for event in events
                if event["type"] == "test_finish" and event["test"] == test
            )
            self.assertEqual(finish["status"], "failed")
            self.assertGreaterEqual(finish["duration"], 0.0)
            summary = events[-1]
            self.assertEqual(summary["type"], "summary")
            self.assertEqual(summary["status"], "failed")
            self.assertEqual(summary["passed"], 0)
            self.assertEqual(summary["failed"], 1)

    def test_the_control_driver_reports_each_selected_scenario(self) -> None:
        import run_control_e2e as driver

        out, err = io.StringIO(), io.StringIO()
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(
                driver,
                "SCENARIO_RUNNERS",
                {
                    "control_extraction": lambda _root: [
                        ("the control extraction holds", True, "")
                    ],
                    "acceptance_e2e": lambda _root: [
                        ("the acceptance scenario holds", False, "red")
                    ],
                },
            ), mock.patch.dict(
                os.environ,
                {"FORGEL_E2E_SCENARIOS": "control_extraction,acceptance_e2e"},
            ), mock.patch(
                "tempfile.mkdtemp", return_value=tmp
            ), contextlib.redirect_stdout(
                out
            ), contextlib.redirect_stderr(
                err
            ):
                code = driver.main()
        self.assertEqual(code, 1)
        self.assertIn(
            "FORGEL_SCENARIO_START run_control_e2e.py::control_extraction",
            out.getvalue(),
        )
        self.assertIn(
            "FORGEL_SCENARIO_FINISH run_control_e2e.py::control_extraction "
            "passed",
            out.getvalue(),
        )
        self.assertIn(
            "FORGEL_SCENARIO_FINISH run_control_e2e.py::acceptance_e2e failed",
            out.getvalue(),
        )
        self.assertIn(
            "SCENARIO run_control_e2e.py::control_extraction ... started",
            err.getvalue(),
        )
        self.assertIn(
            "SCENARIO run_control_e2e.py::acceptance_e2e ... failed in",
            err.getvalue(),
        )
        self.assertLess(
            out.getvalue().index("FORGEL_SCENARIO_START"),
            out.getvalue().index("FORGEL_SCENARIO_FINISH"),
        )

    def test_the_release_session_driver_reports_its_scenarios_and_replay(
        self,
    ) -> None:
        import run_release_session_e2e as driver

        result = {
            "checks": [("the selection scenario holds", True, "")],
            "signature": {"selection": "none"},
            "reset_seconds": 0.0,
            "elapsed": 0.1,
        }
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(
            driver, "_run_scenario", return_value=result
        ), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            checks, failure, _transcript = driver._run_scenarios(
                ["selection_none"]
            )
        self.assertEqual(failure, "")
        self.assertTrue(all(ok for _n, ok, _d in checks))
        text = out.getvalue()
        self.assertEqual(
            text.count(
                "FORGEL_SCENARIO_START "
                "run_release_session_e2e.py::selection_none"
            ),
            2,
        )
        self.assertEqual(
            text.count(
                "FORGEL_SCENARIO_FINISH "
                "run_release_session_e2e.py::selection_none passed"
            ),
            2,
        )
        self.assertIn(
            "SCENARIO run_release_session_e2e.py::selection_none ... passed in",
            err.getvalue(),
        )


class DaemonSurfaceDeterminismTest(unittest.TestCase):
    def _run(self, tmp: str) -> Any:
        import run_release_session_e2e as driver

        root = Path(tmp) / "code"
        (root / "forgel_code").mkdir(parents=True)
        (root / "install.sh").write_text("", encoding="utf-8")
        with mock.patch.dict(os.environ, {"FORGEL_REPO_CODE": str(root)}):
            run = driver.DaemonCommandSurfaceRun("regression")
        self.addCleanup(run.close)
        return run

    def test_the_scenario_installs_runtime_dependencies_without_network(
        self,
    ) -> None:
        import run_release_session_e2e as driver

        with tempfile.TemporaryDirectory() as tmp:
            run = self._run(tmp)
            environment = run.environment(with_installed=False)
            self.assertEqual(environment["PIP_NO_INDEX"], "1")
            self.assertEqual(environment["PIP_CONFIG_FILE"], os.devnull)
            links = Path(environment["PIP_FIND_LINKS"])
            self.assertTrue(links.is_dir())
            names = sorted(path.name for path in links.glob("*.whl"))
            self.assertTrue(
                any(name.startswith("cryptography-") for name in names),
                names,
            )
            self.assertTrue(
                any(name.startswith("tiktoken-") for name in names), names
            )
            self.assertTrue(callable(driver.tail))

    def test_an_installer_failure_reports_its_real_diagnostic(self) -> None:
        import run_release_session_e2e as driver

        with tempfile.TemporaryDirectory() as tmp:
            run = self._run(tmp)
            failed = subprocess.CompletedProcess(
                args=["install.sh"],
                returncode=1,
                stdout="installer-out",
                stderr="installer-cause-marker",
            )
            with mock.patch.object(
                driver.subprocess, "run", return_value=failed
            ):
                with self.assertRaises(AssertionError) as caught:
                    run.install_engine()
            self.assertIn("installer-cause-marker", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
