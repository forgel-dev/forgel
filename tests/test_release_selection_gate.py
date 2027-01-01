"""The release selection scenarios' declaration, selection and criteria order.

These checks keep the declared scenario set in step with the scenarios the
release gate can execute, keep a scenario selection ordered and strict, and
verify the deterministic criteria chooser and model-role responses the
scenarios rely on.
"""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "e2e"))

import run_release_session_e2e as driver  # noqa: E402
from forgel.environment import load_environment  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402


class ScenarioDeclarationTest(unittest.TestCase):
    """The declared scenarios match the scenarios the release gate runs."""

    def _declared(self) -> tuple[str, ...]:
        environment = load_environment(ProjectLayout.detect(ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        declared: list[str] = []
        for command in environment.commands("e2e"):
            if "run_release_session_e2e.py" in str(command):
                declared.extend(environment.scenarios(str(command)))
        return tuple(declared)

    def test_the_declaration_matches_the_gate_scenarios_in_order(self) -> None:
        self.assertEqual(self._declared(), driver.SCENARIOS)

    def test_every_declared_scenario_is_executable(self) -> None:
        self.assertIn(driver.RELEASE_LIFECYCLE_SCENARIO, driver.SCENARIOS)
        for name in driver.SCENARIOS:
            with self.subTest(scenario=name):
                if name == driver.RELEASE_LIFECYCLE_SCENARIO:
                    continue
                self.assertTrue(callable(driver.SCENARIO_RUNNERS.get(name)))

    def test_the_declaration_names_the_selection_behaviours(self) -> None:
        declared = set(self._declared())
        self.assertTrue(
            {
                "selection_none",
                "selection_single_planned",
                "selection_single_roadmap",
                "selection_multi_releases",
                "selection_multi_roadmap",
                "selection_release_and_roadmap",
                "selection_criterion_dependency",
                "selection_criterion_continuation",
                "selection_criterion_importance",
                "roadmap_activation",
                "version_timing_at_start",
            }
            <= declared
        )

    def test_the_declaration_names_the_owner_message_behaviours(self) -> None:
        declared = set(self._declared())
        self.assertTrue(
            {
                "owner_message_step_boundary",
                "owner_message_other_agent",
                "owner_message_planning",
                "owner_message_quality_verification",
                "owner_message_review",
                "owner_message_release_audit",
                "owner_message_release_finalization",
                "owner_message_sizing",
                "owner_message_product",
                "owner_message_requirements_gate",
                "owner_message_review_gate",
                "owner_message_selection",
                "owner_message_task_respec",
                "owner_message_confined_replan",
                "owner_message_roadmap_request",
                "owner_message_new_request",
                "owner_message_planned_release_request",
                "owner_message_paused_release_request",
                "owner_message_between_tasks_request",
                "owner_message_after_finished_release",
                "owner_message_after_stopped_release",
                "owner_message_work_actions",
            }
            <= declared
        )


class ScenarioSelectionTest(unittest.TestCase):
    """A selection keeps its order and an empty one is the whole set."""

    def test_an_empty_selection_is_the_whole_declared_set(self) -> None:
        self.assertEqual(
            driver.scenario_selection(""), list(driver.SCENARIOS)
        )

    def test_a_selection_sets_the_order_it_runs_in(self) -> None:
        self.assertEqual(
            driver.scenario_selection(
                "selection_none,version_timing_at_start,selection_none"
            ),
            ["selection_none", "version_timing_at_start"],
        )

    def test_an_unknown_scenario_is_refused(self) -> None:
        with self.assertRaises(driver.ScenarioSelectionError) as caught:
            driver.scenario_selection("selection_none,no_such_scenario")
        self.assertIn("no_such_scenario", str(caught.exception))


class CriteriaChooserTest(unittest.TestCase):
    """The owner's criteria decide in priority order, then queue order."""

    def test_dependency_free_comes_first(self) -> None:
        chosen, criterion = driver.choose_offered(
            [
                {"id": "a", "title": "Dependent", "depends_on": ["x"], "queue_position": 1},
                {"id": "b", "title": "Independent", "queue_position": 2},
            ]
        )
        self.assertEqual(chosen["id"], "b")
        self.assertEqual(criterion, "dependency-free")

    def test_direct_continuation_comes_next(self) -> None:
        chosen, criterion = driver.choose_offered(
            [
                {"id": "a", "title": "Fresh", "queue_position": 1},
                {
                    "id": "b",
                    "title": "Continues",
                    "continues": "Earlier work",
                    "queue_position": 2,
                },
            ]
        )
        self.assertEqual(chosen["id"], "b")
        self.assertEqual(criterion, "direct continuation")

    def test_importance_comes_next(self) -> None:
        chosen, criterion = driver.choose_offered(
            [
                {"id": "a", "importance": "low", "queue_position": 1},
                {"id": "b", "importance": "high", "queue_position": 2},
            ]
        )
        self.assertEqual(chosen["id"], "b")
        self.assertEqual(criterion, "importance")

    def test_queue_order_breaks_a_full_tie(self) -> None:
        chosen, criterion = driver.choose_offered(
            [
                {"id": "a", "queue_position": 1},
                {"id": "b", "queue_position": 2},
            ]
        )
        self.assertEqual(chosen["id"], "a")
        self.assertEqual(criterion, "queue order")

    def test_an_earlier_criterion_beats_a_later_one(self) -> None:
        chosen, criterion = driver.choose_offered(
            [
                {"id": "a", "depends_on": ["x"], "queue_position": 1},
                {
                    "id": "b",
                    "continues": "Earlier work",
                    "importance": "low",
                    "queue_position": 2,
                },
                {"id": "c", "importance": "high", "queue_position": 3},
            ]
        )
        self.assertEqual(chosen["id"], "b")
        self.assertEqual(criterion, "direct continuation")


class BridgeResponseTest(unittest.TestCase):
    """The bridge answers the selection and planning roles deterministically."""

    def test_the_offered_candidates_are_read_from_the_prompt(self) -> None:
        offered = [
            {"id": "release:20260101000000_first", "title": "First"},
            {"id": "roadmap:1:next", "title": "Next"},
        ]
        prompt = (
            "State: no release is active.\n\n"
            "The offered candidates, in queue order:\n"
            + json.dumps(offered, indent=2)
            + "\n\nChoose one offered candidate by applying the criteria in "
            "priority order."
        )
        self.assertEqual(driver.offered_candidates(prompt), offered)

    def test_the_selection_answer_names_the_offered_candidate(self) -> None:
        offered = [
            {"id": "release:one", "depends_on": ["x"], "queue_position": 1},
            {"id": "release:two", "queue_position": 2},
        ]
        prompt = (
            "The offered candidates, in queue order:\n"
            + json.dumps(offered)
            + "\n\nChoose one offered candidate by applying the criteria in "
            "priority order."
        )
        answer = json.loads(driver._selection_response(prompt))
        self.assertEqual(answer["candidate"], "release:two")
        self.assertEqual(answer["criterion"], "dependency-free")

    def test_the_planner_answer_carries_the_recorded_description(self) -> None:
        description = "The recorded roadmap entry description."
        prompt = (
            driver.PLANNER_GOAL_PREFIX
            + description
            + "\n\nReal conversation history:\n(no conversation)\n\n"
        )
        answer = json.loads(driver._planner_response(prompt))
        self.assertEqual(
            answer["tasks"][0]["summary"], description
        )

    def test_the_criteria_order_is_read_from_the_system_prompt(self) -> None:
        system = (
            "Selection criteria, in priority order:\n"
            "1. dependency-free\n2. direct continuation\n"
            "3. importance\n4. queue order\n"
        )
        self.assertTrue(driver.criteria_in_order(system))
        self.assertFalse(
            driver.criteria_in_order(
                "1. queue order\n2. dependency-free\n3. direct "
                "continuation\n4. importance\n"
            )
        )


if __name__ == "__main__":
    unittest.main()
