"""Judgements of the live-work proofs in the real-terminal verification.

These checks keep the readings of the two-line block, the answer text, the
shortened diff and the release history honest, and keep the new scenarios
declared in the project's real-terminal gate.
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "e2e"))

from forgel import event_stream  # noqa: E402
from run_client_terminal_e2e import (  # noqa: E402
    answer_block,
    block_fields,
    clean_frame,
    diff_shown_lines,
    diff_truncation,
    input_block,
    input_frame,
    internal_answer_labels,
    prompt_row_of,
    release_history_entries,
    work_block,
)
from terminal_driver import Bridge  # noqa: E402

FRAME = [
    "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
    "\u2502 forgel> \u2502",
    "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
]
BLOCK = [
    "project: the verification release · release: 20260102_release · "
    "finalization · tasks: 1 of 3 finished",
    "task: 20260102_beryl the beryl task · stage: review",
]


class BlockParsingTest(unittest.TestCase):
    def test_the_block_reads_project_release_stage_counts_task_and_stage(self) -> None:
        fields = block_fields(BLOCK)
        self.assertEqual(fields["project"], "the verification release")
        self.assertEqual(fields["release"], "20260102_release")
        self.assertEqual(fields["release_stage"], "finalization")
        self.assertEqual(fields["tasks_finished"], "1")
        self.assertEqual(fields["tasks_total"], "3")
        self.assertEqual(fields["task"], "20260102_beryl")
        self.assertEqual(fields["task_title"], "the beryl task")
        self.assertEqual(fields["task_stage"], "review")

    def test_a_block_without_a_release_or_task_is_read_plainly(self) -> None:
        fields = block_fields(
            [
                "project: terminal-e2e · no release under way",
                "no task under way",
            ]
        )
        self.assertEqual(fields["project"], "terminal-e2e")
        self.assertTrue(fields["no_release"])
        self.assertTrue(fields["no_task"])

    def test_the_block_sits_exactly_two_rows_below_the_input_frame(self) -> None:
        rows = [*FRAME, *BLOCK, ""]
        prompt = prompt_row_of(rows)
        frame = input_frame(rows, prompt)
        self.assertTrue(frame)
        indices, why = input_block(rows, frame[-1])
        self.assertEqual(indices, [3, 4])
        self.assertEqual(why, "")
        lines, why = work_block("\n".join(rows))
        self.assertEqual(lines, BLOCK)
        self.assertEqual(why, "")

    def test_a_missing_or_extra_row_below_the_frame_is_refused(self) -> None:
        rows = [
            *FRAME,
            BLOCK[0],
            BLOCK[1],
            "a stray row below the block",
        ]
        indices, why = input_block(rows, 2)
        self.assertEqual(indices, [])
        self.assertIn("below the two-line block", why)
        rows = [*FRAME, BLOCK[0], ""]
        indices, why = input_block(rows, 2)
        self.assertEqual(indices, [])
        self.assertIn("two-line live work block", why)


class FrameBlockTest(unittest.TestCase):
    def test_a_clean_frame_carries_the_two_line_block_below_it(self) -> None:
        rows = [*FRAME, *BLOCK]
        ok, _why = clean_frame(rows, prompt_row_of(rows))
        self.assertTrue(ok)

    def test_a_frame_without_the_block_is_not_clean(self) -> None:
        rows = [*FRAME]
        ok, why = clean_frame(rows, prompt_row_of(rows))
        self.assertFalse(ok)
        self.assertIn("block", why)


class AnswerReadingTest(unittest.TestCase):
    def test_the_answer_keeps_paragraphs_and_bullets_until_the_live_rows(self) -> None:
        screen = "\n".join(
            [
                "── dialog ──",
                "you Where does the work stand?",
                "── answer ──────────────────",
                "Live work state:",
                "Current release: R1 — A release",
                "",
                "Queued tasks, in order:",
                "",
                "\u2022 T1 — First",
                "",
                "Later releases:",
                "\u2022 A later help screen",
                "",
                "in progress: T1",
                "┌────┐",
                "│ forgel> │",
                "└────┘",
                "project: P · no release under way",
                "no task under way",
            ]
        )
        text = answer_block(screen)
        self.assertIn("Current release: R1 — A release", text)
        self.assertIn("Queued tasks, in order:", text)
        self.assertIn("\u2022 A later help screen", text)
        self.assertNotIn("in progress: T1", text)
        self.assertNotIn("project: P", text)

    def test_no_answer_section_is_an_empty_answer(self) -> None:
        self.assertEqual(answer_block("\n".join(FRAME)), "")


class DiffReadingTest(unittest.TestCase):
    def test_a_shortened_diff_reports_its_marker_and_hint(self) -> None:
        screen = "\n".join(
            [
                "app/big_notes.txt  +60 / -0",
                "+ line 001",
                "+ line 002",
                "\u2026 58 more line(s) not shown (Ctrl+O shows them)",
            ]
        )
        self.assertEqual(len(diff_shown_lines(screen)), 2)
        marker = diff_truncation(screen)
        self.assertEqual(marker["more"], "58")
        self.assertEqual(marker["hint"], "(Ctrl+O shows them)")

    def test_an_expanded_diff_has_no_shortening_marker(self) -> None:
        screen = "\n".join(
            [
                "+ line 059",
                "+ line 060",
                "\u2026 all 60 line(s) shown (Ctrl+O hides them again)",
            ]
        )
        self.assertEqual(diff_truncation(screen)["more"], "")

    def test_the_latest_rendering_decides_the_diff_state(self) -> None:
        screen = "\n".join(
            [
                "app/big_notes.txt  +60 / -0",
                "+ line 001",
                "\u2026 58 more line(s) not shown (Ctrl+O shows them)",
                "app/big_notes.txt  +60 / -0",
                "+ line 059",
                "+ line 060",
                "\u2026 all 60 line(s) shown (Ctrl+O hides them again)",
            ]
        )
        self.assertEqual(diff_truncation(screen), {"more": "", "hint": ""})


class ReleaseHistoryReadingTest(unittest.TestCase):
    def test_release_and_task_transitions_and_actions_are_history(self) -> None:
        screen = "\n".join(
            [
                "\u25b8 release stage: finalizing",
                "\u25b8 task 20260102_beryl the beryl task: running \u2192 done",
                "\u2022 read_file app/greeting.py  done",
                "in progress: something else",
            ]
        )
        self.assertEqual(
            release_history_entries(screen),
            [
                "\u25b8 release stage: finalizing",
                "\u25b8 task 20260102_beryl the beryl task: running \u2192 done",
                "\u2022 read_file app/greeting.py  done",
            ],
        )


class StateAnswerTextTest(unittest.TestCase):
    def test_the_answer_text_is_the_live_state_block_the_engine_gave(self) -> None:
        messages = [
            {
                "role": "user",
                "content": (
                    "Context\n"
                    "Live work state (read from the project's records):\n"
                    "Current release: R1 — A release\n"
                    "Release stage: planning — planning the release\n"
                    "Next stage: execution — owner: daemon\n"
                    "tail"
                ),
            }
        ]
        text = Bridge._state_text(messages)
        self.assertIn("Current release: R1 — A release", text)
        self.assertIn("Release stage: planning", text)
        self.assertIn("Next stage:", text)
        self.assertNotIn("tail", text)


class PlainStateAnswerTest(unittest.TestCase):
    BLOCK = (
        "Context\n"
        "Live work state (read from the project's records at the moment of "
        "this answer; reading it changes nothing):\n"
        "Current release: R1 — A release\n"
        "Release stage: verification — verifying the release tasks "
        "(1 of 3 tasks done)\n"
        "Current task: T1 — A task\n"
        "Task status: running\n"
        "Task stage: verification — running the quality checks\n"
        "Working now: the coder — check the greeting\n"
        "Later releases, in recorded order:\n"
        "- A later help screen — Show what every command does.\n"
        "Control flow, in order:\n"
        "- planning: planner\n"
        "Current stage: verification — owner: runtime\n"
        "Next stage: release — owner: runtime\n"
        "tail"
    )

    def test_the_plain_answer_describes_the_state_in_ordinary_words(
        self,
    ) -> None:
        messages = [{"role": "user", "content": self.BLOCK}]
        answer = Bridge._plain_state_answer(messages)
        for phrase in (
            "The current release is R1 — A release.",
            "verifying the release tasks (1 of 3 tasks done)",
            "The current task is T1 — A task.",
            "The task is running the quality checks.",
            "Right now the coder is working on: check the greeting.",
            "A later help screen",
        ):
            self.assertIn(phrase, answer)
        self.assertEqual(internal_answer_labels(answer, ("coding agent",)), [])
        self.assertNotIn("tail", answer)

    def test_internal_stage_and_role_labels_fail_the_plain_answer_check(
        self,
    ) -> None:
        raw = Bridge._state_text([{"role": "user", "content": self.BLOCK}])
        labels = internal_answer_labels(raw)
        for label in (
            "Task stage:",
            "Release stage:",
            "Task status:",
            "Current stage:",
            "Next stage:",
            "Working now:",
            "Control flow",
            "Live work state",
            "owner:",
        ):
            self.assertIn(label, labels)
        self.assertIn(
            "Task stage:",
            internal_answer_labels("The task is at Task stage: verification."),
        )
        self.assertIn(
            "coding agent",
            internal_answer_labels(
                "The coding agent is doing the work.", ("coding agent",)
            ),
        )


class PassiveRefreshReadTest(unittest.TestCase):
    def test_state_refresh_reads_are_not_recorded_as_work_actions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            with patch.object(
                event_stream, "_operation_project"
            ) as resolver:
                resolver.return_value = None
                for operation in ("status", "tasks", "session", "project-for"):
                    with self.subTest(operation=operation):
                        self.assertIsNone(
                            event_stream.begin_operation(
                                home, operation, {}, {}
                            )
                        )
                resolver.assert_not_called()
            with patch.object(
                event_stream, "_operation_project"
            ) as resolver:
                resolver.return_value = None
                self.assertIsNone(
                    event_stream.begin_operation(home, "say", {}, {})
                )
                resolver.assert_called_once()


if __name__ == "__main__":
    unittest.main()
