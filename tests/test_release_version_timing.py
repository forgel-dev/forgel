from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from forgel import prerelease, selection
from forgel.artifacts import write_text
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.program_manifest import set_entries, write_program
from forgel.projects import create_project
from forgel.release_train import (
    load_release,
    plan_release,
    process_releases,
    release_tasks,
    render_plan,
    resume_release,
    save_release,
    stop_release,
)
from forgel.runtime_model import process_model
from forgel.tasks import create_task, get_task, update_task

REPO_ROOT = Path(__file__).resolve().parents[1]

PASS_AUDIT = json.dumps(
    {
        "verdict": "pass",
        "summary": "The change set is coherent and tested.",
        "findings": [],
    }
)

GATE_AGREE = json.dumps(
    {
        "decision": "agree",
        "reason": "The audit result is correct.",
        "errors": [],
    }
)


class _ForbiddenClient:
    """A model client that fails when the stage must not ask a model."""

    answers_local = True

    def __init__(self) -> None:
        self.requests: list[list[object]] = []

    def complete(self, messages, model=None):  # noqa: ANN001
        self.requests.append(list(messages))
        raise AssertionError("the release must not ask a model")


def _run(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=True,
    )


class ReleaseVersionTimingTest(unittest.TestCase):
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
        project_id = create_project(
            self.settings,
            self.ledger,
            "version-timing",
            "A one-repository project.",
            mode="brownfield",
        )
        self.project = self.ledger.get_project(project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])
        remote = self.home / "main.git"
        _run(self.home, "init", "--bare", "-q", str(remote))
        _run(remote, "symbolic-ref", "HEAD", "refs/heads/main")
        self.remote = remote
        set_entries(
            self.layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": str(remote),
                    "depends_on": [],
                }
            ],
        )
        write_program(self.layout, "version-timing", "")
        repo = self.layout.repo_path("main")
        _run(self.home, "clone", "-q", str(remote), str(repo))
        write_text(
            repo / "CHANGELOG.md",
            "# Changelog\n\n## [1.2.3] - 2026-11-01\n\n### Fixed\n\n- one\n",
        )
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
        _run(repo, "tag", "-a", "v1.2.3", "-m", "v1.2.3")
        _run(repo, "push", "origin", "main", "--tags")

    def _publish_tag(self, version: str) -> None:
        repo = self.layout.repo_path("main")
        _run(
            repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "tag",
            "-a",
            f"v{version}",
            "-m",
            f"v{version}",
        )
        _run(repo, "push", "origin", "--tags")

    def _plan(
        self,
        release_class: str = "minor",
        release_id: str = "20261220000000_feature",
    ) -> tuple[dict, dict]:
        task = create_task(
            self.layout,
            "Feature work",
            ["Do the feature work"],
            ["The feature works"],
            repo_id="main",
            release_id=release_id,
            release_class=release_class,
            summary="Delivers the feature",
        )
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        release = plan_release(
            self.layout,
            self.project,
            release_id,
            title="Feature work",
            request="Feature work",
            release_class=release_class,
            task_items=[stored],
            ledger=self.ledger,
            settings=self.settings,
        )
        return release, stored

    def _activate(self, release_id: str) -> dict:
        client = _ForbiddenClient()
        result = selection.run_selection(
            self.layout,
            client=client,
            log=lambda _m: None,
            ledger=self.ledger,
            project=self.project,
            settings=self.settings,
        )
        self.assertEqual(result["status"], "selected", result)
        self.assertEqual(result["chosen"]["release_id"], release_id)
        self.assertEqual(client.requests, [])
        stored = load_release(self.layout, release_id)
        assert stored is not None
        return stored

    def _finish_task(self, task_id: str) -> None:
        repo = self.layout.repo_path("main")
        sha = _run(repo, "rev-parse", "HEAD").stdout.strip()
        update_task(
            self.layout,
            task_id,
            status="done",
            result={
                "acceptance": {
                    "status": "accepted",
                    "actor": "auto",
                    "at": "2026-12-20T00:00:00+00:00",
                    "notes": "",
                },
                "files_changed": [],
                "git": {"base": sha, "head": sha},
                "qa": {"status": "pass"},
                "review": {"status": "pass"},
            },
        )

    def test_active_work_begins_with_the_version_from_the_latest_available(
        self,
    ) -> None:
        release, _task = self._plan()
        self.assertEqual(release["status"], "planned")
        self.assertEqual(release["repos"]["main"]["version"], "")

        stored = self._activate(str(release["id"]))

        self.assertEqual(stored["status"], "running")
        self.assertEqual(stored["repos"]["main"]["version"], "1.3.0")
        self.assertEqual(stored["repos"]["main"]["base_version"], "1.2.3")
        self.assertEqual(
            stored["repos"]["main"]["planned_version"], "1.3.0"
        )
        self.assertIn(
            "releases 1.3.0",
            render_plan(
                stored, release_tasks(self.layout, str(stored["id"]))
            ),
        )

    def test_a_newer_published_version_replaces_the_planning_value(
        self,
    ) -> None:
        release, _task = self._plan()
        # A record written while the release was being planned still holds
        # an older value; it must not determine the release version.
        release["repos"]["main"]["planned_version"] = "1.3.0"
        save_release(self.layout, release)
        self._publish_tag("1.5.0")

        stored = self._activate(str(release["id"]))

        self.assertEqual(stored["repos"]["main"]["version"], "1.6.0")
        self.assertEqual(stored["repos"]["main"]["base_version"], "1.5.0")
        self.assertEqual(
            stored["repos"]["main"]["planned_version"], "1.6.0"
        )
        plan = render_plan(
            stored, release_tasks(self.layout, str(stored["id"]))
        )
        self.assertIn("releases 1.6.0", plan)
        self.assertNotIn("1.3.0", plan)
        model = process_model(self.layout, self.project)
        self.assertIn("main 1.6.0", model)
        self.assertNotIn("1.3.0", model)

    def test_a_release_that_never_starts_presents_no_released_version(
        self,
    ) -> None:
        release, _task = self._plan()
        release["repos"]["main"]["planned_version"] = "9.9.9"
        save_release(self.layout, release)

        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "planned")
        self.assertEqual(stored["repos"]["main"]["version"], "")
        self.assertEqual(stored["repos"]["main"]["tag"], "")
        plan = render_plan(
            stored, release_tasks(self.layout, str(stored["id"]))
        )
        self.assertIn("planned 9.9.9", plan)
        self.assertNotIn("releases 9.9.9", plan)
        model = process_model(self.layout, self.project)
        self.assertIn("Feature work: planned (main 9.9.9)", model)
        self.assertNotIn("Feature work: released", model)
        self.assertNotIn("Feature work: tagged", model)

    def test_the_fixed_version_stays_for_the_rest_of_the_release(self) -> None:
        release, task = self._plan()
        stored = self._activate(str(release["id"]))
        self.assertEqual(stored["repos"]["main"]["version"], "1.3.0")

        # Another version is published while this release is running.
        self._publish_tag("1.9.0")

        current = load_release(self.layout, str(release["id"]))
        assert current is not None
        self.assertEqual(current["repos"]["main"]["version"], "1.3.0")
        context = prerelease.version_context(self.layout, current)
        self.assertIn("release version 1.3.0", context)
        self.assertNotIn("1.4.0", context)

        self._finish_task(str(task["id"]))
        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )
        finished = load_release(self.layout, str(release["id"]))
        assert finished is not None
        self.assertEqual(finished["repos"]["main"]["version"], "1.3.0")
        self.assertIn(
            "v1.3.0",
            _run(
                self.layout.repo_path("main"), "tag", "--list"
            ).stdout,
        )
        self.assertIn("v1.3.0", _run(self.remote, "tag", "--list").stdout)

    def test_pause_and_resume_keep_the_version_fixed_at_start(self) -> None:
        release, _task = self._plan()
        stored = self._activate(str(release["id"]))
        self.assertEqual(stored["repos"]["main"]["version"], "1.3.0")

        stop_release(
            self.layout,
            release_id=str(release["id"]),
            reason="paused by the owner",
        )
        self._publish_tag("1.5.0")
        resumed = resume_release(self.layout, str(release["id"]))

        self.assertEqual(resumed["status"], "running")
        self.assertEqual(resumed["repos"]["main"]["version"], "1.3.0")
        self.assertEqual(resumed["repos"]["main"]["base_version"], "1.2.3")

    def test_a_release_stopped_before_work_begins_fixes_its_version_on_resume(
        self,
    ) -> None:
        release, _task = self._plan()
        stop_release(
            self.layout,
            release_id=str(release["id"]),
            reason="paused before work starts",
        )
        paused = load_release(self.layout, str(release["id"]))
        assert paused is not None
        self.assertEqual(paused["repos"]["main"]["version"], "")

        self._publish_tag("1.5.0")
        resumed = resume_release(self.layout, str(release["id"]))

        self.assertEqual(resumed["status"], "running")
        self.assertEqual(resumed["repos"]["main"]["version"], "1.6.0")
        self.assertEqual(resumed["repos"]["main"]["base_version"], "1.5.0")


if __name__ == "__main__":
    unittest.main()
