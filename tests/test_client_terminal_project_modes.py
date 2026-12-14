"""What the client terminal gate reads from the recorded project modes.

The gate judges a no-project session by whether every project the daemon holds
appears unfiltered with its own name and state, with no project named as the
session's own, and a project-scoped session by whether any task of another
project appears on it. These checks feed the same judgements synthetic screens:
the unfiltered observations pass, and withholding a project, misattributing it
or leaking another project's task each turns the judgement red.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from typing import Any, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests" / "e2e"))

from run_client_terminal_e2e import (  # noqa: E402
    SELECTED_WORK,
    OTHER_WORK,
    shows_only_project_work,
    unfiltered_attribution_ok,
    unfiltered_block,
    unfiltered_mode_ok,
    unfiltered_names_no_project,
    work_tokens,
)

SELECTED = {
    "id": "20260101000101_terminal-e2e-a",
    "name": "terminal e2e",
    "state": "task paused",
}
OTHER = {
    "id": "20260101000201_terminal-e2e-b",
    "name": "terminal e2e second",
    "state": "task running",
}
PROJECTS = [SELECTED, OTHER]


def unfiltered_screen(
    projects: Sequence[dict[str, Any]] = PROJECTS,
    *,
    statement: str = "no project selected",
    extra: Sequence[str] = (),
    project_rows: Sequence[str] = (),
) -> str:
    """A real-terminal screen of an unfiltered session."""

    rows = ["Projects: %d" % len(projects)]
    for index, project in enumerate(projects):
        marker = "*" if index == 0 else " "
        rows.append(
            "%s %s  %s" % (marker, project["id"], project["name"])
        )
        rows.append("    gen 1  %s" % project["state"])
    rows.extend(extra)
    if statement:
        rows.append(statement)
    rows.extend(project_rows)
    rows.extend(
        [
            "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
            "\u2502 forgel>       \u2502",
            "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
        ]
    )
    return "\n".join(rows)


class UnfilteredModeTest(unittest.TestCase):
    """A no-project session shows every project unfiltered and attributes it."""

    def test_every_project_is_shown_with_its_own_name_and_state(self) -> None:
        screen = unfiltered_screen()
        block = unfiltered_block(screen)
        self.assertTrue(unfiltered_names_no_project(screen, PROJECTS))
        self.assertTrue(unfiltered_attribution_ok(block, PROJECTS))
        self.assertTrue(unfiltered_mode_ok(screen, PROJECTS))

    def test_a_session_showing_the_work_of_every_project_passes(self) -> None:
        # No expectation demands that a no-project session show no task: a
        # screen carrying running work of the projects still passes.
        task_rows = [
            "in progress: 20260101000104_tern-task tern",
            "completed 3, last: 20260101000103_wren-task wren",
        ]
        screen = unfiltered_screen(extra=task_rows)
        self.assertTrue(unfiltered_mode_ok(screen, PROJECTS))

    def test_withholding_a_project_fails(self) -> None:
        screen = unfiltered_screen([SELECTED])
        self.assertFalse(unfiltered_attribution_ok(
            unfiltered_block(screen), PROJECTS
        ))
        self.assertFalse(unfiltered_mode_ok(screen, PROJECTS))

    def test_a_project_presented_under_another_projects_state_fails(self) -> None:
        swapped = [
            dict(SELECTED, state=OTHER["state"]),
            dict(OTHER, state=SELECTED["state"]),
        ]
        screen = unfiltered_screen(swapped)
        self.assertFalse(unfiltered_attribution_ok(
            unfiltered_block(screen), PROJECTS
        ))
        self.assertFalse(unfiltered_mode_ok(screen, PROJECTS))

    def test_a_project_entry_under_another_projects_name_fails(self) -> None:
        renamed = [
            dict(SELECTED, name=OTHER["name"]),
            dict(OTHER, name=SELECTED["name"]),
        ]
        screen = unfiltered_screen(renamed)
        self.assertFalse(unfiltered_attribution_ok(
            unfiltered_block(screen), PROJECTS
        ))
        self.assertFalse(unfiltered_mode_ok(screen, PROJECTS))

    def test_naming_a_project_of_its_own_fails(self) -> None:
        screen = unfiltered_screen(
            project_rows=["project: %s (inherited from the engine)" % SELECTED["id"]]
        )
        self.assertFalse(unfiltered_names_no_project(screen, PROJECTS))
        self.assertFalse(unfiltered_mode_ok(screen, PROJECTS))

    def test_a_screen_without_the_no_project_statement_fails(self) -> None:
        screen = unfiltered_screen(statement="")
        self.assertFalse(unfiltered_names_no_project(screen, PROJECTS))
        self.assertFalse(unfiltered_mode_ok(screen, PROJECTS))


class ScopedModeTest(unittest.TestCase):
    """A project-scoped session shows only that project's work."""

    @staticmethod
    def _screen(tokens: Sequence[str]) -> str:
        rows = ["project: terminal-e2e-a (from the startup folder)"]
        for token in tokens:
            rows.append("in progress: 20260101000104_%s-task %s" % (token, token))
        rows.extend(
            [
                "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
                "\u2502 forgel>       \u2502",
                "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
            ]
        )
        return "\n".join(rows)

    def test_a_session_naming_only_its_own_work_passes(self) -> None:
        own = work_tokens(SELECTED_WORK)
        other = work_tokens(OTHER_WORK)
        screen = self._screen([SELECTED_WORK["running"]])
        self.assertTrue(
            shows_only_project_work(screen, own, other, (SELECTED_WORK["running"],))
        )

    def test_another_projects_task_anywhere_fails(self) -> None:
        own = work_tokens(SELECTED_WORK)
        other = work_tokens(OTHER_WORK)
        screen = self._screen(
            [SELECTED_WORK["running"], OTHER_WORK["queued"][0]]
        )
        self.assertFalse(
            shows_only_project_work(screen, own, other, (SELECTED_WORK["running"],))
        )
        self.assertFalse(
            shows_only_project_work(screen, own, other)
        )

    def test_a_session_missing_its_own_work_fails(self) -> None:
        own = work_tokens(SELECTED_WORK)
        other = work_tokens(OTHER_WORK)
        screen = self._screen([])
        self.assertFalse(
            shows_only_project_work(screen, own, other, (SELECTED_WORK["running"],))
        )


if __name__ == "__main__":
    unittest.main()
