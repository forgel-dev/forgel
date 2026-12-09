from __future__ import annotations

import json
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

SPEC = json.dumps(
    {
        "problem": "The notes are missing.",
        "outcome": "The notes are present.",
        "scope": ["the notes"],
        "non_goals": [],
        "requirements": ["The notes are present."],
        "acceptance": ["The notes are present."],
        "constraints": [],
        "assumptions": [],
        "risks": [],
        "goals": ["The notes are present."],
        "user_decisions": [],
        "user_stories": [],
        "open_questions": [],
        "related_documents": [],
        "revision_history": [],
        "external_dependencies": [],
    }
)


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
            ScriptedModelClient([]),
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
            ScriptedModelClient([]),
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

    def test_an_unowned_path_gets_its_own_task(self) -> None:
        write_text(self.repo / "extra.py", "value = 2\n")
        source = self._review_source(
            [{"path": "extra.py", "reason": "no task owns it"}]
        )

        escalation_routing.route_escalated_files(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([SPEC, SPEC]),
            log=lambda _m: None,
        )

        stored_source = get_task(self.layout, str(source["id"]))
        assert stored_source is not None
        self.assertEqual(stored_source["status"], "done")
        self.assertEqual(stored_source["result"]["escalated"], [])
        created = [
            task
            for task in list_tasks(self.layout)
            if str(task["id"]) != str(source["id"])
            and str(task.get("title") or "").startswith(
                "Complete the change left by"
            )
        ]
        self.assertEqual(len(created), 1)
        self.assertEqual(created[0]["status"], "pending")
        self.assertEqual(
            created[0]["carry_over"]["files"], ["extra.py"]
        )

    def test_an_already_decided_path_is_cleared_and_released(self) -> None:
        source = self._review_source(
            [{"path": "decided.py", "reason": "already handled"}]
        )

        escalation_routing.route_escalated_files(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([]),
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
