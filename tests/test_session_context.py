from __future__ import annotations

import unittest
from types import SimpleNamespace
from unittest.mock import patch

from forgel.session_context import (
    SessionState,
    budget_for,
    handoff_prompt,
    messages_tokens,
)
from forgel.tokens import count_tokens, heuristic_tokens


class EstimateTest(unittest.TestCase):
    def test_estimate_is_conservative_and_monotonic(self) -> None:
        self.assertGreaterEqual(heuristic_tokens("a" * 300), 100)
        self.assertGreater(
            heuristic_tokens("longer text"), heuristic_tokens("short")
        )

    def test_messages_tokens_sums_content(self) -> None:
        messages = [
            SimpleNamespace(content="a" * 300),
            SimpleNamespace(content="b" * 300),
        ]
        with patch(
            "forgel.session_context.count_tokens",
            side_effect=lambda text, model="": heuristic_tokens(text),
        ):
            self.assertGreaterEqual(messages_tokens(messages), 200)


class BudgetTest(unittest.TestCase):
    def test_small_window_reserves_a_quarter(self) -> None:
        budget = budget_for(4096)
        self.assertEqual(budget.reserve, 1024)
        self.assertEqual(budget.usable, 3072)
        self.assertEqual(budget.threshold, 3072)

    def test_a_million_token_window_compacts_at_eight_hundred_thousand(
        self,
    ) -> None:
        budget = budget_for(1_000_000)
        self.assertEqual(budget.window, 1_000_000)
        self.assertEqual(budget.reserve, 200_000)
        self.assertEqual(budget.usable, 800_000)
        self.assertEqual(budget.threshold, 800_000)

    def test_large_window_reserves_the_cap(self) -> None:
        self.assertEqual(budget_for(131072).reserve, 32768)

    def test_compaction_threshold(self) -> None:
        budget = budget_for(4096)
        small = [SimpleNamespace(content="a" * 300)]
        large = [SimpleNamespace(content="a" * 30000)]
        with patch(
            "forgel.session_context.count_tokens",
            side_effect=lambda text, model="": heuristic_tokens(text),
        ):
            self.assertFalse(budget.should_compact(small))
            self.assertTrue(budget.should_compact(large))


class SessionStateTest(unittest.TestCase):
    def test_state_markdown_carries_the_handoff(self) -> None:
        state = SessionState(
            task_id="t1",
            title="Add a page",
            session=2,
            requirements=["Add a page"],
            acceptance=["The page exists"],
            constraints=["stdlib only"],
            assumptions=["The page goes in main"],
            files_changed=["app.py"],
            actions=["write_file: app.py"],
            commands=[{"command": ["python", "-m", "unittest"], "exit_code": 0}],
            observations=["wrote app.py", "tests passed"],
            next_step="Fix the failing check",
            last_test_outcome="failed: python -m unittest (exit 1)",
            failing_check="python -m unittest",
        )
        text = state.to_markdown()
        self.assertIn("# Session State: Add a page", text)
        self.assertIn("- Session: 2", text)
        self.assertIn("Add a page", text)
        self.assertIn("The page goes in main", text)
        self.assertIn("write_file: app.py", text)
        self.assertIn("unittest", text)
        self.assertIn("exit 0", text)
        self.assertIn("tests passed", text)
        self.assertIn("## Last Test Outcome", text)
        self.assertIn("## Failing Check", text)
        self.assertIn("## Next Step", text)
        self.assertIn("Fix the failing check", text)
        self.assertIn("failed: python -m unittest (exit 1)", text)

    def test_the_state_says_what_it_omits(self) -> None:
        state = SessionState(
            task_id="t1",
            title="Long",
            session=3,
            actions=[f"action {number}" for number in range(30)],
            commands=[
                {"command": ["python", "-m", "unittest"], "exit_code": 0}
                for _ in range(15)
            ],
            observations=[f"observation {number}" for number in range(6)],
        )
        text = state.to_markdown()
        self.assertEqual(text, state.to_markdown())
        self.assertIn("10 earlier actions omitted", text)
        self.assertIn("5 earlier commands omitted", text)
        self.assertIn("3 earlier observations omitted", text)
        self.assertIn("action 29", text)
        self.assertEqual(text.count("- action 29"), 1)

    def test_a_long_observation_is_a_bounded_reference(self) -> None:
        observation = "OBSERVATION-START-" + (
            "o" * 20_000
        ) + "-OBSERVATION-TAIL"
        state = SessionState(
            task_id="t1",
            title="Long",
            session=1,
            observations=[observation],
        )
        text = state.to_markdown()
        self.assertNotIn(observation, text)
        self.assertNotIn("o" * 100, text)
        self.assertIn(f"{len(observation)} chars", text)
        pages = (len(observation) + 8_000 - 1) // 8_000
        self.assertIn(f"{pages} page(s)", text)
        self.assertIn("context_page", text)
        self.assertIn("run record", text)
        self.assertIn('"key": "obs-1"', text)
        self.assertNotIn("observation-1", text)
        compact = state.to_markdown(max_tokens=300)
        self.assertLessEqual(count_tokens(compact), 500)
        self.assertIn("long observation", compact)
        self.assertNotIn("o" * 100, compact)

    def test_a_long_observation_is_carried_whole(self) -> None:
        observation = "OBSERVATION-START-" + (
            "o" * 20_000
        ) + "-OBSERVATION-TAIL"
        state = SessionState(
            task_id="t1",
            title="Long",
            session=1,
            observations=[observation],
        )
        text = state.to_markdown()
        self.assertNotIn(observation, text)
        self.assertNotIn("truncated", text)
        self.assertIn(f"{len(observation)} chars", text)
        pages = (len(observation) + 8_000 - 1) // 8_000
        self.assertIn(f"{pages} page(s)", text)
        self.assertIn("context_page", text)
        self.assertIn("run record", text)

    def test_state_is_bounded(self) -> None:
        state = SessionState(
            task_id="t1",
            title="Long",
            session=1,
            observations=["x" * 5000] * 10,
        )
        text = state.to_markdown(max_tokens=300)
        self.assertLessEqual(count_tokens(text), 500)
        self.assertNotIn("x" * 5000, text)

    def test_handoff_prompt_asks_to_continue(self) -> None:
        state = SessionState(task_id="t1", title="Task", session=1)
        prompt = handoff_prompt(state)
        self.assertIn("SESSION HANDOFF", prompt)
        self.assertIn("Continue", prompt)


if __name__ == "__main__":
    unittest.main()
