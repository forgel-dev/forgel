"""The configuration and broken-pair scenarios of the real-terminal gate.

These checks keep the two new scenarios declared and executable, keep the
locally reachable stand-in answering the engine's request with a real
credential refusal, and keep the observed setting window reading the value row
beside its closing notice.
"""

from __future__ import annotations

import sys
import unittest
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "e2e"))

from forgel.environment import load_environment  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from run_client_terminal_e2e import (  # noqa: E402
    CONFIG_SETTING,
    ISOLATED_DAEMON_SCENARIOS,
    SCENARIOS,
    RefusingModelEndpoint,
    Steps,
    scenario_selection,
)


class ConfigurationScenarioDeclarationTest(unittest.TestCase):
    """Both new scenarios are named, selectable and executable steps."""

    def _declared(self) -> tuple[str, ...]:
        environment = load_environment(ProjectLayout.detect(ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        declared: list[str] = []
        for command in environment.commands("e2e"):
            if "run_client_terminal_e2e.py" in str(command):
                declared.extend(environment.scenarios(str(command)))
        return tuple(declared)

    def test_both_scenarios_are_declared_in_order(self) -> None:
        for name in ("configuration_lifecycle", "broken_key_endpoint"):
            with self.subTest(scenario=name):
                self.assertIn(name, SCENARIOS)
                self.assertIn(name, self._declared())
                self.assertTrue(callable(getattr(Steps, name, None)))
        self.assertEqual(self._declared(), SCENARIOS)

    def test_each_scenario_is_selected_on_its_own_and_in_another_order(self) -> None:
        self.assertEqual(
            scenario_selection("configuration_lifecycle"),
            ["configuration_lifecycle"],
        )
        self.assertEqual(
            scenario_selection("broken_key_endpoint,configuration_lifecycle"),
            ["broken_key_endpoint", "configuration_lifecycle"],
        )

    def test_the_configuration_scenario_manages_its_daemon_lifecycle(self) -> None:
        self.assertIn("configuration_lifecycle", ISOLATED_DAEMON_SCENARIOS)
        self.assertNotIn("broken_key_endpoint", ISOLATED_DAEMON_SCENARIOS)


class RefusingEndpointTest(unittest.TestCase):
    """The local stand-in really answers the request with a refusal."""

    def test_it_refuses_a_model_request_with_unauthorized(self) -> None:
        endpoint = RefusingModelEndpoint()
        endpoint.start()
        try:
            self.assertTrue(endpoint.address.startswith("http://127.0.0.1:"))
            self.assertTrue(endpoint.address.endswith("/v1"))
            request = urllib.request.Request(
                endpoint.address + "/chat/completions",
                data=b'{"model": "test"}',
                headers={
                    "Content-Type": "application/json",
                    "Authorization": "Bearer presented-key",
                },
                method="POST",
            )
            with self.assertRaises(urllib.error.HTTPError) as caught:
                urllib.request.urlopen(request, timeout=10)
            error = caught.exception
            self.assertEqual(error.code, 401)
            error.close()
            self.assertEqual(len(endpoint.requests), 1)
            recorded = endpoint.requests[0]
            self.assertEqual(recorded["method"], "POST")
            self.assertTrue(str(recorded["path"]).endswith("/chat/completions"))
            self.assertEqual(
                recorded["authorization"], "Bearer presented-key"
            )
            self.assertEqual(recorded["answered"], 401)
        finally:
            endpoint.stop()


class SettingWindowTest(unittest.TestCase):
    """The latest setting window reads the value row above a closing notice."""

    def test_the_value_row_is_kept_when_a_closing_notice_names_the_setting(self) -> None:
        screen = "\n".join(
            [
                "models.retries = 5 (source: default)",
                "description: how many times a failed model request is tried again",
                "scope: engine; secret: no; restart: no",
                "models.retries is no longer stored; the default applies again",
                "state: ready for the next message",
            ]
        )
        window = Steps._latest_window(screen, CONFIG_SETTING)
        self.assertIn("5", window)
        self.assertIn("default", window)
        self.assertIn("no longer stored", window)


if __name__ == "__main__":
    unittest.main()
