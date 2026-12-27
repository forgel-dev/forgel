from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from forgel import product, selection, tasks
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.release_train import (
    TERMINAL_RELEASE_STATUSES,
    eligible_pending_task,
    list_releases,
    load_release,
    save_release,
)
from forgel.runtime_model import PROCESS, process_model

REPO_ROOT = Path(__file__).resolve().parents[1]

PLAN = {
    "notes": "One step from the recorded roadmap entry.",
    "tasks": [
        {
            "title": "Deliver the recorded roadmap work",
            "summary": "Deliver what the roadmap entry describes",
            "repo_id": "main",
        }
    ],
}


def _spec_for(intent: dict) -> dict:
    return {
        "problem": intent.get("summary") or intent["title"],
        "outcome": "The intended outcome is observable.",
        "scope": ["the change described by the intent"],
        "non_goals": [],
        "requirements": [f"Deliver: {intent['title']}"],
        "acceptance": ["The outcome is observable"],
        "constraints": [],
        "assumptions": [],
        "risks": [],
    }


CRITIC = {"sufficient": True, "findings": []}


def _plan_answers(payload: dict | None = None) -> list[str]:
    data = payload or PLAN
    tasks = data.get("tasks") or []
    return [
        json.dumps(data),
        *[json.dumps(_spec_for(item)) for item in tasks],
        json.dumps(CRITIC),
    ]


class _ForbiddenClient:
    """A model client that fails when the stage must not ask a model."""

    answers_local = True

    def __init__(self) -> None:
        self.requests: list[list[object]] = []

    def complete(self, messages, model=None):  # noqa: ANN001
        self.requests.append(list(messages))
        raise AssertionError("the selection stage must not ask a model")


class NextReleaseSelectionTest(unittest.TestCase):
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
            self.settings,
            self.ledger,
            "selection",
            "A brief.",
            mode="brownfield",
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
        self.layout.repo_path("main").mkdir(parents=True, exist_ok=True)
        product.save(
            self.layout,
            {
                "goal": "A brief goal.",
                "stacks": [],
                "repositories": [],
                "decisions": [],
                "roadmap": {"milestones": []},
            },
        )

    # ------------------------------------------------------------ helpers

    def _roadmap(self, items: list[dict]) -> None:
        data = product.load(self.layout)
        data["roadmap"] = {"milestones": [dict(item) for item in items]}
        product.save(self.layout, data)

    def _milestone(
        self,
        title: str,
        functionality: str,
        *,
        release: str = "",
    ) -> dict:
        return {
            "title": title,
            "status": product.RECORDED_RELEASE,
            "release": release,
            "functionality": functionality,
            "request_digest": "",
        }

    def _release(
        self,
        release_id: str,
        title: str,
        *,
        status: str = "planned",
        task_status: str = "",
        extra: dict | None = None,
    ) -> dict:
        release = {
            "id": release_id,
            "project": self.project["id"],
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
        if extra:
            release.update(extra)
        if task_status:
            task = tasks.create_task(
                self.layout,
                f"{title} task",
                ["Do the work"],
                ["The work is done"],
                repo_id="main",
                release_id=release_id,
                release_class="minor",
                task_id=f"{release_id}_task",
            )
            tasks.update_task(self.layout, str(task["id"]), status=task_status)
            release["tasks"] = [str(task["id"])]
        save_release(self.layout, release)
        return release

    # ------------------------------------------------- work package 1

    def test_no_candidates_selects_nothing_and_starts_no_work(self) -> None:
        self._release("20260101000000_old", "Old work", status="released")
        self._release("20260101000001_dropped", "Dropped", status="cancelled")
        client = _ForbiddenClient()

        result = selection.run_selection(
            self.layout, client=client, log=lambda _m: None
        )

        self.assertEqual(result["status"], "none")
        self.assertIsNone(result["chosen"])
        self.assertEqual(selection.list_selections(self.layout), [])
        self.assertEqual(client.requests, [])
        self.assertEqual(
            [item["status"] for item in list_releases(self.layout)],
            ["released", "cancelled"],
        )

    def test_daemon_start_selects_nothing_when_no_candidate_exists(self) -> None:
        from forgel.daemon import run_once

        client = _ForbiddenClient()
        processed = run_once(
            self.settings,
            self.ledger,
            client=client,
            log=lambda _m: None,
        )

        self.assertEqual(processed, [])
        self.assertEqual(selection.list_selections(self.layout), [])
        self.assertEqual(
            [item for item in tasks.list_tasks(self.layout)], []
        )

    def test_stage_does_not_run_while_a_release_is_active(self) -> None:
        self._release("20260101000000_active", "Active", status="running")
        self._release("20260101000001_pending", "Pending")
        self._roadmap(
            [self._milestone("Later", "Later functionality")]
        )
        client = _ForbiddenClient()

        result = selection.run_selection(
            self.layout, client=client, log=lambda _m: None
        )

        self.assertEqual(result["status"], "skipped")
        self.assertIsNone(result["chosen"])
        self.assertEqual(selection.list_selections(self.layout), [])
        self.assertEqual(client.requests, [])
        stored = load_release(self.layout, "20260101000001_pending")
        assert stored is not None
        self.assertEqual(stored["status"], "planned")

    def test_stage_does_not_run_while_a_release_is_paused(self) -> None:
        self._release(
            "20260101000000_paused",
            "Paused",
            status="stopped",
            task_status="paused",
        )
        self._release("20260101000001_pending", "Pending")
        self._roadmap([self._milestone("Later", "Later functionality")])
        client = _ForbiddenClient()

        result = selection.run_selection(
            self.layout, client=client, log=lambda _m: None
        )

        self.assertEqual(result["status"], "skipped")
        self.assertEqual(selection.list_selections(self.layout), [])
        self.assertEqual(client.requests, [])

    def test_only_pending_planned_releases_and_unplanned_roadmap_entries_are_candidates(
        self,
    ) -> None:
        self._release("20260101000000_pending", "Pending work")
        self._release(
            "20260101000001_started",
            "Started work",
            task_status="running",
        )
        self._release(
            "20260101000002_running", "Running work", status="running"
        )
        self._release(
            "20260101000003_paused",
            "Paused work",
            status="stopped",
            task_status="paused",
        )
        for index, status in enumerate(
            ("released", "tagged", "cancelled", "blocked", "failed")
        ):
            self._release(
                f"2026010100001{index}_{status}",
                f"{status} work",
                status=status,
            )
        self._roadmap(
            [
                self._milestone("Never planned", "First future piece"),
                self._milestone("Pending work", "Already has a release"),
                self._milestone(
                    "Linked", "Linked elsewhere", release="r-linked"
                ),
                self._milestone("Also never planned", "Second future piece"),
            ]
        )

        offered = selection.candidates(self.layout)

        self.assertEqual(
            [(item["kind"], item["title"]) for item in offered],
            [
                ("planned_release", "Pending work"),
                ("roadmap_entry", "Never planned"),
                ("roadmap_entry", "Also never planned"),
            ],
        )
        self.assertEqual(
            [item["queue_position"] for item in offered], [1, 2, 3]
        )
        statuses = {
            str(item.get("status") or "")
            for item in list_releases(self.layout)
        }
        self.assertTrue(TERMINAL_RELEASE_STATUSES <= statuses)

    def test_single_planned_release_is_selected_without_a_model(self) -> None:
        release = self._release(
            "20260101000000_only",
            "Only release",
            task_status="pending",
        )
        client = _ForbiddenClient()

        result = selection.run_selection(
            self.layout, client=client, log=lambda _m: None
        )

        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["criterion"], selection.ONLY_CRITERION)
        self.assertEqual(result["source"], "automatic")
        self.assertEqual(result["chosen"]["kind"], "planned_release")
        self.assertEqual(result["chosen"]["release_id"], release["id"])
        self.assertEqual(client.requests, [])
        stored = load_release(self.layout, release["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        self.assertEqual(stored["plan_id"], release["plan_id"])
        self.assertEqual(stored["tasks"], release["tasks"])
        pending = eligible_pending_task(self.layout)
        assert pending is not None
        self.assertEqual(pending["release_id"], release["id"])
        self.assertEqual(
            selection.latest_selection(self.layout)["chosen"]["release_id"],
            release["id"],
        )

    def test_single_roadmap_entry_is_activated_and_consumed(self) -> None:
        description = "The recorded description of the next piece of work."
        self._roadmap([self._milestone("Next piece", description)])
        client = ScriptedModelClient(_plan_answers())

        result = selection.run_selection(
            self.layout,
            client=client,
            log=lambda _m: None,
            ledger=self.ledger,
            project=self.project,
            settings=self.settings,
        )

        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["criterion"], selection.ONLY_CRITERION)
        self.assertEqual(result["chosen"]["kind"], "roadmap_entry")
        self.assertEqual(result["chosen"]["title"], "Next piece")
        self.assertEqual(result["applied"], "active_release")
        release_id = result["release_id"]
        self.assertTrue(release_id)
        releases = list_releases(self.layout)
        self.assertEqual([item["id"] for item in releases], [release_id])
        release = releases[0]
        self.assertEqual(release["status"], "running")
        self.assertEqual(release["title"], "Next piece")
        self.assertEqual(release["request"], description)
        self.assertTrue(release["tasks"])
        roadmap = product.load(self.layout)["roadmap"]["milestones"]
        self.assertEqual(roadmap, [])
        planner_prompt = client.requests[0][1].content
        self.assertIn(
            "Product request (a summary; the real conversation below is "
            f"the source of truth):\n{description}",
            planner_prompt,
        )
        self.assertNotIn(
            "the source of truth):\nNext piece", planner_prompt
        )
        recorded = selection.latest_selection(self.layout)
        assert recorded is not None
        self.assertEqual(recorded["chosen"]["title"], "Next piece")
        self.assertEqual(recorded["chosen"]["functionality"], description)
        self.assertEqual(recorded["release_id"], release_id)

    # ------------------------------------------------- work package 2

    def test_several_candidates_use_the_selection_agent_in_priority_order(
        self,
    ) -> None:
        self._release(
            "20260101000000_alpha",
            "Alpha work",
            extra={"depends_on": ["20260101000001_beta"]},
        )
        beta = self._release(
            "20260101000001_beta",
            "Beta work",
            extra={"importance": "high"},
        )
        self._roadmap(
            [self._milestone("Gamma work", "Gamma functionality")]
        )
        offered = selection.candidates(self.layout)
        self.assertEqual(
            [item["title"] for item in offered],
            ["Alpha work", "Beta work", "Gamma work"],
        )
        answer = json.dumps(
            {
                "candidate": offered[1]["id"],
                "criterion": "dependency-free",
                "reason": "Beta work depends on nothing.",
            }
        )
        client = ScriptedModelClient([answer])

        result = selection.run_selection(
            self.layout, client=client, log=lambda _m: None
        )

        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["chosen"]["title"], "Beta work")
        self.assertEqual(result["criterion"], "dependency-free")
        self.assertEqual(result["source"], "model")
        self.assertEqual(len(client.requests), 1)
        system = client.requests[0][0].content
        user = client.requests[0][1].content
        positions = [
            system.index(name) for name, _text in selection.CRITERIA
        ]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("dependency-free", system)
        self.assertIn("direct continuation", system)
        self.assertIn("importance", system)
        self.assertIn("queue order", system)
        self.assertLess(
            user.index(offered[0]["id"]),
            user.index(offered[1]["id"]),
        )
        self.assertLess(
            user.index(offered[1]["id"]),
            user.index(offered[2]["id"]),
        )
        self.assertIn('"queue_position": 1', user)
        self.assertIn('"depends_on"', user)
        self.assertIn('"importance": "high"', user)
        self.assertIn("Gamma functionality", user)
        self.assertEqual(
            [item["kind"] for item in offered],
            ["planned_release", "planned_release", "roadmap_entry"],
        )
        stored = load_release(self.layout, beta["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        self.assertEqual(stored["plan_id"], beta["plan_id"])
        alpha = load_release(self.layout, "20260101000000_alpha")
        assert alpha is not None
        self.assertEqual(alpha["status"], "planned")
        record = selection.latest_selection(self.layout)
        assert record is not None
        self.assertEqual(record["criterion"], "dependency-free")
        self.assertEqual(record["chosen"]["id"], offered[1]["id"])
        self.assertEqual(
            [item["id"] for item in record["offered"]],
            [item["id"] for item in offered],
        )

    def test_a_choice_outside_the_offered_candidates_is_never_applied(self) -> None:
        self._release("20260101000000_alpha", "Alpha work")
        self._release("20260101000001_beta", "Beta work")
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "candidate": "release:20260101000009_unknown",
                        "criterion": "queue order",
                    }
                )
            ]
        )

        result = selection.run_selection(
            self.layout, client=client, log=lambda _m: None
        )

        self.assertEqual(result["status"], "unavailable")
        self.assertIsNone(result["chosen"])
        self.assertEqual(selection.list_selections(self.layout), [])
        for release_id in (
            "20260101000000_alpha",
            "20260101000001_beta",
        ):
            stored = load_release(self.layout, release_id)
            assert stored is not None
            self.assertEqual(stored["status"], "planned")

    def test_unusable_model_answers_do_not_select_and_are_retried(
        self,
    ) -> None:
        self._release("20260101000000_alpha", "Alpha work")
        self._release("20260101000001_beta", "Beta work")
        answers = [
            "I cannot decide.",
            json.dumps({"candidate": "not offered", "criterion": "queue"}),
            "{}",
            "[not json",
        ]
        client = ScriptedModelClient(
            [
                *answers,
                json.dumps(
                    {
                        "candidate": "Beta work",
                        "criterion": "queue order",
                        "reason": "Beta work is first in queue order.",
                    }
                ),
            ]
        )

        result = selection.run_selection(
            self.layout, client=client, log=lambda _m: None
        )

        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["chosen"]["title"], "Beta work")
        self.assertEqual(result["criterion"], "queue order")
        self.assertEqual(len(client.requests), len(answers) + 1)
        for release_id, status in (
            ("20260101000000_alpha", "planned"),
            ("20260101000001_beta", "running"),
        ):
            stored = load_release(self.layout, release_id)
            assert stored is not None
            self.assertEqual(stored["status"], status)

    def test_unusable_model_answers_alone_select_nothing(self) -> None:
        self._release("20260101000000_alpha", "Alpha work")
        self._release("20260101000001_beta", "Beta work")
        answers = [
            "I cannot decide.",
            json.dumps({"candidate": "not offered", "criterion": "queue"}),
            "{}",
            "[not json",
        ]
        client = ScriptedModelClient(answers)

        result = selection.run_selection(
            self.layout, client=client, log=lambda _m: None
        )

        self.assertEqual(result["status"], "unavailable")
        self.assertIsNone(result["chosen"])
        self.assertGreaterEqual(len(client.requests), len(answers))
        self.assertEqual(selection.list_selections(self.layout), [])
        for release_id in (
            "20260101000000_alpha",
            "20260101000001_beta",
        ):
            stored = load_release(self.layout, release_id)
            assert stored is not None
            self.assertEqual(stored["status"], "planned")

    def test_several_never_planned_roadmap_entries_use_the_selection_agent(
        self,
    ) -> None:
        self._roadmap(
            [
                self._milestone("First later", "First functionality"),
                self._milestone("Second later", "Second functionality"),
            ]
        )
        offered = selection.candidates(self.layout)
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "candidate": "Second later",
                        "criterion": "importance",
                        "reason": "The affected functionality matters more.",
                    }
                ),
                *_plan_answers(),
            ]
        )

        result = selection.run_selection(
            self.layout,
            client=client,
            log=lambda _m: None,
            ledger=self.ledger,
            project=self.project,
            settings=self.settings,
        )

        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["chosen"]["title"], "Second later")
        self.assertEqual(result["criterion"], "importance")
        self.assertEqual(result["applied"], "active_release")
        self.assertEqual(
            [item["title"] for item in offered],
            ["First later", "Second later"],
        )
        releases = list_releases(self.layout)
        self.assertEqual(len(releases), 1)
        self.assertEqual(releases[0]["request"], "Second functionality")
        roadmap = product.load(self.layout)["roadmap"]["milestones"]
        self.assertEqual([item["title"] for item in roadmap], ["First later"])

    # ------------------------------------------------- work package 3

    def test_recorded_selection_names_the_candidate_and_criterion(self) -> None:
        self._roadmap(
            [
                self._milestone("First later", "First functionality"),
                self._milestone("Second later", "Second functionality"),
            ]
        )
        offered = selection.candidates(self.layout)
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "candidate": offered[0]["id"],
                        "criterion": "direct continuation",
                    }
                ),
                *_plan_answers(),
            ]
        )

        selection.run_selection(
            self.layout,
            client=client,
            log=lambda _m: None,
            ledger=self.ledger,
            project=self.project,
            settings=self.settings,
        )

        record = selection.latest_selection(self.layout)
        assert record is not None
        self.assertEqual(record["chosen"]["id"], offered[0]["id"])
        self.assertEqual(record["criterion"], "direct continuation")
        self.assertEqual(
            [item["id"] for item in record["offered"]],
            [item["id"] for item in offered],
        )
        self.assertEqual(
            [item["queue_position"] for item in record["offered"]],
            [1, 2],
        )

    def test_daemon_selects_a_single_planned_release_on_start(self) -> None:
        from forgel import daemon

        release = self._release(
            "20260101000000_only",
            "Only release",
            task_status="pending",
        )
        started: list[str] = []

        def fake_run_task(*args, **kwargs):  # noqa: ANN002, ANN003
            task = args[4]
            started.append(str(task["id"]))
            return True

        with patch("forgel.daemon._run_task", side_effect=fake_run_task):
            processed = daemon.run_once(
                self.settings,
                self.ledger,
                client=_ForbiddenClient(),
                log=lambda _m: None,
            )

        self.assertIn(self.project["id"], processed)
        stored = load_release(self.layout, release["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        record = selection.latest_selection(self.layout)
        assert record is not None
        self.assertEqual(record["chosen"]["release_id"], release["id"])
        self.assertEqual(started, [f"{release['id']}_task"])

    def test_daemon_selection_runs_after_an_active_release_reaches_its_end(
        self,
    ) -> None:
        from forgel import daemon

        active = self._release(
            "20260101000000_active",
            "Active work",
            status="running",
            task_status="done",
        )
        pending = self._release(
            "20260101000001_pending", "Pending work"
        )

        def finish_active(*_args, **_kwargs):  # noqa: ANN002, ANN003
            stored = load_release(self.layout, active["id"])
            assert stored is not None
            stored["status"] = "released"
            save_release(self.layout, stored)
            return []

        with patch(
            "forgel.daemon.process_releases", side_effect=finish_active
        ):
            daemon.run_once(
                self.settings,
                self.ledger,
                client=_ForbiddenClient(),
                log=lambda _m: None,
            )

        stored = load_release(self.layout, pending["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        record = selection.latest_selection(self.layout)
        assert record is not None
        self.assertEqual(record["chosen"]["release_id"], pending["id"])

    def test_daemon_starts_no_work_when_the_agent_names_no_offered_candidate(
        self,
    ) -> None:
        from forgel import daemon

        self._release(
            "20260101000000_alpha", "Alpha work", task_status="pending"
        )
        self._release(
            "20260101000001_beta", "Beta work", task_status="pending"
        )
        started: list[str] = []

        def fake_run_task(*args, **kwargs):  # noqa: ANN002, ANN003
            started.append(str(args[4].get("id") or ""))
            return True

        with patch("forgel.daemon._run_task", side_effect=fake_run_task):
            processed = daemon.run_once(
                self.settings,
                self.ledger,
                client=ScriptedModelClient(
                    [json.dumps({"candidate": "unknown", "criterion": "x"})]
                ),
                log=lambda _m: None,
            )

        self.assertEqual(started, [])
        self.assertEqual(processed, [])
        self.assertEqual(selection.list_selections(self.layout), [])
        for release_id in (
            "20260101000000_alpha",
            "20260101000001_beta",
        ):
            stored = load_release(self.layout, release_id)
            assert stored is not None
            self.assertEqual(stored["status"], "planned")

    def test_daemon_activates_a_single_roadmap_entry_on_start(self) -> None:
        from forgel import daemon

        description = "The next piece of work recorded on the roadmap"
        self._roadmap([self._milestone("Next piece", description)])
        started: list[str] = []

        def fake_run_task(*args, **kwargs):  # noqa: ANN002, ANN003
            started.append(str(args[4]["id"]))
            return True

        with patch("forgel.daemon._run_task", side_effect=fake_run_task):
            processed = daemon.run_once(
                self.settings,
                self.ledger,
                client=ScriptedModelClient(_plan_answers()),
                log=lambda _m: None,
            )

        self.assertIn(self.project["id"], processed)
        self.assertEqual(product.load(self.layout)["roadmap"]["milestones"], [])
        releases = list_releases(self.layout)
        self.assertEqual(len(releases), 1)
        self.assertEqual(releases[0]["status"], "running")
        self.assertEqual(releases[0]["request"], description)
        self.assertEqual(started, [str(releases[0]["tasks"][0])])

    def test_activation_happens_once_and_survives_a_restart(self) -> None:
        description = "The durable description of the work"
        self._roadmap([self._milestone("Next piece", description)])
        client = ScriptedModelClient(_plan_answers())

        first = selection.run_selection(
            self.layout,
            client=client,
            log=lambda _m: None,
            ledger=self.ledger,
            project=self.project,
            settings=self.settings,
        )
        restarted_layout = ProjectLayout.detect(self.project["workspace"])
        second = selection.run_selection(
            restarted_layout,
            client=_ForbiddenClient(),
            log=lambda _m: None,
            ledger=self.ledger,
            project=self.project,
            settings=self.settings,
        )

        self.assertEqual(first["status"], "selected")
        self.assertEqual(second["status"], "skipped")
        self.assertEqual(len(selection.list_selections(restarted_layout)), 1)
        roadmap = product.load(restarted_layout)["roadmap"]["milestones"]
        self.assertEqual(roadmap, [])
        active = selection.active_release(restarted_layout)
        assert active is not None
        self.assertEqual(active["id"], first["release_id"])
        self.assertEqual(active["status"], "running")
        self.assertEqual(active["request"], description)
        self.assertEqual(len(list_releases(restarted_layout)), 1)

    def test_activation_keeps_other_entries_candidates_and_existing_tasks(
        self,
    ) -> None:
        existing = tasks.create_task(
            self.layout,
            "Existing work",
            ["Keep the existing work intact"],
            ["The existing work is unchanged"],
            repo_id="main",
            task_id="20260101000000_existing",
        )
        before_task = tasks.get_task(self.layout, str(existing["id"]))
        pending = self._release("20260101000001_pending", "Pending work")
        self._roadmap(
            [
                self._milestone("First later", "First functionality"),
                self._milestone("Second later", "Second functionality"),
                self._milestone("Third later", "Third functionality"),
            ]
        )
        offered = selection.candidates(self.layout)
        chosen = next(
            item for item in offered if item["title"] == "Second later"
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "candidate": chosen["id"],
                        "criterion": "queue order",
                    }
                ),
                *_plan_answers(),
            ]
        )

        result = selection.run_selection(
            self.layout,
            client=client,
            log=lambda _m: None,
            ledger=self.ledger,
            project=self.project,
            settings=self.settings,
        )

        self.assertEqual(result["status"], "selected")
        roadmap = product.load(self.layout)["roadmap"]["milestones"]
        self.assertEqual(
            [item["title"] for item in roadmap],
            ["First later", "Third later"],
        )
        self.assertEqual(
            [item["functionality"] for item in roadmap],
            ["First functionality", "Third functionality"],
        )
        stored_pending = load_release(self.layout, pending["id"])
        assert stored_pending is not None
        self.assertEqual(stored_pending["status"], "planned")
        after_task = tasks.get_task(self.layout, str(existing["id"]))
        self.assertEqual(after_task, before_task)

    def test_a_roadmap_entry_removed_during_planning_is_not_activated(
        self,
    ) -> None:
        description = "The roadmap work that the owner removed"
        self._roadmap([self._milestone("Next piece", description)])
        layout = self.layout

        class RemovingClient(ScriptedModelClient):
            def complete(self, messages, model=None):  # noqa: ANN001
                answer = super().complete(messages, model=model)
                data = product.load(layout)
                data["roadmap"] = {"milestones": []}
                product.save(layout, data)
                return answer

        client = RemovingClient(_plan_answers())
        result = selection.run_selection(
            self.layout,
            client=client,
            log=lambda _m: None,
            ledger=self.ledger,
            project=self.project,
            settings=self.settings,
        )

        self.assertEqual(result["status"], "error")
        self.assertEqual(list_releases(self.layout), [])
        self.assertEqual(selection.list_selections(self.layout), [])
        self.assertEqual(
            product.load(self.layout)["roadmap"]["milestones"], []
        )

    def test_a_roadmap_entry_whose_planning_fails_stays_on_the_roadmap(
        self,
    ) -> None:
        description = "The description that must not be lost"
        self._roadmap([self._milestone("Next piece", description)])
        client = ScriptedModelClient([])

        result = selection.run_selection(
            self.layout,
            client=client,
            log=lambda _m: None,
            ledger=self.ledger,
            project=self.project,
            settings=self.settings,
        )

        self.assertEqual(result["status"], "error")
        self.assertEqual(list_releases(self.layout), [])
        self.assertEqual(selection.list_selections(self.layout), [])
        roadmap = product.load(self.layout)["roadmap"]["milestones"]
        self.assertEqual(
            [(item["title"], item["functionality"]) for item in roadmap],
            [("Next piece", description)],
        )

    # ------------------------------------------------- work package 4

    def test_process_model_names_the_selection_stage_runner_and_owner(
        self,
    ) -> None:
        stages = {stage: (owner, detail) for stage, owner, detail in PROCESS}
        self.assertIn("next-release selection", stages)
        owner, detail = stages["next-release selection"]
        self.assertIn("runtime", owner)
        self.assertIn("selection agent", owner)
        self.assertIn("no release is active", detail)
        self.assertIn("daemon start", detail)
        self.assertIn("after an active release ends", detail)
        self.assertIn("dependency-free", detail)
        self.assertIn("direct continuation", detail)
        self.assertIn("importance", detail)
        self.assertIn("queue order", detail)

        text = process_model(
            self.layout, self.project, role="selection agent"
        )
        self.assertIn("You are the selection agent.", text)
        self.assertIn("next-release selection", text)
        self.assertIn(
            "you hand control to runtime when an offered candidate is chosen",
            text,
        )


if __name__ == "__main__":
    unittest.main()
