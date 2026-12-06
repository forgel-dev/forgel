"""The working-state fixture of the client terminal gate and what it expects.

The gate judges the working-state area of the selected project on the tasks it
wrote into the disposable projects: the finished ones, the one in progress and
the queue behind it. These checks keep that fixture and the expectation drawn
from it consistent, so the gate cannot pass by expecting work the project does
not hold.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests" / "e2e"))

from run_client_terminal_e2e import (  # noqa: E402
    OTHER_WORK,
    SELECTED_WORK,
    expected_state,
    moved_work,
    says_no_project,
    work_tokens,
)


class WorkStateFixtureTest(unittest.TestCase):
    """The fixture holds work the area names, and work it must leave out."""

    def test_the_area_names_the_current_last_completed_and_next_queued_work(
        self,
    ) -> None:
        tasks, counts = expected_state(SELECTED_WORK)
        self.assertEqual(
            tasks,
            {
                SELECTED_WORK["running"],
                SELECTED_WORK["finished"][-1],
                SELECTED_WORK["queued"][0],
            },
        )
        self.assertEqual(
            counts,
            {
                str(len(SELECTED_WORK["finished"])),
                str(len(SELECTED_WORK["queued"])),
            },
        )
        self.assertFalse(tasks & (set(work_tokens(SELECTED_WORK)) - tasks))

    def test_the_project_holds_tasks_the_area_must_not_name(self) -> None:
        tasks, _counts = expected_state(SELECTED_WORK)
        self.assertTrue(set(work_tokens(SELECTED_WORK)) - tasks)

    def test_the_moved_work_names_the_next_task_of_the_project(self) -> None:
        moved = moved_work(SELECTED_WORK)
        self.assertEqual(
            moved["finished"],
            (*SELECTED_WORK["finished"], SELECTED_WORK["running"]),
        )
        self.assertEqual(moved["running"], SELECTED_WORK["queued"][0])
        self.assertEqual(moved["queued"], tuple(SELECTED_WORK["queued"][1:]))
        self.assertNotEqual(
            expected_state(moved)[1], expected_state(SELECTED_WORK)[1]
        )

    def test_the_two_projects_share_no_task_word(self) -> None:
        self.assertFalse(
            set(work_tokens(SELECTED_WORK)) & set(work_tokens(OTHER_WORK))
        )


class NoProjectStatementTest(unittest.TestCase):
    """A row states that no project is selected, and a task row never does."""

    def test_the_plain_statement_is_recognised(self) -> None:
        self.assertTrue(says_no_project("no project selected"))
        self.assertTrue(
            says_no_project(
                "project: none selected (the engine uses its own active project)"
            )
        )

    def test_a_selected_project_or_a_task_is_not_the_statement(self) -> None:
        self.assertFalse(says_no_project("project: terminal-e2e-8246ceb0"))
        self.assertFalse(
            says_no_project("in progress: 20260101000104_tern-task tern")
        )


if __name__ == "__main__":
    unittest.main()
