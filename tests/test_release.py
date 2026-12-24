from __future__ import annotations

import json
import os
import subprocess
import tempfile
import unittest
from contextlib import ExitStack, contextmanager
from pathlib import Path
from unittest.mock import patch

from forgel.artifacts import write_text
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.program_manifest import set_entries, write_program
from forgel.projects import create_project
from forgel.providers.github_api import GithubAPIError
from forgel.providers.github_auth import GithubAuth
from forgel.release import ReleaseError, release_project
from forgel.secrets import set_secret

REPO_ROOT = Path(__file__).resolve().parents[1]


def _run(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, check=True
    )


class FakeReleaseAPI:
    def __init__(self) -> None:
        self.created: dict[str, object] | None = None

    def release_for_tag(self, full_name: str, tag: str) -> None:
        return None

    def create_release(
        self,
        full_name: str,
        tag: str,
        target: str,
        name: str = "",
        body: str = "",
        draft: bool = False,
        prerelease: bool = False,
        generate_notes: bool = False,
    ) -> dict[str, object]:
        self.created = {
            "full_name": full_name,
            "tag": tag,
            "target": target,
            "name": name,
            "body": body,
            "draft": draft,
            "prerelease": prerelease,
            "generate_notes": generate_notes,
        }
        return {
            "html_url": f"https://github.com/{full_name}/releases/tag/{tag}"
        }


class RejectingReleaseAPI(FakeReleaseAPI):
    def release_for_tag(self, full_name: str, tag: str) -> None:
        raise GithubAPIError(403, "Resource not accessible by integration")


GITHUB_CREDENTIAL_ENV = (
    "FORGEL_GITHUB_TOKEN",
    "GITHUB_TOKEN",
    "GH_TOKEN",
    "FORGEL_GITHUB_APP_ID",
    "GITHUB_APP_ID",
    "FORGEL_GITHUB_APP_PRIVATE_KEY",
    "FORGEL_GITHUB_APP_PRIVATE_KEY_PATH",
    "FORGEL_GITHUB_INSTALLATION_ID",
    "FORGEL_GITHUB_API_BASE",
)


def _unexpected_github_request(*_args, **_kwargs):
    raise AssertionError(
        "the test reached the GitHub API without a credential"
    )


@contextmanager
def _without_github_credentials(absent: bool = False):
    """Remove every GitHub credential source the engine consults."""

    if absent:
        env_patch = patch.dict(
            os.environ,
            {
                key: value
                for key, value in os.environ.items()
                if key not in GITHUB_CREDENTIAL_ENV
            },
            clear=True,
        )
    else:
        env_patch = patch.dict(
            os.environ,
            {key: "" for key in GITHUB_CREDENTIAL_ENV},
        )
    with ExitStack() as stack:
        stack.enter_context(env_patch)
        stack.enter_context(
            patch.object(GithubAuth, "pat", return_value="")
        )
        stack.enter_context(
            patch.object(GithubAuth, "app_ready", return_value=False)
        )
        stack.enter_context(
            patch.object(GithubAuth, "session_token", return_value="")
        )
        stack.enter_context(
            patch(
                "urllib.request.urlopen",
                side_effect=_unexpected_github_request,
            )
        )
        yield


@contextmanager
def _with_stored_github_token(home: Path):
    """Make the stored secret the only GitHub credential that can answer."""

    set_secret(home, "github.token", "ghp_test")
    with ExitStack() as stack:
        stack.enter_context(
            patch.dict(
                os.environ, {key: "" for key in GITHUB_CREDENTIAL_ENV}
            )
        )
        stack.enter_context(
            patch.object(GithubAuth, "app_ready", return_value=False)
        )
        stack.enter_context(
            patch.object(GithubAuth, "session_token", return_value="")
        )
        stack.enter_context(
            patch(
                "urllib.request.urlopen",
                side_effect=_unexpected_github_request,
            )
        )
        yield


class ReleaseTest(unittest.TestCase):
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
        self.remote = self.home / "remote.git"
        _run(self.home, "init", "--bare", "-q", str(self.remote))
        _run(self.remote, "symbolic-ref", "HEAD", "refs/heads/main")

    def _project(self, url: str = "") -> tuple[dict, ProjectLayout, Path]:
        project_id = create_project(
            self.settings,
            self.ledger,
            "release-demo",
            "A demo project.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        repo = layout.repo_path("app")
        _run(self.home, "clone", "-q", str(self.remote), str(repo))
        set_entries(
            layout,
            [
                {
                    "id": "app",
                    "role": "application",
                    "provider": "github" if url else "local",
                    "url": url or str(self.remote),
                    "depends_on": [],
                }
            ],
        )
        write_program(layout, "release-demo", "")
        repo.joinpath("README.md").write_text("hello\n", encoding="utf-8")
        _run(repo, "add", "-A")
        _run(
            repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "initial",
        )
        _run(repo, "push", "origin", "main")
        return project, layout, repo

    def test_a_release_tags_and_pushes_without_an_api_token(self) -> None:
        project, layout, _repo = self._project()
        with _without_github_credentials():
            result = release_project(
                self.settings,
                self.ledger,
                project,
                version="1.2.3",
                log=lambda _m: None,
            )
        self.assertEqual(result.tag, "v1.2.3")
        self.assertEqual(result.status, "tagged")
        tags = _run(self.remote, "tag", "--list").stdout
        self.assertIn("v1.2.3", tags)
        manifest = layout.artifact("docs/program/releases/v1.2.3.json")
        self.assertTrue(manifest.exists())
        data = json.loads(manifest.read_text(encoding="utf-8"))
        self.assertEqual(data["version"], "v1.2.3")
        self.assertIn("app", data["repos"])

    def test_a_conflicting_tag_is_moved_to_the_released_commit(self) -> None:
        project, layout, repo = self._project()
        old = _run(repo, "rev-parse", "HEAD").stdout.strip()
        _run(
            repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "tag",
            "-a",
            "v1.2.3",
            "-m",
            "old",
            old,
        )
        _run(repo, "push", "origin", "refs/tags/v1.2.3")
        self.assertEqual(
            _run(
                self.remote, "rev-parse", "v1.2.3^{commit}"
            ).stdout.strip(),
            old,
        )
        repo.joinpath("README.md").write_text("changed\n", encoding="utf-8")
        _run(repo, "add", "-A")
        _run(
            repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "later change",
        )
        head = _run(repo, "rev-parse", "HEAD").stdout.strip()
        self.assertNotEqual(head, old)

        with _without_github_credentials():
            result = release_project(
                self.settings,
                self.ledger,
                project,
                version="1.2.3",
                log=lambda _m: None,
            )

        self.assertEqual(result.tag, "v1.2.3")
        self.assertEqual(result.status, "tagged")
        released = result.repos[0].sha
        self.assertNotEqual(released, old)
        self.assertEqual(
            _run(repo, "rev-parse", "v1.2.3^{commit}").stdout.strip(),
            released,
        )
        self.assertEqual(
            _run(
                self.remote, "rev-parse", "v1.2.3^{commit}"
            ).stdout.strip(),
            released,
        )

    def test_an_api_release_is_created_when_a_token_exists(self) -> None:
        project, layout, _repo = self._project(
            url="https://github.com/owner/repo.git"
        )
        api = FakeReleaseAPI()
        with _with_stored_github_token(self.home):
            result = release_project(
                self.settings,
                self.ledger,
                project,
                version="2.0.0",
                notes="A release",
                api=api,
                log=lambda _m: None,
            )
        self.assertEqual(result.status, "released")
        self.assertEqual(result.repos[0].release_url,
                         "https://github.com/owner/repo/releases/tag/v2.0.0")
        assert api.created is not None
        self.assertEqual(api.created["tag"], "v2.0.0")
        self.assertIn("A release", str(api.created["body"]))
        manifest = layout.artifact("docs/program/releases/v2.0.0.json")
        data = json.loads(manifest.read_text(encoding="utf-8"))
        self.assertIn("releases/tag", json.dumps(data))

    def test_a_github_release_without_a_credential_fails_clearly(self) -> None:
        project, _layout, _repo = self._project(
            url="https://github.com/owner/repo.git"
        )
        with _without_github_credentials():
            result = release_project(
                self.settings,
                self.ledger,
                project,
                version="4.0.0",
                log=lambda _m: None,
            )
        self.assertEqual(result.status, "failed")
        self.assertEqual(result.repos[0].release_url, "")
        detail = result.repos[0].detail
        self.assertIn("missing or not configured", detail)
        self.assertIn("FORGEL_GITHUB_TOKEN", detail)
        self.assertNotIn("v4.0.0", _run(self.remote, "tag", "--list").stdout)

    def test_a_github_release_with_an_absent_credential_fails_clearly(
        self,
    ) -> None:
        project, _layout, _repo = self._project(
            url="https://github.com/owner/repo.git"
        )
        with _without_github_credentials(absent=True):
            result = release_project(
                self.settings,
                self.ledger,
                project,
                version="4.0.0",
                log=lambda _m: None,
            )
        self.assertEqual(result.status, "failed")
        detail = result.repos[0].detail
        self.assertIn("missing or not configured", detail)
        self.assertIn("FORGEL_GITHUB_TOKEN", detail)

    def test_a_rejected_credential_keeps_its_own_explanation(self) -> None:
        project, _layout, _repo = self._project(
            url="https://github.com/owner/repo.git"
        )
        with _with_stored_github_token(self.home):
            result = release_project(
                self.settings,
                self.ledger,
                project,
                version="5.0.0",
                api=RejectingReleaseAPI(),
                log=lambda _m: None,
            )
        self.assertEqual(result.status, "tagged")
        detail = result.repos[0].detail
        self.assertIn("Resource not accessible by integration", detail)
        self.assertNotIn("missing or not configured", detail)
        self.assertNotIn("FORGEL_GITHUB_TOKEN", detail)

    def test_a_dirty_repository_cannot_be_released(self) -> None:
        project, _layout, repo = self._project()
        repo.joinpath("README.md").write_text("changed\n", encoding="utf-8")
        with self.assertRaises(ReleaseError):
            release_project(
                self.settings,
                self.ledger,
                project,
                version="3.0.0",
                log=lambda _m: None,
            )


if __name__ == "__main__":
    unittest.main()
