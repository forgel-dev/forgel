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

    def test_single_roadmap_entry_is_selected_and_handed_on_without_consuming_it(
        self,
    ) -> None:
        self._roadmap(
            [self._milestone("Next piece", "The next piece of work")]
        )
        client = _ForbiddenClient()

        result = selection.run_selection(
            self.layout, client=client, log=lambda _m: None
        )

        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["criterion"], selection.ONLY_CRITERION)
        self.assertEqual(result["chosen"]["kind"], "roadmap_entry")
        self.assertEqual(result["chosen"]["title"], "Next piece")
        self.assertEqual(result["applied"], "handed_on")
        self.assertEqual(client.requests, [])
        self.assertEqual(list_releases(self.layout), [])
        roadmap = product.load(self.layout)["roadmap"]["milestones"]
        self.assertEqual(
            [item["title"] for item in roadmap], ["Next piece"]
        )
        recorded = selection.latest_selection(self.layout)
        assert recorded is not None
        self.assertEqual(recorded["chosen"]["title"], "Next piece")
        self.assertEqual(
            recorded["chosen"]["functionality"],
            "The next piece of work",
        )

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

        self.assertEqual(result["status"], "rejected")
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
        client = ScriptedModelClient(answers)

        for _index in range(len(answers)):
            result = selection.run_selection(
                self.layout, client=client, log=lambda _m: None
            )
            self.assertEqual(result["status"], "rejected")
            self.assertIsNone(result["chosen"])
        self.assertEqual(len(client.requests), len(answers))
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
                )
            ]
        )

        result = selection.run_selection(
            self.layout, client=client, log=lambda _m: None
        )

        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["chosen"]["title"], "Second later")
        self.assertEqual(result["criterion"], "importance")
        self.assertEqual(result["applied"], "handed_on")
        self.assertEqual(
            [item["title"] for item in offered],
            ["First later", "Second later"],
        )
        self.assertEqual(list_releases(self.layout), [])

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
                )
            ]
        )

        selection.run_selection(
            self.layout, client=client, log=lambda _m: None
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

    def test_daemon_does_not_repeat_an_identical_handed_on_roadmap_choice(
        self,
    ) -> None:
        from forgel import daemon

        self._roadmap(
            [self._milestone("Next piece", "The next piece of work")]
        )
        logs: list[str] = []
        first = daemon.run_once(
            self.settings,
            self.ledger,
            client=_ForbiddenClient(),
            log=logs.append,
        )
        records = selection.list_selections(self.layout)
        second = daemon.run_once(
            self.settings,
            self.ledger,
            client=_ForbiddenClient(),
            log=logs.append,
        )

        self.assertEqual(first, [self.project["id"]])
        self.assertEqual(second, [])
        self.assertEqual(selection.list_selections(self.layout), records)
        self.assertEqual(len(records), 1)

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
