from __future__ import annotations

import unittest
from types import SimpleNamespace

from forgel.chat import _wants_runtime


def _result(operation: str) -> SimpleNamespace:
    return SimpleNamespace(
        kind="action",
        actions=[
            {
                "action": "runtime",
                "action_args": {"operation": operation},
            }
        ],
    )


class RuntimeDrainTest(unittest.TestCase):
    def test_a_runtime_retry_continues_the_runtime(self) -> None:
        for operation in (
            "task_retry",
            "task_restart",
            "drive",
            "task_process",
        ):
            with self.subTest(operation=operation):
                self.assertTrue(_wants_runtime(_result(operation)))

    def test_a_direct_release_replan_continues_the_runtime(self) -> None:
        result = SimpleNamespace(
            kind="action",
            actions=[{"action": "release_replan"}],
        )
        self.assertTrue(_wants_runtime(result))

    def test_a_runtime_respec_does_not_start_work(self) -> None:
        self.assertFalse(_wants_runtime(_result("task_respec")))

    def test_a_runtime_cancel_does_not_continue(self) -> None:
        self.assertFalse(_wants_runtime(_result("task_cancel")))

    def test_a_runtime_stop_does_not_continue_the_runtime(self) -> None:
        self.assertFalse(_wants_runtime(_result("release_stop")))

    def test_a_runtime_rework_continues_the_runtime(self) -> None:
        self.assertTrue(_wants_runtime(_result("task_rework")))

    def test_a_chain_continues_when_a_later_action_needs_the_runtime(
        self,
    ) -> None:
        result = SimpleNamespace(
            kind="actions",
            actions=[
                {
                    "action": "runtime",
                    "action_args": {"operation": "task_cancel"},
                },
                {
                    "action": "runtime",
                    "action_args": {"operation": "task_cancel"},
                },
                {
                    "action": "runtime",
                    "action_args": {"operation": "release_audit"},
                },
            ],
        )
        self.assertTrue(_wants_runtime(result))


if __name__ == "__main__":
    unittest.main()
