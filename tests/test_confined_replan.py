from __future__ import annotations

import json
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from forgel import product
from forgel.agent import ProjectAgent, append_history
from forgel.chat import CommandRouter
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.planner import PlanningError, plan_project
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.release_train import (
    eligible_pending_task,
    list_releases,
    load_release,
    save_release,
)
from forgel.runtime_ops import run_operation
from forgel.tasks import create_task, get_task, list_tasks, update_task

REPO_ROOT = Path(__file__).resolve().parents[1]

ADDED = "Add CSV export to the target release."

OTHER_REQUEST = "docs/program/requests/20260101000000_other_request.md"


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


def _plan_response(tasks: list[dict]) -> str:
    return json.dumps(
        {
            "notes": "Plan the existing release with its added requirement.",
            "tasks": tasks,
        }
    )


def _review_response() -> str:
    return json.dumps(
        {
            "sufficient": True,
            "findings": [],
            "coverage": [
                {
                    "requirement": "Build the target feature.",
                    "tasks": [0],
                    "acceptance": ["The outcome is observable"],
                    "evidence": "unit test",
                },
                {
                    "requirement": ADDED,
                    "tasks": [1],
                    "acceptance": ["The outcome is observable"],
                    "evidence": "unit test",
                },
            ],
        }
    )


def _surrounding_release_state(
    layout: ProjectLayout, target_id: str
) -> dict[str, dict[str, str]]:
    """The recorded content of every release except the replanned one."""

    root = layout.artifact("docs/program/releases")
    state: dict[str, dict[str, str]] = {}
    if not root.is_dir():
        return state
    for directory in sorted(root.iterdir()):
        if not directory.is_dir() or directory.name == target_id:
            continue
        files: dict[str, str] = {}
        for path in sorted(directory.rglob("*")):
            if path.is_file():
                files[path.relative_to(directory).as_posix()] = (
                    path.read_text(encoding="utf-8")
                )
        state[directory.name] = files
    return state


def _surrounding_state(
    layout: ProjectLayout, target_id: str
) -> dict[str, object]:
    """Everything outside the replanned release that a replan must leave."""

    product_json = layout.artifact(product.PRODUCT_FILE)
    product_doc = layout.artifact(product.PRODUCT_DOC)
    decisions_doc = layout.artifact(product.DECISIONS_FILE)
    product_state = product.load(layout)
    requests: dict[str, str] = {}
    request_dir = layout.artifact("docs/program/requests")
    if request_dir.is_dir():
        for path in sorted(request_dir.glob("*.md")):
            requests[path.name] = path.read_text(encoding="utf-8")
    return {
        "product_json": (
            product_json.read_text(encoding="utf-8")
            if product_json.is_file()
            else ""
        ),
        "product_doc": (
            product_doc.read_text(encoding="utf-8")
            if product_doc.is_file()
            else ""
        ),
        "decisions_doc": (
            decisions_doc.read_text(encoding="utf-8")
            if decisions_doc.is_file()
            else ""
        ),
        "roadmap": product_state["roadmap"]["milestones"],
        "sizing": product_state["sizing"],
        "decisions": product_state["decisions"],
        "requests": requests,
        "releases": _surrounding_release_state(layout, target_id),
        "tasks": {
            str(task["id"]): task
            for task in list_tasks(layout)
            if str(task.get("release_id") or "") != target_id
        },
    }


class ConfinedReplanTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.settings = replace(
            Settings(
                home=Path(self._tmp.name),
                registry_path=REPO_ROOT / "registry" / "recipes.json",
                templates_path=REPO_ROOT / "src" / "forgel" / "templates",
                jurisdiction_path=REPO_ROOT / "jurisdiction",
                qa_runtime="local",
            ),
            product_agent=True,
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        project_id = create_project(
            self.settings,
            self.ledger,
            "Confined replan",
            "A demo project.",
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
        self.layout.repo_path("main").mkdir(parents=True)
        append_history(
            self.layout, "user", "Build the target release.", "@tester"
        )
        other_request = self.layout.artifact(OTHER_REQUEST)
        other_request.parent.mkdir(parents=True, exist_ok=True)
        other_request.write_text(
            "# Other request\n\n"
            "- Keep this stored requirement unchanged.\n",
            encoding="utf-8",
        )
        product.save(
            self.layout,
            {
                "goal": "Build the product.",
                "stacks": [
                    {"name": "Python", "parts": ["engine"]}
                ],
                "repositories": [
                    {
                        "id": "main",
                        "role": "application",
                        "function": "engine",
                    }
                ],
                "decisions": [
                    {
                        "id": "D-001",
                        "decision": "Keep the work local to one release.",
                        "source": "owner message",
                        "supersedes": "",
                    }
                ],
                "roadmap": {
                    "milestones": [
                        {
                            "title": "Later recorded release",
                            "status": product.RECORDED_RELEASE,
                            "release": "",
                            "functionality": "later work",
                            "request_digest": "other-request-digest",
                        }
                    ]
                },
                "sizing": {
                    "kind": "several_releases",
                    "request_digest": "other-request-digest",
                    "releases": [
                        {
                            "title": "Other first release",
                            "functionality": "other first work",
                        },
                        {
                            "title": "Other later release",
                            "functionality": "other later work",
                        },
                    ],
                },
                "request_digest": "",
            },
        )

    def _setup_releases(self) -> tuple[str, str]:
        other_id = "20260101000000_other"
        save_release(
            self.layout,
            {
                "id": other_id,
                "title": "Other release",
                "request": "Build another release.",
                "status": "running",
                "repos": {},
                "tasks": [],
            },
        )
        other_task = create_task(
            self.layout,
            "Other release work",
            ["Keep the other release."],
            ["The other release keeps its work."],
            repo_id="main",
            release_id=other_id,
        )
        update_task(self.layout, other_task["id"], status="running")
        target_id = "20260102000000_target"
        save_release(
            self.layout,
            {
                "id": target_id,
                "title": "Target release",
                "request": "Build the target feature.",
                "release_class": "minor",
                "status": "running",
                "repos": {},
                "tasks": [],
                "scope": {
                    "release": {
                        "title": "Target release",
                        "functionality": "the original target scope",
                        "position": 1,
                        "count": 2,
                    },
                    "later": [
                        {
                            "title": "Later recorded release",
                            "functionality": "later work",
                        }
                    ],
                },
            },
        )
        return other_id, target_id

    def _refresh_response(self) -> str:
        return json.dumps(
            {
                "title": "Target release refined",
                "summary": "The target release with its added requirement.",
                "requirements": [
                    "Build the target feature.",
                    ADDED,
                ],
                "acceptance": ["The outcome is observable"],
                "user_decisions": [
                    {
                        "decision": "The added requirement is binding.",
                        "source": "owner message",
                    }
                ],
            }
        )

    def _assert_surrounding_unchanged(
        self,
        before: dict[str, object],
        after: dict[str, object],
    ) -> None:
        for key in (
            "product_json",
            "product_doc",
            "decisions_doc",
            "roadmap",
            "sizing",
            "decisions",
            "releases",
            "tasks",
        ):
            self.assertEqual(after[key], before[key], key)
        for name, text in dict(before["requests"]).items():
            self.assertEqual(
                dict(after["requests"]).get(name), text, name
            )

    def test_a_replan_leaves_sizing_product_and_roadmap_untouched(
        self,
    ) -> None:
        other_id, target_id = self._setup_releases()
        running = create_task(
            self.layout,
            "Old target work",
            ["Build the target feature."],
            ["The outcome is observable"],
            repo_id="main",
            release_id=target_id,
        )
        update_task(self.layout, running["id"], status="running")
        release = load_release(self.layout, target_id)
        assert release is not None
        release["tasks"] = [running["id"]]
        save_release(self.layout, release)

        product_before = product.load(self.layout)
        product_json_before = self.layout.artifact(
            product.PRODUCT_FILE
        ).read_text(encoding="utf-8")
        product_doc_before = self.layout.artifact(
            product.PRODUCT_DOC
        ).read_text(encoding="utf-8")
        roadmap_before = product_before["roadmap"]["milestones"]
        sizing_before = product_before["sizing"]
        other_plan_before = self.layout.artifact(
            f"docs/program/releases/{other_id}/plan.md"
        ).read_text(encoding="utf-8")
        other_release_before = self.layout.artifact(
            f"docs/program/releases/{other_id}/release.json"
        ).read_text(encoding="utf-8")
        releases_before = [item["id"] for item in list_releases(self.layout)]
        plans_before = set(
            self.layout.artifact("docs/program/plans").glob("*.md")
        )
        surrounding_before = _surrounding_state(self.layout, target_id)

        tasks = [
            {
                "title": "Keep the original target scope",
                "summary": "Deliver the original target behaviour.",
                "repo_id": "main",
            },
            {
                "title": "Add CSV export",
                "summary": "Deliver the owner's added CSV export.",
                "repo_id": "main",
            },
        ]
        client = ScriptedModelClient(
            [
                _plan_response(tasks),
                json.dumps(_spec_for(tasks[0])),
                json.dumps(_spec_for(tasks[1])),
                _review_response(),
                self._refresh_response(),
            ]
        )

        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "release_replan",
            {"release_id": target_id, "changes": ADDED},
            client,
            log=lambda _m: None,
        )

        self.assertIn("replanned", text)
        self.assertIn(ADDED, text)
        self.assertEqual(
            self.layout.artifact(product.PRODUCT_FILE).read_text(
                encoding="utf-8"
            ),
            product_json_before,
        )
        self.assertEqual(
            self.layout.artifact(product.PRODUCT_DOC).read_text(
                encoding="utf-8"
            ),
            product_doc_before,
        )
        product_after = product.load(self.layout)
        self.assertEqual(
            product_after["roadmap"]["milestones"], roadmap_before
        )
        self.assertEqual(product_after["sizing"], sizing_before)
        self.assertNotIn(
            ADDED,
            self.layout.artifact(product.PRODUCT_FILE).read_text(
                encoding="utf-8"
            ),
        )
        self._assert_surrounding_unchanged(
            surrounding_before, _surrounding_state(self.layout, target_id)
        )
        self.assertEqual(
            self.layout.artifact(
                f"docs/program/releases/{other_id}/plan.md"
            ).read_text(encoding="utf-8"),
            other_plan_before,
        )
        self.assertEqual(
            self.layout.artifact(
                f"docs/program/releases/{other_id}/release.json"
            ).read_text(encoding="utf-8"),
            other_release_before,
        )
        self.assertEqual(
            [item["id"] for item in list_releases(self.layout)],
            releases_before,
        )

        planner_prompt = next(
            request[1].content
            for request in client.requests
            if "Forgel's planner" in request[0].content
        )
        self.assertIn("Build the target feature.", planner_prompt)
        self.assertIn(ADDED, planner_prompt)
        self.assertIn("Replanned release scope (binding)", planner_prompt)

        refreshed = load_release(self.layout, target_id)
        assert refreshed is not None
        self.assertEqual(refreshed["status"], "planned")
        self.assertIn(ADDED, refreshed["request"])
        self.assertIn(
            ADDED, refreshed["scope"]["release"]["functionality"]
        )
        self.assertIn(
            "the original target scope",
            refreshed["scope"]["release"]["functionality"],
        )
        self.assertEqual(
            [item["title"] for item in refreshed["scope"]["later"]],
            ["Later recorded release"],
        )
        self.assertIn(
            ADDED,
            self.layout.artifact(
                f"docs/program/releases/{target_id}/plan.md"
            ).read_text(encoding="utf-8"),
        )
        new_tasks = [
            task
            for task in list_tasks(self.layout)
            if str(task.get("release_id")) == target_id
            and task["id"] != running["id"]
        ]
        self.assertEqual(len(new_tasks), 2)
        self.assertEqual(
            {task["title"] for task in new_tasks},
            {"Keep the original target scope", "Add CSV export"},
        )
        new_plans = set(
            self.layout.artifact("docs/program/plans").glob("*.md")
        )
        self.assertEqual(len(new_plans - plans_before), 1)
        self.assertEqual(
            len(
                [
                    task
                    for task in new_tasks
                    if task["plan_id"] == refreshed["plan_id"]
                ]
            ),
            2,
        )
        superseded = get_task(self.layout, running["id"])
        assert superseded is not None
        self.assertEqual(superseded["status"], "cancelled")
        self.assertEqual(
            superseded["result"]["superseded_by"], "release_replan"
        )

    def test_a_replan_updates_the_release_in_place(self) -> None:
        other_id, target_id = self._setup_releases()
        later_id = "20260103000000_later"
        save_release(
            self.layout,
            {
                "id": later_id,
                "title": "Later release",
                "request": "Build a later release.",
                "status": "planned",
                "repos": {},
                "tasks": [],
            },
        )
        other = load_release(self.layout, other_id)
        assert other is not None
        other["created_at"] = "2026-01-01T00:00:00+00:00"
        other["repos"] = {
            "main": {
                "base_sha": "other-sha",
                "base_version": "0.1.0",
                "status": "pending",
            }
        }
        other["audit"] = {
            "rounds": 1,
            "verdict": "fail",
            "summary": "other audit",
            "report": f"docs/program/releases/{other_id}/audit.md",
            "task_ids": ["other-task"],
        }
        save_release(self.layout, other)

        completed = create_task(
            self.layout,
            "Completed work",
            ["Build the target feature."],
            ["The outcome is observable"],
            repo_id="main",
            release_id=target_id,
            plan_id="plan-old",
        )
        update_task(
            self.layout,
            completed["id"],
            status="done",
            result={
                "summary": "carried result",
                "files_changed": ["src/done.py"],
            },
        )
        open_task = create_task(
            self.layout,
            "Open work",
            ["Build the target feature."],
            ["The outcome is observable"],
            repo_id="main",
            release_id=target_id,
            plan_id="plan-old",
        )
        update_task(self.layout, open_task["id"], status="running")
        earlier_superseded = create_task(
            self.layout,
            "Earlier superseded work",
            ["Build the target feature."],
            ["The outcome is observable"],
            repo_id="main",
            release_id=target_id,
            plan_id="plan-old",
        )
        update_task(
            self.layout,
            earlier_superseded["id"],
            status="cancelled",
            result={
                "summary": "superseded by an earlier replan",
                "superseded_by": "release_replan",
            },
        )
        abandoned = create_task(
            self.layout,
            "Abandoned plan work",
            ["Build the target feature."],
            ["The outcome is observable"],
            repo_id="main",
            release_id=target_id,
            plan_id="plan-abandoned",
        )
        update_task(self.layout, abandoned["id"], status="pending")

        attached_repos = {
            "main": {
                "base_sha": "base-sha",
                "base_version": "0.1.0",
                "base_source": "tag",
                "preset": "",
                "planned_version": "0.2.0",
                "version": "0.2.0",
                "status": "pending",
                "tag": "",
                "sha": "",
                "release": "",
                "detail": "",
            }
        }
        release = load_release(self.layout, target_id)
        assert release is not None
        release["created_at"] = "2026-01-02T03:04:05+00:00"
        release["plan_id"] = "plan-old"
        release["status"] = "ready"
        release["repos"] = attached_repos
        release["tasks"] = [completed["id"], open_task["id"]]
        release["superseded_tasks"] = [earlier_superseded["id"]]
        release["carried_tasks"] = []
        release["audit"] = {
            "rounds": 2,
            "verdict": "pass",
            "summary": "the old plan passed audit",
            "report": f"docs/program/releases/{target_id}/audit.md",
            "task_ids": [completed["id"]],
            "findings": [{"severity": "minor"}],
        }
        save_release(self.layout, release)

        releases_before = [item["id"] for item in list_releases(self.layout)]
        surrounding_before = _surrounding_release_state(
            self.layout, target_id
        )
        state_before = _surrounding_state(self.layout, target_id)
        other_before = load_release(self.layout, other_id)

        tasks = [
            {
                "title": "Keep the original target scope",
                "summary": "Deliver the original target behaviour.",
                "repo_id": "main",
            },
            {
                "title": "Add CSV export",
                "summary": "Deliver the owner's added CSV export.",
                "repo_id": "main",
            },
        ]
        client = ScriptedModelClient(
            [
                _plan_response(tasks),
                json.dumps(_spec_for(tasks[0])),
                json.dumps(_spec_for(tasks[1])),
                _review_response(),
                self._refresh_response(),
            ]
        )

        run_operation(
            self.settings,
            self.ledger,
            self.project,
            "release_replan",
            {"release_id": target_id, "changes": ADDED},
            client,
            log=lambda _m: None,
        )

        releases_after = list_releases(self.layout)
        self.assertEqual(
            [item["id"] for item in releases_after], releases_before
        )
        self.assertEqual(
            [item["id"] for item in releases_after].count(target_id), 1
        )
        self.assertEqual(
            _surrounding_release_state(self.layout, target_id),
            surrounding_before,
        )
        self._assert_surrounding_unchanged(
            state_before, _surrounding_state(self.layout, target_id)
        )
        self.assertEqual(
            load_release(self.layout, other_id), other_before
        )

        refreshed = load_release(self.layout, target_id)
        assert refreshed is not None
        self.assertEqual(refreshed["id"], target_id)
        self.assertEqual(
            refreshed["created_at"], "2026-01-02T03:04:05+00:00"
        )
        self.assertEqual(refreshed["repos"], attached_repos)
        self.assertEqual(refreshed["status"], "planned")
        self.assertNotEqual(refreshed["plan_id"], "plan-old")
        self.assertEqual(refreshed["audit"]["rounds"], 0)
        self.assertEqual(refreshed["audit"]["verdict"], "")
        self.assertEqual(refreshed["audit"]["summary"], "")
        self.assertEqual(refreshed["audit"]["report"], "")
        self.assertNotIn("findings", refreshed["audit"])
        self.assertIn(ADDED, refreshed["request"])
        self.assertIn(
            ADDED, refreshed["scope"]["release"]["functionality"]
        )
        self.assertIn(
            "the original target scope",
            refreshed["scope"]["release"]["functionality"],
        )
        plan_text = self.layout.artifact(
            f"docs/program/releases/{target_id}/plan.md"
        ).read_text(encoding="utf-8")
        self.assertIn("Verdict: not run", plan_text)
        self.assertIn(ADDED, plan_text)

        kept = get_task(self.layout, completed["id"])
        assert kept is not None
        self.assertEqual(kept["status"], "done")
        self.assertEqual(kept["result"]["summary"], "carried result")
        self.assertEqual(kept["plan_id"], refreshed["plan_id"])
        self.assertIn(completed["id"], refreshed["tasks"])
        self.assertIn(completed["id"], refreshed["carried_tasks"])

        replaced = get_task(self.layout, open_task["id"])
        assert replaced is not None
        self.assertEqual(replaced["status"], "cancelled")
        self.assertEqual(
            replaced["result"]["superseded_by"], "release_replan"
        )
        earlier = get_task(self.layout, earlier_superseded["id"])
        assert earlier is not None
        self.assertEqual(earlier["status"], "cancelled")
        self.assertEqual(
            earlier["result"]["superseded_by"], "release_replan"
        )
        self.assertEqual(
            set(refreshed["superseded_tasks"]),
            {earlier_superseded["id"], open_task["id"]},
        )
        self.assertNotIn(open_task["id"], refreshed["tasks"])
        self.assertNotIn(earlier_superseded["id"], refreshed["tasks"])
        self.assertNotIn(abandoned["id"], refreshed["tasks"])

        new_tasks = [
            task
            for task in list_tasks(self.layout)
            if str(task.get("release_id")) == target_id
            and task["id"]
            not in {
                completed["id"],
                open_task["id"],
                earlier_superseded["id"],
                abandoned["id"],
            }
        ]
        self.assertEqual(
            {task["title"] for task in new_tasks},
            {"Keep the original target scope", "Add CSV export"},
        )
        self.assertEqual(
            {task["plan_id"] for task in new_tasks},
            {refreshed["plan_id"]},
        )
        self.assertTrue(
            all(task["id"] in refreshed["tasks"] for task in new_tasks)
        )

    def test_the_surrounding_state_comparison_detects_changes(self) -> None:
        other_id, target_id = self._setup_releases()
        before = _surrounding_release_state(self.layout, target_id)
        self.assertEqual(
            _surrounding_release_state(self.layout, target_id), before
        )
        release = load_release(self.layout, other_id)
        assert release is not None
        release["request"] = "A changed request."
        save_release(self.layout, release)
        self.assertNotEqual(
            _surrounding_release_state(self.layout, target_id), before
        )
        save_release(
            self.layout,
            {
                "id": "20260104000000_added",
                "title": "Added release",
                "request": "Added while another release ran.",
                "status": "planned",
                "repos": {},
                "tasks": [],
            },
        )
        self.assertNotIn(
            "20260104000000_added",
            before,
        )
        self.assertIn(
            "20260104000000_added",
            _surrounding_release_state(self.layout, target_id),
        )

    def test_an_unusable_replan_changes_nothing_and_reports_no_plan(
        self,
    ) -> None:
        other_id, target_id = self._setup_releases()
        running = create_task(
            self.layout,
            "Old target work",
            ["Build the target feature."],
            ["The outcome is observable"],
            repo_id="main",
            release_id=target_id,
        )
        update_task(self.layout, running["id"], status="running")
        release = load_release(self.layout, target_id)
        assert release is not None
        release["tasks"] = [running["id"]]
        save_release(self.layout, release)

        product_json_before = self.layout.artifact(
            product.PRODUCT_FILE
        ).read_text(encoding="utf-8")
        product_doc_before = self.layout.artifact(
            product.PRODUCT_DOC
        ).read_text(encoding="utf-8")
        roadmap_before = product.load(self.layout)["roadmap"]["milestones"]
        sizing_before = product.load(self.layout)["sizing"]
        other_plan_before = self.layout.artifact(
            f"docs/program/releases/{other_id}/plan.md"
        ).read_text(encoding="utf-8")
        target_before = self.layout.artifact(
            f"docs/program/releases/{target_id}/release.json"
        ).read_text(encoding="utf-8")
        tasks_before = [
            (task["id"], task.get("status"))
            for task in list_tasks(self.layout)
        ]
        plans_before = set(
            self.layout.artifact("docs/program/plans").glob("*.md")
        )
        surrounding_before = _surrounding_state(self.layout, target_id)
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "question": "Which export format should be used?",
                        "options": ["CSV", "JSON"],
                    }
                ),
            ]
        )

        message = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "release_replan",
            {"release_id": target_id, "changes": ADDED},
            client,
            log=lambda _m: None,
        )

        self.assertIn("paused", message)
        self.assertIn("Which export format should be used?", message)
        from forgel import questions

        pending = questions.pending(self.layout, questions.PLANNER)
        self.assertEqual(
            [item.prompt for item in pending],
            ["Which export format should be used?"],
        )
        self.assertEqual(
            self.layout.artifact(product.PRODUCT_FILE).read_text(
                encoding="utf-8"
            ),
            product_json_before,
        )
        self.assertEqual(
            self.layout.artifact(product.PRODUCT_DOC).read_text(
                encoding="utf-8"
            ),
            product_doc_before,
        )
        product_after = product.load(self.layout)
        self.assertEqual(
            product_after["roadmap"]["milestones"], roadmap_before
        )
        self.assertEqual(product_after["sizing"], sizing_before)
        self.assertEqual(
            self.layout.artifact(
                f"docs/program/releases/{other_id}/plan.md"
            ).read_text(encoding="utf-8"),
            other_plan_before,
        )
        self.assertEqual(
            self.layout.artifact(
                f"docs/program/releases/{target_id}/release.json"
            ).read_text(encoding="utf-8"),
            target_before,
        )
        self.assertEqual(
            [
                (task["id"], task.get("status"))
                for task in list_tasks(self.layout)
            ],
            tasks_before,
        )
        self.assertEqual(
            set(self.layout.artifact("docs/program/plans").glob("*.md")),
            plans_before,
        )
        self._assert_surrounding_unchanged(
            surrounding_before, _surrounding_state(self.layout, target_id)
        )

    def test_an_unusable_replan_does_not_write_a_request_document(
        self,
    ) -> None:
        _, target_id = self._setup_releases()
        running = create_task(
            self.layout,
            "Old target work",
            ["Build the target feature."],
            ["The outcome is observable"],
            repo_id="main",
            release_id=target_id,
        )
        update_task(self.layout, running["id"], status="running")
        release = load_release(self.layout, target_id)
        assert release is not None
        release["tasks"] = [running["id"]]
        save_release(self.layout, release)
        requests_before = sorted(
            path.name
            for path in self.layout.artifact(
                "docs/program/requests"
            ).glob("*.md")
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "question": "Which export format should be used?",
                        "options": ["CSV", "JSON"],
                    }
                )
            ]
        )

        run_operation(
            self.settings,
            self.ledger,
            self.project,
            "release_replan",
            {"release_id": target_id, "changes": ADDED},
            client,
            log=lambda _m: None,
        )

        self.assertEqual(
            sorted(
                path.name
                for path in self.layout.artifact(
                    "docs/program/requests"
                ).glob("*.md")
            ),
            requests_before,
        )

    def test_an_unnamed_replan_targets_the_current_open_release(self) -> None:
        _, target_id = self._setup_releases()
        other = load_release(self.layout, "20260101000000_other")
        assert other is not None
        other["status"] = "released"
        save_release(self.layout, other)
        later_id = "20260105000000_later"
        save_release(
            self.layout,
            {
                "id": later_id,
                "title": "Later queued release",
                "request": "Build the later queued release.",
                "release_class": "minor",
                "status": "planned",
                "repos": {},
                "tasks": [],
            },
        )
        later_before = load_release(self.layout, later_id)
        running = create_task(
            self.layout,
            "Old target work",
            ["Build the target feature."],
            ["The outcome is observable"],
            repo_id="main",
            release_id=target_id,
        )
        update_task(self.layout, running["id"], status="running")
        release = load_release(self.layout, target_id)
        assert release is not None
        release["tasks"] = [running["id"]]
        release["request"] = "Build the target feature."
        release["release_class"] = "minor"
        save_release(self.layout, release)
        surrounding_before = _surrounding_state(self.layout, target_id)
        tasks = [
            {
                "title": "Keep the original target scope",
                "summary": "Deliver the original target behaviour.",
                "repo_id": "main",
            },
            {
                "title": "Add CSV export",
                "summary": "Deliver the owner's added CSV export.",
                "repo_id": "main",
            },
        ]
        client = ScriptedModelClient(
            [
                _plan_response(tasks),
                json.dumps(_spec_for(tasks[0])),
                json.dumps(_spec_for(tasks[1])),
                _review_response(),
                self._refresh_response(),
            ]
        )

        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "release_replan",
            {"changes": ADDED},
            client,
            log=lambda _m: None,
        )

        self.assertIn("replanned", text)
        refreshed = load_release(self.layout, target_id)
        assert refreshed is not None
        self.assertEqual(refreshed["status"], "planned")
        self.assertIn(ADDED, refreshed["request"])
        self.assertIn(
            ADDED,
            self.layout.artifact(
                f"docs/program/releases/{target_id}/plan.md"
            ).read_text(encoding="utf-8"),
        )
        self.assertEqual(load_release(self.layout, later_id), later_before)
        self._assert_surrounding_unchanged(
            surrounding_before, _surrounding_state(self.layout, target_id)
        )
        next_task = eligible_pending_task(self.layout)
        assert next_task is not None
        self.assertEqual(next_task["release_id"], target_id)
        self.assertNotEqual(next_task["id"], running["id"])
        self.assertEqual(
            next_task["plan_id"], refreshed["plan_id"]
        )

    def test_a_finished_or_stopped_release_is_not_the_current_release(
        self,
    ) -> None:
        for index, status in enumerate(
            ("released", "tagged", "cancelled", "stopped")
        ):
            release_id = f"2026010100000{index}_{status}"
            release = {
                "id": release_id,
                "title": f"{status} release",
                "request": "Build the release.",
                "release_class": "minor",
                "status": status,
                "repos": {},
                "tasks": [],
            }
            save_release(self.layout, release)
            before = self.layout.artifact(
                f"docs/program/releases/{release_id}/release.json"
            ).read_text(encoding="utf-8")
            with self.subTest(status=status):
                with self.assertRaises(ValueError):
                    run_operation(
                        self.settings,
                        self.ledger,
                        self.project,
                        "release_replan",
                        {"changes": ADDED},
                        ScriptedModelClient([]),
                        log=lambda _m: None,
                    )
                self.assertEqual(
                    self.layout.artifact(
                        f"docs/program/releases/{release_id}/release.json"
                    ).read_text(encoding="utf-8"),
                    before,
                )

    def test_a_routed_message_replans_the_current_open_release_when_idle(
        self,
    ) -> None:
        _, target_id = self._setup_releases()
        other = load_release(self.layout, "20260101000000_other")
        assert other is not None
        other["status"] = "released"
        save_release(self.layout, other)
        later_id = "20260105000000_later"
        save_release(
            self.layout,
            {
                "id": later_id,
                "title": "Later queued release",
                "request": "Build the later queued release.",
                "release_class": "minor",
                "status": "planned",
                "repos": {},
                "tasks": [],
            },
        )
        running = create_task(
            self.layout,
            "Old target work",
            ["Build the target feature."],
            ["The outcome is observable"],
            repo_id="main",
            release_id=target_id,
        )
        update_task(self.layout, running["id"], status="running")
        release = load_release(self.layout, target_id)
        assert release is not None
        release["tasks"] = [running["id"]]
        release["request"] = "Build the target feature."
        release["release_class"] = "minor"
        save_release(self.layout, release)
        surrounding_before = _surrounding_state(self.layout, target_id)
        planned_tasks = [
            {
                "title": "Keep the original target scope",
                "summary": "Deliver the original target behaviour.",
                "repo_id": "main",
            },
            {
                "title": "Add CSV export",
                "summary": "Deliver the owner's added CSV export.",
                "repo_id": "main",
            },
        ]
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "kind": "action",
                        "action": "release_replan",
                        "action_args": {"changes": ADDED},
                    }
                ),
                _plan_response(planned_tasks),
                json.dumps(_spec_for(planned_tasks[0])),
                json.dumps(_spec_for(planned_tasks[1])),
                _review_response(),
                self._refresh_response(),
                json.dumps(
                    {
                        "kind": "answer",
                        "reply": f"Release {target_id} replanned.",
                    }
                ),
            ],
            classification="product_request",
        )
        router = CommandRouter(
            self.settings,
            self.ledger,
            agent=ProjectAgent(self.settings, self.ledger, client),
        )
        self.ledger.set_session(7, self.project["id"])

        reply = router.handle(7, "Change the release requirements.", "@owner")

        self.assertIn("replanned", reply.text)
        refreshed = load_release(self.layout, target_id)
        assert refreshed is not None
        self.assertEqual(refreshed["status"], "planned")
        self.assertIn(ADDED, refreshed["request"])
        old = get_task(self.layout, str(running["id"]))
        assert old is not None
        self.assertEqual(old["status"], "cancelled")
        self.assertEqual(old["result"]["superseded_by"], "release_replan")
        self._assert_surrounding_unchanged(
            surrounding_before, _surrounding_state(self.layout, target_id)
        )

    def test_a_queued_release_is_not_replanned_over_the_running_one(
        self,
    ) -> None:
        _, target_id = self._setup_releases()
        other = load_release(self.layout, "20260101000000_other")
        assert other is not None
        other["status"] = "released"
        save_release(self.layout, other)
        queued_id = "20260101500000_queued"
        save_release(
            self.layout,
            {
                "id": queued_id,
                "title": "Queued release",
                "request": "Build the queued release.",
                "release_class": "minor",
                "status": "planned",
                "repos": {},
                "tasks": [],
            },
        )
        queued_before = load_release(self.layout, queued_id)
        running = create_task(
            self.layout,
            "Old target work",
            ["Build the target feature."],
            ["The outcome is observable"],
            repo_id="main",
            release_id=target_id,
        )
        update_task(self.layout, running["id"], status="running")
        release = load_release(self.layout, target_id)
        assert release is not None
        release["tasks"] = [running["id"]]
        release["request"] = "Build the target feature."
        release["release_class"] = "minor"
        save_release(self.layout, release)
        planned_tasks = [
            {
                "title": "Keep the original target scope",
                "summary": "Deliver the original target behaviour.",
                "repo_id": "main",
            },
            {
                "title": "Add CSV export",
                "summary": "Deliver the owner's added CSV export.",
                "repo_id": "main",
            },
        ]
        client = ScriptedModelClient(
            [
                _plan_response(planned_tasks),
                json.dumps(_spec_for(planned_tasks[0])),
                json.dumps(_spec_for(planned_tasks[1])),
                _review_response(),
                self._refresh_response(),
            ]
        )

        text = run_operation(
            self.settings,
            self.ledger,
            self.project,
            "release_replan",
            {"changes": ADDED},
            client,
            log=lambda _m: None,
        )

        self.assertIn("replanned", text)
        refreshed = load_release(self.layout, target_id)
        assert refreshed is not None
        self.assertEqual(refreshed["status"], "planned")
        self.assertIn(ADDED, refreshed["request"])
        self.assertEqual(load_release(self.layout, queued_id), queued_before)

    def test_a_new_request_still_refreshes_sizes_and_splits(self) -> None:
        stored = product.load(self.layout)
        product_response = json.dumps(
            {
                "goal": "Build the product.",
                "stacks": stored["stacks"],
                "repositories": stored["repositories"],
                "decisions": stored["decisions"],
                "roadmap": {
                    "milestones": stored["roadmap"]["milestones"]
                },
            }
        )
        sizing = json.dumps(
            {
                "sizing": {
                    "kind": "several_releases",
                    "releases": [
                        {
                            "title": "New first release",
                            "functionality": "new first work",
                        },
                        {
                            "title": "New later release",
                            "functionality": "new later work",
                        },
                    ],
                },
                "reason": "volume estimate",
            }
        )
        tasks = [
            {
                "title": "New first task",
                "summary": "Deliver the first release.",
                "repo_id": "main",
            }
        ]
        client = ScriptedModelClient(
            [
                product_response,
                sizing,
                _plan_response(tasks),
                json.dumps(_spec_for(tasks[0])),
                json.dumps(
                    {
                        "sufficient": True,
                        "findings": [],
                        "coverage": [
                            {
                                "requirement": "Build a new request.",
                                "tasks": [0],
                                "acceptance": ["The outcome is observable"],
                                "evidence": "unit test",
                            }
                        ],
                    }
                ),
            ]
        )

        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Build a new request.",
            client=client,
            log=lambda _m: None,
        )

        self.assertEqual(
            product.load(self.layout)["sizing"]["releases"][0]["title"],
            "New first release",
        )
        self.assertIn(
            "Sizing: this request is several releases.",
            result.sizing_statement,
        )
        roadmap = product.load(self.layout)["roadmap"]["milestones"]
        self.assertIn(
            ("New later release", "new later work"),
            [(item["title"], item["functionality"]) for item in roadmap],
        )
        self.assertEqual(
            [item["title"] for item in result.tasks],
            ["New first task"],
        )
        # The product description was refreshed for the new request.
        self.assertNotEqual(
            product.load(self.layout)["request_digest"], ""
        )
