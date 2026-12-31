"""The cleaned command surface scenario's declaration and failure surface.

The scenario drives the real interactive engine console and the real engine
command line from a real terminal, and proves the cleaned command surface:
the console's help, offering and accepted commands agree, deploy is absent and
refused on the command line and in the console, the chat agent offers only
executable actions, and the controlling agent refuses an unknown or obsolete
operation without rework. These checks keep that scenario in the declared
release-work set, keep it selectable on its own, and verify that every
regression the scenario must catch turns its named property red.
"""

from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "e2e"))

import run_release_session_e2e as driver  # noqa: E402
from forgel.environment import load_environment  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402

SCENARIO = "command_surface"


def _sample_observed() -> dict:
    handled = ["/cost", "/exit", "/help", "/quit"]
    return {
        "terminal_attached": True,
        "console_interactive": True,
        "handled_commands": list(handled),
        "help_commands": list(handled),
        "completion_commands": list(handled),
        "console_help_text": "/help  show this help\n/cost  show spend\n",
        "console_reachability": {name: True for name in handled},
        "console_reachability_notes": [],
        "console_refusals": {
            "/deploy": {"refused": True, "state_unchanged": True},
            "/accept": {"refused": True, "state_unchanged": True},
        },
        "cli_listing_text": "Available operations:\n  adopt, chat, doctor\n",
        "cli_listing": ["adopt", "chat", "doctor"],
        "cli_vocabulary": ["adopt", "chat", "doctor", "version"],
        "cli_help_text": "usage: forgel {adopt,chat,doctor} ...\n",
        "cli_help_listing": ["adopt", "chat", "doctor"],
        "cli_deploy": {
            "exit": 2,
            "refused": True,
            "choose_from": ["adopt", "chat", "doctor"],
            "state_unchanged": True,
        },
        "doctor": {
            "exit": 1,
            "removed_present": [],
            "unknown_mentions": [],
        },
        "chat_executable_actions": ["plan", "status", "task_rework"],
        "chat_offered_actions": ["plan", "status", "task_rework"],
        "chat_declaration_names": [
            "context_page",
            "plan",
            "read_file",
            "status",
            "task_rework",
        ],
        "chat_executable_vocabulary": [
            "context_page",
            "plan",
            "read_file",
            "status",
            "task_rework",
        ],
        "chat_removed_action": {
            "refused": True,
            "not_performed": True,
            "task_state_unchanged": True,
        },
        "controller_offered_operations": ["rework", "task_retry"],
        "controller_known_operations": ["rework", "task_retry"],
        "controller_offered_consistent": True,
        "controller_unknown": {
            "refused": True,
            "no_rework": True,
            "task_state_unchanged": True,
            "release_status_unchanged": True,
        },
        "controller_accept": {
            "refused": True,
            "no_rework": True,
            "task_state_unchanged": True,
            "release_status_unchanged": True,
        },
    }


PROPERTIES = (
    driver.PROPERTY_TERMINAL,
    driver.PROPERTY_CONSOLE_SETS,
    driver.PROPERTY_CONSOLE_REACHABLE,
    driver.PROPERTY_CONSOLE_REMOVED,
    driver.PROPERTY_CLI_DEPLOY,
    driver.PROPERTY_CLI_EXISTING,
    driver.PROPERTY_CHAT_ACTIONS,
    driver.PROPERTY_CONTROLLER,
)


class CommandSurfaceDeclarationTest(unittest.TestCase):
    """The scenario belongs to the declared release-work set."""

    def _environment(self):
        environment = load_environment(ProjectLayout.detect(ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        return environment

    def test_the_scenario_is_declared_with_the_release_work_set(self) -> None:
        environment = self._environment()
        declared: list[str] = []
        for command in environment.commands("e2e"):
            if "run_release_session_e2e.py" in str(command):
                declared.extend(environment.scenarios(str(command)))
        self.assertIn(SCENARIO, declared)
        self.assertEqual(tuple(declared), driver.SCENARIOS)

    def test_the_scenario_adds_no_separate_declared_run(self) -> None:
        environment = self._environment()
        declaring = [
            str(command)
            for command in environment.commands("e2e")
            if SCENARIO in environment.scenarios(str(command))
        ]
        self.assertEqual(len(declaring), 1)
        self.assertIn("run_release_session_e2e.py", declaring[0])

    def test_the_scenario_is_selectable_and_runnable(self) -> None:
        self.assertTrue(callable(driver.SCENARIO_RUNNERS.get(SCENARIO)))
        self.assertEqual(
            driver.scenario_selection(
                "command_surface,confined_replan,command_surface"
            ),
            ["command_surface", "confined_replan"],
        )
        self.assertIn(SCENARIO, driver.SCENARIOS)


class CommandSurfaceFactsTest(unittest.TestCase):
    """Each regression the scenario must catch turns its property red."""

    def test_the_baseline_observations_hold_every_property(self) -> None:
        facts = driver.command_surface_facts(_sample_observed())
        self.assertEqual(set(facts), set(PROPERTIES))
        self.assertTrue(all(facts.values()), facts)

    def test_details_name_the_observations(self) -> None:
        details = driver.command_surface_details(_sample_observed())
        self.assertEqual(set(details), set(PROPERTIES))
        for name in PROPERTIES:
            self.assertTrue(details[name].strip(), name)

    def test_a_non_terminal_console_fails_the_terminal_property(self) -> None:
        observed = _sample_observed()
        observed["terminal_attached"] = False
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_TERMINAL])

    def test_a_command_missing_from_completion_fails_the_set_property(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["completion_commands"] = ["/cost", "/exit", "/help"]
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CONSOLE_SETS])
        details = driver.command_surface_details(observed)
        self.assertIn(
            "missing from completion: /quit",
            details[driver.PROPERTY_CONSOLE_SETS],
        )

    def test_a_removed_console_command_in_help_fails_the_set_property(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["help_commands"] = sorted(
            set(observed["help_commands"]) | {"/deploy"}
        )
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CONSOLE_SETS])

    def test_a_command_answered_as_unknown_fails_the_reachable_property(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["console_reachability"]["/help"] = False
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CONSOLE_REACHABLE])

    def test_a_removed_console_command_changing_state_fails_the_property(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["console_refusals"]["/deploy"]["state_unchanged"] = False
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CONSOLE_REMOVED])

    def test_a_removed_console_command_not_refused_fails_the_property(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["console_refusals"]["/accept"]["refused"] = False
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CONSOLE_REMOVED])

    def test_deploy_in_the_command_listing_fails_the_deploy_property(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["cli_listing"] = sorted(
            set(observed["cli_listing"]) | {"deploy"}
        )
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CLI_DEPLOY])

    def test_deploy_in_the_diagnostic_fails_the_deploy_property(self) -> None:
        observed = _sample_observed()
        observed["doctor"]["removed_present"] = ["deploy"]
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CLI_DEPLOY])

    def test_an_accepted_deploy_request_fails_the_deploy_property(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["cli_deploy"]["refused"] = False
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CLI_DEPLOY])

    def test_a_deploy_request_changing_state_fails_the_deploy_property(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["cli_deploy"]["state_unchanged"] = False
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CLI_DEPLOY])

    def test_a_listing_name_that_does_not_exist_fails_the_existing_property(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["cli_listing"] = sorted(
            set(observed["cli_listing"]) | {"ghost"}
        )
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CLI_EXISTING])
        details = driver.command_surface_details(observed)
        self.assertIn(
            "listing names not existing: ghost",
            details[driver.PROPERTY_CLI_EXISTING],
        )

    def test_a_help_name_not_listed_fails_the_existing_property(self) -> None:
        observed = _sample_observed()
        observed["cli_help_listing"] = sorted(
            set(observed["cli_help_listing"]) | {"ghost"}
        )
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CLI_EXISTING])

    def test_a_diagnostic_mentioning_a_missing_command_fails(self) -> None:
        observed = _sample_observed()
        observed["doctor"]["unknown_mentions"] = ["ghost"]
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CLI_EXISTING])

    def test_a_missing_diagnostic_observation_fails_the_cli_properties(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["doctor"] = {}
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CLI_DEPLOY])
        self.assertFalse(facts[driver.PROPERTY_CLI_EXISTING])

    def test_a_removed_chat_action_offered_fails_the_chat_property(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["chat_offered_actions"] = sorted(
            set(observed["chat_offered_actions"]) | {"accept"}
        )
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CHAT_ACTIONS])

    def test_an_executable_chat_action_not_offered_fails_the_property(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["chat_offered_actions"] = ["plan", "status"]
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CHAT_ACTIONS])

    def test_a_performed_removed_action_fails_the_chat_property(self) -> None:
        observed = _sample_observed()
        observed["chat_removed_action"]["not_performed"] = False
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CHAT_ACTIONS])

    def test_the_obsolete_accept_operation_offered_fails_the_controller(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["controller_offered_operations"] = sorted(
            set(observed["controller_offered_operations"]) | {"accept"}
        )
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CONTROLLER])

    def test_the_unknown_operation_performing_rework_fails(self) -> None:
        observed = _sample_observed()
        observed["controller_unknown"]["no_rework"] = False
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CONTROLLER])

    def test_the_accept_operation_refused_without_rework(self) -> None:
        observed = _sample_observed()
        observed["controller_accept"]["task_state_unchanged"] = False
        facts = driver.command_surface_facts(observed)
        self.assertFalse(facts[driver.PROPERTY_CONTROLLER])

    def test_each_property_names_itself_in_its_detail(self) -> None:
        observed = copy.deepcopy(_sample_observed())
        observed["console_phase_error"] = "AssertionError: broken console"
        details = driver.command_surface_details(observed)
        self.assertIn(
            "broken console", details[driver.PROPERTY_CONSOLE_SETS]
        )


if __name__ == "__main__":
    unittest.main()
