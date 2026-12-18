"""The confined replan real-run scenario's declaration and failure surface.

The scenario runs the real studio to replan an active release with the owner's
added requirement. These checks keep that scenario in the already declared
release-work set, keep it executable on its own, and verify that every
regression the scenario must catch turns its observed facts red.
"""

from __future__ import annotations

import copy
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

SCENARIO = "confined_replan"


class ConfinedReplanDeclarationTest(unittest.TestCase):
    """The confined replan scenario belongs to the declared release-work set."""

    def _environment(self):
        environment = load_environment(ProjectLayout.detect(ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        return environment

    def _declared(self) -> tuple[str, ...]:
        environment = self._environment()
        declared: list[str] = []
        for command in environment.commands("e2e"):
            if "run_release_session_e2e.py" in str(command):
                declared.extend(environment.scenarios(str(command)))
        return tuple(declared)

    def test_the_confined_replan_scenario_is_declared_with_the_release_work_set(
        self,
    ) -> None:
        declared = self._declared()
        self.assertIn(SCENARIO, declared)
        self.assertEqual(declared, driver.SCENARIOS)

    def test_the_scenario_adds_no_separate_declared_run(self) -> None:
        environment = self._environment()
        declaring = [
            str(command)
            for command in environment.commands("e2e")
            if SCENARIO in environment.scenarios(str(command))
        ]
        self.assertEqual(len(declaring), 1)
        self.assertIn("run_release_session_e2e.py", declaring[0])

    def test_the_confined_replan_scenario_is_executable_and_selectable(
        self,
    ) -> None:
        self.assertTrue(callable(driver.SCENARIO_RUNNERS.get(SCENARIO)))
        self.assertEqual(
            driver.scenario_selection(
                "confined_replan,selection_none,confined_replan"
            ),
            ["confined_replan", "selection_none"],
        )

    def test_the_scripted_planner_answer_carries_the_added_requirement_only_when_asked(
        self,
    ) -> None:
        carried = json.loads(
            driver._confined_plan_response(
                "The owner added: " + driver.CONFINED_REPLAN_ADDED
            )
        )
        missing = json.loads(
            driver._confined_plan_response("Plan the existing release.")
        )
        carried_text = json.dumps(carried)
        missing_text = json.dumps(missing)
        self.assertIn(driver.CONFINED_REPLAN_ADDED, carried_text)
        self.assertNotIn(driver.CONFINED_REPLAN_ADDED, missing_text)


class ConfinedReplanFactsTest(unittest.TestCase):
    """Each regression the scenario must catch turns its observed facts red."""

    def _before(self) -> dict[str, object]:
        return {
            "description": {
                "goal": "A small local tool with a command palette.",
                "stacks": [{"name": "Python", "parts": ["tool"]}],
                "repositories": [
                    {
                        "id": "main",
                        "role": "application",
                        "function": "The local tool.",
                    }
                ],
                "decisions": [
                    {
                        "id": "D-001",
                        "decision": "Keep the work local to one release.",
                        "source": "owner message",
                        "supersedes": "",
                    }
                ],
                "decisions_doc": "# User Decisions\n",
            },
            "roadmap": {
                "milestones": [
                    {
                        "title": "Add the plugin marketplace",
                        "status": "recorded later release",
                        "release": "",
                        "functionality": "A marketplace that installs plugins.",
                        "request_digest": "other-request-digest",
                    }
                ]
            },
            "sizing": {
                "kind": "several_releases",
                "request_digest": "other-request-digest",
                "releases": [
                    {
                        "title": "Add the plugin marketplace",
                        "functionality": "A marketplace that installs plugins.",
                    }
                ],
            },
            "releases": {
                "20260101000000_other_release": {
                    "release.json": '{"id": "20260101000000_other_release"}',
                    "plan.md": "# Release plan other\n",
                }
            },
            "tasks": {
                "other_task": {
                    "id": "other_task",
                    "release_id": "20260101000000_other_release",
                    "status": "pending",
                }
            },
            "requests": {
                "20260101000000_other_request.md": (
                    "# Other request\n\n- Keep this unchanged.\n"
                )
            },
        }

    def _facts(
        self,
        before: dict[str, object],
        after: dict[str, object] | None = None,
        **overrides: object,
    ) -> dict[str, bool]:
        arguments: dict[str, object] = {
            "added": driver.CONFINED_REPLAN_ADDED,
            "release": {
                "id": "20260103000000_active_release",
                "plan_id": "20260104000000_plan",
                "status": "planned",
            },
            "plan_text": (
                "# Plan\n\n- summary: Deliver the added requirement to "
                + driver.CONFINED_REPLAN_ADDED
                + ".\n"
            ),
            "task_texts": [
                "Show the recent commands in the palette\nDeliver the added "
                "requirement to " + driver.CONFINED_REPLAN_ADDED + "."
            ],
            "sizing_prompts": 0,
            "outcome_completed": True,
            "answer": "Release 20260103000000_active_release replanned.",
        }
        arguments.update(overrides)
        return driver.confined_replan_facts(
            before,
            copy.deepcopy(before) if after is None else after,
            **arguments,  # type: ignore[arg-type]
        )

    def test_an_unchanged_confined_replan_passes_every_fact(self) -> None:
        facts = self._facts(self._before())
        self.assertTrue(all(facts.values()), facts)

    def test_a_volume_sizing_run_fails_the_scenario(self) -> None:
        facts = self._facts(self._before(), sizing_prompts=1)
        self.assertFalse(facts["no volume sizing step ran"])

    def test_a_changed_sizing_record_fails_the_scenario(self) -> None:
        before = self._before()
        after = copy.deepcopy(before)
        after["sizing"]["releases"].append(
            {"title": "Replanned", "functionality": "Added work."}
        )
        facts = self._facts(before, after)
        self.assertFalse(facts["the sizing of other requests is unchanged"])

    def test_a_changed_other_request_requirement_fails_the_scenario(self) -> None:
        before = self._before()
        after = copy.deepcopy(before)
        after["requests"]["20260101000000_other_request.md"] = (
            "# Other request\n\n- Changed.\n"
        )
        facts = self._facts(before, after)
        self.assertFalse(facts["the sizing of other requests is unchanged"])

    def test_a_changed_roadmap_fails_the_scenario(self) -> None:
        before = self._before()
        after = copy.deepcopy(before)
        after["roadmap"]["milestones"].append(
            {"title": "Added during replan", "functionality": "New work."}
        )
        facts = self._facts(before, after)
        self.assertFalse(facts["the roadmap is unchanged"])

    def test_a_changed_product_description_fails_the_scenario(self) -> None:
        before = self._before()
        after = copy.deepcopy(before)
        after["description"]["goal"] = "A different goal."
        facts = self._facts(before, after)
        self.assertFalse(facts["the product description is unchanged"])

    def test_a_changed_product_decision_fails_the_scenario(self) -> None:
        before = self._before()
        after = copy.deepcopy(before)
        after["description"]["decisions"].append(
            {"id": "D-002", "decision": "Added during replan."}
        )
        facts = self._facts(before, after)
        self.assertFalse(facts["the product description is unchanged"])

    def test_a_changed_other_release_record_fails_the_scenario(self) -> None:
        before = self._before()
        after = copy.deepcopy(before)
        after["releases"]["20260101000000_other_release"]["plan.md"] = (
            "# Rewritten plan\n"
        )
        facts = self._facts(before, after)
        self.assertFalse(
            facts["every other release and its tasks are unchanged"]
        )

    def test_a_new_other_release_fails_the_scenario(self) -> None:
        before = self._before()
        after = copy.deepcopy(before)
        after["releases"]["20260105000000_new"] = {
            "release.json": '{"id": "20260105000000_new"}'
        }
        facts = self._facts(before, after)
        self.assertFalse(
            facts["every other release and its tasks are unchanged"]
        )

    def test_a_changed_other_release_task_fails_the_scenario(self) -> None:
        before = self._before()
        after = copy.deepcopy(before)
        after["tasks"]["other_task"]["status"] = "cancelled"
        facts = self._facts(before, after)
        self.assertFalse(
            facts["every other release and its tasks are unchanged"]
        )

    def test_missing_added_requirement_in_the_plan_fails_the_scenario(self) -> None:
        facts = self._facts(
            self._before(),
            plan_text="# Plan\n\nThe original palette work.\n",
        )
        self.assertFalse(facts["the added requirement is in the new plan"])

    def test_missing_added_requirement_in_the_plan_tasks_fails_the_scenario(
        self,
    ) -> None:
        facts = self._facts(
            self._before(),
            task_texts=["Add the command palette\nList every command."],
        )
        self.assertFalse(facts["the added requirement is in the new plan"])

    def test_a_missing_recorded_plan_fails_the_scenario(self) -> None:
        facts = self._facts(
            self._before(),
            release={
                "id": "20260103000000_active_release",
                "plan_id": "",
                "status": "planned",
            },
        )
        self.assertFalse(facts["the added requirement is in the new plan"])

    def test_an_unstated_replan_fails_the_scenario(self) -> None:
        facts = self._facts(
            self._before(),
            outcome_completed=False,
            answer="The model did not answer.",
        )
        self.assertFalse(facts["the owner's replan was carried out and stated"])


if __name__ == "__main__":
    unittest.main()
