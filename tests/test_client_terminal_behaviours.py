"""What the client terminal gate reads the four behaviours with.

The gate judges the active project, its source, the release stage and the caret
of a wrapped message on what the terminal draws. These checks keep those
judgements honest: each reads the rows a real screen carries and refuses the
rows that mean something else, so a step cannot pass on a screen that does not
state the behaviour.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests" / "e2e"))

from run_client_terminal_e2e import (  # noqa: E402
    composed_text,
    project_origin,
    release_stage,
    says_no_project,
    window_lines,
)


class ProjectOriginTest(unittest.TestCase):
    """A project row states where the active project came from."""

    def test_a_folder_derived_project_is_recognised(self) -> None:
        self.assertEqual(
            project_origin("project: terminal-e2e-1a2b (from the startup folder)"),
            "folder",
        )

    def test_an_inherited_project_is_recognised(self) -> None:
        self.assertEqual(
            project_origin(
                "project: terminal-e2e-1a2b (inherited from the engine)"
            ),
            "engine",
        )

    def test_the_owner_s_own_selection_is_recognised(self) -> None:
        self.assertEqual(
            project_origin("project: terminal-e2e-1a2b (your selection)"),
            "selection",
        )

    def test_a_row_that_states_no_source_states_none(self) -> None:
        self.assertEqual(project_origin("project: terminal-e2e-1a2b"), "")
        self.assertEqual(project_origin("│ forgel> │"), "")

    def test_an_inherited_row_is_not_read_as_a_folder_row(self) -> None:
        self.assertEqual(
            project_origin(
                "project: terminal-e2e-1a2b (inherited from the engine; the "
                "startup folder could not be read)"
            ),
            "engine",
        )

    def test_a_statement_of_no_project_is_not_an_origin(self) -> None:
        self.assertEqual(
            project_origin(
                "project: none (neither the startup folder nor the engine "
                "names a project)"
            ),
            "",
        )
        self.assertTrue(
            says_no_project(
                "project: none (neither the startup folder nor the engine "
                "names a project)"
            )
        )


class ReleaseStageTest(unittest.TestCase):
    """A release row names the stage the release record holds."""

    def test_a_plain_stage_is_read(self) -> None:
        self.assertEqual(release_stage("release: finalizing"), "finalizing")

    def test_a_version_before_the_stage_is_left_out(self) -> None:
        self.assertEqual(release_stage("release: 0.9.0 running"), "running")
        self.assertEqual(
            release_stage("release: 0.7.0-alpha.1 finalizing"), "finalizing"
        )

    def test_a_row_without_a_release_names_no_stage(self) -> None:
        self.assertEqual(release_stage("state: ready for the next message"), "")
        self.assertEqual(release_stage("in progress: tern"), "")

    def test_an_unknown_release_states_no_stage_of_the_record(self) -> None:
        self.assertEqual(release_stage("release: unknown"), "unknown")


class ComposedTextTest(unittest.TestCase):
    """The caret of a wrapped message is read from the input window it draws."""

    def test_the_wrapped_rows_are_the_message_the_owner_typed(self) -> None:
        rows = [
            "│ forgel> Summarize the fixture for the owner in one long │",
            "│         sentence that wraps over several rows and its  │",
            "│         later part needs the arrow keys.               │",
        ]
        self.assertEqual(
            composed_text(rows),
            "Summarizethefixturefortheownerinonelongsentence"
            "thatwrapsoverseveralrowsanditslaterpartneedsthearrowkeys.",
        )

    def test_a_typing_marker_lands_where_the_caret_was(self) -> None:
        rows = [
            "│ forgel> 7Summarize the fixture for the owner in one long │",
            "│         sentence that wraps over several rows and its 7 │",
        ]
        text = composed_text(rows)
        self.assertTrue(text.startswith("7"))
        self.assertTrue(text.endswith("7"))
        self.assertEqual(text.count("7"), 2)

    def test_the_border_and_the_prompt_are_not_part_of_the_message(self) -> None:
        self.assertEqual(composed_text(["│ forgel> hello there │"]), "hellothere")
        self.assertEqual(composed_text(["│                      │"]), "")


class WindowLinesTest(unittest.TestCase):
    """A message of several lines is read back exactly as the window holds it."""

    def test_the_rows_hold_the_message_with_its_spaces(self) -> None:
        rows = [
            "│ forgel> Summarize the fixture                    │",
            "│         in two lines                             │",
            "│         for the owner.                           │",
        ]
        self.assertEqual(
            window_lines(rows),
            ["Summarize the fixture", "in two lines", "for the owner."],
        )

    def test_a_space_the_window_lost_is_visible(self) -> None:
        rows = [
            "│ forgel> Summarize thefixture                     │",
            "│         in two lines                             │",
        ]
        self.assertNotEqual(
            window_lines(rows), ["Summarize the fixture", "in two lines"]
        )

    def test_a_character_the_window_lost_is_visible(self) -> None:
        rows = ["│ forgel> Summarize the fixtur                     │"]
        self.assertNotEqual(window_lines(rows), ["Summarize the fixture"])

    def test_rows_that_carry_no_prompt_hold_no_message(self) -> None:
        self.assertEqual(window_lines(["│         in two lines │"]), [])
        self.assertEqual(window_lines([]), [])

    def test_the_padding_up_to_the_border_is_not_the_message(self) -> None:
        self.assertEqual(
            window_lines(["│ forgel> in two lines                             │"]),
            ["in two lines"],
        )


if __name__ == "__main__":
    unittest.main()
