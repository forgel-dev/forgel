from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from forgel.artifacts import write_text
from forgel.environment import (
    Environment,
    parse_environment,
    render_environment,
)
from forgel.layout import ProjectLayout
from forgel.model import ScriptedModelClient
from forgel.release_train import (
    _recorded_failures,
    _run_program_e2e,
    _run_program_units,
)
from forgel.task_qa import _qa_checks


class ScenarioScopeTest(unittest.TestCase):
    def test_the_contract_parses_named_scenarios(self) -> None:
        text = (
            render_environment(
                Environment(image="python:3.12-slim", e2e=("python check.py",))
            )
            + 'e2e_scenarios:\n  - "python check.py :: first,second"\n'
        )
        environment = parse_environment(text, source="test")
        self.assertEqual(
            environment.scenarios("python check.py"),
            ("first", "second"),
        )

    def test_a_task_runs_only_its_scenarios(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            layout = ProjectLayout(root=root, kind="legacy")
            environment = Environment(
                image="python:3.12-slim",
                e2e=("python check.py",),
                e2e_scenarios=(
                    ("python check.py", ("first", "second")),
                ),
            )
            executable, _review = _qa_checks(
                layout,
                environment,
                {
                    "e2e": [
                        {
                            "command": "python check.py",
                            "scenarios": ["second"],
                        }
                    ]
                },
                "",
            )
            e2e = [
                item
                for item in executable
                if item.get("scope") == "e2e"
            ]
            self.assertEqual(len(e2e), 1)
            self.assertEqual(
                e2e[0]["command"],
                "env FORGEL_E2E_SCENARIOS=second python check.py",
            )

    def test_a_task_without_a_scope_runs_no_e2e(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            layout = ProjectLayout(
                root=Path(tmp), kind="legacy"
            )
            environment = Environment(image="python:3.12-slim", e2e=("python check.py",))
            executable, _review = _qa_checks(
                layout, environment, {"e2e": []}, ""
            )
            self.assertFalse(
                [
                    item
                    for item in executable
                    if item.get("scope") == "e2e"
                ]
            )


class AuditUnitTest(unittest.TestCase):
    def test_the_audit_runs_every_declared_unit_suite_whole(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            layout = ProjectLayout(root=root, kind="legacy")
            layout.repo_path("main").mkdir(parents=True, exist_ok=True)
            (root / "project.json").write_text(
                json.dumps(
                    {
                        "repos": [
                            {
                                "id": "main",
                                "role": "application",
                                "provider": "local",
                                "url": "",
                                "depends_on": [],
                                "test": [
                                    "python -c \"print('first')\"",
                                    "python -c \"import sys; sys.exit(3)\"",
                                ],
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            text, failures = _run_program_units(
                layout, ScriptedModelClient([]), lambda _m: None
            )
            self.assertIn("exit 0", text)
            self.assertIn("first", text)
            self.assertIn("exit 3", text)
            self.assertEqual(len(failures), 1)
            self.assertEqual(failures[0][1], 3)

    def test_the_audit_recovers_a_recorded_failure_from_the_run_output(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            layout = ProjectLayout(root=root, kind="legacy")
            layout.repo_path("main").mkdir(parents=True, exist_ok=True)
            (root / "project.json").write_text(
                json.dumps(
                    {
                        "repos": [
                            {
                                "id": "main",
                                "role": "application",
                                "provider": "local",
                                "url": "",
                                "depends_on": [],
                                "test": [
                                    "python -c \"import sys; sys.exit(3)\""
                                ],
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            text, failures = _run_program_units(
                layout, ScriptedModelClient([]), lambda _m: None
            )
            recorded = _recorded_failures(text, "unit")
            self.assertEqual(len(recorded), len(failures))
            self.assertEqual(recorded[0]["kind"], "unit")
            self.assertEqual(recorded[0]["command"], failures[0][0])
            self.assertEqual(recorded[0]["exit_code"], 3)


class AuditE2ETest(unittest.TestCase):
    def test_the_audit_runs_every_declared_command_whole(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            layout = ProjectLayout(root=root, kind="legacy")
            write_text(
                layout.control / "environment.yaml",
                render_environment(
                    Environment(
                        image="python:3.12-slim",
                        e2e=(
                            "python -c \"print('first')\"",
                            "python -c \"import sys; sys.exit(3)\"",
                        )
                    )
                ),
            )
            text, failures = _run_program_e2e(
                layout, ScriptedModelClient([]), lambda _m: None
            )
            self.assertIn("exit 0", text)
            self.assertIn("first", text)
            self.assertIn("exit 3", text)
            self.assertEqual(len(failures), 1)
            self.assertEqual(failures[0][1], 3)

    def test_the_audit_recovers_a_recorded_e2e_failure_from_the_run_output(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            layout = ProjectLayout(root=root, kind="legacy")
            write_text(
                layout.control / "environment.yaml",
                render_environment(
                    Environment(
                        image="python:3.12-slim",
                        e2e=(
                            "python -c \"import sys; sys.exit(3)\"",
                        ),
                    )
                ),
            )
            text, failures = _run_program_e2e(
                layout, ScriptedModelClient([]), lambda _m: None
            )
            recorded = _recorded_failures(text, "e2e")
            self.assertEqual(len(recorded), len(failures))
            self.assertEqual(recorded[0]["kind"], "e2e")
            self.assertEqual(recorded[0]["command"], failures[0][0])
            self.assertEqual(recorded[0]["exit_code"], 3)


if __name__ == "__main__":
    unittest.main()
