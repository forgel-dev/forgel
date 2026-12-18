from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from forgel import e2e_layout
from forgel.adopt import extract_control
from forgel.artifacts import write_json, write_text
from forgel.config import Settings
from forgel.environment import load_e2e_environment, load_environment
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.program_manifest import entries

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


if __name__ == "__main__":
    unittest.main()
