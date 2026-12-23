"""New unrelated requests go to the roadmap whenever a release is current."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from forgel import daemon, pending, product, selection, tasks
from forgel.agent import ProjectAgent
from forgel.chat import CommandRouter
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.release_train import (
    list_releases,
    load_release,
    save_release,
)

REPO_ROOT = Path(__file__).resolve().parents[1]


class CurrentReleaseRoadmapRoutingTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.settings = Settings(
            home=Path(self._tmp.name),
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            peak_policy="always",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)

    # ------------------------------------------------------------ helpers

    def _new_project(self, name: str = "routing"):
        project_id = create_project(
            self.settings,
            self.ledger,
            name,
            "A brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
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
        layout.repo_path("main").mkdir(parents=True, exist_ok=True)
        product.save(
            layout,
            {
                "goal": "A brief goal.",
                "stacks": [],
                "repositories": [],
                "decisions": [],
                "roadmap": {"milestones": []},
            },
        )
        self.ledger.set_session(7, project_id)
        return project, layout

    def _roadmap(self, layout: ProjectLayout, items: list[dict]) -> None:
        data = product.load(layout)
        data["roadmap"] = {
            "milestones": [dict(item) for item in items]
        }
        product.save(layout, data)

    def _milestone(self, title: str, functionality: str) -> dict:
        return {
            "title": title,
            "status": product.RECORDED_RELEASE,
            "release": "",
            "functionality": functionality,
            "request_digest": "",
        }

    def _release(
        self,
        layout: ProjectLayout,
        release_id: str,
        title: str,
        *,
        status: str = "planned",
        task_statuses: tuple[str, ...] = (),
    ) -> dict:
        release = {
            "id": release_id,
            "title": title,
            "request": f"Request for {title}",
            "release_class": "minor",
            "plan_id": f"plan-{release_id}",
            "scope": {},
            "created_at": "2026-01-01T00:00:00+00:00",
            "status": status,
            "tasks": [],
            "repos": {},
            "audit": {
                "rounds": 0,
                "verdict": "",
                "summary": "",
                "report": "",
                "task_ids": [],
            },
            "control_push": {},
            "finalized_at": "",
            "detail": "",
        }
        task_ids: list[str] = []
        for index, task_status in enumerate(task_statuses):
            task = tasks.create_task(
                layout,
                f"{title} task {index + 1}",
                ["Do the work"],
                ["The work is done"],
                repo_id="main",
                release_id=release_id,
                release_class="minor",
                task_id=f"{release_id}_task_{index + 1}",
            )
            if task_status != "pending":
                tasks.update_task(
                    layout, str(task["id"]), status=task_status
                )
            task_ids.append(str(task["id"]))
        release["tasks"] = task_ids
        save_release(layout, release)
        return release

    def _router(self, responses: list[str] | None = None) -> CommandRouter:
        if responses is None:
            return CommandRouter(
                self.settings,
                self.ledger,
                keep_when_running=False,
            )
        client = ScriptedModelClient(responses)
        agent = ProjectAgent(self.settings, self.ledger, client)
        router = CommandRouter(
            self.settings,
            self.ledger,
            agent=agent,
            keep_when_running=False,
        )
        self.client = client
        return router

    def _plan_action(self, goal: str) -> list[str]:
        return [
            json.dumps(
                {
                    "kind": "action",
                    "action": "plan",
                    "action_args": {"goal": goal},
                }
            ),
            json.dumps({"kind": "answer", "reply": "Recorded."}),
        ]

    def _state(
        self, layout: ProjectLayout, release_id: str
    ) -> tuple[dict, dict | None, list[dict]]:
        product_before = product.load(layout)
        release_before = load_release(layout, release_id)
        tasks_before = tasks.listed_tasks(layout)
        return product_before, release_before, tasks_before

    def _assert_recorded_on_roadmap(
        self,
        layout: ProjectLayout,
        release_id: str,
        goal: str,
    ) -> None:
        existing = self._milestone(
            "Existing later release", "Existing later functionality."
        )
        self._roadmap(layout, [existing])
        before_product, before_release, before_tasks = self._state(
            layout, release_id
        )
        router = self._router()
        with patch(
            "forgel.chat.plan_project",
            side_effect=AssertionError(
                "sizing and planning must not run for a recorded request"
            ),
        ):
            reply = router.handle(7, f"/plan {goal}", "owner")
        after_product = product.load(layout)
        milestones = after_product["roadmap"]["milestones"]
        self.assertEqual(milestones[:1], before_product["roadmap"]["milestones"])
        self.assertEqual(len(milestones), 2, milestones)
        self.assertEqual(milestones[-1]["functionality"], goal)
        self.assertNotEqual(milestones[-1]["title"], existing["title"])
        self.assertIn("roadmap", reply.text.lower())
        self.assertIn(release_id, reply.text)
        self.assertEqual(
            after_product["goal"], before_product["goal"]
        )
        self.assertEqual(
            load_release(layout, release_id), before_release
        )
        self.assertEqual(tasks.listed_tasks(layout), before_tasks)
        self.assertEqual(len(list_releases(layout)), 1)

    def _assert_starts_planning(
        self,
        layout: ProjectLayout,
        existing_release_id: str = "",
    ) -> None:
        self._roadmap(
            layout,
            [self._milestone("Existing later", "Existing functionality.")],
        )
        roadmap_before = product.load(layout)["roadmap"]["milestones"]
        release_before = (
            load_release(layout, existing_release_id)
            if existing_release_id
            else None
        )
        planned = SimpleNamespace(
            plan_id="plan-new",
            notes="",
            dry_run=False,
            tasks=[
                {
                    "title": "New work",
                    "repo_id": "main",
                    "task_id": "task-new",
                }
            ],
        )
        router = self._router()
        with patch(
            "forgel.chat.plan_project", return_value=planned
        ) as plan:
            reply = router.handle(7, "/plan Add a new feature", "owner")
        plan.assert_called_once()
        self.assertEqual(plan.call_args.args[3], "Add a new feature")
        self.assertNotIn("error", reply.text.lower())
        self.assertIn("plan-new", reply.text)
        after = product.load(layout)
        self.assertEqual(after["roadmap"]["milestones"], roadmap_before)
        if existing_release_id:
            self.assertEqual(
                load_release(layout, existing_release_id), release_before
            )

    # ------------------------------------------- work package 1: current

    def test_a_planned_not_started_release_records_the_request(
        self,
    ) -> None:
        _, layout = self._new_project("planned")
        self._release(
            layout,
            "20260101000000_planned",
            "Planned release",
            status="planned",
            task_statuses=("pending", "pending"),
        )

        self._assert_recorded_on_roadmap(
            layout,
            "20260101000000_planned",
            "Add billing exports",
        )

    def test_running_between_tasks_and_paused_releases_record_the_request(
        self,
    ) -> None:
        states = (
            ("running", "20260101000001_running", ("running", "pending")),
            (
                "between tasks",
                "20260101000002_between",
                ("done", "pending"),
            ),
            ("paused", "20260101000003_paused", ("paused",)),
            ("blocked", "20260101000004_blocked", ("blocked",)),
            ("failed", "20260101000005_failed", ("failed",)),
            ("awaiting", "20260101000006_awaiting", ("done",)),
        )
        for index, (label, release_id, statuses) in enumerate(states):
            status = (
                "ready"
                if label == "awaiting"
                else (
                    "blocked"
                    if label == "blocked"
                    else ("failed" if label == "failed" else "running")
                )
            )
            with self.subTest(state=label):
                _, layout = self._new_project(
                    f"state {index} {label}"
                )
                self._release(
                    layout,
                    release_id,
                    f"{label} release",
                    status=status,
                    task_statuses=statuses,
                )
                self._assert_recorded_on_roadmap(
                    layout,
                    release_id,
                    "Add billing exports",
                )

    def test_a_free_text_request_is_recorded_and_routed_by_the_studio(
        self,
    ) -> None:
        _, layout = self._new_project("free text")
        release = self._release(
            layout,
            "20260101000007_free",
            "Planned release",
            status="planned",
            task_statuses=("pending",),
        )
        release_before = load_release(layout, "20260101000007_free")
        router = self._router(
            self._plan_action("Add billing exports")
        )
        with patch(
            "forgel.chat.plan_project",
            side_effect=AssertionError(
                "sizing and planning must not run for a recorded request"
            ),
        ):
            router.handle(7, "Also add billing exports later", "owner")
        milestones = product.load(layout)["roadmap"]["milestones"]
        self.assertEqual(len(milestones), 1, milestones)
        self.assertEqual(milestones[0]["functionality"], "Add billing exports")
        self.assertEqual(
            load_release(layout, release["id"]), release_before
        )
        self.assertEqual(len(list_releases(layout)), 1)
        self.assertEqual(len(tasks.listed_tasks(layout)), 1)
        observation = self.client.requests[2][-1].content
        self.assertIn("roadmap", observation.lower())
        self.assertIn(release["id"], observation)

    def test_a_kept_message_taken_up_at_a_boundary_is_recorded(
        self,
    ) -> None:
        project, layout = self._new_project("kept message")
        release = self._release(
            layout,
            "20260101000008_kept",
            "Planned release",
            status="planned",
            task_statuses=("pending",),
        )
        release_before = load_release(layout, release["id"])
        pending.queue_message(
            layout,
            str(project["id"]),
            "7",
            "owner",
            "Also add billing exports later",
        )
        waiting = pending.waiting(layout)
        self.assertEqual(len(waiting), 1, waiting)
        path, message = waiting[0]
        client = ScriptedModelClient(
            self._plan_action("Add billing exports")
        )
        logs: list[str] = []
        with patch(
            "forgel.chat.plan_project",
            side_effect=AssertionError(
                "sizing and planning must not run for a recorded request"
            ),
        ):
            handled = daemon._take_up_message(
                self.settings,
                self.ledger,
                project,
                layout,
                path,
                message,
                client,
                logs.append,
            )
        self.assertTrue(handled, logs)
        milestones = product.load(layout)["roadmap"]["milestones"]
        self.assertEqual(len(milestones), 1, milestones)
        self.assertEqual(milestones[0]["functionality"], "Add billing exports")
        self.assertEqual(
            load_release(layout, release["id"]), release_before
        )
        self.assertEqual(len(list_releases(layout)), 1)
        self.assertEqual(len(tasks.listed_tasks(layout)), 1)
        self.assertEqual(pending.waiting(layout), [])

    def test_a_refused_duplicate_recording_neither_plans_nor_changes_anything(
        self,
    ) -> None:
        _, layout = self._new_project("duplicate")
        self._release(
            layout,
            "20260101000009_duplicate",
            "Planned release",
            status="planned",
            task_statuses=("pending",),
        )
        self._roadmap(
            layout,
            [self._milestone("Add billing exports", "Older functionality.")],
        )
        before = product.load(layout)
        router = self._router()
        with patch(
            "forgel.chat.plan_project",
            side_effect=AssertionError(
                "sizing and planning must not run for a recorded request"
            ),
        ):
            reply = router.handle(
                7, "/plan Add billing exports", "owner"
            )
        self.assertIn("already has a later release", reply.text)
        self.assertEqual(product.load(layout), before)
        self.assertEqual(len(list_releases(layout)), 1)
        self.assertEqual(len(tasks.listed_tasks(layout)), 1)

    # ------------------------------------------- work package 2: no current

    def test_with_no_release_at_all_the_request_starts_planning(self) -> None:
        _, layout = self._new_project("no release")
        self._assert_starts_planning(layout)
        self.assertEqual(list_releases(layout), [])

    def test_with_only_finished_or_stopped_releases_the_request_starts_planning(
        self,
    ) -> None:
        for index, status in enumerate(
            ("released", "tagged", "cancelled", "stopped")
        ):
            with self.subTest(status=status):
                _, layout = self._new_project(f"old {index} {status}")
                release_id = f"2026010100001{index}_{status}"
                self._release(
                    layout,
                    release_id,
                    f"{status} release",
                    status=status,
                    task_statuses=(
                        ("done",)
                        if status in {"released", "tagged"}
                        else ()
                    ),
                )
                self._assert_starts_planning(layout, release_id)

    # ------------------------------------------- work package 3: selection

    def test_a_planned_not_started_release_stays_a_selection_candidate(
        self,
    ) -> None:
        _, layout = self._new_project("planned candidate")
        release = self._release(
            layout,
            "20260101000020_candidate",
            "Planned candidate",
            status="planned",
            task_statuses=("pending",),
        )
        offered = selection.candidates(layout)
        self.assertEqual(
            [(item["kind"], item["release_id"]) for item in offered],
            [("planned_release", release["id"])],
        )
        result = selection.run_selection(
            layout,
            client=ScriptedModelClient([]),
            log=lambda _m: None,
        )
        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["chosen"]["release_id"], release["id"])
        stored = load_release(layout, release["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        self.assertEqual(stored["plan_id"], release["plan_id"])
        self.assertEqual(stored["tasks"], release["tasks"])

    def test_a_recorded_request_is_an_unplanned_roadmap_candidate(
        self,
    ) -> None:
        _, layout = self._new_project("recorded candidate")
        release = self._release(
            layout,
            "20260101000021_current",
            "Planned release",
            status="planned",
            task_statuses=("pending",),
        )
        router = self._router()
        with patch(
            "forgel.chat.plan_project",
            side_effect=AssertionError(
                "sizing and planning must not run for a recorded request"
            ),
        ):
            router.handle(7, "/plan Add billing exports", "owner")
        self.assertEqual(
            load_release(layout, release["id"]), release
        )
        offered = selection.candidates(layout)
        kinds = {item["kind"]: item for item in offered}
        self.assertIn("planned_release", kinds)
        self.assertEqual(
            kinds["planned_release"]["release_id"], release["id"]
        )
        self.assertIn("roadmap_entry", kinds)
        self.assertEqual(
            kinds["roadmap_entry"]["functionality"],
            "Add billing exports",
        )
        self.assertEqual(
            kinds["roadmap_entry"]["status"], product.RECORDED_RELEASE
        )

    def test_selection_chooses_nothing_when_no_candidate_exists(self) -> None:
        _, layout = self._new_project("no candidate")
        result = selection.run_selection(
            layout,
            client=ScriptedModelClient([]),
            log=lambda _m: None,
        )
        self.assertEqual(result["status"], "none")
        self.assertIsNone(result["chosen"])
        self.assertEqual(list_releases(layout), [])
        self.assertEqual(
            product.load(layout)["roadmap"]["milestones"], []
        )


if __name__ == "__main__":
    unittest.main()
