from __future__ import annotations

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any, Sequence
from unittest import mock

from forgel import adopt_layout
from forgel.environment import load_environment
from forgel.layout import ProjectLayout
from forgel.native_tools import ActionDeclaration
from forgel.model import ModelMessage

REPO_ROOT = Path(__file__).resolve().parents[1]


def _driver(name: str) -> Any:
    path = REPO_ROOT / "tests" / "e2e" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"forgel_e2e_{name}", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class ConvertedRolesScenarioTest(unittest.TestCase):
    def setUp(self) -> None:
        self.driver = _driver("run_planner_gates_native_e2e")

    def test_the_converted_roles_scenario_is_declared_in_the_e2e_set(
        self,
    ) -> None:
        environment = load_environment(ProjectLayout.detect(REPO_ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        declared: dict[str, set[str]] = {}
        for command, names in environment.e2e_scenarios:
            declared.setdefault(command, set()).update(names)
        commands = [
            command
            for command in declared
            if "run_planner_gates_native_e2e.py" in command
        ]
        self.assertTrue(commands)
        for command in commands:
            self.assertIn(
                "converted_roles_native_tools", declared[command]
            )
        self.assertIn(
            "converted_roles_native_tools", self.driver.SCENARIOS
        )
        self.assertEqual(
            self.driver.scenario_selection("converted_roles_native_tools"),
            ["converted_roles_native_tools"],
        )

    def test_the_converted_roles_adoption_check_is_green(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            checks = self.driver._converted_adoption(Path(tmp))
        self.assertTrue(checks)
        self.assertTrue(all(ok for _name, ok, _detail in checks), checks)

    def test_a_removed_native_declaration_turns_the_check_red(self) -> None:
        empty = ActionDeclaration([])
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(
            adopt_layout, "adoption_declaration", return_value=empty
        ):
            checks = self.driver._converted_adoption(Path(tmp))
        self.assertTrue(checks)
        self.assertFalse(
            all(ok for _name, ok, _detail in checks), checks
        )

    def test_accepting_markup_or_fixed_json_while_native_is_available_is_red(
        self,
    ) -> None:
        from forgel import native_tools

        def text_only(
            client: Any,
            messages: Sequence[ModelMessage],
            declaration: Any,
            rule: Any,
            dispatch: Any,
            model: str | None = None,
        ) -> Any:
            return native_tools._run_text_decision(
                client,
                list(messages),
                declaration,
                declaration.decision_names,
                rule,
                dispatch,
                model,
            )

        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(
            adopt_layout, "run_decision", side_effect=text_only
        ):
            checks = self.driver._converted_adoption(Path(tmp))
        self.assertTrue(checks)
        self.assertFalse(
            all(ok for _name, ok, _detail in checks), checks
        )


if __name__ == "__main__":
    unittest.main()
