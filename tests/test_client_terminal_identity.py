"""What the client terminal gate reads from the first screen.

The gate judges the startup identity block and the four screen regions from
what the terminal displays: the logo, the two labelled versions, the rows that
belong to each region, the colour each region shows and the border around the
input window. These checks keep that reading honest, so the gate cannot pass
on a screen that carries none of them.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "tests" / "e2e")
)

from run_client_terminal_e2e import (  # noqa: E402
    CLIENT_VERSION_LABEL,
    ENGINE_VERSION_LABEL,
    client_version_of,
    colour_name,
    identity_parts,
    input_frame,
    is_text_art,
    region_colours_ok,
    region_rows,
)

FIRST_SCREEN = [
    "      .",
    "     / \\",
    "    / . \\",
    "   / / \\ \\",
    "  /_/   \\_\\",
    "",
    "Forgel Code 0.6.0-alpha.2",
    "Engine 0.4.0-alpha.1",
    "\u2500\u2500 state \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500",
    "project: none selected (the engine uses its own active project)",
    "state: ready for the next message",
    "release: unknown",
    "no project selected",
    "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
    "\u2502 forgel>      \u2502",
    "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
]
PROMPT_ROW = 14


class IdentityBlockTest(unittest.TestCase):
    """The first screen carries a text-art logo and both labelled versions."""

    def test_the_client_version_is_read_from_its_own_report(self) -> None:
        self.assertEqual(
            client_version_of(
                "forgel-code 0.6.0-alpha.2 minimum supported engine version: 0.1.0"
            ),
            "0.6.0-alpha.2",
        )
        self.assertEqual(client_version_of("no version here"), "")

    def test_the_logo_and_both_labelled_versions_are_read(self) -> None:
        identity = identity_parts(FIRST_SCREEN)

        self.assertIsNotNone(identity)
        assert identity is not None
        self.assertEqual(
            identity.logo,
            (
                "      .",
                "     / \\",
                "    / . \\",
                "   / / \\ \\",
                "  /_/   \\_\\",
            ),
        )
        self.assertEqual(identity.client_version, "0.6.0-alpha.2")
        self.assertEqual(identity.engine_version, "0.4.0-alpha.1")
        self.assertTrue(identity.at_top)
        self.assertTrue(is_text_art(identity.logo))

    def test_a_single_plain_line_is_not_a_text_art_logo(self) -> None:
        rows = [
            "FORGEL CODE",
            "",
            "Forgel Code 1.0.0",
            "Engine 2.0.0",
        ]
        identity = identity_parts(rows)

        self.assertIsNotNone(identity)
        assert identity is not None
        self.assertEqual(identity.logo, ("FORGEL CODE",))
        self.assertFalse(is_text_art(identity.logo))

    def test_versions_without_a_logo_are_not_a_logo(self) -> None:
        identity = identity_parts(["Forgel Code 1.0.0", "Engine 2.0.0"])

        self.assertIsNotNone(identity)
        assert identity is not None
        self.assertEqual(identity.logo, ())
        self.assertFalse(is_text_art(identity.logo))

    def test_an_unlabelled_version_is_not_part_of_the_identity_block(self) -> None:
        rows = ["      .", "     / \\", "", "1.0.0", "2.0.0"]

        self.assertIsNone(identity_parts(rows))

    def test_both_labels_are_found_in_a_multi_line_selection(self) -> None:
        selected = "\n".join(FIRST_SCREEN[:8])

        self.assertIsNotNone(CLIENT_VERSION_LABEL.search(selected))
        self.assertIsNotNone(ENGINE_VERSION_LABEL.search(selected))


class RegionTest(unittest.TestCase):
    """The four regions are identified by the labels the screen draws."""

    def test_each_region_owns_the_rows_that_name_it(self) -> None:
        groups = region_rows(FIRST_SCREEN, PROMPT_ROW)

        self.assertEqual(groups["current project"], [9])
        self.assertEqual(groups["current work"], [10, 11])
        self.assertEqual(groups["task list"], [12])
        self.assertEqual(groups["input window"], [13, 14, 15])

    def test_the_input_window_is_enclosed_by_its_border(self) -> None:
        self.assertEqual(input_frame(FIRST_SCREEN, PROMPT_ROW), (13, 14, 15))

    def test_a_missing_border_leaves_the_window_unidentified(self) -> None:
        rows = [
            "project: acme",
            "state: ready",
            "no project selected",
            "forgel> ",
        ]
        groups = region_rows(rows, 3)

        self.assertEqual(groups["input window"], [])
        self.assertEqual(groups["current project"], [0])
        self.assertEqual(groups["current work"], [1])

    def test_a_region_that_is_not_drawn_is_not_identified(self) -> None:
        groups = region_rows(["state: ready"], 0)

        self.assertEqual(groups["current project"], [])
        self.assertEqual(groups["task list"], [])
        self.assertEqual(groups["input window"], [])


class ColourVerdictTest(unittest.TestCase):
    """The colour judgement fails on a missing or shared colour."""

    def test_four_different_colours_pass(self) -> None:
        self.assertTrue(
            region_colours_ok(
                {
                    "current project": (0, 205, 205),
                    "task list": (0, 205, 0),
                    "current work": (205, 0, 205),
                    "input window": (205, 205, 0),
                }
            )
        )

    def test_two_regions_sharing_a_colour_fail(self) -> None:
        self.assertFalse(
            region_colours_ok(
                {
                    "current project": (0, 205, 205),
                    "task list": (0, 205, 205),
                    "current work": (205, 0, 205),
                    "input window": (205, 205, 0),
                }
            )
        )

    def test_a_region_without_a_colour_fails(self) -> None:
        self.assertFalse(
            region_colours_ok(
                {
                    "current project": None,
                    "task list": (0, 205, 0),
                    "current work": (205, 0, 205),
                    "input window": (205, 205, 0),
                }
            )
        )

    def test_a_colour_is_reported_as_the_terminal_drew_it(self) -> None:
        self.assertEqual(colour_name((205, 205, 0)), "#cdcd00")


if __name__ == "__main__":
    unittest.main()
