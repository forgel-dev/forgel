from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from forgel import prerelease
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.model import ScriptedModelClient
from forgel.program_manifest import set_entries, write_program
from forgel.release_train import discover_base

REPO_ROOT = Path(__file__).resolve().parents[1]


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=str(repo),
        capture_output=True,
        text=True,
        check=False,
    )


class PrereleaseTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name) / "home"
        self.home.mkdir()
        self.repo = Path(self._tmp.name) / "fixture"
        self.repo.mkdir()
        (self.repo / "pyproject.toml").write_text(
            '[project]\nname = "fixture"\nversion = "0.1.0"\n',
            encoding="utf-8",
        )
        (self.repo / "__init__.py").write_text(
            'MIN_ENGINE_VERSION = "0.2.0-alpha.1"\n',
            encoding="utf-8",
        )
        (self.repo / ".forgel").mkdir()
        (self.repo / ".forgel" / "project.json").write_text(
            json.dumps({"repos": []}), encoding="utf-8"
        )
        _git(self.repo, "init", "-q", "-b", "main")
        _git(self.repo, "add", "-A")
        _git(
            self.repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "initial",
        )
        self.origin = Path(self._tmp.name) / "origin.git"
        _git(Path(self._tmp.name), "init", "--bare", "-q", "-b", "main", str(self.origin))
        _git(self.repo, "remote", "add", "origin", str(self.origin))
        _git(self.repo, "push", "-q", "origin", "main")
        self.settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
        )
        self.layout = ProjectLayout.detect(self.repo)
        set_entries(
            self.layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": str(self.origin),
                    "depends_on": [],
                }
            ],
        )
        write_program(self.layout, "fixture", "")
        self.release = {
            "id": "release",
            "repos": {"main": {"planned_version": "0.2.0"}},
        }

    def test_versions_parse_and_compare(self) -> None:
        self.assertTrue(prerelease.is_final("0.2.0"))
        self.assertTrue(prerelease.is_alpha("0.2.0-alpha.3"))
        self.assertEqual(prerelease.final_version("0.2.0-alpha.3"), "0.2.0")
        self.assertEqual(prerelease.final_version("v0.2.0"), "0.2.0")
        self.assertEqual(prerelease.alpha_version("0.2.0", 3), "0.2.0-alpha.3")
        self.assertEqual(prerelease.next_alpha_number(self.repo, "0.2.0"), 1)

    def test_discover_base_ignores_internal_alphas(self) -> None:
        _git(
            self.repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "tag",
            "v0.1.0",
        )
        _git(self.repo, "tag", "v0.2.0-alpha.1")
        base, _source = discover_base(self.repo)
        self.assertEqual(base, "0.1.0")
        self.assertEqual(prerelease.next_alpha_number(self.repo, "0.2.0"), 2)

    def test_a_reviewed_feature_gets_an_alpha_version_and_tag(self) -> None:
        info = prerelease.assign(
            self.settings,
            self.layout,
            self.release,
            {"repo_id": "main", "release_id": "release"},
            log=lambda _m: None,
        )
        self.assertEqual(info["version"], "0.2.0-alpha.1")
        self.assertIn(
            'version = "0.2.0-alpha.1"',
            (self.repo / "pyproject.toml").read_text(encoding="utf-8"),
        )
        self.assertIn(
            "v0.2.0-alpha.1", _git(self.repo, "tag", "--list").stdout
        )
        self.assertIn(
            "v0.2.0-alpha.1",
            _git(self.origin, "tag", "--list").stdout,
        )

    def test_the_scan_ignores_tests_and_untracked_files(self) -> None:
        tests = self.repo / "tests"
        tests.mkdir()
        (tests / "test_versions.py").write_text(
            'ALPHA = "0.2.0-alpha.1"\n', encoding="utf-8"
        )
        _git(self.repo, "add", "tests/test_versions.py")
        _git(
            self.repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "tests",
        )
        vendor = self.repo / "vendor"
        vendor.mkdir()
        (vendor / "lib.py").write_text(
            'VERSION = "0.2.0-alpha.1"\n', encoding="utf-8"
        )
        found = prerelease.scan_alpha_tokens(
            self.layout, {"main": {}}
        )
        self.assertIn(("main", "__init__.py"), found)
        self.assertNotIn(("main", "tests/test_versions.py"), found)
        self.assertNotIn(("main", "vendor/lib.py"), found)

    def test_the_finalizer_replaces_every_internal_version(self) -> None:
        prerelease.assign(
            self.settings,
            self.layout,
            self.release,
            {"repo_id": "main", "release_id": "release"},
            log=lambda _m: None,
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "replacements": [
                            {
                                "repo": "main",
                                "path": "pyproject.toml",
                                "from": "0.2.0-alpha.1",
                                "to": "0.2.0",
                            },
                            {
                                "repo": "main",
                                "path": "__init__.py",
                                "from": "0.2.0-alpha.1",
                                "to": "0.2.0",
                            },
                        ]
                    }
                )
            ]
        )
        prerelease.finalize_versions(
            self.settings,
            self.layout,
            {"id": "p", "name": "fixture"},
            self.release,
            client,
            log=lambda _m: None,
        )
        self.assertIn(
            'version = "0.2.0"',
            (self.repo / "pyproject.toml").read_text(encoding="utf-8"),
        )
        self.assertIn(
            'MIN_ENGINE_VERSION = "0.2.0"',
            (self.repo / "__init__.py").read_text(encoding="utf-8"),
        )
        self.assertEqual(
            prerelease.scan_alpha_tokens(
                self.layout, {"main": self.release["repos"]["main"]}
            ),
            {},
        )
        self.assertTrue(self.release.get("versions_finalized"))
        self.assertEqual(
            self.release.get("version_replacements"),
            [
                {
                    "repo": "main",
                    "path": "__init__.py",
                    "from": "0.2.0-alpha.1",
                    "to": "0.2.0",
                },
                {
                    "repo": "main",
                    "path": "pyproject.toml",
                    "from": "0.2.0-alpha.1",
                    "to": "0.2.0",
                },
            ],
        )

    def test_the_version_context_names_the_internal_version(self) -> None:
        prerelease.assign(
            self.settings,
            self.layout,
            self.release,
            {"repo_id": "main", "release_id": "release"},
            log=lambda _m: None,
        )
        text = prerelease.version_context(self.layout, self.release)
        self.assertIn("0.2.0", text)
        self.assertIn("v0.2.0-alpha.1", text)


if __name__ == "__main__":
    unittest.main()
