from __future__ import annotations

import json
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from forgel import product
from forgel.agent import append_history
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.planner import PlanningError, plan_project
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.release_train import (
    list_releases,
    load_release,
    save_release,
)
from forgel.runtime_ops import run_operation
from forgel.tasks import create_task, get_task, list_tasks, update_task

REPO_ROOT = Path(__file__).resolve().parents[1]

ADDED = "Add CSV export to the target release."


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
            }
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
                self._refresh_response(),
                _plan_response(tasks),
                json.dumps(_spec_for(tasks[0])),
                json.dumps(_spec_for(tasks[1])),
                _review_response(),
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
        client = ScriptedModelClient(
            [
                self._refresh_response(),
                json.dumps(
                    {
                        "question": "Which export format should be used?",
                        "options": ["CSV", "JSON"],
                    }
                ),
            ]
        )

        with self.assertRaises(PlanningError) as raised:
            run_operation(
                self.settings,
                self.ledger,
                self.project,
                "release_replan",
                {"release_id": target_id, "changes": ADDED},
                client,
                log=lambda _m: None,
            )

        self.assertIn("no plan was produced", str(raised.exception))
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
