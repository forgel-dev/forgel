from __future__ import annotations

import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from forgel import client
from forgel import client_cli
from forgel import entry
from forgel import release_train
from forgel.artifacts import write_json
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.tasks import create_task, list_tasks, update_task

REPO_ROOT = Path(__file__).resolve().parents[1]
ENVELOPE = {"ok", "kind", "text", "error"}


class ProjectResolutionTest(unittest.TestCase):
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
        self.project_id = create_project(
            self.settings,
            self.ledger,
            "Client",
            "A brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(self.project_id)
        assert project is not None
        self.layout = ProjectLayout.detect(project["workspace"])
        set_entries(
            self.layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                }
            ],
        )
        self.repo = self.layout.repo_path("main")
        self.repo.mkdir(parents=True, exist_ok=True)
        self.env = {
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_MODEL_API_KEY": "",
            "FORGEL_PEAK_POLICY": "always",
        }

    # helpers

    def _raw(self, *argv: str) -> tuple[int, str]:
        out = io.StringIO()
        with patch.dict(os.environ, self.env, clear=False):
            with redirect_stdout(out):
                code = entry.execute([*argv, "--home", str(self.home)])
        return code, out.getvalue()

    def _call(self, *argv: str) -> tuple[int, dict, str]:
        code, text = self._raw(*argv)
        lines = [line for line in text.splitlines() if line.strip()]
        self.assertEqual(len(lines), 1, text)
        data = json.loads(lines[0])
        self.assertIsInstance(data, dict)
        return code, data, text

    def _task(self, title: str, status: str) -> str:
        return self._task_in(self.layout, title, status)

    def _task_in(
        self, layout: ProjectLayout, title: str, status: str
    ) -> str:
        task = create_task(
            layout,
            title,
            ["Do it"],
            ["It is done"],
            repo_id="main",
        )
        update_task(layout, str(task["id"]), status=status)
        return str(task["id"])

    def _second_project(self) -> tuple[str, ProjectLayout]:
        other_id = self._linked_project(
            "other-project", "Other", {"main": self.home / "other-repo"}
        )
        (self.home / "other-repo").mkdir(parents=True, exist_ok=True)
        other = self.ledger.get_project(other_id)
        assert other is not None
        return other_id, ProjectLayout.detect(other["workspace"])

    def _release(self, status: str) -> dict:
        project = self.ledger.get_project(self.project_id)
        assert project is not None
        release = release_train.plan_release(
            self.layout,
            project,
            "20260101000000000000_release-work",
            "Release work",
            "Advance the release.",
            "minor",
            [],
        )
        release["status"] = status
        release_train.save_release(self.layout, release)
        return release

    def _linked_project(
        self, project_id: str, name: str, repos: dict[str, Path]
    ) -> str:
        root = self.home / "linked" / project_id
        (root / ".forgel").mkdir(parents=True, exist_ok=True)
        write_json(
            root / ".forgel" / "project.json",
            {
                "id": project_id,
                "name": name,
                "layout": "linked",
                "control": str(root),
                "repos": [
                    {"id": repo_id, "path": str(path)}
                    for repo_id, path in repos.items()
                ],
            },
        )
        self.ledger.create_project(project_id, name, "A brief.", str(root))
        return project_id

    # the project that holds the engine's active work

    def test_work_in_progress_names_its_project(self) -> None:
        self._task("Running change", "running")
        code, data, _ = self._call("active", "--json")
        self.assertEqual(code, 0, data)
        self.assertTrue(ENVELOPE.issubset(data.keys()), data)
        self.assertTrue(data["ok"])
        self.assertEqual(data["error"], "")
        self.assertEqual(data["kind"], "active")
        self.assertEqual(data["project"], {"id": self.project_id, "name": "Client"})
        self.assertIn("Client", data["text"])

    def test_work_under_review_names_its_project(self) -> None:
        self._task("Reviewed change", "review")
        code, data, _ = self._call("active", "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["project"]["id"], self.project_id)

    def test_no_active_work_is_a_successful_plain_answer(self) -> None:
        code, data, _ = self._call("active", "--json")
        self.assertEqual(code, 0, data)
        self.assertTrue(data["ok"])
        self.assertEqual(data["error"], "")
        self.assertIsNone(data["project"])
        self.assertEqual(data["text"], "No project is active.")
        self.assertNotIn(self.project_id, data["text"])

    def test_a_project_waiting_to_be_advanced_is_the_active_project(self) -> None:
        self._task("Queued change", "pending")
        code, data, _ = self._call("active", "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["project"]["id"], self.project_id)

    def test_a_finished_project_is_no_longer_active(self) -> None:
        task_id = self._task("Finished change", "pending")
        code, data, _ = self._call("active", "--json")
        self.assertEqual(data["project"]["id"], self.project_id)

        update_task(self.layout, task_id, status="done")
        code, data, _ = self._call("active", "--json")
        self.assertEqual(code, 0, data)
        self.assertIsNone(data["project"])

        task_id = self._task("Next change", "running")
        code, data, _ = self._call("active", "--json")
        self.assertEqual(data["project"]["id"], self.project_id)

        update_task(self.layout, task_id, status="failed")
        code, data, _ = self._call("active", "--json")
        self.assertIsNone(data["project"])

    def test_the_human_text_is_plain_without_json(self) -> None:
        code, text = self._raw("active")
        self.assertEqual(code, 0, text)
        self.assertEqual(text.strip(), "No project is active.")

    def test_a_running_release_names_its_project_without_a_running_task(
        self,
    ) -> None:
        self._release("running")
        code, data, _ = self._call("active", "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["project"], {"id": self.project_id, "name": "Client"})
        self.assertIn("Client", data["text"])

    def test_a_release_the_engine_still_has_to_publish_names_its_project(
        self,
    ) -> None:
        for status in ("ready", "finalizing"):
            with self.subTest(status=status):
                self._release(status)
                code, data, _ = self._call("active", "--json")
                self.assertEqual(code, 0, data)
                self.assertEqual(data["project"]["id"], self.project_id)

    def test_release_work_is_reported_before_queued_work_of_another_project(
        self,
    ) -> None:
        self._release("running")
        other_id = self._linked_project(
            "other-project", "Other", {"main": self.home / "other-repo"}
        )
        (self.home / "other-repo").mkdir(parents=True, exist_ok=True)
        other = self.ledger.get_project(other_id)
        assert other is not None
        other_layout = ProjectLayout.detect(other["workspace"])
        create_task(
            other_layout,
            "Queued change",
            ["Do it"],
            ["It is done"],
            repo_id="main",
        )
        code, data, _ = self._call("active", "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["project"]["id"], self.project_id)

    def test_a_release_the_engine_is_not_working_on_is_not_active(self) -> None:
        release = self._release("running")
        code, data, _ = self._call("active", "--json")
        self.assertEqual(data["project"]["id"], self.project_id)

        for status in ("planned", "blocked", "released", "tagged", "cancelled"):
            with self.subTest(status=status):
                release["status"] = status
                release_train.save_release(self.layout, release)
                code, data, _ = self._call("active", "--json")
                self.assertEqual(code, 0, data)
                self.assertIsNone(data["project"])
                self.assertEqual(data["text"], "No project is active.")

    def test_the_active_answer_states_the_engine_own_work_as_its_source(
        self,
    ) -> None:
        self._task("Running change", "running")
        other_id, _ = self._second_project()
        # The owner explicitly chose the other project for the conversation.
        code, chosen, _ = self._call("session", other_id, "--json")
        self.assertEqual(code, 0, chosen)
        self.assertEqual(chosen["kind"], "session")
        self.assertEqual(chosen["project"]["id"], other_id)

        code, active, _ = self._call("active", "--json")
        self.assertEqual(code, 0, active)
        self.assertEqual(active["kind"], "active")
        self.assertNotEqual(active["kind"], chosen["kind"])
        self.assertEqual(
            active["project"], {"id": self.project_id, "name": "Client"}
        )

    def test_work_moving_to_another_project_moves_the_answer(self) -> None:
        finished = self._task("Running change", "running")
        code, before, _ = self._call("active", "--json")
        self.assertEqual(code, 0, before)
        self.assertEqual(before["project"]["id"], self.project_id)

        other_id, other_layout = self._second_project()
        update_task(self.layout, finished, status="done")
        self._task_in(other_layout, "Next change", "running")

        code, after, _ = self._call("active", "--json")
        self.assertEqual(code, 0, after)
        self.assertEqual(after["project"]["id"], other_id)
        self.assertNotIn(self.project_id, after["text"])

    def test_a_request_naming_another_project_does_not_move_the_active_one(
        self,
    ) -> None:
        self._task("Running change", "running")
        other_id, other_layout = self._second_project()
        self._task_in(other_layout, "Other change", "pending")

        code, served, _ = self._call("status", other_id, "--json")
        self.assertEqual(code, 0, served)
        self.assertTrue(served["ok"])
        self.assertEqual(served["project"]["id"], other_id)

        code, active, _ = self._call("active", "--json")
        self.assertEqual(code, 0, active)
        self.assertEqual(active["project"]["id"], self.project_id)

    # the project that owns a folder

    def test_the_repository_root_names_its_project(self) -> None:
        code, data, _ = self._call("project-for", str(self.repo), "--json")
        self.assertEqual(code, 0, data)
        self.assertTrue(ENVELOPE.issubset(data.keys()), data)
        self.assertTrue(data["ok"])
        self.assertEqual(data["error"], "")
        self.assertEqual(data["kind"], "project_for")
        self.assertEqual(data["project"], {"id": self.project_id, "name": "Client"})

    def test_a_folder_nested_inside_a_repository_names_its_project(self) -> None:
        nested = self.repo / "src" / "deep" / "deeper"
        nested.mkdir(parents=True, exist_ok=True)
        code, data, _ = self._call("project-for", str(nested), "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["project"]["id"], self.project_id)
        self.assertEqual(data["project"]["name"], "Client")

    def test_a_folder_outside_every_repository_is_a_plain_no_match(self) -> None:
        outside = self.home / "elsewhere"
        outside.mkdir()
        code, data, _ = self._call("project-for", str(outside), "--json")
        self.assertEqual(code, 0, data)
        self.assertTrue(data["ok"])
        self.assertEqual(data["error"], "")
        self.assertIsNone(data["project"])
        self.assertEqual(
            data["text"], f"No project owns the folder {outside}."
        )
        self.assertNotIn(self.project_id, data["text"])

    def test_the_innermost_attached_repository_decides(self) -> None:
        base = self.home / "work"
        outer = base / "outer"
        inner = outer / "inner"
        (inner / "deep").mkdir(parents=True)
        (outer / "sibling").mkdir(parents=True)
        outer_id = self._linked_project("outer-project", "Outer", {"main": outer})
        inner_id = self._linked_project("inner-project", "Inner", {"main": inner})

        code, first, _ = self._call(
            "project-for", str(inner / "deep"), "--json"
        )
        self.assertEqual(code, 0, first)
        self.assertEqual(first["project"]["id"], inner_id)

        code, second, _ = self._call(
            "project-for", str(inner / "deep"), "--json"
        )
        self.assertEqual(code, 0, second)
        self.assertEqual(first, second)

        code, data, _ = self._call("project-for", str(outer / "sibling"), "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["project"]["id"], outer_id)

    def test_a_missing_folder_is_a_failure_not_a_no_match(self) -> None:
        missing = self.home / "no-such-folder"
        code, failure, _ = self._call("project-for", str(missing), "--json")
        self.assertNotEqual(code, 0)
        self.assertFalse(failure["ok"])
        self.assertTrue(failure["error"])
        self.assertNotIn("project", failure)
        self.assertEqual(failure["text"], "")

        outside = self.home / "elsewhere"
        outside.mkdir()
        code, no_match, _ = self._call("project-for", str(outside), "--json")
        self.assertEqual(code, 0, no_match)
        self.assertTrue(no_match["ok"])
        self.assertEqual(no_match["error"], "")
        self.assertNotEqual(no_match["ok"], failure["ok"])

    @unittest.skipIf(
        hasattr(os, "geteuid") and os.geteuid() == 0,
        "a root process can read any folder",
    )
    def test_an_unreadable_folder_is_a_failure(self) -> None:
        private = self.home / "private"
        private.mkdir()
        os.chmod(private, 0)
        self.addCleanup(os.chmod, private, 0o700)
        code, data, _ = self._call("project-for", str(private), "--json")
        self.assertNotEqual(code, 0)
        self.assertFalse(data["ok"])
        self.assertTrue(data["error"])
        self.assertNotIn("project", data)

    # one chosen project per conversation

    def test_a_recorded_choice_is_what_the_conversation_reports(self) -> None:
        code, data, _ = self._call("session", self.project_id, "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["project"]["id"], self.project_id)

        code, data, _ = self._call("session", "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["project"]["id"], self.project_id)

    def test_a_recorded_choice_is_not_replaced_by_the_questions(self) -> None:
        other_id = self._linked_project(
            "other-project", "Other", {"main": self.home / "other-repo"}
        )
        (self.home / "other-repo").mkdir(parents=True, exist_ok=True)
        self._call("session", self.project_id, "--json")

        other = self.ledger.get_project(other_id)
        assert other is not None
        other_layout = ProjectLayout.detect(other["workspace"])
        create_task(
            other_layout,
            "Other change",
            ["Do it"],
            ["It is done"],
            repo_id="main",
        )
        running = list_tasks(other_layout)[0]
        update_task(other_layout, str(running["id"]), status="running")

        code, data, _ = self._call("active", "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["project"]["id"], other_id)

        code, data, _ = self._call(
            "project-for", str(self.home / "other-repo"), "--json"
        )
        self.assertEqual(code, 0, data)
        self.assertEqual(data["project"]["id"], other_id)

        code, data, _ = self._call("session", "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["project"]["id"], self.project_id)
        self.assertEqual(set(data["project"]), {"id", "name"})

    def test_releasing_a_choice_leaves_the_conversation_with_none(self) -> None:
        self._call("session", self.project_id, "--json")
        code, data, _ = self._call("session", "--release", "--json")
        self.assertEqual(code, 0, data)
        self.assertTrue(data["ok"])
        self.assertEqual(data["error"], "")
        self.assertIsNone(data["project"])
        self.assertEqual(data["text"], "Session local has no project selected.")
        self.assertIsNone(self.ledger.get_session(0))

        code, data, _ = self._call("session", "--json")
        self.assertEqual(code, 0, data)
        self.assertIsNone(data["project"])

        # Nothing resolves on its own after a release: the question about the
        # engine's active work still answers what the engine is doing.
        self._task("Running change", "running")
        code, data, _ = self._call("active", "--json")
        self.assertEqual(data["project"]["id"], self.project_id)
        self.assertIsNone(self.ledger.get_session(0))

    def test_releasing_one_conversation_leaves_the_other_alone(self) -> None:
        self._call("session", self.project_id, "--json")
        self._call(
            "session", self.project_id, "--session", "other", "--json"
        )
        code, data, _ = self._call(
            "session", "--release", "--session", "other", "--json"
        )
        self.assertEqual(code, 0, data)
        self.assertEqual(data["session"], "other")
        self.assertIsNone(data["project"])

        code, data, _ = self._call("session", "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["session"], "local")
        self.assertEqual(data["project"]["id"], self.project_id)

    # nothing existing changed

    def test_the_questions_change_nothing(self) -> None:
        task_id = self._task("Queued change", "pending")
        self._call("session", self.project_id, "--json")
        before_tasks = json.dumps(list_tasks(self.layout), sort_keys=True)
        before_metadata = (self.layout.root / "project.json").read_text(
            encoding="utf-8"
        )

        self._call("active", "--json")
        self._call("project-for", str(self.repo), "--json")
        self._call("project-for", str(self.home), "--json")

        self.assertEqual(
            json.dumps(list_tasks(self.layout), sort_keys=True), before_tasks
        )
        self.assertEqual(
            (self.layout.root / "project.json").read_text(encoding="utf-8"),
            before_metadata,
        )
        self.assertEqual(self.ledger.get_session(0), self.project_id)
        self.assertEqual(
            [task["status"] for task in list_tasks(self.layout)], ["pending"]
        )
        self.assertEqual(list_tasks(self.layout)[0]["id"], task_id)
        self.assertIsNone(self.ledger.checkpoint_state(self.project_id))

    def test_existing_questions_keep_their_answer(self) -> None:
        self._task("Queued change", "pending")
        code, before, _ = self._call("status", self.project_id, "--json")
        self.assertEqual(code, 0, before)

        self._call("active", "--json")
        self._call("project-for", str(self.repo), "--json")

        code, after, _ = self._call("status", self.project_id, "--json")
        self.assertEqual(code, 0, after)
        self.assertEqual(after, before)

        code, data, _ = self._call("tasks", self.project_id, "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(len(data["tasks"]), 1)

    def test_the_new_commands_are_taken_over_by_the_client(self) -> None:
        parser = client.build_parser()
        self.assertIs(
            parser.parse_args(["active", "--json"]).func, client_cli.active
        )
        parsed = parser.parse_args(["project-for", ".", "--json"])
        self.assertIs(parsed.func, client_cli.project_for)
        self.assertEqual(parsed.folder, ".")


if __name__ == "__main__":
    unittest.main()
