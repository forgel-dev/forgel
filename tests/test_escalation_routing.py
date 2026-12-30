from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from forgel import escalation_routing, tasks
from forgel.artifacts import write_text
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.tasks import create_task, get_task, list_tasks, update_task

REPO_ROOT = Path(__file__).resolve().parents[1]


class EscalationRoutingTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.settings = Settings(
            home=Path(self._tmp.name),
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        project_id = create_project(
            self.settings, self.ledger, "routing", "A brief."
        )
        self.project = self.ledger.get_project(project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])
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
        subprocess.run(
            ["git", "init", "-q"], cwd=self.repo, check=True
        )

    def _task(self, title: str, status: str, result: dict) -> dict:
        task = create_task(
            self.layout, title, ["A"], ["B"], repo_id="main"
        )
        update_task(
            self.layout, str(task["id"]), status=status, result=result
        )
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        return stored

    def _review_source(self, escalated: list[dict[str, str]]) -> dict:
        return self._task(
            "Source work",
            "review",
            {
                "qa": {"status": "pass"},
                "review": {"status": "pass"},
                "acceptance": {
                    "status": "pending",
                    "reason": "the task escalated files",
                },
                "escalated": escalated,
            },
        )

    def test_a_failed_owner_is_resumed_at_implementation(self) -> None:
        write_text(self.repo / "extra.py", "value = 2\n")
        source = self._review_source(
            [{"path": "extra.py", "reason": "belongs to the installer"}]
        )
        owner = self._task(
            "Installer work",
            "failed",
            {
                "files_changed": ["extra.py"],
                "failure": {"kind": "code", "message": "the test failed"},
            },
        )

        actions = escalation_routing.route_escalated_files(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            log=lambda _m: None,
        )

        stored_source = get_task(self.layout, str(source["id"]))
        stored_owner = get_task(self.layout, str(owner["id"]))
        assert stored_source is not None and stored_owner is not None
        self.assertEqual(stored_source["status"], "done")
        self.assertEqual(stored_source["result"]["escalated"], [])
        self.assertEqual(
            stored_source["result"]["escalation_routes"][0]["to"],
            owner["id"],
        )
        self.assertEqual(stored_owner["status"], "pending")
        self.assertEqual(
            stored_owner["result"]["resume_stage"], "developer"
        )
        self.assertIn("extra.py", stored_owner["carry_over"]["files"])
        self.assertTrue(
            any(action.startswith("routed:") for action in actions)
        )

    def test_an_owner_is_resumed_even_with_a_legacy_block_marker(self) -> None:
        write_text(self.repo / "extra.py", "value = 2\n")
        source = self._review_source(
            [{"path": "extra.py", "reason": "belongs to the installer"}]
        )
        owner = self._task(
            "Installer work",
            "blocked",
            {
                "files_changed": ["extra.py"],
                "blocked_by": "decision",
            },
        )

        escalation_routing.route_escalated_files(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            log=lambda _m: None,
        )

        stored_source = get_task(self.layout, str(source["id"]))
        stored_owner = get_task(self.layout, str(owner["id"]))
        assert stored_source is not None and stored_owner is not None
        self.assertEqual(stored_source["status"], "done")
        self.assertEqual(stored_owner["status"], "pending")
        self.assertEqual(
            stored_owner["result"]["resume_stage"], "developer"
        )
        self.assertNotIn("blocked_by", stored_owner["result"])
        self.assertIn("extra.py", stored_owner["carry_over"]["files"])

    def test_an_unowned_path_waits_for_the_controller(self) -> None:
        write_text(self.repo / "extra.py", "value = 2\n")
        source = self._review_source(
            [{"path": "extra.py", "reason": "no task owns it"}]
        )

        actions = escalation_routing.route_escalated_files(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            log=lambda _m: None,
        )

        stored_source = get_task(self.layout, str(source["id"]))
        assert stored_source is not None
        self.assertEqual(stored_source["status"], "done")
        self.assertEqual(
            [item["path"] for item in stored_source["result"]["escalated"]],
            ["extra.py"],
        )
        self.assertEqual(len(list_tasks(self.layout)), 1)
        self.assertIn(f"held:{source['id']}", actions)

    def _route(self) -> list[str]:
        return escalation_routing.route_escalated_files(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            log=lambda _m: None,
        )

    def test_a_directory_in_the_change_set_owns_the_path_beneath_it(self) -> None:
        write_text(self.repo / "src" / "notes.py", "value = 2\n")
        source = self._review_source(
            [{"path": "src/notes.py", "reason": "left behind"}]
        )
        owner = self._task(
            "Directory work", "pending", {"files_changed": ["src"]}
        )

        self._route()

        stored_source = get_task(self.layout, str(source["id"]))
        stored_owner = get_task(self.layout, str(owner["id"]))
        assert stored_source is not None and stored_owner is not None
        self.assertEqual(stored_source["result"]["escalated"], [])
        self.assertEqual(
            stored_source["result"]["escalation_routes"][0]["to"],
            owner["id"],
        )
        self.assertIn("src/notes.py", stored_owner["carry_over"]["files"])
        self.assertEqual(
            stored_owner["result"]["resume_stage"], "developer"
        )

    def test_a_recorded_exact_path_beats_a_containing_directory(self) -> None:
        write_text(self.repo / "src" / "notes.py", "value = 2\n")
        source = self._review_source(
            [{"path": "src/notes.py", "reason": "left behind"}]
        )
        exact = self._task(
            "Exact work", "pending", {"files_changed": ["src/notes.py"]}
        )
        update_task(
            self.layout,
            str(exact["id"]),
            created_at="2026-12-01T10:00:00+00:00",
        )
        directory = self._task(
            "Directory work", "pending", {"files_changed": ["src"]}
        )
        update_task(
            self.layout,
            str(directory["id"]),
            created_at="2026-12-02T10:00:00+00:00",
        )

        self._route()

        stored = get_task(self.layout, str(exact["id"]))
        assert stored is not None
        self.assertIn("src/notes.py", stored["carry_over"]["files"])
        stored_directory = get_task(self.layout, str(directory["id"]))
        assert stored_directory is not None
        self.assertEqual(stored_directory["carry_over"], {})
        stored_source = get_task(self.layout, str(source["id"]))
        assert stored_source is not None
        self.assertEqual(
            stored_source["result"]["escalation_routes"][0]["to"],
            exact["id"],
        )

    def test_the_most_recently_created_owner_wins_an_equal_claim(self) -> None:
        write_text(self.repo / "extra.py", "value = 2\n")
        source = self._review_source(
            [{"path": "extra.py", "reason": "left behind"}]
        )
        older = self._task(
            "Older work", "pending", {"files_changed": ["extra.py"]}
        )
        update_task(
            self.layout,
            str(older["id"]),
            created_at="2026-12-01T10:00:00+00:00",
        )
        newer = self._task(
            "Newer work", "pending", {"files_changed": ["extra.py"]}
        )
        update_task(
            self.layout,
            str(newer["id"]),
            created_at="2026-12-02T10:00:00+00:00",
        )

        self._route()

        stored = get_task(self.layout, str(newer["id"]))
        assert stored is not None
        self.assertIn("extra.py", stored["carry_over"]["files"])
        stored_older = get_task(self.layout, str(older["id"]))
        assert stored_older is not None
        self.assertEqual(stored_older["carry_over"], {})
        stored_source = get_task(self.layout, str(source["id"]))
        assert stored_source is not None
        self.assertEqual(
            stored_source["result"]["escalation_routes"][0]["to"],
            newer["id"],
        )

    def test_a_finished_or_foreign_task_never_owns_the_path(self) -> None:
        write_text(self.repo / "extra.py", "value = 2\n")
        source = self._review_source(
            [{"path": "extra.py", "reason": "nobody owns it"}]
        )
        done = self._task(
            "Finished work", "done", {"files_changed": ["extra.py"]}
        )
        foreign = create_task(
            self.layout, "Foreign work", ["A"], ["B"], repo_id="web"
        )
        update_task(
            self.layout,
            str(foreign["id"]),
            result={"files_changed": ["extra.py"]},
        )

        self._route()

        stored_done = get_task(self.layout, str(done["id"]))
        stored_foreign = get_task(self.layout, str(foreign["id"]))
        assert stored_done is not None and stored_foreign is not None
        self.assertEqual(stored_done["carry_over"], {})
        self.assertEqual(stored_foreign["carry_over"], {})
        self.assertEqual(stored_foreign["result"]["files_changed"], ["extra.py"])
        stored_source = get_task(self.layout, str(source["id"]))
        assert stored_source is not None
        self.assertEqual(stored_source["status"], "done")
        self.assertEqual(
            [item["path"] for item in stored_source["result"]["escalated"]],
            ["extra.py"],
        )
        self.assertEqual(
            {
                str(task["id"])
                for task in list_tasks(self.layout)
            },
            {str(source["id"]), str(done["id"]), str(foreign["id"])},
        )

    def test_a_failed_owner_keeps_its_failure_as_history(self) -> None:
        write_text(self.repo / "extra.py", "value = 2\n")
        self._review_source(
            [{"path": "extra.py", "reason": "belongs to the installer"}]
        )
        owner = self._task(
            "Installer work",
            "failed",
            {
                "files_changed": ["extra.py"],
                "failure": {"kind": "code", "message": "the test failed"},
            },
        )

        self._route()

        stored = get_task(self.layout, str(owner["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertEqual(
            stored["result"]["last_failure"]["message"], "the test failed"
        )
        self.assertNotIn("failure", stored["result"])

    def test_a_review_owner_loses_its_pending_acceptance(self) -> None:
        write_text(self.repo / "extra.py", "value = 2\n")
        self._review_source(
            [{"path": "extra.py", "reason": "belongs to the reviewer"}]
        )
        owner = self._task(
            "Review work",
            "review",
            {
                "files_changed": ["extra.py"],
                "review": {"status": "pass"},
                "acceptance": {"status": "pending", "reason": "waiting"},
            },
        )

        self._route()

        stored = get_task(self.layout, str(owner["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        # Task acceptance is gone: an old acceptance record is neither used
        # nor rewritten nor deleted when the owner resumes at implementation.
        self.assertEqual(
            stored["result"]["acceptance"],
            {"status": "pending", "reason": "waiting"},
        )
        self.assertEqual(stored["result"]["resume_stage"], "developer")

    def test_a_finished_source_stays_finished_while_its_file_is_routed(
        self,
    ) -> None:
        write_text(self.repo / "extra.py", "value = 2\n")
        source = self._task(
            "Delivered work",
            "done",
            {
                "review": {"status": "pass"},
                "escalated": [
                    {"path": "extra.py", "reason": "belongs to the installer"}
                ],
            },
        )
        owner = self._task(
            "Installer work", "pending", {"files_changed": ["extra.py"]}
        )

        actions = self._route()

        stored_source = get_task(self.layout, str(source["id"]))
        stored_owner = get_task(self.layout, str(owner["id"]))
        assert stored_source is not None and stored_owner is not None
        # The reviewed task is finished and stays finished: the leftover
        # change is the owner's work, not a reason to re-open it.
        self.assertEqual(stored_source["status"], "done")
        self.assertEqual(stored_source["result"]["escalated"], [])
        self.assertEqual(
            stored_source["result"]["escalation_routes"][0]["to"],
            owner["id"],
        )
        self.assertEqual(stored_owner["status"], "pending")
        self.assertEqual(
            stored_owner["result"]["resume_stage"], "developer"
        )
        self.assertIn("extra.py", stored_owner["carry_over"]["files"])
        self.assertIn(
            f"routed:{source['id']}:extra.py:{owner['id']}", actions
        )

    def test_a_running_owner_takes_the_path_without_restarting(self) -> None:
        write_text(self.repo / "extra.py", "value = 2\n")
        self._review_source(
            [{"path": "extra.py", "reason": "belongs to the running task"}]
        )
        owner = self._task(
            "Running work", "running", {"files_changed": ["extra.py"]}
        )

        self._route()

        stored = get_task(self.layout, str(owner["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        self.assertIn("extra.py", stored["carry_over"]["files"])
        self.assertNotIn("resume_stage", stored["result"])

    def test_a_held_owner_keeps_the_hold_reason_as_history(self) -> None:
        from forgel.release_train import eligible_pending_task

        write_text(self.repo / "extra.py", "value = 2\n")
        self._review_source(
            [{"path": "extra.py", "reason": "belongs to the held task"}]
        )
        owner = self._task(
            "Held work",
            "blocked",
            {
                "files_changed": ["extra.py"],
                "summary": "blocked: pick the output format",
                "blocked_by": "decision",
            },
        )

        self._route()

        stored = get_task(self.layout, str(owner["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertNotIn("blocked_by", stored["result"])
        self.assertEqual(
            stored["result"]["hold_history"][0]["reason"],
            "pick the output format",
        )
        eligible = eligible_pending_task(self.layout)
        assert eligible is not None
        self.assertEqual(eligible["id"], owner["id"])

    def test_a_controller_hold_keeps_its_recorded_reason(self) -> None:
        write_text(self.repo / "extra.py", "value = 2\n")
        self._review_source(
            [{"path": "extra.py", "reason": "belongs to the held task"}]
        )
        owner = self._task(
            "Owner question",
            "blocked",
            {
                "files_changed": ["extra.py"],
                "summary": "needs the owner: choose the badge colour",
                "blocked_by": "owner",
            },
        )

        self._route()

        stored = get_task(self.layout, str(owner["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertNotIn("blocked_by", stored["result"])
        history = stored["result"]["hold_history"]
        self.assertEqual(
            history[0]["reason"],
            "needs the owner: choose the badge colour",
        )
        self.assertEqual(history[0]["held_by"], "owner")

    def test_a_plan_note_does_not_park_a_task_that_took_routed_files(
        self,
    ) -> None:
        from forgel.release_train import eligible_pending_task

        write_text(self.repo / "extra.py", "value = 2\n")
        self._review_source(
            [{"path": "extra.py", "reason": "belongs to the noted task"}]
        )
        owner = self._task(
            "Noted work",
            "pending",
            {
                "files_changed": ["extra.py"],
                "plan_note": "the work waits for a decision",
            },
        )

        self._route()

        stored = get_task(self.layout, str(owner["id"]))
        assert stored is not None
        self.assertIn("extra.py", stored["carry_over"]["files"])
        self.assertEqual(
            stored["result"]["plan_note"], "the work waits for a decision"
        )
        eligible = eligible_pending_task(self.layout)
        assert eligible is not None
        self.assertEqual(eligible["id"], owner["id"])

    def test_a_routed_path_is_not_handed_on_again(self) -> None:
        write_text(self.repo / "extra.py", "value = 2\n")
        self._review_source(
            [{"path": "extra.py", "reason": "belongs to the installer"}]
        )
        owner = self._task(
            "Installer work", "pending", {"files_changed": ["extra.py"]}
        )

        self.assertTrue(self._route())
        self.assertEqual(self._route(), [])

        stored = get_task(self.layout, str(owner["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertIn("extra.py", stored["carry_over"]["files"])

    def test_an_already_decided_path_is_cleared_and_released(self) -> None:
        source = self._review_source(
            [{"path": "decided.py", "reason": "already handled"}]
        )

        escalation_routing.route_escalated_files(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            log=lambda _m: None,
        )

        stored = get_task(self.layout, str(source["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "done")
        self.assertEqual(stored["result"]["escalated"], [])
        routes = stored["result"].get("escalation_routes") or []
        self.assertEqual(routes[0]["path"], "decided.py")
        self.assertEqual(routes[0]["to"], "")


class DeveloperResumeTest(unittest.TestCase):
    def test_the_runtime_runs_implementation_for_a_developer_resume(
        self,
    ) -> None:
        from types import SimpleNamespace
        from unittest.mock import patch

        from forgel.daemon import run_daemon
        from forgel.program_manifest import set_entries

        with tempfile.TemporaryDirectory() as tmp:
            settings = Settings(
                home=Path(tmp),
                registry_path=REPO_ROOT / "registry" / "recipes.json",
                templates_path=REPO_ROOT
                / "src"
                / "forgel"
                / "templates",
                jurisdiction_path=REPO_ROOT / "jurisdiction",
                qa_runtime="local",
            )
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)
            project_id = create_project(
                settings, ledger, "Developer", "A brief.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            set_entries(
                layout,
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
            task = create_task(
                layout, "Routed work", ["A"], ["B"], repo_id="main"
            )
            tasks.update_task(
                layout,
                str(task["id"]),
                status="pending",
                result={
                    "files_changed": ["extra.py"],
                    "resume_stage": "developer",
                },
            )

            with patch(
                "forgel.daemon.process_task_result"
            ) as pipeline, patch(
                "forgel.daemon.CodingAgent"
            ) as agent:
                agent.return_value.run.return_value = SimpleNamespace(
                    status="paused", summary="", steps=0, control=None
                )
                run_daemon(
                    settings,
                    ledger,
                    once=True,
                    log=lambda _m: None,
                    client=ScriptedModelClient([]),
                )

            pipeline.assert_not_called()
            agent.return_value.run.assert_called_once()
            stored = get_task(layout, str(task["id"]))
            assert stored is not None
            self.assertEqual(stored["status"], "paused")
            self.assertNotIn(
                "resume_stage", stored.get("result") or {}
            )


if __name__ == "__main__":
    unittest.main()
