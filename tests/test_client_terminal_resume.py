"""How the client terminal gate reads a resume answer.

The gate turns red when a resume that follows a project picked through the
client is refused as unusable or does not answer for that project. These checks
keep that reading honest, so the gate cannot pass on a screen that carries
neither the answer nor the picked project.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "tests" / "e2e")
)

from run_client_terminal_e2e import (  # noqa: E402
    answered_as_invalid_request,
    row_with,
)


class InvalidRequestAnswerTest(unittest.TestCase):
    """A refused request is recognised, and a continued session is not."""

    def test_the_engine_refusing_the_arguments_is_recognised(self) -> None:
        screen = "error: invalid arguments\nforgel> "
        self.assertTrue(answered_as_invalid_request(screen))

    def test_a_request_refused_as_unknown_is_recognised(self) -> None:
        self.assertTrue(
            answered_as_invalid_request("error: unknown command: resume")
        )
        self.assertTrue(
            answered_as_invalid_request(
                "error: unrecognized arguments: --project"
            )
        )

    def test_the_answer_of_a_continued_session_is_not_a_refusal(self) -> None:
        screen = "Daemon resumed for project terminal e2e.\nforgel> "
        self.assertFalse(answered_as_invalid_request(screen))


class AnswerRowTest(unittest.TestCase):
    """The answer is read from the row the terminal drew it on."""

    def test_the_row_carrying_the_answer_is_returned(self) -> None:
        screen = (
            "earlier output\n"
            "Daemon resumed for project terminal e2e.\n"
            "forgel> "
        )
        self.assertEqual(
            row_with(screen, "Daemon resumed"),
            "Daemon resumed for project terminal e2e.",
        )

    def test_a_screen_without_the_answer_returns_no_row(self) -> None:
        self.assertEqual(row_with("forgel> ", "Daemon resumed"), "")


if __name__ == "__main__":
    unittest.main()
