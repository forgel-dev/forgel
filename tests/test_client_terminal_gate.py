"""The real-terminal gate's declaration, isolation and failure behaviour.

These checks keep the gate's declared scenario set in step with the scenarios
it can execute, keep a scenario selection ordered and strict, keep the fixture
reset cheap and complete, and keep a missing terminal capability a named
failure instead of a skipped pass.
"""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "e2e"))

import terminal_driver  # noqa: E402
from forgel.environment import load_environment  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from forgel.tasks import list_tasks  # noqa: E402
from run_client_terminal_e2e import (  # noqa: E402
    ACTION_ANSWER,
    ACTION_TEXT,
    ENTER_ANSWER,
    ENTER_MESSAGE,
    EXIT_PHRASE,
    EXIT_PHRASE_ANSWER,
    SCENARIOS,
    TASK_ID_ANSWER,
    TASK_ID_TEXT,
    GateError,
    Steps,
    empty_task_list_stated,
    local_task_refusal,
    prepare,
    restore_projects,
    scenario_selection,
    snapshot_projects,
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


if __name__ == "__main__":
    unittest.main()
