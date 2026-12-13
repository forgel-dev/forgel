from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from forgel import product, tasks, work_state
from forgel.agent import SYSTEM_PROMPT, ProjectAgent, parse_answer
from forgel.artifacts import write_json
from forgel.chat import CommandRouter
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.projects import create_project

REPO_ROOT = Path(__file__).resolve().parents[1]

LATER = [
    {
        "title": "Billing reports",
        "status": product.RECORDED_RELEASE,
        "release": "",
        "functionality": "statements; exports",
        "request_digest": "",
    },
    {
        "title": "Billing settings",
        "status": product.RECORDED_RELEASE,
        "release": "",
        "functionality": "owner-editable rules",
        "request_digest": "",
    },
    {
        "title": "Billing audits",
        "status": product.RECORDED_RELEASE,
        "release": "",
        "functionality": "audit trails",
        "request_digest": "",
    },
]


class RoadmapEditTest(unittest.TestCase):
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
            self.settings, self.ledger, "roadmap", "A product."
        )
        self.project = self.ledger.get_project(project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])
        self._save_roadmap([dict(item) for item in LATER])

    # ------------------------------------------------------------- helpers

    def _save_roadmap(self, milestones: list[dict]) -> None:
        stored = product.load(self.layout)
        stored["roadmap"] = {"milestones": milestones}
        product.save(self.layout, stored)

    def _roadmap(self) -> list[dict]:
        return product.load(self.layout)["roadmap"]["milestones"]

    def _entries(self) -> list[tuple[str, str]]:
        return [
            (item["title"], item["functionality"])
            for item in self._roadmap()
        ]

    def _edit(self, operation: str, **values: str) -> dict:
        return product.edit_roadmap(self.layout, operation, **values)

    def _start_release(self, title: str, release_id: str = "r1") -> Path:
        path = self.layout.artifact(
            f"docs/program/releases/{release_id}/release.json"
        )
        write_json(
            path,
            {
                "id": release_id,
                "title": title,
                "status": "running",
                "plan_id": "plan-1",
                "tasks": [],
                "repos": {},
            },
        )
        return path

    # ---------------------------------------------------------------- add

    def test_an_added_later_release_goes_last_and_keeps_the_rest(self) -> None:
        outcome = self._edit(
            "add",
            title="Billing exports",
            functionality="scheduled export runs",
        )

        self.assertTrue(outcome["applied"])
        self.assertEqual(
            self._entries(),
            [
                ("Billing reports", "statements; exports"),
                ("Billing settings", "owner-editable rules"),
                ("Billing audits", "audit trails"),
                ("Billing exports", "scheduled export runs"),
            ],
        )
        self.assertEqual(
            self._roadmap()[-1]["status"], product.RECORDED_RELEASE
        )
        self.assertIn("Billing exports", outcome["message"])
        self.assertIn("scheduled export runs", outcome["message"])
        self.assertIn("No release was planned", outcome["message"])

    def test_an_added_later_release_takes_the_named_place(self) -> None:
        self._edit(
            "add",
            title="Billing exports",
            functionality="scheduled export runs",
            position="Billing reports",
        )
        self.assertEqual(
            [item["title"] for item in self._roadmap()],
            [
                "Billing reports",
                "Billing exports",
                "Billing settings",
                "Billing audits",
            ],
        )

        self._edit(
            "add",
            title="Billing import",
            functionality="incoming ledgers",
            position="1",
        )
        self.assertEqual(
            [item["title"] for item in self._roadmap()],
            [
                "Billing import",
                "Billing reports",
                "Billing exports",
                "Billing settings",
                "Billing audits",
            ],
        )

    def test_an_out_of_range_place_changes_nothing(self) -> None:
        outcome = self._edit(
            "add", title="Billing exports", functionality="runs", position="9"
        )
        self.assertFalse(outcome["applied"])
        self.assertEqual(
            [item["title"] for item in self._roadmap()],
            [item["title"] for item in LATER],
        )

    def test_a_duplicate_later_release_is_refused(self) -> None:
        outcome = self._edit(
            "add", title="Billing settings", functionality="something else"
        )
        self.assertFalse(outcome["applied"])
        self.assertEqual(
            self._roadmap()[1]["functionality"], "owner-editable rules"
        )

    # ------------------------------------------------------------- remove

    def test_removing_a_later_release_keeps_the_rest_in_order(self) -> None:
        outcome = self._edit("remove", release="Billing settings")

        self.assertTrue(outcome["applied"])
        self.assertEqual(
            self._entries(),
            [
                ("Billing reports", "statements; exports"),
                ("Billing audits", "audit trails"),
            ],
        )
        self.assertIn("Billing settings", outcome["message"])

    def test_removing_named_functionality_keeps_that_release(self) -> None:
        outcome = self._edit(
            "remove", release="Billing reports", functionality="exports"
        )

        self.assertTrue(outcome["applied"])
        self.assertEqual(
            self._entries(),
            [
                ("Billing reports", "statements"),
                ("Billing settings", "owner-editable rules"),
                ("Billing audits", "audit trails"),
            ],
        )
        self.assertNotIn(
            "exports", self._roadmap()[0]["functionality"]
        )
        self.assertIn("Billing reports", outcome["message"])

    def test_functionality_named_without_a_release_is_removed_once(self) -> None:
        outcome = self._edit("remove", functionality="audit trails")

        self.assertTrue(outcome["applied"])
        self.assertEqual(
            self._entries(),
            [
                ("Billing reports", "statements; exports"),
                ("Billing settings", "owner-editable rules"),
                ("Billing audits", ""),
            ],
        )
        self.assertIn("Billing audits", outcome["message"])

    # ------------------------------------------------------------- change

    def test_a_change_replaces_the_old_wording(self) -> None:
        outcome = self._edit(
            "change",
            release="Billing settings",
            functionality="self-service plan changes",
        )

        self.assertTrue(outcome["applied"])
        self.assertEqual(
            self._entries(),
            [
                ("Billing reports", "statements; exports"),
                ("Billing settings", "self-service plan changes"),
                ("Billing audits", "audit trails"),
            ],
        )
        self.assertIn("Billing settings", outcome["message"])
        self.assertIn("self-service plan changes", outcome["message"])
        saved = product.load(self.layout)
        self.assertNotIn(
            "owner-editable rules",
            json.dumps(saved["roadmap"]),
        )

    # --------------------------------------------------------------- move

    def test_a_move_leaves_the_functionality_only_under_the_destination(
        self,
    ) -> None:
        outcome = self._edit(
            "move",
            functionality="exports",
            source="Billing reports",
            destination="Billing audits",
        )

        self.assertTrue(outcome["applied"])
        self.assertEqual(
            self._entries(),
            [
                ("Billing reports", "statements"),
                ("Billing settings", "owner-editable rules"),
                ("Billing audits", "audit trails; exports"),
            ],
        )
        self.assertIn("Billing reports", outcome["message"])
        self.assertIn("Billing audits", outcome["message"])

    def test_a_move_without_a_source_finds_the_one_release(self) -> None:
        outcome = self._edit(
            "move",
            functionality="owner-editable rules",
            destination="Billing reports",
        )

        self.assertTrue(outcome["applied"])
        self.assertEqual(
            self._entries(),
            [
                ("Billing reports", "statements; exports; owner-editable rules"),
                ("Billing settings", ""),
                ("Billing audits", "audit trails"),
            ],
        )

    # ---------------------------------------------------- unclear targets

    def test_a_target_matching_several_entries_changes_nothing(self) -> None:
        before = self._roadmap()
        for operation, values in (
            ("remove", {"release": "Billing"}),
            ("change", {"release": "Billing", "functionality": "anything"}),
            (
                "move",
                {"functionality": "rules", "destination": "Billing"},
            ),
        ):
            with self.subTest(operation=operation):
                outcome = self._edit(operation, **values)
                self.assertFalse(outcome["applied"])
                self.assertIn("several", outcome["message"])
                self.assertIn("nothing was changed", outcome["message"])
                self.assertEqual(self._roadmap(), before)

    def test_a_target_matching_nothing_changes_nothing(self) -> None:
        before = self._roadmap()
        outcome = self._edit("remove", release="Payments")
        self.assertFalse(outcome["applied"])
        self.assertIn("Nothing on the roadmap matches", outcome["message"])
        self.assertIn("Tell me which", outcome["message"])
        self.assertEqual(self._roadmap(), before)

    def test_an_unknown_operation_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            self._edit("rename", title="Billing reports")

    # ------------------------------------------------ running work untouched

    def test_a_started_release_is_never_edited(self) -> None:
        release_path = self._start_release("Billing settings")
        before = release_path.read_text(encoding="utf-8")
        roadmap = self._roadmap()

        for operation, values in (
            ("change", {"release": "Billing settings", "functionality": "x"}),
            ("remove", {"release": "Billing settings"}),
            (
                "move",
                {
                    "functionality": "statements",
                    "source": "Billing reports",
                    "destination": "Billing settings",
                },
            ),
        ):
            with self.subTest(operation=operation):
                outcome = self._edit(operation, **values)
                self.assertFalse(outcome["applied"])
                self.assertIn("already started", outcome["message"])
                self.assertEqual(self._roadmap(), roadmap)

        self.assertEqual(
            release_path.read_text(encoding="utf-8"), before
        )

    def test_an_edit_creates_no_task_and_starts_no_release(self) -> None:
        release_path = self._start_release("Billing settings")
        task = tasks.create_task(
            self.layout,
            "A running task",
            ["The result is delivered"],
            ["The result is verified"],
            repo_id="api",
            release_id="r1",
        )
        tasks.update_task(self.layout, str(task["id"]), status="running")
        release_before = release_path.read_text(encoding="utf-8")
        tasks_before = tasks.listed_tasks(self.layout)

        self._edit(
            "add", title="Billing exports", functionality="scheduled runs"
        )

        self.assertEqual(
            release_path.read_text(encoding="utf-8"), release_before
        )
        self.assertEqual(tasks.listed_tasks(self.layout), tasks_before)
        self.assertEqual(
            len(product.load(self.layout)["roadmap"]["milestones"]),
            len(LATER) + 1,
        )

    # --------------------------------------------------- read back at once

    def test_the_changed_roadmap_is_read_back_at_once(self) -> None:
        self._edit(
            "change",
            release="Billing audits",
            functionality="reviewed audit trails",
        )

        text = work_state.render(self.layout)
        self.assertIn("Billing audits", text)
        self.assertIn("reviewed audit trails", text)
        self.assertNotIn("Billing audits — audit trails", text)

    def test_every_unnamed_entry_survives_a_series_of_edits(self) -> None:
        untouched = (LATER[0]["title"], LATER[0]["functionality"])
        self._edit(
            "add",
            title="Billing exports",
            functionality="scheduled runs",
            position="Billing reports",
        )
        self._edit(
            "change",
            release="Billing settings",
            functionality="self-service plan changes",
        )
        self._edit(
            "remove", release="Billing audits", functionality="audit"
        )

        entries = self._entries()
        self.assertEqual(entries[0], untouched)
        self.assertEqual(
            [item["title"] for item in self._roadmap()],
            [
                "Billing reports",
                "Billing exports",
                "Billing settings",
                "Billing audits",
            ],
        )


class RoadmapOwnerOnlyTest(unittest.TestCase):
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
            self.settings, self.ledger, "owner", "A product."
        )
        self.project = self.ledger.get_project(project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])
        stored = product.load(self.layout)
        stored["roadmap"] = {"milestones": [dict(item) for item in LATER]}
        product.save(self.layout, stored)

    def _proposal(self, milestones: list[dict]) -> str:
        stored = product.load(self.layout)
        return json.dumps(
            {
                "goal": stored["goal"],
                "stacks": stored["stacks"],
                "repositories": stored["repositories"],
                "decisions": stored["decisions"],
                "roadmap": {"milestones": milestones},
            }
        )

    def test_the_product_agent_cannot_change_any_roadmap_item(self) -> None:
        recorded = product.load(self.layout)["roadmap"]["milestones"]
        renamed = [dict(item, title="Billing exports") for item in recorded]
        client = ScriptedModelClient(
            [self._proposal(renamed), self._proposal(recorded)]
        )
        product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Answer a question about the product.",
            client,
            log=lambda _m: None,
        )
        self.assertEqual(len(client.requests), 2)
        self.assertIn(
            "explicit owner instruction",
            client.requests[1][-1].content,
        )
        self.assertEqual(
            product.load(self.layout)["roadmap"]["milestones"], recorded
        )


class RoadmapAgentActionTest(unittest.TestCase):
    def test_the_roadmap_action_is_offered_to_the_agent(self) -> None:
        answer = parse_answer(
            json.dumps(
                {
                    "kind": "action",
                    "action": "roadmap",
                    "action_args": {
                        "operation": "add",
                        "title": "Later release",
                        "functionality": "the rest",
                    },
                }
            )
        )
        self.assertEqual(answer["kind"], "action")
        self.assertEqual(answer["action"], "roadmap")
        self.assertEqual(
            answer["action_args"]["operation"], "add"
        )
        self.assertIn("roadmap {operation", SYSTEM_PROMPT)
        self.assertIn(
            "The roadmap of later releases changes only on an explicit "
            "owner instruction",
            SYSTEM_PROMPT,
        )


class RoadmapChatTest(unittest.TestCase):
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
        self.project_id = create_project(
            self.settings, self.ledger, "roadmap-chat", "A product."
        )
        self.project = self.ledger.get_project(self.project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])
        stored = product.load(self.layout)
        stored["roadmap"] = {"milestones": [dict(item) for item in LATER]}
        product.save(self.layout, stored)
        self.ledger.set_session(7, self.project_id)

    def _roadmap(self) -> list[dict]:
        return product.load(self.layout)["roadmap"]["milestones"]

    def test_the_chat_agent_applies_the_roadmap_action(self) -> None:
        action = json.dumps(
            {
                "kind": "action",
                "action": "roadmap",
                "action_args": {
                    "operation": "add",
                    "title": "Billing exports",
                    "functionality": "scheduled runs",
                },
            }
        )
        client = ScriptedModelClient(
            [action, "Added the later release."],
            classification="product_request",
        )
        router = CommandRouter(
            self.settings,
            self.ledger,
            agent=ProjectAgent(self.settings, self.ledger, client),
        )
        router.handle(7, "Add a later release for scheduled runs", "@tester")

        self.assertEqual(
            [item["title"] for item in self._roadmap()][-1],
            "Billing exports",
        )
        self.assertIn(
            "Added the later release",
            client.requests[-1][-1].content,
        )

    def test_one_instruction_edits_the_roadmap_and_acts_on_running_work(
        self,
    ) -> None:
        task = tasks.create_task(
            self.layout,
            "A running task",
            ["The result is delivered"],
            ["The result is verified"],
            repo_id="api",
        )
        tasks.update_task(self.layout, str(task["id"]), status="running")
        answer = json.dumps(
            {
                "kind": "actions",
                "actions": [
                    {
                        "action": "roadmap",
                        "action_args": {
                            "operation": "change",
                            "release": "Billing settings",
                            "functionality": "self-service plan changes",
                        },
                    },
                    {
                        "action": "runtime",
                        "action_args": {
                            "operation": "task_pause",
                            "task_id": str(task["id"]),
                        },
                    },
                ],
            }
        )
        client = ScriptedModelClient(
            [answer, "The roadmap changed and the task is paused."],
            classification="product_request",
        )
        router = CommandRouter(
            self.settings,
            self.ledger,
            agent=ProjectAgent(self.settings, self.ledger, client),
        )
        router.handle(7, "Change the later release and pause the task", "@tester")

        self.assertEqual(
            self._roadmap()[1]["functionality"],
            "self-service plan changes",
        )
        stored = tasks.get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "paused")
        observation = client.requests[-1][-1].content
        self.assertIn("Changed the later release", observation)
        self.assertIn("is paused", observation)


if __name__ == "__main__":
    unittest.main()
