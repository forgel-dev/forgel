from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from forgel import product, tasks, work_state
from forgel.agent import ProjectAgent, build_context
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
        self.assertIn("Release stage: execution", text)
        self.assertIn(f"Current task: {task['id']} — The current task", text)
        self.assertIn("Task status: running", text)
        self.assertIn("Task stage: execution (developer)", text)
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
        self.assertIn("Task stage: execution (developer)", first)

        tasks.update_task(self.layout, str(task["id"]), status="review")
        second = work_state.render(self.layout)
        self.assertIn("Release stage: verification", second)
        self.assertIn("Task stage: verification (review)", second)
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
        self.assertIn("(status: stopped)", text)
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
        self.assertIn("Release stage: execution (status: blocked)", text)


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
        self.assertIn("Task stage: execution (developer)", user)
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
        self.assertIn("Task stage: execution (developer)", cold)

        tasks.update_task(self.layout, str(task["id"]), status="review")
        warm = build_context(self.layout, self.project, self.ledger)

        self.assertIn("Task stage: verification (review)", warm)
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
