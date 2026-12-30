from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from forgel import activity, product, tasks, work_state
from forgel.agent import (
    NATIVE_AGENT_SYSTEM_PROMPT,
    SYSTEM_PROMPT,
    ProjectAgent,
    build_context,
)
from forgel.artifacts import write_json
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.projects import create_project

REPO_ROOT = Path(__file__).resolve().parents[1]


class WorkStateTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.layout = ProjectLayout.detect(Path(self._tmp.name))

    def _release(
        self,
        status: str = "running",
        release_id: str = "r1",
        title: str = "Release one",
    ) -> None:
        write_json(
            self.layout.artifact(
                f"docs/program/releases/{release_id}/release.json"
            ),
            {
                "id": release_id,
                "title": title,
                "status": status,
                "plan_id": "",
                "tasks": [],
                "repos": {},
            },
        )

    def _task(
        self,
        title: str = "The current task",
        status: str = "running",
        release_id: str = "r1",
    ) -> dict:
        task = tasks.create_task(
            self.layout,
            title,
            ["The requested result is delivered"],
            ["The result is verified"],
            repo_id="main",
            release_id=release_id,
        )
        return tasks.update_task(
            self.layout, str(task["id"]), status=status
        )

    def _roadmap(self, milestones: list[dict]) -> None:
        product.save(
            self.layout,
            {
                "goal": "A product.",
                "stacks": [],
                "repositories": [],
                "decisions": [],
                "roadmap": {"milestones": milestones},
            },
        )

    # --------------------------------------------------------- live work state

    def test_a_running_release_reports_its_release_task_and_roadmap(self) -> None:
        self._release(status="running")
        task = self._task(status="running")
        self._roadmap(
            [
                {
                    "title": "Later reports",
                    "status": product.RECORDED_RELEASE,
                    "functionality": "statements and exports",
                },
                {
                    "title": "Later settings",
                    "status": product.RECORDED_RELEASE,
                    "functionality": "owner-editable rules",
                },
            ]
        )

        text = work_state.render(self.layout)

        self.assertIn("Current release: r1 — Release one", text)
        self.assertIn(
            "Release stage: execution — working on the release tasks "
            "(0 of 1 tasks done)",
            text,
        )
        self.assertIn(f"Current task: {task['id']} — The current task", text)
        self.assertIn("Task status: running", text)
        self.assertIn("Task stage: execution — implementing the change", text)
        self.assertIn("Working now: nobody is working at this moment.", text)
        self.assertIn("Later reports", text)
        self.assertIn("statements and exports", text)
        self.assertLess(text.index("Later reports"), text.index("Later settings"))

    def test_a_release_without_a_running_task_names_no_task(self) -> None:
        self._release(status="running")

        text = work_state.render(self.layout)

        self.assertIn("Current release: r1 — Release one", text)
        self.assertIn("Current task: no task is in progress.", text)
        self.assertNotIn("Task stage:", text)
        self.assertNotIn("Task status:", text)

    def test_a_queued_task_is_not_named_as_a_task_in_progress(self) -> None:
        self._release(status="running")
        self._task(status="pending")

        text = work_state.render(self.layout)

        self.assertIn("Current task: no task is in progress.", text)
        self.assertNotIn("Task stage:", text)
        self.assertIn("Release stage: execution", text)

    def test_queued_tasks_are_listed_separately_in_queue_order(self) -> None:
        self._release(status="running")
        running = self._task(title="The running task", status="running")
        first = tasks.create_task(
            self.layout,
            "First queued task",
            ["The first queued result is delivered"],
            ["The first queued result is verified"],
            repo_id="main",
            order=2,
            release_id="r1",
        )
        second = tasks.create_task(
            self.layout,
            "Second queued task",
            ["The second queued result is delivered"],
            ["The second queued result is verified"],
            repo_id="main",
            order=3,
            release_id="r1",
        )

        text = work_state.render(self.layout)

        self.assertIn(
            f"Current task: {running['id']} — The running task", text
        )
        self.assertIn("Queued tasks, in order:", text)
        first_line = f"- {first['id']} — First queued task"
        second_line = f"- {second['id']} — Second queued task"
        self.assertIn(first_line, text)
        self.assertIn(second_line, text)
        self.assertLess(text.index(first_line), text.index(second_line))

    def test_a_released_release_is_not_reported_as_current_work(self) -> None:
        self._release(status="released")
        self._task(status="done")

        text = work_state.render(self.layout)

        self.assertIn("Current release: no release is in progress.", text)
        self.assertIn("Current task: no task is in progress.", text)
        self.assertIn("Work in progress: none.", text)
        self.assertNotIn("Release stage:", text)

    def test_no_release_and_no_task_report_no_work(self) -> None:
        text = work_state.render(self.layout)

        self.assertIn("Current release: no release is in progress.", text)
        self.assertIn("Current task: no task is in progress.", text)
        self.assertIn("Work in progress: none.", text)
        self.assertNotIn("Release stage:", text)
        self.assertNotIn("Task stage:", text)

    def test_the_next_answer_reflects_a_changed_release_and_task(self) -> None:
        self._release(status="running")
        task = self._task(status="running")
        first = work_state.render(self.layout)
        self.assertIn("Release stage: execution", first)
        self.assertIn("Task stage: execution — implementing the change", first)

        tasks.update_task(self.layout, str(task["id"]), status="review")
        second = work_state.render(self.layout)
        self.assertIn("Release stage: verification", second)
        self.assertIn("Task stage: review — in independent review", second)
        self.assertNotIn("Task stage: execution", second)

    def test_the_next_answer_reflects_a_changed_roadmap(self) -> None:
        self._release(status="running")
        self._roadmap(
            [
                {
                    "title": "Old later release",
                    "status": product.RECORDED_RELEASE,
                    "functionality": "old functionality",
                }
            ]
        )
        first = work_state.render(self.layout)
        self.assertIn("Old later release", first)

        self._roadmap(
            [
                {
                    "title": "New later release",
                    "status": product.RECORDED_RELEASE,
                    "functionality": "new functionality",
                }
            ]
        )
        second = work_state.render(self.layout)
        self.assertIn("New later release", second)
        self.assertIn("new functionality", second)
        self.assertNotIn("Old later release", second)

    def test_functionality_moved_between_later_releases_is_reported(self) -> None:
        self._release(status="running")
        self._roadmap(
            [
                {
                    "title": "Alpha release",
                    "status": product.RECORDED_RELEASE,
                    "functionality": "one",
                },
                {
                    "title": "Beta release",
                    "status": product.RECORDED_RELEASE,
                    "functionality": "two",
                },
            ]
        )
        first = work_state.render(self.layout)
        self.assertIn("Alpha release — one", first)
        self.assertIn("Beta release — two", first)

        self._roadmap(
            [
                {
                    "title": "Alpha release",
                    "status": product.RECORDED_RELEASE,
                    "functionality": "two",
                },
                {
                    "title": "Beta release",
                    "status": product.RECORDED_RELEASE,
                    "functionality": "one",
                },
            ]
        )
        second = work_state.render(self.layout)
        self.assertIn("Alpha release — two", second)
        self.assertIn("Beta release — one", second)
        self.assertNotIn("Alpha release — one", second)

    def test_a_planned_release_is_at_planning(self) -> None:
        self._release(status="planned")

        text = work_state.render(self.layout)

        self.assertIn("Release stage: planning", text)
        self.assertIn("Current stage: planning", text)
        self.assertIn("Next stage: execution", text)

    def test_a_line_of_work_without_later_releases_says_so(self) -> None:
        self._release(status="running")
        self._roadmap([])

        text = work_state.render(self.layout)

        self.assertIn(
            "Later releases: none recorded — this line of work is a single "
            "release.",
            text,
        )
        self.assertNotIn("Later releases, in recorded order:", text)

    def test_a_missing_roadmap_is_reported_as_unavailable(self) -> None:
        text = work_state.render(self.layout)

        self.assertIn("the roadmap is not recorded", text)
        self.assertIn("this information is not available", text)
        self.assertNotIn("single release", text)

    def test_absent_work_names_no_unrecorded_release_task_or_roadmap(
        self,
    ) -> None:
        text = work_state.render(self.layout)

        self.assertIn("Current release: no release is in progress.", text)
        self.assertIn("Current task: no task is in progress.", text)
        self.assertIn("Work in progress: none.", text)
        self.assertIn("the roadmap is not recorded", text)
        self.assertNotIn("Release stage:", text)
        self.assertNotIn("Task status:", text)
        self.assertNotIn("Task stage:", text)
        self.assertNotIn("Later releases, in recorded order:", text)

        self._release(
            status="released", release_id="r9", title="Released release"
        )
        task = self._task(title="Finished task", status="done", release_id="r9")
        after = work_state.render(self.layout)

        self.assertIn("Current release: no release is in progress.", after)
        self.assertIn("Current task: no task is in progress.", after)
        self.assertIn("Work in progress: none.", after)
        self.assertNotIn("r9", after)
        self.assertNotIn("Released release", after)
        self.assertNotIn(str(task["id"]), after)
        self.assertNotIn("Finished task", after)

    # -------------------------------------------------------- control flow

    def test_control_flow_reports_the_current_and_next_stage_with_owners(
        self,
    ) -> None:
        self._release(status="running")
        self._task(status="running")

        text = work_state.render(self.layout)

        from forgel.runtime_model import PROCESS

        self.assertIn("Control flow, in order:", text)
        positions = [
            text.index(f"- {stage}: {owner}") for stage, owner, _ in PROCESS
        ]
        self.assertEqual(positions, sorted(positions))
        owners = {stage: owner for stage, owner, _detail in PROCESS}
        self.assertIn(
            "Current stage: execution — owner: " + owners["execution"], text
        )
        self.assertIn(
            "Next stage: verification — owner: " + owners["verification"], text
        )

    def test_verification_hands_the_next_stage_to_the_release(
        self,
    ) -> None:
        self._release(status="running")
        self._task(status="review")

        text = work_state.render(self.layout)

        self.assertIn("Current stage: verification", text)
        self.assertIn("Next stage: release", text)

    def test_idle_work_starts_at_intake_and_hands_next_to_product(self) -> None:
        text = work_state.render(self.layout)

        self.assertIn("Current stage: intake and control", text)
        self.assertIn("Next stage: product", text)

    # -------------------------------------------------------------- truthful

    def test_reading_the_state_changes_nothing(self) -> None:
        self._release(status="blocked")
        task = self._task(status="failed")
        self._roadmap(
            [
                {
                    "title": "Later reports",
                    "status": product.RECORDED_RELEASE,
                    "functionality": "statements and exports",
                }
            ]
        )

        def snapshot() -> dict[str, bytes]:
            return {
                path.relative_to(self.layout.root).as_posix(): path.read_bytes()
                for path in sorted(self.layout.root.rglob("*"))
                if path.is_file()
            }

        before = snapshot()
        work_state.render(self.layout)
        work_state.render(self.layout)
        self.assertEqual(snapshot(), before)
        stored = tasks.get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "failed")
        self.assertEqual(
            json.loads(
                self.layout.artifact(
                    "docs/program/releases/r1/release.json"
                ).read_text(encoding="utf-8")
            )["status"],
            "blocked",
        )

    def test_a_stopped_release_names_the_task_it_stopped_at(self) -> None:
        self._release(status="stopped")
        task = self._task(status="done")
        path = self.layout.artifact(
            "docs/program/releases/r1/release.json"
        )
        data = json.loads(path.read_text(encoding="utf-8"))
        data["stopped_at_task"] = task["id"]
        write_json(path, data)

        text = work_state.render(self.layout)

        self.assertIn("Current release: r1 — Release one", text)
        self.assertIn("Release stage: stopped", text)
        self.assertIn(
            "Release stopped by the owner at task: "
            f"{task['id']} — The current task",
            text,
        )

    def test_a_stopped_task_is_not_reported_as_current_work(self) -> None:
        self._release(status="blocked")
        self._task(status="failed")

        text = work_state.render(self.layout)

        self.assertIn("Current task: no task is in progress.", text)
        self.assertIn("Release stage: blocked", text)

    # -------------------------------------- chosen, planning and working

    def _snapshot(self) -> dict[str, bytes]:
        return {
            path.relative_to(self.layout.root).as_posix(): path.read_bytes()
            for path in sorted(self.layout.root.rglob("*"))
            if path.is_file()
        }

    def _roadmap_entry(self) -> None:
        self._roadmap(
            [
                {
                    "title": "Show the recent commands",
                    "status": product.RECORDED_RELEASE,
                    "functionality": (
                        "show the ten most recent commands above the palette "
                        "list"
                    ),
                }
            ]
        )

    def test_a_release_chosen_for_planning_is_named_and_never_reported_absent(
        self,
    ) -> None:
        self._roadmap_entry()
        planning = activity.begin(
            self.layout,
            actor="planner",
            stage="planning",
            action="plan the release tasks",
            target="show the ten most recent commands above the palette list",
            work="release",
            work_id="20261227_show-recent",
            title="show the ten most recent commands above the palette list",
        )
        self.addCleanup(planning.finish)
        before = self._snapshot()

        text = work_state.render(self.layout)

        self.assertEqual(self._snapshot(), before)
        self.assertIn(
            "Current release: 20261227_show-recent — Show the recent commands",
            text,
        )
        self.assertIn(
            "Release stage: planning — planning the release "
            "(the plan and its tasks are not recorded yet)",
            text,
        )
        self.assertIn(
            "Working now: the planner — plan the release tasks", text
        )
        self.assertIn("Current task: no task is in progress.", text)
        self.assertNotIn("no release is in progress", text)
        self.assertNotIn("Work in progress: none.", text)

        planning.finish()
        write_json(
            self.layout.artifact(
                "docs/program/releases/20261227_show-recent/release.json"
            ),
            {
                "id": "20261227_show-recent",
                "title": "Show the recent commands",
                "status": "planned",
                "plan_id": "",
                "tasks": [],
                "repos": {},
            },
        )
        after = work_state.render(self.layout)
        self.assertIn(
            "Current release: 20261227_show-recent — Show the recent commands",
            after,
        )
        self.assertIn("Release stage: planning — planning the release", after)
        self.assertNotIn("not recorded yet", after)
        self.assertIn(
            "Working now: nobody is working at this moment.", after
        )

    def test_planning_continues_while_the_task_requirements_are_written(
        self,
    ) -> None:
        self._roadmap_entry()
        planning = activity.begin(
            self.layout,
            actor="planner",
            stage="planning",
            action="plan the release tasks",
            target="show the ten most recent commands above the palette list",
            work="release",
            work_id="20261227_show-recent",
            title="show the ten most recent commands above the palette list",
        )
        planning.finish()
        between = work_state.render(self.layout)
        self.assertIn(
            "Current release: 20261227_show-recent — Show the recent commands",
            between,
        )
        self.assertNotIn("no release is in progress", between)

        spec = activity.begin(
            self.layout,
            actor="requirements writer",
            stage="planning",
            action="write the task specification",
            target="Show the recent commands",
        )
        self.addCleanup(spec.finish)
        writing = work_state.render(self.layout)
        self.assertIn(
            "Current release: 20261227_show-recent — Show the recent commands",
            writing,
        )
        self.assertIn("Release stage: planning", writing)
        self.assertIn(
            "Working now: the requirements writer — write the task "
            "specification",
            writing,
        )

    def test_a_failed_plan_is_not_reported_as_a_release_in_progress(
        self,
    ) -> None:
        self._roadmap_entry()
        planning = activity.begin(
            self.layout,
            actor="planner",
            stage="planning",
            action="plan the release tasks",
            target="show the ten most recent commands above the palette list",
            work="release",
            work_id="20261227_failed",
            title="show the ten most recent commands above the palette list",
        )
        planning.fail("the planner model call failed")

        text = work_state.render(self.layout)

        self.assertIn("Current release: no release is in progress.", text)
        self.assertIn("Working now: nobody is working at this moment.", text)

    def test_a_stale_planning_record_does_not_hide_the_running_release(
        self,
    ) -> None:
        self._roadmap_entry()
        stale = activity.begin(
            self.layout,
            actor="planner",
            stage="planning",
            action="plan the release tasks",
            target="show the ten most recent commands above the palette list",
            work="release",
            work_id="20261227_stale",
            title="show the ten most recent commands above the palette list",
        )
        stale.finish()
        self._release(status="running")
        task = self._task(status="running")
        respec = activity.begin(
            self.layout,
            actor="requirements writer",
            stage="planning",
            action="write the task specification",
            target=str(task["title"]),
        )
        self.addCleanup(respec.finish)

        text = work_state.render(self.layout)

        self.assertIn("Current release: r1 — Release one", text)
        self.assertNotIn("20261227_stale", text)
        self.assertNotIn("not recorded yet", text)
        self.assertIn(f"Current task: {task['id']} — The current task", text)
        self.assertIn("Task status: running", text)
        self.assertIn(
            "Task stage: planning — writing the task requirements", text
        )
        self.assertIn(
            "Working now: the requirements writer — write the task "
            "specification",
            text,
        )

    def test_a_replan_planning_record_leaves_no_phantom_release(self) -> None:
        self._roadmap_entry()
        stale = activity.begin(
            self.layout,
            actor="planner",
            stage="planning",
            action="plan the release tasks",
            target="show the ten most recent commands above the palette list",
            work="release",
            work_id="20261227_stale",
            title="show the ten most recent commands above the palette list",
        )
        stale.finish()
        self._release(status="running")
        self._task(status="running")
        replan = activity.begin(
            self.layout,
            actor="planner",
            stage="planning",
            action="plan the release tasks",
            target="Release one with the added requirement",
            work="release",
            work_id="r1",
            title="Release one",
        )
        replan.finish()
        gate = activity.begin(
            self.layout,
            actor="release requirements gate",
            stage="planning",
            action="review the release requirements",
            target="Release one with the added requirement",
        )
        self.addCleanup(gate.finish)

        text = work_state.render(self.layout)

        self.assertIn("Current release: r1 — Release one", text)
        self.assertNotIn("20261227_stale", text)
        self.assertNotIn("not recorded yet", text)
        self.assertIn(
            "Working now: the plan reviewer — review the release requirements",
            text,
        )

    def test_planning_stays_visible_while_the_planned_tasks_are_recorded(
        self,
    ) -> None:
        self._roadmap_entry()
        planning = activity.begin(
            self.layout,
            actor="planner",
            stage="planning",
            action="plan the release tasks",
            target="show the ten most recent commands above the palette list",
            work="release",
            work_id="20261227_show-recent",
            title="show the ten most recent commands above the palette list",
        )
        planning.finish()
        queued = tasks.create_task(
            self.layout,
            "Show the recent commands",
            ["The recent commands are shown"],
            ["The recent commands listing is verified"],
            repo_id="main",
            release_id="20261227_show-recent",
        )
        activity.step(
            self.layout,
            actor=activity.ACTOR_RUNTIME,
            stage="planning",
            action="queue the planned task",
            target=str(queued["title"]),
            work="task",
            work_id=str(queued["id"]),
            title=str(queued["title"]),
        )

        text = work_state.render(self.layout)

        self.assertIn(
            "Current release: 20261227_show-recent — Show the recent commands",
            text,
        )
        self.assertIn(
            "Release stage: planning — planning the release "
            "(the plan and its tasks are not recorded yet)",
            text,
        )
        self.assertNotIn("no release is in progress", text)

    def test_an_open_planning_action_does_not_revive_a_stopped_plan(
        self,
    ) -> None:
        self._roadmap_entry()
        script = (
            "import sys\n"
            "from forgel import activity\n"
            "from forgel.layout import ProjectLayout\n"
            "layout = ProjectLayout.detect(sys.argv[1])\n"
            "handle = activity.begin(\n"
            "    layout,\n"
            "    actor='planner',\n"
            "    stage='planning',\n"
            "    action='plan the release tasks',\n"
            "    target='show the ten most recent commands above the "
            "palette list',\n"
            "    work='release',\n"
            "    work_id='20261227_stopped',\n"
            "    title='show the ten most recent commands above the "
            "palette list',\n"
            ")\n"
            "handle.finish()\n"
            "print('ready', flush=True)\n"
        )
        process = self._spawn_activity(script, str(self.layout.root))
        self._await_begun(process)
        process.wait(timeout=10)
        respec = activity.begin(
            self.layout,
            actor="requirements writer",
            stage="planning",
            action="write the task specification",
            target="An existing task of another release",
        )
        self.addCleanup(respec.finish)

        text = work_state.render(self.layout)

        self.assertIn("Current release: no release is in progress.", text)
        self.assertNotIn("20261227_stopped", text)

    def test_the_release_stage_follows_the_whole_release_life(self) -> None:
        release_id = "r1"
        self._release(status="planned", release_id=release_id)
        self.assertIn(
            "Release stage: planning — planning the release",
            work_state.render(self.layout),
        )

        task = self._task(status="running", release_id=release_id)
        self._release(status="running", release_id=release_id)
        execution = work_state.render(self.layout)
        self.assertIn(
            "Release stage: execution — working on the release tasks "
            "(0 of 1 tasks done)",
            execution,
        )
        self.assertIn(
            "Task stage: execution — implementing the change", execution
        )

        tasks.update_task(self.layout, str(task["id"]), status="review")
        verification = work_state.render(self.layout)
        self.assertIn(
            "Release stage: verification — verifying the release tasks",
            verification,
        )
        self.assertIn(
            "Task stage: review — in independent review", verification
        )

        tasks.update_task(self.layout, str(task["id"]), status="done")
        activity.step(
            self.layout,
            actor="release auditor",
            stage="release",
            action="audit the change set",
            work="release",
            work_id=release_id,
            title="Release one",
        )
        audit = work_state.render(self.layout)
        self.assertIn(
            "Release stage: audit — auditing the change set "
            "(1 of 1 tasks done)",
            audit,
        )
        self.assertIn("Current task: no task is in progress.", audit)

        self._release(status="finalizing", release_id=release_id)
        finalization = work_state.render(self.layout)
        self.assertIn(
            "Release stage: finalization — finalizing and publishing the "
            "release",
            finalization,
        )

    def test_the_working_agent_and_its_activity_follow_the_actions(
        self,
    ) -> None:
        self._release(status="running")
        coding = activity.begin(
            self.layout,
            actor="coding agent",
            stage="execution",
            action="decide the next implementation step",
            work="task",
            work_id="t1",
            title="The task",
        )
        first = work_state.render(self.layout)
        self.assertIn(
            "Working now: the coder — decide the next implementation step",
            first,
        )

        coding.finish()
        review = activity.begin(
            self.layout,
            actor="reviewer",
            stage="review",
            action="review the task change",
            work="task",
            work_id="t1",
            title="The task",
        )
        second = work_state.render(self.layout)
        self.assertIn(
            "Working now: the reviewer — review the task change", second
        )
        self.assertNotIn("the coder", second)

        review.finish()
        idle = work_state.render(self.layout)
        self.assertIn(
            "Working now: nobody is working at this moment.", idle
        )

        chat = activity.begin(
            self.layout,
            actor="project agent",
            stage="intake and control",
            action="classify the owner's message",
        )
        self.addCleanup(chat.finish)
        handling = work_state.render(self.layout)
        self.assertIn(
            "Working now: nobody is working at this moment.", handling
        )

    def test_an_action_left_open_by_a_stopped_process_is_not_working(
        self,
    ) -> None:
        self._release(status="running")
        abandoned = activity.begin(
            self.layout,
            actor="coding agent",
            stage="execution",
            action="decide the next implementation step",
            work="task",
            work_id="t1",
            title="The task",
        )
        self.assertIn(
            "Working now: the coder — decide the next implementation step",
            work_state.render(self.layout),
        )

        closed = activity.close_open()

        self.assertGreaterEqual(closed, 1)
        after = work_state.render(self.layout)
        self.assertIn("Working now: nobody is working at this moment.", after)
        self.assertNotIn("the coder", after)
        journal_path = activity.journal_path(self.layout)
        self.assertTrue(journal_path.is_file())
        lines = [
            json.loads(line)
            for line in journal_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        closed_record = next(
            item for item in lines if item.get("id") == abandoned.id
            and item.get("state") == "failed"
        )
        self.assertIn("stopped", str(closed_record.get("detail") or ""))

    def _spawn_activity(self, script: str, *args: str) -> subprocess.Popen[str]:
        env = dict(os.environ)
        source = str(REPO_ROOT / "src")
        existing = env.get("PYTHONPATH", "")
        env["PYTHONPATH"] = source + (
            os.pathsep + existing if existing else ""
        )
        process = subprocess.Popen(
            [sys.executable, "-c", script, *args],
            cwd=str(REPO_ROOT),
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        self.addCleanup(self._stop_activity_process, process)
        return process

    @staticmethod
    def _stop_activity_process(process: subprocess.Popen[str]) -> None:
        if process.poll() is None:
            process.kill()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            pass
        for stream in (process.stdout, process.stderr):
            if stream is not None:
                stream.close()

    def _await_begun(self, process: subprocess.Popen[str]) -> str:
        line = process.stdout.readline() if process.stdout else ""
        if line.startswith("ready"):
            return line[len("ready"):].strip()
        process.kill()
        process.wait(timeout=10)
        self.fail(
            "the activity process did not begin its action: "
            + (process.stderr.read() if process.stderr else "")
        )
        return ""

    def test_work_of_a_killed_process_is_not_reported_as_running(self) -> None:
        self._release(status="running")
        task = self._task(status="running")
        script = (
            "import sys, time\n"
            "from forgel import activity\n"
            "from forgel.layout import ProjectLayout\n"
            "layout = ProjectLayout.detect(sys.argv[1])\n"
            "activity.begin(\n"
            "    layout,\n"
            "    actor='coding agent',\n"
            "    stage='execution',\n"
            "    action='decide the next implementation step',\n"
            "    work='task',\n"
            "    work_id=sys.argv[2],\n"
            "    title='The current task',\n"
            ")\n"
            "print('ready', flush=True)\n"
            "time.sleep(120)\n"
        )
        process = self._spawn_activity(
            script, str(self.layout.root), str(task["id"])
        )
        self._await_begun(process)

        running = work_state.render(self.layout)
        self.assertIn(
            "Working now: the coder — decide the next implementation step",
            running,
        )

        process.kill()
        process.wait(timeout=10)

        after = work_state.render(self.layout)
        self.assertIn("Working now: nobody is working at this moment.", after)
        self.assertNotIn("the coder", after)

    def test_a_killed_planning_process_hides_no_current_release(self) -> None:
        self._roadmap_entry()
        self._release(status="running")
        self._task(status="running")
        script = (
            "import sys, time\n"
            "from forgel import activity\n"
            "from forgel.layout import ProjectLayout\n"
            "layout = ProjectLayout.detect(sys.argv[1])\n"
            "activity.begin(\n"
            "    layout,\n"
            "    actor='planner',\n"
            "    stage='planning',\n"
            "    action='plan the release tasks',\n"
            "    target='show the ten most recent commands above the "
            "palette list',\n"
            "    work='release',\n"
            "    work_id='20261227_show-recent',\n"
            "    title='show the ten most recent commands above the "
            "palette list',\n"
            ")\n"
            "print('ready', flush=True)\n"
            "time.sleep(120)\n"
        )
        process = self._spawn_activity(script, str(self.layout.root))
        self._await_begun(process)

        while_running = work_state.render(self.layout)
        self.assertIn(
            "Current release: 20261227_show-recent — Show the recent commands",
            while_running,
        )
        self.assertEqual(activity.close_stale(self.layout), 0)
        self.assertIn(
            "Working now: the planner — plan the release tasks",
            work_state.render(self.layout),
        )

        process.kill()
        process.wait(timeout=10)

        after = work_state.render(self.layout)
        self.assertIn("Current release: r1 — Release one", after)
        self.assertNotIn("Current release: 20261227_show-recent", after)
        self.assertNotIn("Release stage: planning", after)
        self.assertIn("Release stage: execution", after)
        self.assertIn("Working now: nobody is working at this moment.", after)
        self.assertNotIn("the planner", after)

    def test_a_killed_process_between_planning_steps_hides_no_release(
        self,
    ) -> None:
        self._roadmap_entry()
        self._release(status="running")
        self._task(status="running")
        script = (
            "import sys, time\n"
            "from forgel import activity\n"
            "from forgel.layout import ProjectLayout\n"
            "layout = ProjectLayout.detect(sys.argv[1])\n"
            "handle = activity.begin(\n"
            "    layout,\n"
            "    actor='planner',\n"
            "    stage='planning',\n"
            "    action='plan the release tasks',\n"
            "    target='show the ten most recent commands above the "
            "palette list',\n"
            "    work='release',\n"
            "    work_id='20261227_show-recent',\n"
            "    title='show the ten most recent commands above the "
            "palette list',\n"
            ")\n"
            "handle.finish()\n"
            "print('ready', flush=True)\n"
            "time.sleep(120)\n"
        )
        process = self._spawn_activity(script, str(self.layout.root))
        self._await_begun(process)

        between = work_state.render(self.layout)
        self.assertIn(
            "Current release: 20261227_show-recent — Show the recent commands",
            between,
        )

        process.kill()
        process.wait(timeout=10)

        after = work_state.render(self.layout)
        self.assertIn("Current release: r1 — Release one", after)
        self.assertNotIn("Current release: 20261227_show-recent", after)
        self.assertIn("Release stage: execution", after)
        self.assertIn("Working now: nobody is working at this moment.", after)

    def _replace_tree(self) -> None:
        """Replace the project tree with a copy, as a reset of state does."""

        source = self.layout.root
        snapshot_tmp = tempfile.TemporaryDirectory()
        self.addCleanup(snapshot_tmp.cleanup)
        snapshot = Path(snapshot_tmp.name) / "tree"
        shutil.copytree(source, snapshot)
        shutil.rmtree(source)
        shutil.copytree(snapshot, source)

    def _other_process_state(self) -> str:
        """What another process sees for this project, closing stale work."""

        env = dict(os.environ)
        env["PYTHONPATH"] = str(REPO_ROOT / "src")
        script = (
            "import sys\n"
            "from forgel import activity, work_state\n"
            "from forgel.layout import ProjectLayout\n"
            "layout = ProjectLayout.detect(sys.argv[1])\n"
            "print('closed', activity.close_stale(layout))\n"
            "print(work_state.render(layout))\n"
        )
        done = subprocess.run(
            [sys.executable, "-c", script, str(self.layout.root)],
            cwd=str(REPO_ROOT),
            env=env,
            capture_output=True,
            text=True,
        )
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout

    def _working_action(self) -> activity.ActivityHandle:
        handle = activity.begin(
            self.layout,
            actor="coding agent",
            stage="verification",
            action="check the greeting",
            work="task",
            work_id="t1",
            title="The current task",
        )
        self.addCleanup(handle.finish)
        return handle

    def test_a_live_process_keeps_working_after_its_project_tree_is_replaced(
        self,
    ) -> None:
        self._release(status="running")
        self._task(status="running")
        self._working_action()

        self._replace_tree()
        self._working_action()

        seen = self._other_process_state()
        self.assertIn("closed 0", seen)
        self.assertIn(
            "Working now: the coder — check the greeting", seen
        )

    def test_an_unlocked_copy_of_a_lease_does_not_end_a_live_process(
        self,
    ) -> None:
        self._release(status="running")
        self._task(status="running")
        self._working_action()

        self._replace_tree()

        seen = self._other_process_state()
        self.assertIn("closed 0", seen)
        self.assertIn(
            "Working now: the coder — check the greeting", seen
        )

    def test_reconciling_closes_actions_a_killed_process_left_running(
        self,
    ) -> None:
        self._release(status="running")
        task = self._task(status="running")
        script = (
            "import sys, time\n"
            "from forgel import activity\n"
            "from forgel.layout import ProjectLayout\n"
            "layout = ProjectLayout.detect(sys.argv[1])\n"
            "handle = activity.begin(\n"
            "    layout,\n"
            "    actor='coding agent',\n"
            "    stage='execution',\n"
            "    action='decide the next implementation step',\n"
            "    work='task',\n"
            "    work_id=sys.argv[2],\n"
            "    title='The current task',\n"
            ")\n"
            "print('ready ' + handle.id, flush=True)\n"
            "time.sleep(120)\n"
        )
        process = self._spawn_activity(
            script, str(self.layout.root), str(task["id"])
        )
        action_id = self._await_begun(process)
        self.assertTrue(action_id)
        process.kill()
        process.wait(timeout=10)

        closed = activity.close_stale(self.layout)

        self.assertGreaterEqual(closed, 1)
        journal_path = activity.journal_path(self.layout)
        lines = [
            json.loads(line)
            for line in journal_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        matching = [item for item in lines if item.get("id") == action_id]
        self.assertGreaterEqual(len(matching), 2)
        closed_record = matching[-1]
        self.assertEqual(closed_record["state"], "failed")
        self.assertIn("stopped", str(closed_record.get("detail") or ""))
        after = work_state.render(self.layout)
        self.assertIn("Working now: nobody is working at this moment.", after)
        self.assertEqual(activity.close_stale(self.layout), 0)

    def test_a_running_task_without_an_active_step_claims_no_working_agent(
        self,
    ) -> None:
        self._release(status="running")
        self._task(status="running")

        text = work_state.render(self.layout)

        self.assertIn("Working now: nobody is working at this moment.", text)
        self.assertNotIn("Working now: the coder", text)


class WorkStateInTheChatPromptTest(unittest.TestCase):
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
            self.settings, self.ledger, "live", "A live project."
        )
        self.project = self.ledger.get_project(project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])

    def _live_work(self) -> dict:
        write_json(
            self.layout.artifact(
                "docs/program/releases/r1/release.json"
            ),
            {
                "id": "r1",
                "title": "Release one",
                "status": "running",
                "plan_id": "",
                "tasks": [],
                "repos": {},
            },
        )
        task = tasks.create_task(
            self.layout,
            "The current task",
            ["The requested result is delivered"],
            ["The result is verified"],
            repo_id="main",
            release_id="r1",
        )
        tasks.update_task(self.layout, str(task["id"]), status="running")
        product.save(
            self.layout,
            {
                "goal": "A live product.",
                "stacks": [],
                "repositories": [],
                "decisions": [],
                "roadmap": {
                    "milestones": [
                        {
                            "title": "Later reports",
                            "status": product.RECORDED_RELEASE,
                            "functionality": "statements and exports",
                        }
                    ]
                },
            },
        )
        return task

    def test_the_chat_prompt_is_built_from_the_live_work_state(self) -> None:
        task = self._live_work()
        client = ScriptedModelClient(
            [json.dumps({"kind": "answer", "reply": "Here is the state."})]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)

        agent.handle(self.project, "Where are we?", "@tester")

        system = client.requests[1][0].content
        user = client.requests[1][1].content
        self.assertIn("Live work state block", system)
        self.assertIn("Live work state (read from the project's records", user)
        self.assertIn("Current release: r1 — Release one", user)
        self.assertIn("Current task: " + str(task["id"]), user)
        self.assertIn("Task stage: execution — implementing the change", user)
        self.assertIn("Later reports — statements and exports", user)
        self.assertIn(
            "Current stage: execution — owner: daemon and coding agent", user
        )
        stored = tasks.get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        release = json.loads(
            self.layout.artifact(
                "docs/program/releases/r1/release.json"
            ).read_text(encoding="utf-8")
        )
        self.assertEqual(release["status"], "running")

    def test_the_narrated_status_answer_receives_the_live_work_state(
        self,
    ) -> None:
        self._live_work()
        client = ScriptedModelClient(
            [json.dumps({"kind": "answer", "reply": "Release one is running."})]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)
        observation = build_context(self.layout, self.project, self.ledger)

        answer = agent.narrate(
            self.project, "Where are we?", observation, action="status"
        )

        self.assertEqual(answer, "Release one is running.")
        system = client.requests[0][0].content
        user = client.requests[0][1].content
        self.assertIn("Live work state", system)
        self.assertIn("Current release: r1 — Release one", user)

    def test_the_context_reads_fresh_work_state_each_time(self) -> None:
        task = self._live_work()
        cold = build_context(self.layout, self.project, self.ledger)
        self.assertIn("Task stage: execution — implementing the change", cold)

        tasks.update_task(self.layout, str(task["id"]), status="review")
        warm = build_context(self.layout, self.project, self.ledger)

        self.assertIn("Task stage: review — in independent review", warm)
        self.assertNotIn("Task stage: execution", warm)

    def test_answering_a_question_changes_no_work_record(self) -> None:
        task = self._live_work()

        def snapshot() -> dict[str, bytes]:
            paths: list[Path] = []
            for relative in ("docs/program/releases", "docs/program/tasks"):
                directory = self.layout.artifact(relative)
                if directory.is_dir():
                    paths.extend(
                        sorted(
                            path
                            for path in directory.rglob("*.json")
                            if path.is_file()
                        )
                    )
            for relative in (
                "docs/program/product.json",
                "docs/program/product.md",
            ):
                path = self.layout.artifact(relative)
                if path.is_file():
                    paths.append(path)
            return {
                path.relative_to(self.layout.root).as_posix(): path.read_bytes()
                for path in paths
            }

        before = snapshot()
        client = ScriptedModelClient(
            [json.dumps({"kind": "answer", "reply": "Here is the state."})]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)

        result = agent.handle(self.project, "Where are we?", "@tester")

        self.assertEqual(result.text, "Here is the state.")
        self.assertEqual(snapshot(), before)
        stored = tasks.get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")

    def test_the_chat_prompt_asks_for_plain_language_matching_the_state(
        self,
    ) -> None:
        for prompt in (SYSTEM_PROMPT, NATIVE_AGENT_SYSTEM_PROMPT):
            self.assertIn("planning is under way", prompt)
            self.assertIn(
                "agent working at the moment and what it is doing", prompt
            )
            self.assertIn("ordinary product language", prompt)
            self.assertIn(
                "internal stage names or agent role names", prompt
            )
            self.assertIn(
                "never promise a next step it does not hold", prompt
            )

    def test_the_chat_prompt_states_an_absent_work_state_plainly(self) -> None:
        client = ScriptedModelClient(
            [
                json.dumps(
                    {"kind": "answer", "reply": "No work is recorded."}
                )
            ]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)

        agent.handle(self.project, "Where are we?", "@tester")

        user = client.requests[1][1].content
        self.assertIn("Current release: no release is in progress.", user)
        self.assertIn("Current task: no task is in progress.", user)
        self.assertIn("Work in progress: none.", user)
        self.assertIn(
            "Later releases: none recorded — this line of work is a single "
            "release.",
            user,
        )
        self.assertNotIn("Release stage:", user)
        self.assertNotIn("Task status:", user)
        self.assertNotIn("Task stage:", user)


if __name__ == "__main__":
    unittest.main()
