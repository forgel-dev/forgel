from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from forgel import e2e_layout, engine_version
from forgel.adopt import extract_control
from forgel.artifacts import write_json, write_text
from forgel.config import Settings
from forgel.environment import (
    Environment,
    EnvironmentError,
    declared_acceptance,
    declared_engine_version,
    load_e2e_environment,
    load_environment,
    verify_installed_engine,
)
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.program_manifest import entries
from forgel.projects import create_project
from forgel.release_train import _run_program_e2e
from forgel.task_qa import run_task_qa
from forgel.tasks import create_task, update_task
from tests import github_support

REPO_ROOT = Path(__file__).resolve().parents[1]


class E2ELayoutTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name)
        self.settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        github_support.isolate_github(self)

    def _linked(self, repos: list[dict]) -> tuple[dict, ProjectLayout]:
        root = self.home / "main"
        (root / ".forgel").mkdir(parents=True)
        write_json(
            root / ".forgel" / "project.json",
            {
                "id": "p1",
                "name": "demo",
                "layout": "linked",
                "mode": "brownfield",
                "repos": repos,
            },
        )
        write_text(root / "README.md", "demo\n")
        subprocess.run(
            ["git", "init", "-q", "-b", "main"],
            cwd=root,
            check=True,
        )
        subprocess.run(
            [
                "git",
                "-c",
                "user.name=T",
                "-c",
                "user.email=t@example.com",
                "add",
                "-A",
            ],
            cwd=root,
            check=True,
        )
        subprocess.run(
            [
                "git",
                "-c",
                "user.name=T",
                "-c",
                "user.email=t@example.com",
                "commit",
                "-q",
                "-m",
                "initial",
            ],
            cwd=root,
            check=True,
        )
        self.ledger.create_project(
            "p1", "demo", "A demo.", str(root)
        )
        project = self.ledger.get_project("p1")
        assert project is not None
        return project, ProjectLayout.detect(root)

    def _separate_control(
        self, repos: list[dict]
    ) -> tuple[dict, ProjectLayout]:
        project, _layout = self._linked(repos)
        root = Path(project["workspace"])
        control = self.home / "control"
        control.mkdir(exist_ok=True)
        subprocess.run(
            ["git", "init", "-q", "-b", "main"],
            cwd=control,
            check=True,
        )
        metadata = json.loads(
            (root / ".forgel" / "project.json").read_text(
                encoding="utf-8"
            )
        )
        metadata["control"] = str(control)
        write_json(root / ".forgel" / "project.json", metadata)
        return project, ProjectLayout.detect(root)

    def test_a_new_e2e_repository_receives_the_launch_declaration(
        self,
    ) -> None:
        project, layout = self._separate_control(
            [
                {"id": "main", "path": ".", "role": "application"},
                {"id": "api", "path": "../api", "role": "backend"},
            ]
        )
        write_text(layout.root / "compose.yaml", "services: {}\n")
        write_text(
            layout.root / "environment.yaml",
            "image: python:3.12-slim\n"
            "services: [compose.yaml]\n"
            "setup:\n"
            "  - python -m pip install -r requirements.txt\n"
            "e2e:\n"
            "  - env PYTHONPATH=src python e2e/check.py\n"
            "  - python e2e/whole.py\n"
            "e2e_scenarios:\n"
            '  - "env PYTHONPATH=src python e2e/check.py :: first,second"\n'
            "e2e_requires: [docker]\n"
            "env:\n"
            "  PYTHONPATH: src\n"
            "  APP_MODE: test\n"
            "ports: [8000]\n"
            'health: "/health"\n',
        )
        kind, entry = e2e_layout.ensure_e2e_location(
            self.settings, self.ledger, project
        )
        self.assertEqual(kind, "repository")
        assert entry is not None
        updated = ProjectLayout.detect(layout.root)
        declaration = load_e2e_environment(updated)
        self.assertIsNotNone(declaration)
        assert declaration is not None
        self.assertEqual(declaration.repo, "e2e")
        self.assertEqual(
            list(declaration.e2e),
            ["python e2e/check.py", "python e2e/whole.py"],
        )
        self.assertEqual(
            declaration.scenarios("python e2e/check.py"),
            ("first", "second"),
        )
        self.assertEqual(list(declaration.e2e_requires), ["docker"])
        self.assertTrue(
            any(
                item.startswith("python -m pip install forgel==")
                for item in declaration.setup
            )
        )
        self.assertNotIn("PYTHONPATH", declaration.env_map)
        self.assertEqual(declaration.env_map.get("APP_MODE"), "test")
        self.assertEqual(declaration.services, ())
        self.assertEqual(declaration.ports, ())
        self.assertEqual(declaration.health, "")
        working = load_environment(updated)
        self.assertIsNotNone(working)
        assert working is not None
        self.assertEqual(working.e2e, ())
        self.assertEqual(working.e2e_scenarios, ())
        self.assertEqual(working.e2e_requires, ())
        self.assertEqual(
            working.setup,
            ("python -m pip install -r requirements.txt",),
        )
        self.assertEqual(working.services, ("compose.yaml",))
        self.assertEqual(working.ports, (8000,))
        self.assertEqual(working.health, "/health")
        self.assertEqual(working.env_map.get("PYTHONPATH"), "src")
        repo = Path(entry["path"])
        self.assertEqual(
            sorted(item.name for item in repo.iterdir()),
            [".git", "README.md", "environment.yaml"],
        )
        from forgel import task_qa

        self.assertTrue(callable(task_qa.run_task_qa))

    def test_preparing_the_same_project_again_keeps_one_declaration(
        self,
    ) -> None:
        project, layout = self._separate_control(
            [
                {"id": "main", "path": ".", "role": "application"},
                {"id": "api", "path": "../api", "role": "backend"},
            ]
        )
        write_text(
            layout.root / "environment.yaml",
            "image: python:3.12-slim\n"
            "e2e:\n"
            "  - python e2e/check.py\n"
            "e2e_scenarios:\n"
            '  - "python e2e/check.py :: smoke"\n',
        )
        kind, entry = e2e_layout.ensure_e2e_location(
            self.settings, self.ledger, project
        )
        self.assertEqual(kind, "repository")
        assert entry is not None
        repo = Path(entry["path"])
        first = (repo / "environment.yaml").read_text(encoding="utf-8")
        kind, again = e2e_layout.ensure_e2e_location(
            self.settings, self.ledger, project
        )
        self.assertEqual(kind, "existing")
        self.assertIsNotNone(again)
        self.assertEqual(
            (repo / "environment.yaml").read_text(encoding="utf-8"),
            first,
        )
        declaring = [
            path.resolve()
            for path in self.home.rglob("environment.yaml")
            if ".git" not in path.parts
            and "e2e:" in path.read_text(encoding="utf-8")
        ]
        self.assertEqual(declaring, [(repo / "environment.yaml").resolve()])
        working = load_environment(ProjectLayout.detect(layout.root))
        self.assertIsNotNone(working)
        assert working is not None
        self.assertEqual(working.e2e, ())
        self.assertEqual(working.e2e_scenarios, ())

    def test_a_combined_layout_keeps_its_declaration(self) -> None:
        project, layout = self._linked(
            [{"id": "main", "path": ".", "role": "application"}]
        )
        write_text(
            layout.root / "environment.yaml",
            "image: python:3.12-slim\n"
            "e2e:\n"
            "  - python e2e/check.py\n"
            "e2e_scenarios:\n"
            '  - "python e2e/check.py :: smoke"\n',
        )
        kind, _entry = e2e_layout.ensure_e2e_location(
            self.settings, self.ledger, project
        )
        self.assertEqual(kind, "folder")
        self.assertFalse(
            (layout.root / "e2e" / "environment.yaml").exists()
        )
        working = load_environment(ProjectLayout.detect(layout.root))
        self.assertIsNotNone(working)
        assert working is not None
        self.assertEqual(list(working.e2e), ["python e2e/check.py"])
        self.assertEqual(
            working.scenarios("python e2e/check.py"), ("smoke",)
        )
        declaration = load_e2e_environment(ProjectLayout.detect(layout.root))
        self.assertIsNotNone(declaration)
        assert declaration is not None
        self.assertEqual(list(declaration.e2e), ["python e2e/check.py"])
        self.assertEqual(
            declaration.scenarios("python e2e/check.py"), ("smoke",)
        )

    def test_a_combined_project_uses_the_e2e_folder(self) -> None:
        project, layout = self._linked(
            [{"id": "main", "path": ".", "role": "application"}]
        )
        kind, entry = e2e_layout.ensure_e2e_location(
            self.settings, self.ledger, project
        )
        self.assertEqual(kind, "folder")
        self.assertIsNotNone(entry)
        path = e2e_layout.e2e_path(layout)
        assert path is not None
        self.assertEqual(path.resolve(), (layout.root / "e2e").resolve())
        self.assertTrue(path.is_dir())
        self.assertIn("e2e/ folder", e2e_layout.e2e_location(layout))

    def test_a_configured_e2e_folder_is_used(self) -> None:
        project, layout = self._linked(
            [{"id": "main", "path": ".", "role": "application"}]
        )
        write_text(
            layout.root / ".forgelpaths",
            '{"control": "docs/program", "e2e": "qa-e2e"}\n',
        )
        kind, _entry = e2e_layout.ensure_e2e_location(
            self.settings, self.ledger, project
        )
        self.assertEqual(kind, "folder")
        self.assertTrue((layout.root / "qa-e2e").is_dir())
        self.assertFalse((layout.root / "e2e").exists())
        self.assertIn("qa-e2e/ folder", e2e_layout.e2e_location(layout))

    def test_a_combined_control_keeps_e2e_in_its_repository(self) -> None:
        project, layout = self._linked(
            [
                {"id": "main", "path": ".", "role": "application"},
                {
                    "id": "code",
                    "path": "../code",
                    "role": "application",
                },
            ]
        )
        write_text(
            layout.root / ".forgelpaths",
            '{"control": "docs/program", "e2e": "tests/e2e"}\n',
        )
        kind, entry = e2e_layout.ensure_e2e_location(
            self.settings, self.ledger, project
        )
        self.assertEqual(kind, "folder")
        assert entry is not None
        self.assertEqual(entry["id"], "main")
        self.assertTrue((layout.root / "tests" / "e2e").is_dir())
        self.assertEqual(
            e2e_layout.e2e_path(layout).resolve(),
            (layout.root / "tests" / "e2e").resolve(),
        )
        self.assertIn("tests/e2e/ folder", e2e_layout.e2e_location(layout))

    def test_a_separate_control_project_gets_an_e2e_repository(self) -> None:
        project, _layout = self._linked(
            [
                {"id": "main", "path": ".", "role": "application"},
                {
                    "id": "api",
                    "path": "../api",
                    "role": "backend",
                },
            ]
        )
        root = Path(project["workspace"])
        control = self.home / "control"
        control.mkdir()
        subprocess.run(
            ["git", "init", "-q", "-b", "main"],
            cwd=control,
            check=True,
        )
        metadata = json.loads(
            (root / ".forgel" / "project.json").read_text(
                encoding="utf-8"
            )
        )
        metadata["control"] = str(control)
        write_json(root / ".forgel" / "project.json", metadata)
        layout = ProjectLayout.detect(root)
        kind, entry = e2e_layout.ensure_e2e_location(
            self.settings, self.ledger, project
        )
        self.assertEqual(kind, "repository")
        assert entry is not None
        self.assertEqual(entry["id"], "e2e")
        self.assertEqual(entry["role"], "acceptance")
        path = Path(entry["path"])
        self.assertTrue((path / ".git").is_dir())
        self.assertEqual(e2e_layout.e2e_repository(layout), "e2e")
        ids = {item["id"] for item in entries(layout)}
        self.assertIn("e2e", ids)
        program = (layout.control / "program.yaml").read_text(
            encoding="utf-8"
        )
        self.assertIn("id: e2e", program)

    def test_disabled_e2e_creates_no_location(self) -> None:
        project, layout = self._linked(
            [{"id": "main", "path": ".", "role": "application"}]
        )
        write_text(
            layout.control / "forgel.toml",
            "[e2e]\nenabled = false\n",
        )
        kind, entry = e2e_layout.ensure_e2e_location(
            self.settings, self.ledger, project
        )
        self.assertEqual(kind, "disabled")
        self.assertIsNone(entry)
        self.assertFalse((layout.root / "e2e").exists())
        self.assertEqual(entries(layout), [
            {
                "id": "main",
                "role": "application",
                "provider": "local",
                "url": "",
                "depends_on": [],
                "contracts": {},
                "test": [],
                "path": ".",
            }
        ])

    def test_control_extraction_moves_a_configured_control_folder(self) -> None:
        project, layout = self._linked(
            [{"id": "main", "path": ".", "role": "application"}]
        )
        write_text(
            layout.root / ".forgelpaths",
            '{"control": ".forgel/control", "e2e": "e2e"}\n',
        )
        state = layout.root / ".forgel" / "control"
        state.mkdir(parents=True)
        write_text(state / "state.md", "# State\n")
        target = self.home / "program-state"
        extract_control(self.settings, self.ledger, project, str(target))
        self.assertTrue(
            (target / "docs" / "program" / "state.md").is_file()
        )
        self.assertFalse(
            (layout.root / ".forgel" / "control").exists()
        )

    def test_control_extraction_moves_e2e_to_its_own_repository(self) -> None:
        project, layout = self._linked(
            [{"id": "main", "path": ".", "role": "application"}]
        )
        e2e = layout.root / "e2e"
        e2e.mkdir(parents=True)
        write_text(e2e / "check.py", "print('e2e')\n")
        write_text(
            layout.root / "environment.yaml",
            "image: python:3.12\n"
            "repo: main\n"
            "setup:\n  - python -m pip install -r requirements.txt\n"
            "e2e:\n  - env PYTHONPATH=src python e2e/check.py\n"
            "env:\n  PYTHONPATH: src\n",
        )
        subprocess.run(
            ["git", "add", "-A"], cwd=layout.root, check=True
        )
        subprocess.run(
            [
                "git",
                "-c",
                "user.name=T",
                "-c",
                "user.email=t@example.com",
                "commit",
                "-q",
                "-m",
                "e2e",
            ],
            cwd=layout.root,
            check=True,
        )
        target = self.home / "program-state"
        extract_control(self.settings, self.ledger, project, str(target))
        updated = ProjectLayout.detect(layout.root)
        ids = {item["id"] for item in entries(updated)}
        self.assertIn("e2e", ids)
        entry = next(
            item for item in entries(updated) if item["id"] == "e2e"
        )
        repo = Path(entry["path"])
        self.assertTrue(
            (repo / "e2e" / "check.py").is_file()
        )
        self.assertFalse((layout.root / "e2e").exists())
        self.assertTrue((target / "program.yaml").is_file())
        program = (target / "program.yaml").read_text(encoding="utf-8")
        self.assertIn("id: e2e", program)
        e2e_environment = load_e2e_environment(updated)
        self.assertIsNotNone(e2e_environment)
        self.assertEqual(e2e_environment.repo, "e2e")
        self.assertEqual(
            list(e2e_environment.e2e), ["python e2e/check.py"]
        )
        self.assertTrue(
            any(
                "forgel==" in item
                for item in e2e_environment.setup
            )
        )
        self.assertNotIn("PYTHONPATH", e2e_environment.env_map)
        working = load_environment(updated)
        self.assertEqual(list(working.e2e), [])
        self.assertEqual(working.env_map.get("PYTHONPATH"), "src")

    def test_control_extraction_carries_the_complete_launch_declaration(
        self,
    ) -> None:
        project, layout = self._linked(
            [{"id": "main", "path": ".", "role": "application"}]
        )
        e2e = layout.root / "e2e"
        e2e.mkdir(parents=True)
        write_text(e2e / "check.py", "print('e2e')\n")
        write_text(layout.root / "compose.yaml", "services: {}\n")
        write_text(
            layout.root / "environment.yaml",
            "image: python:3.12-slim\n"
            "services: [compose.yaml]\n"
            "setup:\n"
            "  - python -m pip install -r requirements.txt\n"
            "e2e:\n"
            "  - env PYTHONPATH=src python e2e/check.py\n"
            "e2e_scenarios:\n"
            '  - "env PYTHONPATH=src python e2e/check.py :: first,second"\n'
            "e2e_requires: [docker]\n"
            "env:\n"
            "  PYTHONPATH: src\n"
            "ports: [8000]\n"
            'health: "/health"\n',
        )
        subprocess.run(["git", "add", "-A"], cwd=layout.root, check=True)
        subprocess.run(
            [
                "git",
                "-c",
                "user.name=T",
                "-c",
                "user.email=t@example.com",
                "commit",
                "-q",
                "-m",
                "e2e",
            ],
            cwd=layout.root,
            check=True,
        )
        target = self.home / "program-state"
        extract_control(self.settings, self.ledger, project, str(target))
        updated = ProjectLayout.detect(layout.root)
        entry = next(
            item for item in entries(updated) if item["id"] == "e2e"
        )
        repo = Path(entry["path"])
        self.assertEqual(
            sorted(item.name for item in repo.iterdir()),
            [
                ".git",
                ".gitignore",
                "AGENTS.md",
                "FORGEL.md",
                "README.md",
                "e2e",
                "environment.yaml",
            ],
        )
        declaration = load_e2e_environment(updated)
        self.assertIsNotNone(declaration)
        assert declaration is not None
        self.assertEqual(declaration.repo, "e2e")
        self.assertEqual(list(declaration.e2e), ["python e2e/check.py"])
        self.assertEqual(
            declaration.scenarios("python e2e/check.py"),
            ("first", "second"),
        )
        self.assertEqual(list(declaration.e2e_requires), ["docker"])
        self.assertTrue(
            any(
                item.startswith("python -m pip install forgel==")
                for item in declaration.setup
            )
        )
        working = load_environment(updated)
        self.assertIsNotNone(working)
        assert working is not None
        self.assertEqual(working.e2e, ())
        self.assertEqual(working.e2e_scenarios, ())
        self.assertEqual(working.e2e_requires, ())
        self.assertEqual(
            working.setup,
            ("python -m pip install -r requirements.txt",),
        )
        self.assertEqual(working.services, ("compose.yaml",))
        self.assertEqual(working.ports, (8000,))
        self.assertEqual(working.health, "/health")
        self.assertEqual(working.env_map.get("PYTHONPATH"), "src")

    def _acceptance_declaration(self, version: str = "") -> str:
        version = version or engine_version.engine_version()
        return (
            "image: python:3.12-slim\n"
            "repo: e2e\n"
            "setup:\n"
            f"  - 'python -m pip install forgel=={version}'\n"
            "e2e:\n"
            "  - 'python e2e/check.py'\n"
            "e2e_scenarios:\n"
            '  - "python e2e/check.py :: first,second"\n'
        )

    def _separated_with_acceptance(
        self,
    ) -> tuple[dict, ProjectLayout, Path]:
        project, layout = self._separate_control(
            [
                {"id": "main", "path": ".", "role": "application"},
                {"id": "e2e", "path": "../acceptance", "role": "acceptance"},
            ]
        )
        acceptance = self.home / "acceptance"
        acceptance.mkdir(exist_ok=True)
        return project, layout, acceptance

    def test_a_separated_acceptance_declaration_is_the_only_e2e_source(
        self,
    ) -> None:
        _project, layout, acceptance = self._separated_with_acceptance()
        write_text(
            acceptance / "environment.yaml",
            self._acceptance_declaration(),
        )
        write_text(
            layout.root / "environment.yaml",
            "image: python:3.12-slim\n"
            "repo: main\n"
            "e2e:\n  - python wrong.py\n",
        )
        declaration = load_e2e_environment(layout)
        self.assertIsNotNone(declaration)
        assert declaration is not None
        self.assertEqual(declaration.repo, "e2e")
        self.assertEqual(list(declaration.e2e), ["python e2e/check.py"])
        self.assertEqual(
            declaration.scenarios("python e2e/check.py"),
            ("first", "second"),
        )
        working = load_environment(layout)
        self.assertIsNotNone(working)
        assert working is not None
        self.assertEqual(list(working.e2e), ["python wrong.py"])

    def test_a_missing_acceptance_declaration_fails_with_guidance(self) -> None:
        _project, layout, _acceptance = self._separated_with_acceptance()
        write_text(
            layout.root / "environment.yaml",
            "image: python:3.12-slim\n"
            "repo: main\n"
            "e2e:\n  - python wrong.py\n",
        )
        with self.assertRaises(EnvironmentError) as ctx:
            load_e2e_environment(layout)
        message = str(ctx.exception)
        self.assertIn("acceptance repository", message)
        self.assertIn("environment.yaml", message)
        self.assertIn("installed engine version", message)
        text, failures = _run_program_e2e(
            layout, ScriptedModelClient([]), lambda _m: None
        )
        self.assertTrue(failures)
        self.assertIn("environment.yaml", text)
        self.assertNotIn("wrong.py", text)

    def test_an_incomplete_or_unreadable_acceptance_declaration_fails(
        self,
    ) -> None:
        _project, layout, acceptance = self._separated_with_acceptance()
        write_text(
            acceptance / "environment.yaml",
            "image: python:3.12-slim\nrepo: e2e\n",
        )
        with self.assertRaises(EnvironmentError) as ctx:
            load_e2e_environment(layout)
        self.assertIn("declares no end-to-end commands", str(ctx.exception))
        write_text(
            acceptance / "environment.yaml",
            "image: python:3.12-slim\n"
            "repo: e2e\n"
            "e2e:\n  - 'python e2e/check.py'\n",
        )
        with self.assertRaises(EnvironmentError) as ctx:
            load_e2e_environment(layout)
        self.assertIn("installed engine version", str(ctx.exception))
        write_text(
            acceptance / "environment.yaml",
            "image: python:3.12-slim\nunknown: y\n",
        )
        with self.assertRaises(EnvironmentError):
            load_e2e_environment(layout)

    def test_the_named_installed_engine_version_is_verified(self) -> None:
        environment = Environment(
            setup=("python -m pip install forgel==1.0.0",),
            e2e=("python check.py",),
        )
        self.assertEqual(declared_engine_version(environment), "1.0.0")
        with mock.patch(
            "forgel.engine_version.installed_version",
            return_value="1.0.0",
        ):
            self.assertEqual(
                verify_installed_engine(environment), "1.0.0"
            )
        with mock.patch(
            "forgel.engine_version.installed_version",
            return_value="1.0.0a1",
        ):
            alphabetic = Environment(
                setup=("python -m pip install forgel==1.0.0-alpha.1",),
                e2e=("python check.py",),
            )
            self.assertEqual(
                verify_installed_engine(alphabetic), "1.0.0-alpha.1"
            )
        with mock.patch(
            "forgel.engine_version.installed_version",
            return_value="2.0.0",
        ):
            with self.assertRaises(EnvironmentError) as ctx:
                verify_installed_engine(environment)
        self.assertIn("1.0.0", str(ctx.exception))
        self.assertIn("unavailable", str(ctx.exception))
        # Working-repository sources alone never satisfy the declaration.
        with mock.patch(
            "forgel.engine_version.installed_version", return_value=""
        ), mock.patch(
            "forgel.engine_version.resolved_version", return_value="1.0.0"
        ):
            with self.assertRaises(EnvironmentError) as ctx:
                verify_installed_engine(environment)
        self.assertIn("installed engine version: none", str(ctx.exception))
        with self.assertRaises(EnvironmentError):
            verify_installed_engine(
                Environment(e2e=("python check.py",))
            )

    def test_task_qa_and_release_run_use_the_acceptance_declaration(
        self,
    ) -> None:
        project, layout, acceptance = self._separated_with_acceptance()
        (acceptance / "e2e").mkdir()
        write_text(
            acceptance / "e2e" / "check.py",
            "import os\n"
            "from pathlib import Path\n"
            "root = Path(__file__).resolve().parents[1]\n"
            "if Path.cwd().resolve() != root:\n"
            "    raise SystemExit(3)\n"
            "print('ACCEPTANCE ' + os.environ.get("
            "'FORGEL_E2E_SCENARIOS', ''))\n",
        )
        write_text(
            acceptance / "environment.yaml",
            self._acceptance_declaration(),
        )
        write_text(
            layout.root / "environment.yaml",
            "image: python:3.12-slim\n"
            "repo: main\n"
            "e2e:\n  - python wrong.py\n"
            "env:\n  PYTHONPATH: src\n",
        )
        before = (acceptance / "environment.yaml").read_bytes()
        task = create_task(
            layout,
            "Run the scenarios",
            ["Run them."],
            ["They run."],
            repo_id="main",
            test_command=[
                "python",
                "-c",
                "import os; print('PYTHONPATH=' + "
                "str(os.environ.get('PYTHONPATH')))",
            ],
            e2e=[
                {
                    "command": "python e2e/check.py",
                    "scenarios": ["second"],
                }
            ],
        )
        update_task(
            layout,
            task["id"],
            status="done",
            result={"files_changed": ["main.py"], "summary": "kept"},
        )
        with mock.patch(
            "forgel.engine_version.installed_version",
            return_value=engine_version.engine_version(),
        ):
            result = run_task_qa(
                self.settings,
                self.ledger,
                project,
                task,
                log=lambda _m: None,
            )
            self.assertEqual(result.status, "pass", result.output)
            e2e_checks = [
                item for item in result.checks if item.get("scope") == "e2e"
            ]
            self.assertEqual(len(e2e_checks), 1)
            self.assertEqual(e2e_checks[0]["repo"], "e2e")
            self.assertEqual(
                Path(str(e2e_checks[0]["workdir"])).resolve(),
                acceptance.resolve(),
            )
            self.assertIn(
                "FORGEL_E2E_SCENARIOS=second",
                str(e2e_checks[0]["command"]),
            )
            self.assertIn("ACCEPTANCE second", result.output)
            self.assertIn("PYTHONPATH=src", result.output)
            self.assertEqual(
                (acceptance / "environment.yaml").read_bytes(), before
            )
            text, failures = _run_program_e2e(
                layout, ScriptedModelClient([]), lambda _m: None
            )
            self.assertEqual(failures, [])
            self.assertIn("ACCEPTANCE", text)
            self.assertIn("exit 0", text)
            self.assertIn(str(acceptance.resolve()), text)
            self.assertEqual(
                (acceptance / "environment.yaml").read_bytes(), before
            )
        with mock.patch(
            "forgel.engine_version.installed_version",
            return_value="0.0.0-other",
        ):
            text, failures = _run_program_e2e(
                layout, ScriptedModelClient([]), lambda _m: None
            )
            self.assertTrue(failures)
            self.assertIn("unavailable", text)
            self.assertNotIn("ACCEPTANCE", text)

    def test_a_container_project_reads_its_contract_without_a_declaration(
        self,
    ) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "container-demo",
            "A minimal web app.",
        )
        root = self.settings.projects_dir / project_id
        layout = ProjectLayout.detect(root)
        write_text(
            layout.control / "environment.yaml",
            "image: python:3.12-slim\n"
            "repo: e2e\n"
            "e2e:\n  - python check.py\n",
        )
        self.assertFalse(
            (layout.repo_path("e2e") / "environment.yaml").exists()
        )
        self.assertEqual(declared_acceptance(layout), "")
        declaration = load_e2e_environment(layout)
        self.assertIsNotNone(declaration)
        assert declaration is not None
        self.assertEqual(declaration.repo, "e2e")
        self.assertEqual(list(declaration.e2e), ["python check.py"])

    def test_a_container_acceptance_declaration_is_used_and_verified(
        self,
    ) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "container-acceptance",
            "A minimal web app.",
        )
        root = self.settings.projects_dir / project_id
        layout = ProjectLayout.detect(root)
        acceptance = layout.repo_path("e2e")
        write_text(
            layout.control / "environment.yaml",
            "image: python:3.12-slim\n"
            "repo: e2e\n"
            "e2e:\n  - python wrong.py\n",
        )
        (acceptance / "e2e").mkdir(parents=True, exist_ok=True)
        write_text(
            acceptance / "e2e" / "check.py",
            "import os\n"
            "from pathlib import Path\n"
            "root = Path(__file__).resolve().parents[1]\n"
            "if Path.cwd().resolve() != root:\n"
            "    raise SystemExit(3)\n"
            "print('ACCEPTANCE ' + os.environ.get("
            "'FORGEL_E2E_SCENARIOS', ''))\n",
        )
        write_text(
            acceptance / "environment.yaml",
            self._acceptance_declaration(),
        )
        self.assertEqual(declared_acceptance(layout), "e2e")
        declaration = load_e2e_environment(layout)
        self.assertIsNotNone(declaration)
        assert declaration is not None
        self.assertEqual(declaration.repo, "e2e")
        self.assertEqual(list(declaration.e2e), ["python e2e/check.py"])
        self.assertEqual(
            declaration.scenarios("python e2e/check.py"),
            ("first", "second"),
        )
        with mock.patch(
            "forgel.engine_version.installed_version",
            return_value=engine_version.engine_version(),
        ):
            text, failures = _run_program_e2e(
                layout, ScriptedModelClient([]), lambda _m: None
            )
        self.assertEqual(failures, [])
        self.assertIn("ACCEPTANCE", text)
        self.assertIn(str(acceptance), text)
        with mock.patch(
            "forgel.engine_version.installed_version",
            return_value="0.0.0-other",
        ):
            text, failures = _run_program_e2e(
                layout, ScriptedModelClient([]), lambda _m: None
            )
        self.assertTrue(failures)
        self.assertIn("unavailable", text)
        self.assertNotIn("ACCEPTANCE", text)

    def test_a_non_extracted_project_keeps_its_contract_without_declaration(
        self,
    ) -> None:
        _project, layout = self._linked(
            [
                {"id": "main", "path": ".", "role": "application"},
                {
                    "id": "e2e",
                    "path": "../acceptance",
                    "role": "acceptance",
                },
            ]
        )
        (self.home / "acceptance").mkdir()
        write_text(
            layout.root / "environment.yaml",
            "image: python:3.12-slim\n"
            "repo: main\n"
            "e2e:\n  - python own.py\n",
        )
        self.assertEqual(declared_acceptance(layout), "")
        declaration = load_e2e_environment(layout)
        self.assertIsNotNone(declaration)
        assert declaration is not None
        self.assertEqual(list(declaration.e2e), ["python own.py"])

    def test_the_control_extraction_unit_declares_its_scenarios(
        self,
    ) -> None:
        environment = load_environment(ProjectLayout.detect(REPO_ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        command = next(
            item
            for item in environment.e2e
            if "run_control_e2e.py" in item
        )
        self.assertEqual(
            environment.scenarios(command),
            (
                "control_extraction",
                "acceptance_e2e",
                "long_output_reaches_reading_roles",
            ),
        )


if __name__ == "__main__":
    unittest.main()
