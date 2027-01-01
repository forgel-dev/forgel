"""The real-terminal gate's declaration, isolation and failure behaviour.

These checks keep the gate's declared scenario set in step with the scenarios
it can execute, keep a scenario selection ordered and strict, keep the fixture
reset cheap and complete, and keep a missing terminal capability a named
failure instead of a skipped pass.
"""

from __future__ import annotations

import io
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "e2e"))

import run_client_terminal_e2e as client_terminal_driver  # noqa: E402
import terminal_driver  # noqa: E402
from forgel.environment import load_environment  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from forgel.tasks import list_tasks  # noqa: E402
from run_client_terminal_e2e import (  # noqa: E402
    ACTION_ANSWER,
    ACTION_TEXT,
    DISPLAY_SPAN,
    ENTER_ANSWER,
    ENTER_MESSAGE,
    EXIT_PHRASE,
    EXIT_PHRASE_ANSWER,
    SCENARIOS,
    display_number,
    TASK_ID_ANSWER,
    TASK_ID_TEXT,
    GateError,
    Steps,
    empty_task_list_stated,
    leftover_processes,
    local_task_refusal,
    prepare,
    question_list_progress,
    restore_projects,
    scenario_selection,
    snapshot_projects,
    wait_no_leftovers,
)


class ScenarioDeclarationTest(unittest.TestCase):
    """The declared real-terminal set matches the scenarios the gate runs."""

    def _declared(self) -> tuple[str, ...]:
        environment = load_environment(ProjectLayout.detect(ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        declared: list[str] = []
        for command in environment.commands("e2e"):
            if "run_client_terminal_e2e.py" in str(command):
                declared.extend(environment.scenarios(str(command)))
        return tuple(declared)

    def test_the_declaration_matches_the_gate_scenarios_in_order(self) -> None:
        self.assertEqual(self._declared(), SCENARIOS)

    def test_every_declared_scenario_is_an_executable_step(self) -> None:
        for name in SCENARIOS:
            with self.subTest(scenario=name):
                self.assertTrue(callable(getattr(Steps, name, None)))

    def test_the_release_scenarios_are_declared_and_no_unstable_one_is(self) -> None:
        declared = set(self._declared())
        self.assertTrue(
            {"enter_send", "empty_task_list", "free_text", "session_exit"}
            <= declared
        )
        self.assertNotIn("no_project", declared)
        self.assertNotIn("project_unfiltered", declared)

    def test_an_unknown_scenario_is_refused(self) -> None:
        with self.assertRaises(GateError) as caught:
            scenario_selection("enter_send,no_project")
        self.assertIn("no_project", str(caught.exception))


class ScenarioSelectionTest(unittest.TestCase):
    """A selection keeps its order and an empty one is the whole set."""

    def test_an_empty_selection_is_the_whole_declared_set(self) -> None:
        self.assertEqual(scenario_selection(""), list(SCENARIOS))

    def test_a_selection_sets_the_order_it_runs_in(self) -> None:
        self.assertEqual(
            scenario_selection("free_text,enter_send,free_text"),
            ["free_text", "enter_send"],
        )


class StateResetTest(unittest.TestCase):
    """The project snapshot restores every change a scenario made."""

    def test_the_snapshot_restores_changes_additions_and_removals(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            projects = root / "projects"
            projects.mkdir()
            (projects / "kept.txt").write_text("one", encoding="utf-8")
            (projects / "folder").mkdir()
            (projects / "folder" / "nested.txt").write_text(
                "two", encoding="utf-8"
            )
            snapshot = root / "snapshot"
            snapshot_projects(projects, snapshot)
            (projects / "kept.txt").write_text("changed", encoding="utf-8")
            (projects / "added.txt").write_text("new", encoding="utf-8")
            shutil.rmtree(projects / "folder")
            restore_projects(snapshot, projects)
            self.assertEqual(
                (projects / "kept.txt").read_text(encoding="utf-8"), "one"
            )
            self.assertEqual(
                (projects / "folder" / "nested.txt").read_text(
                    encoding="utf-8"
                ),
                "two",
            )
            self.assertFalse((projects / "added.txt").exists())


class FixtureTest(unittest.TestCase):
    """The prepared fixture holds a project whose task list is empty."""

    def test_the_empty_project_holds_no_task_and_has_a_repository(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fixture = prepare(Path(tmp))
            try:
                self.assertEqual(list_tasks(fixture.empty_layout), [])
                self.assertTrue(
                    (fixture.empty_repo / "README.md").is_file()
                )
                self.assertNotIn(
                    fixture.empty,
                    (fixture.selected, fixture.other),
                )
            finally:
                fixture.ledger.close()


class FreeTextReadingTest(unittest.TestCase):
    """A local answer about a task without an action is recognised."""

    def test_a_task_without_an_action_answer_is_read_as_a_refusal(self) -> None:
        self.assertTrue(
            local_task_refusal(
                "This request names a task but does not name an action."
            )
        )
        self.assertTrue(
            local_task_refusal("The message names a task without an action.")
        )

    def test_an_ordinary_answer_is_not_read_as_a_refusal(self) -> None:
        self.assertFalse(
            local_task_refusal(
                "The fixture is a single repository with two files."
            )
        )
        self.assertFalse(local_task_refusal(TASK_ID_ANSWER))
        self.assertFalse(local_task_refusal(ACTION_ANSWER))


class EmptyTaskListReadingTest(unittest.TestCase):
    """An empty task list screen states that there is nothing to show."""

    def test_the_client_s_empty_task_list_panel_is_read(self) -> None:
        screen = "\n".join(
            [
                "state: ready for the next message",
                "no task in progress, nothing completed and nothing queued",
                "\u2500\u2500 tasks \u2500\u2500\u2500\u2500\u2500\u2500",
                "there is no current release",
                "\u250c\u2500\u2500\u2510",
                "\u2502 forgel> \u2502",
                "\u2514\u2500\u2500\u2518",
            ]
        )
        self.assertTrue(empty_task_list_stated(screen))

    def test_the_engine_s_no_tasks_statement_is_read(self) -> None:
        screen = (
            "No tasks. A product request sent as a plain message is planned "
            "and queues its tasks.\nforgel> "
        )
        self.assertTrue(
            empty_task_list_stated(screen, "No tasks. A product request sent.")
        )

    def test_a_screen_with_tasks_is_not_read_as_empty(self) -> None:
        self.assertFalse(
            empty_task_list_stated(
                "tasks\n20260102_amy the amethyst task done\nforgel> "
            )
        )


class BridgeStateTest(unittest.TestCase):
    """Each scenario starts with the bridge state the run declares."""

    def test_the_new_messages_are_answered_deterministically(self) -> None:
        for text, answer in (
            (ENTER_MESSAGE, ENTER_ANSWER),
            (TASK_ID_TEXT, TASK_ID_ANSWER),
            (ACTION_TEXT, ACTION_ANSWER),
            (EXIT_PHRASE, EXIT_PHRASE_ANSWER),
        ):
            with self.subTest(message=text):
                self.assertEqual(
                    terminal_driver.REPLIES[text],
                    {"kind": "answer", "reply": answer},
                )

    def test_reset_forgets_requests_and_restores_the_answers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bridge = terminal_driver.Bridge(Path(tmp))
            bridge.prompts.append("an earlier request")
            bridge.requests = 5
            bridge._taken["an earlier message"] = 2
            bridge.delays["an earlier message"] = 4.0
            bridge.contains["marker"] = {"kind": "answer", "reply": ""}
            bridge.answers = {}
            bridge.reset()
            self.assertEqual(bridge.prompts, [])
            self.assertEqual(bridge.requests, 0)
            self.assertEqual(bridge._taken, {})
            self.assertEqual(bridge.delays, {})
            self.assertEqual(bridge.contains, {})
            self.assertEqual(
                bridge.answers[ENTER_MESSAGE]["reply"], ENTER_ANSWER
            )

    def test_reset_clears_progressive_holds_and_reply_times(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bridge = terminal_driver.Bridge(Path(tmp))
            bridge.set_progressive(
                "a streamed message",
                terminal_driver.ProgressiveAnswer(
                    reply={"kind": "answer", "reply": "streamed"}
                ),
            )
            bridge.advance_stream("a streamed message")
            bridge.finish_stream("a streamed message")
            bridge.holds.add("a held message")
            bridge.allow_reply("a held message")
            bridge.reply_times["a streamed message"] = [1.0]
            bridge.reset()
            self.assertEqual(bridge.progressive, {})
            self.assertEqual(bridge.stream_written("a streamed message"), 0)
            self.assertEqual(bridge.holds, set())
            self.assertEqual(bridge.reply_times, {})


class QuestionListProgressTest(unittest.TestCase):
    """The pending-question list states its position and remaining count."""

    def test_the_live_list_states_the_position_and_how_many_remain(self) -> None:
        self.assertTrue(
            question_list_progress(
                "  1 of 3 \u00b7 2 still waiting\n"
                "\u276f Which order should the first list answer be?\n"
            )
        )

    def test_a_total_alone_is_not_the_position_and_remaining(self) -> None:
        self.assertFalse(question_list_progress("3 questions pending"))
        self.assertFalse(question_list_progress("1 of 3"))

    def test_a_remaining_count_without_the_position_is_not_enough(self) -> None:
        self.assertFalse(question_list_progress("2 still waiting"))


class TerminalWaitBoundTest(unittest.TestCase):
    """A wait returns within its stated limit with what it last observed."""

    def test_a_wait_that_times_out_returns_the_last_screen_promptly(self) -> None:
        terminal = object.__new__(terminal_driver.Terminal)
        observed = ["first screen", "second screen"]
        calls = [0]

        def screen() -> str:
            calls[0] += 1
            return observed[min(calls[0] - 1, len(observed) - 1)]

        terminal.screen = screen  # type: ignore[method-assign]
        started = time.monotonic()
        screen = terminal.wait_for(
            lambda value: value == "never shown", timeout=0.2, interval=0.05
        )
        elapsed = time.monotonic() - started
        self.assertEqual(screen, "second screen")
        self.assertLess(elapsed, 2.0)
        self.assertGreaterEqual(calls[0], 2)

    def test_a_wait_returns_as_soon_as_the_screen_appears(self) -> None:
        terminal = object.__new__(terminal_driver.Terminal)
        terminal.screen = lambda: "ready forgel> "  # type: ignore[method-assign]
        self.assertEqual(
            terminal.wait_for(lambda value: "forgel> " in value, timeout=5.0),
            "ready forgel> ",
        )


class DeadDisplayTest(unittest.TestCase):
    """A dead display ends the check with a named failure."""

    def test_a_dead_display_names_the_failure_and_what_it_observed(self) -> None:
        class DeadProcess:
            stdout = None

            def __init__(self) -> None:
                self.stderr = io.StringIO("the display server exited")

            def poll(self) -> int:
                return 1

        terminal = object.__new__(terminal_driver.Terminal)
        terminal._closed = False
        terminal.xvfb = DeadProcess()
        terminal.terminal = DeadProcess()
        with self.assertRaises(terminal_driver.GateError) as caught:
            terminal._check_display()
        message = str(caught.exception)
        self.assertIn("display", message)
        self.assertIn("no longer running", message)
        self.assertIn("the display server exited", message)


class DisplayReadinessTest(unittest.TestCase):
    """The display probe is bounded and Xvfb's output never fills a pipe."""

    def _server(
        self, tmp: str, reply: bytes | None
    ) -> tuple[str, list[bytes]]:
        path = str(Path(tmp) / "xdisplay")
        server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        server.bind(path)
        server.listen(1)
        self.addCleanup(server.close)
        stop = threading.Event()
        handled: list[bytes] = []

        def serve() -> None:
            try:
                connection, _ = server.accept()
            except OSError:
                return
            try:
                connection.settimeout(2.0)
                try:
                    request = b""
                    while len(request) < 12:
                        piece = connection.recv(12 - len(request))
                        if not piece:
                            break
                        request += piece
                    handled.append(request)
                except OSError:
                    pass
                if reply is None:
                    stop.wait(2.0)
                else:
                    connection.sendall(reply)
            except OSError:
                pass
            finally:
                connection.close()

        thread = threading.Thread(target=serve, daemon=True)
        thread.start()
        self.addCleanup(thread.join, 3.0)
        self.addCleanup(stop.set)
        return path, handled

    def test_a_display_that_never_answers_ends_the_probe_within_budget(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path, handled = self._server(tmp, reply=None)
            with patch.object(
                terminal_driver,
                "_display_endpoints",
                return_value=[(socket.AF_UNIX, path)],
            ):
                started = time.monotonic()
                answered = terminal_driver._x11_answers(":4242", timeout=0.4)
                elapsed = time.monotonic() - started
        self.assertFalse(answered)
        self.assertLess(elapsed, 1.5)
        self.assertTrue(handled)
        self.assertEqual(len(handled[0]), 12)
        self.assertIn(handled[0][:1], (b"l", b"B"))

    def test_a_display_answering_the_handshake_is_ready(self) -> None:
        header = b"\x01\x00\x0b\x00\x00\x00\x00\x00"
        with tempfile.TemporaryDirectory() as tmp:
            path, handled = self._server(tmp, reply=header)
            with patch.object(
                terminal_driver,
                "_display_endpoints",
                return_value=[(socket.AF_UNIX, path)],
            ):
                started = time.monotonic()
                answered = terminal_driver._x11_answers(":4242", timeout=2.0)
                elapsed = time.monotonic() - started
        self.assertTrue(answered)
        self.assertLess(elapsed, 2.0)
        self.assertTrue(handled)

    def test_a_local_display_names_its_unix_socket(self) -> None:
        endpoints = terminal_driver._display_endpoints(":11600")
        self.assertEqual(
            endpoints[0], (socket.AF_UNIX, "/tmp/.X11-unix/X11600")
        )

    def test_a_run_display_stays_out_of_the_ephemeral_port_range(self) -> None:
        for _ in range(50):
            number = int(display_number().lstrip(":"))
            self.assertGreaterEqual(number, 1000)
            self.assertLess(6000 + number + DISPLAY_SPAN, 32768)

    def test_a_display_wait_returns_within_its_limit(self) -> None:
        class RunningProcess:
            def poll(self) -> None:
                return None

        terminal = object.__new__(terminal_driver.Terminal)
        terminal.display_name = ":4242"
        terminal.xvfb = RunningProcess()
        with patch.object(
            terminal_driver, "_x11_answers", return_value=False
        ):
            started = time.monotonic()
            ready = terminal._wait_for_display(timeout=0.3)
            elapsed = time.monotonic() - started
        self.assertFalse(ready)
        self.assertLess(elapsed, 2.0)

    def test_a_display_that_does_not_start_names_it_and_what_xvfb_said(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "xvfb.log"
            log.write_text("Xvfb: display :4242 is busy", encoding="utf-8")

            class ReportedProcess:
                output_log = log
                stdin = stdout = stderr = None

                def poll(self) -> None:
                    return None

            with patch.object(
                terminal_driver,
                "x_libraries",
                return_value=(object(), object()),
            ), patch.object(
                terminal_driver.shutil, "which", return_value="/usr/bin/true"
            ), patch.object(
                terminal_driver,
                "_start_logged",
                return_value=ReportedProcess(),
            ), patch.object(
                terminal_driver.Terminal,
                "_wait_for_display",
                return_value=False,
            ), patch.object(
                terminal_driver.Terminal, "close", return_value=None
            ):
                with self.assertRaises(GateError) as caught:
                    terminal_driver.Terminal(["true"], Path(tmp), {}, ":4242")
        message = str(caught.exception)
        self.assertIn(":4242", message)
        self.assertIn("is busy", message)

    def test_a_display_that_never_answers_is_stopped_and_cleaned(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            started = terminal_driver._start_logged(
                [
                    sys.executable,
                    "-c",
                    "import sys, time; "
                    "sys.stderr.write('Xvfb: display is busy'); "
                    "sys.stderr.flush(); time.sleep(30)",
                ],
                text=True,
                start_new_session=True,
            )
            log_path = Path(started.output_log)  # type: ignore[attr-defined]

            def cleanup() -> None:
                if started.poll() is None:
                    terminal_driver.terminate_process_tree(
                        started.pid, grace=1.0
                    )
                    started.wait(timeout=5)
                terminal_driver._remove_output_log(started)

            self.addCleanup(cleanup)
            deadline = time.monotonic() + 5.0
            while time.monotonic() < deadline:
                if "busy" in log_path.read_text(
                    encoding="utf-8", errors="replace"
                ):
                    break
                time.sleep(0.05)
            with patch.object(
                terminal_driver,
                "x_libraries",
                return_value=(object(), object()),
            ), patch.object(
                terminal_driver.shutil, "which", return_value="/usr/bin/true"
            ), patch.object(
                terminal_driver,
                "_start_logged",
                return_value=started,
            ), patch.object(
                terminal_driver.Terminal,
                "_wait_for_display",
                return_value=False,
            ):
                with self.assertRaises(GateError) as caught:
                    terminal_driver.Terminal(["true"], Path(tmp), {}, ":4242")
            self.assertIsNotNone(started.poll())
            self.assertFalse(log_path.exists())
            message = str(caught.exception)
            self.assertIn(":4242", message)
            self.assertIn("is busy", message)

    def test_a_started_process_output_never_fills_a_pipe(self) -> None:
        process = terminal_driver._start_logged(
            [
                sys.executable,
                "-c",
                "import sys; sys.stderr.write('x' * 300000); sys.stderr.flush()",
            ],
            text=True,
            start_new_session=True,
        )
        self.addCleanup(terminal_driver._remove_output_log, process)
        self.addCleanup(process.wait, 10)
        self.assertEqual(process.wait(timeout=10), 0)
        self.assertIn("x" * 100, terminal_driver.Terminal._errors(process))


class ProcessCleanupTest(unittest.TestCase):
    """The terminal's processes and children are ended within a limit."""

    def test_a_terminated_session_ends_the_leader_and_its_children(self) -> None:
        process = subprocess.Popen(
            ["sh", "-c", "sleep 30 & wait"],
            start_new_session=True,
        )
        self.addCleanup(process.wait)
        deadline = time.monotonic() + 5.0
        while time.monotonic() < deadline:
            if len(terminal_driver.session_processes(process.pid)) > 1:
                break
            time.sleep(0.05)
        self.assertGreater(
            len(terminal_driver.session_processes(process.pid)), 1
        )
        terminal_driver.terminate_process_tree(process.pid, grace=2.0)
        process.wait(timeout=5)
        self.assertEqual(
            terminal_driver.session_processes(process.pid), []
        )

    def test_a_leftover_process_is_found_and_cleared(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp) / "run-home"
            home.mkdir()
            process = subprocess.Popen(
                [
                    sys.executable,
                    "-c",
                    "import time; time.sleep(30)",
                    str(home),
                ]
            )
            try:
                found = leftover_processes(home, [])
                self.assertTrue(
                    any(str(process.pid) in item for item in found), found
                )
            finally:
                process.terminate()
                process.wait(timeout=10)
            self.assertEqual(wait_no_leftovers(home, [], timeout=2.0), [])


class MissingCapabilityTest(unittest.TestCase):
    """A missing terminal capability fails the run and names what is absent."""

    def test_a_missing_terminal_program_is_named(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(
                terminal_driver,
                "x_libraries",
                return_value=(object(), object()),
            ), patch.object(terminal_driver.shutil, "which", return_value=None):
                with self.assertRaises(GateError) as caught:
                    terminal_driver.Terminal(["true"], Path(tmp), {}, ":99")
        self.assertIn("Xvfb", str(caught.exception))
        self.assertIn("no real terminal can be driven", str(caught.exception))

    def test_a_missing_x11_library_is_named(self) -> None:
        with patch.object(
            terminal_driver, "_x_library_directories", return_value=[]
        ):
            with self.assertRaises(GateError) as caught:
                terminal_driver.x_libraries()
        self.assertIn("X11", str(caught.exception))


class NoDurationBudgetTest(unittest.TestCase):
    """The real-terminal gate defines no duration budget or reset-share limit."""

    def test_the_driver_has_no_duration_budget_or_reset_share_limit(self) -> None:
        self.assertFalse(
            hasattr(client_terminal_driver, "GATE_BUDGET_SECONDS")
        )
        self.assertFalse(hasattr(client_terminal_driver, "RESET_SHARE_LIMIT"))


if __name__ == "__main__":
    unittest.main()
