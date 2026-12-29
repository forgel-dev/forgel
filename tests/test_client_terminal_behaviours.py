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
    Steps,
    clean_frame,
    composed_text,
    first_frame_drawn,
    live_state,
    project_origin,
    prompt_row_of,
    release_stage,
    says_no_project,
    suggestion_rows,
    window_lines,
)


class ProjectOriginTest(unittest.TestCase):
    """A project row states where the active project came from."""

    def test_a_folder_derived_project_is_recognised(self) -> None:
        self.assertEqual(
            project_origin("project: terminal-e2e-1a2b (from the startup folder)"),
            "folder",
        )

    def test_an_engine_source_is_still_read_so_the_gate_can_refuse_it(self) -> None:
        # The engine no longer decides the session's project, so the gate reads
        # this wording only to refuse a screen that still presents it.
        self.assertEqual(
            project_origin(
                "project: terminal-e2e-1a2b (inherited from the engine)"
            ),
            "engine",
        )

    def test_the_owner_s_own_selection_is_recognised(self) -> None:
        self.assertEqual(
            project_origin("project: terminal-e2e-1a2b (your own selection)"),
            "selection",
        )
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


class FrameCleanTest(unittest.TestCase):
    """A resized screen keeps the input frame in its place and the live block below it."""

    BLOCK = [
        "project: acme · release: R1 · stage: coding · tasks: 1 of 2 finished",
        "task: T1 the task · stage: coding",
    ]

    def test_an_intact_frame_with_the_two_line_block_below_passes(self) -> None:
        rows = [
            "project: acme",
            "state: ready for the next message",
            "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel>       \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
            *self.BLOCK,
        ]
        ok, why = clean_frame(rows, 3)
        self.assertTrue(ok, why)

    def test_a_frame_with_no_row_for_the_block_is_refused(self) -> None:
        rows = [
            "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel>       \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
        ]
        ok, why = clean_frame(rows, 1)
        self.assertFalse(ok)
        self.assertIn("block", why)

    def test_a_frame_missing_the_second_block_row_is_refused(self) -> None:
        rows = [
            "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel>       \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
            self.BLOCK[0],
        ]
        ok, why = clean_frame(rows, 1)
        self.assertFalse(ok)
        self.assertIn("block", why)

    def test_an_extra_row_below_the_block_is_refused(self) -> None:
        rows = [
            "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel>       \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
            *self.BLOCK,
            "a stray row below the block",
        ]
        ok, why = clean_frame(rows, 1)
        self.assertFalse(ok)
        self.assertIn("below the two-line block", why)

    def test_a_side_character_below_the_frame_is_stray(self) -> None:
        rows = [
            "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel>       \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
            "\u2502",
        ]
        ok, _why = clean_frame(rows, 1)
        self.assertFalse(ok)

    def test_a_leftover_rule_below_the_frame_is_stray(self) -> None:
        rows = [
            "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel>       \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
            "\u2500\u2500\u2500\u2500",
        ]
        ok, _why = clean_frame(rows, 1)
        self.assertFalse(ok)

    def test_a_labelled_state_rule_is_not_a_frame_fragment(self) -> None:
        rows = [
            "0.1 Engine 0.2 \u2500\u2500 state \u2500\u2500\u2500\u2500",
            "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel>       \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
            *self.BLOCK,
        ]
        ok, why = clean_frame(rows, 2)
        self.assertTrue(ok, why)

    def test_a_finished_code_block_is_not_a_frame_fragment(self) -> None:
        rows = [
            "\u2500\u2500 answer \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500",
            "The greeting module:",
            "\u250c python \u2500\u2500\u2500\u2500\u2500\u2500\u2510",
            "\u2502 def greet():  \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
            "project: acme",
            "state: ready for the next message",
            "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel>       \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
            *self.BLOCK,
        ]
        ok, why = clean_frame(rows, 8)
        self.assertTrue(ok, why)

    def test_a_missing_frame_fails(self) -> None:
        ok, _why = clean_frame(["forgel> ", ""], 0)
        self.assertFalse(ok)


class SuggestionRowsTest(unittest.TestCase):
    """The suggestion list is the part above the input frame, not the section."""

    def test_the_list_is_read_without_the_work_rows(self) -> None:
        rows = [
            "project: acme",
            "state: ready for the next message",
            "in progress: 20260101000101_quill-task quill",
            "completed 3, last: 20260101000104_tern-task tern",
            "\u276f pause",
            "plan",
            "resume",
            "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel> /     \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
        ]
        self.assertEqual(
            suggestion_rows(rows, 8), ["\u276f pause", "plan", "resume"]
        )

    def test_a_narrowed_list_holds_only_its_entry(self) -> None:
        rows = [
            "in progress: 20260101000101_quill-task quill",
            "\u276f resume",
            "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel> /res  \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
        ]
        self.assertEqual(suggestion_rows(rows, 3), ["\u276f resume"])

    def test_the_prompt_row_is_the_row_the_prompt_stands_on(self) -> None:
        rows = ["state: ready", "forgel> a message", "|"]
        self.assertEqual(prompt_row_of(rows), 1)

    def test_the_live_indicator_row_is_not_part_of_the_suggestion_list(
        self,
    ) -> None:
        rows = [
            "state: ready for the next message",
            "\u2026 current action: working on the request",
            "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel> /     \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
        ]
        self.assertEqual(suggestion_rows(rows, 3), [])


class FirstFrameTest(unittest.TestCase):
    """A session's first screen is read once the client has drawn its work."""

    def test_a_first_screen_that_names_the_work_area_is_drawn(self) -> None:
        screen = "\n".join(
            [
                "project: acme",
                "release: unknown",
                "state: ready for the next message",
                "in progress: 20260101000104_tern-task tern",
                "completed 3, last: 20260101000103_wren-task wren",
                "\u250c\u2500\u2500\u2500\u2510",
                "\u2502 forgel> \u2502",
                "\u2514\u2500\u2500\u2500\u2518",
            ]
        )
        self.assertTrue(first_frame_drawn(screen))

    def test_a_first_screen_that_names_every_project_is_drawn(self) -> None:
        screen = "\n".join(
            [
                "Projects: 2 * terminal-e2e-a terminal e2e gen 1 task done "
                "terminal-e2e-b terminal e2e second gen 1 task done",
                "no project selected",
                "\u250c\u2500\u2500\u2500\u2510",
                "\u2502 forgel> \u2502",
                "\u2514\u2500\u2500\u2500\u2518",
            ]
        )
        self.assertTrue(first_frame_drawn(screen))

    def test_a_screen_before_the_work_is_drawn_is_not_the_first_screen(
        self,
    ) -> None:
        screen = "\n".join(
            [
                "project: acme",
                "release: unknown",
                "state: ready for the next message",
                "\u250c\u2500\u2500\u2500\u2510",
                "\u2502 forgel> \u2502",
                "\u2514\u2500\u2500\u2500\u2518",
            ]
        )
        self.assertFalse(first_frame_drawn(screen))

    def test_a_statement_that_no_project_is_set_alone_is_not_drawn(
        self,
    ) -> None:
        # The list of every project comes after that statement, so the
        # statement on its own still means the client is drawing.
        screen = "project: none (no project is set)\nno project selected\n"
        self.assertFalse(first_frame_drawn(screen))


class LiveStateTest(unittest.TestCase):
    """The state a session holds is read from its own live area."""

    LIVE = [
        "project: terminal-e2e-a (from the startup folder)",
        "release: unknown",
        "state: ready for the next message",
        "in progress: 20260101000104_tern-task tern",
        "completed 3, last: 20260101000103_wren-task wren",
        "\u250c\u2500\u2500\u2500\u2500\u2510",
        "\u2502 forgel> \u2502",
        "\u2514\u2500\u2500\u2500\u2500\u2518",
    ]

    def test_the_live_area_state_is_the_one_the_session_holds(self) -> None:
        rows = [
            "project: terminal-e2e-a (from the startup folder)",
            "release: unknown",
            "state: the agent is working, the answer arrives as it is written",
            "\u2500\u2500 answer \u2500\u2500\u2500\u2500\u2500\u2500",
            "Daemon resumed for project terminal e2e.",
            *self.LIVE,
        ]
        self.assertEqual(
            live_state(rows), "state: ready for the next message"
        )

    def test_a_state_left_in_the_dialogue_is_not_the_live_state(self) -> None:
        # The dialogue keeps the states the session already passed. With no
        # state in the live area, the session states nothing about now, so the
        # working state above must not be read as what it is doing.
        rows = [
            "state: the agent is working, the answer arrives as it is written",
            "\u2500\u2500 answer \u2500\u2500\u2500\u2500\u2500\u2500",
            "The answer.",
            "project: terminal-e2e-a (from the startup folder)",
            "release: unknown",
            "\u250c\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel> \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2518",
        ]
        self.assertEqual(live_state(rows), "")

    def test_a_session_that_is_working_says_so_in_its_live_area(self) -> None:
        rows = [
            "state: ready for the next message",
            "project: terminal-e2e-a (from the startup folder)",
            "release: unknown",
            "state: the agent is working, the answer arrives as it is written",
            "\u250c\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel> \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2518",
        ]
        self.assertEqual(
            live_state(rows),
            "state: the agent is working, the answer arrives as it is written",
        )

    def test_a_screen_without_an_input_window_states_nothing(self) -> None:
        self.assertEqual(
            live_state(["state: ready for the next message", "project: acme"]),
            "",
        )


class UnfilteredListTest(unittest.TestCase):
    """The unfiltered list is read from its newest drawing, project by project."""

    PROJECTS = ("terminal-e2e-a", "terminal-e2e-b")

    def _states(self, screen: str) -> tuple[str, str]:
        block = Steps._unfiltered_block(screen)
        return (
            Steps._stated_state(block, self.PROJECTS[0], self.PROJECTS),
            Steps._stated_state(block, self.PROJECTS[1], self.PROJECTS),
        )

    def test_every_project_is_read_with_its_own_state(self) -> None:
        screen = (
            "Projects: 2 * terminal-e2e-a terminal e2e gen 1 task running "
            "terminal-e2e-b terminal e2e second gen 1 task running\n"
            "no project selected\n"
            "\u250c\u2500\u2500\u2500\u2500\u2510\n"
            "\u2502 forgel> \u2502\n"
            "\u2514\u2500\u2500\u2500\u2500\u2518"
        )
        self.assertEqual(self._states(screen), ("task running", "task running"))

    def test_a_newer_list_states_where_each_project_stands_now(self) -> None:
        screen = (
            "Projects: 2 * terminal-e2e-a terminal e2e gen 1 task running "
            "terminal-e2e-b terminal e2e second gen 1 task running\n"
            "no project selected\n"
            "Projects: 2 * terminal-e2e-a terminal e2e gen 1 task paused "
            "terminal-e2e-b terminal e2e second gen 1 task running\n"
            "no project selected\n"
        )
        self.assertEqual(self._states(screen), ("task paused", "task running"))

    def test_a_screen_without_a_list_states_no_state(self) -> None:
        screen = "project: none (no project is set)\nno project selected\n"
        self.assertEqual(Steps._unfiltered_block(screen), "")
        self.assertEqual(self._states(screen), ("", ""))

    def test_a_project_that_is_not_listed_states_no_state(self) -> None:
        screen = (
            "Projects: 1 * terminal-e2e-a terminal e2e gen 1 task paused\n"
            "no project selected\n"
        )
        self.assertEqual(self._states(screen), ("task paused", ""))

    def test_a_project_the_wrap_split_is_read_back_whole(self) -> None:
        screen = (
            "Projects: 2 * terminal-e2e-a terminal e2e gen 1 task running "
            "terminal-e2e-b termi\n"
            "nal e2e second gen 1 task running\n"
            "no project selected\n"
        )
        self.assertEqual(self._states(screen), ("task running", "task running"))

    def test_a_state_the_wrap_split_is_the_state_that_was_written(self) -> None:
        self.assertTrue(Steps._same_state("taskrunning", "task running"))
        self.assertTrue(Steps._same_state("task running", "task running"))
        self.assertFalse(Steps._same_state("task paused", "task running"))


if __name__ == "__main__":
    unittest.main()
