from __future__ import annotations

import json
import os
import subprocess
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

from forgel import config_store
from forgel import product
from forgel import questions
from forgel.adopt import adopt_repository
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel import specs
from forgel.artifacts import write_text
from forgel.planner import (
    PlanningError,
    _context,
    _system_prompt,
    plan_project,
    plan_status,
)
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.release_train import list_releases, load_release
from forgel.tasks import create_task, list_tasks, update_task
from tests import github_support, pin_peak_always

REPO_ROOT = Path(__file__).resolve().parents[1]

PLAN = {
    "notes": "Two small steps, in order.",
    "tasks": [
        {
            "title": "Add a health endpoint",
            "summary": "Expose GET /health",
            "repo_id": "main",
        },
        {
            "title": "Add an index page",
            "summary": "Expose GET /",
            "repo_id": "main",
            "depends_on": [0],
        },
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


def _add_origin(path: Path) -> None:
    origin = path.parent / f"{path.name}-origin.git"
    subprocess.run(
        ["git", "init", "--bare", "-q", "-b", "main", str(origin)],
        check=True,
    )
    subprocess.run(
        ["git", "remote", "add", "origin", str(origin)],
        cwd=path,
        check=True,
    )


class PlannerTest(unittest.TestCase):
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
        github_support.isolate_github(self)
        self.project_id = create_project(
            self.settings,
            self.ledger,
            "Plan demo",
            "A demo project.",
            mode="brownfield",
        )
        self.project = self.ledger.get_project(self.project_id)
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
        (self.layout.repo_path("main")).mkdir(parents=True)

    def test_the_planner_prompt_requires_real_e2e(self) -> None:
        prompt = _system_prompt(8)
        self.assertIn("real end-to-end verification", prompt)
        self.assertIn("real browser", prompt)
        self.assertIn("emulator, simulator or real device", prompt)
        self.assertIn("fake screen", prompt)
        self.assertIn("recorded transcript", prompt)
        self.assertIn("never a deferred skip", prompt)

    def _client(self, payload: dict = PLAN, specs=None, critic=None, prefix=None):
        tasks = payload.get("tasks") or []
        chosen = specs if specs is not None else [
            _spec_for(item) for item in tasks
        ]
        responses = list(prefix or []) + [json.dumps(payload)]
        responses += [json.dumps(spec) for spec in chosen]
        responses.append(json.dumps(critic or CRITIC))
        return ScriptedModelClient(responses)

    def _plan(self, payload: dict = PLAN, specs=None, critic=None, prefix=None, **kwargs):
        client = self._client(payload, specs, critic, prefix)
        return plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
            **kwargs,
        )

    def _store_sizing(
        self,
        kind: str,
        releases: list[dict[str, str]],
        goal: str = "Bring the project to M1",
    ) -> None:
        stored = product.load(self.layout)
        stored["sizing"] = {
            "kind": kind,
            "request_digest": product.request_digest(goal),
            "releases": releases,
        }
        product.save(self.layout, stored)

    def _sizing_response(
        self, kind: str, releases: list[dict[str, str]]
    ) -> str:
        return json.dumps(
            {
                "sizing": {"kind": kind, "releases": releases},
                "reason": "volume estimate",
            }
        )

    def test_a_split_request_plans_only_its_first_release(self) -> None:
        self._store_sizing(
            "several_releases",
            [
                {
                    "title": "Add a health endpoint",
                    "functionality": "the health surface",
                },
                {
                    "title": "Add an index page",
                    "functionality": "the index surface",
                },
            ],
        )
        payload = {
            "notes": "One step, first release only.",
            "tasks": [
                {
                    "title": "Add a health endpoint",
                    "summary": "Expose GET /health",
                    "repo_id": "main",
                }
            ],
        }
        client = self._client(payload=payload)

        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
        )

        self.assertIn(
            "Sizing: this request is several releases.",
            result.sizing_statement,
        )
        self.assertIn(
            "Add an index page — the index surface",
            result.sizing_statement,
        )
        self.assertIn(
            "Only the first release is planned now.",
            result.sizing_statement,
        )
        self.assertEqual(
            [item["title"] for item in result.tasks],
            ["Add a health endpoint"],
        )
        plan_doc = self.layout.artifact(
            f"docs/program/plans/{result.plan_id}.md"
        ).read_text(encoding="utf-8")
        self.assertTrue(
            plan_doc.startswith("# Plan: Add a health endpoint")
        )
        self.assertNotIn("Add an index page", plan_doc)
        planner_prompt = client.requests[0][1].content
        self.assertIn(
            "Plan only its first release: Add a health "
            "endpoint — the health surface",
            planner_prompt,
        )
        self.assertIn("out of scope", planner_prompt)

    def _record_roadmap(
        self, milestones: list[dict[str, str]]
    ) -> None:
        stored = product.load(self.layout)
        digest = product.request_digest("Bring the project to M1")
        stored["roadmap"] = {
            "milestones": [
                {
                    "title": item["title"],
                    "status": product.RECORDED_RELEASE,
                    "release": "",
                    "functionality": item["functionality"],
                    "request_digest": digest,
                }
                for item in milestones
            ]
        }
        product.save(self.layout, stored)

    def test_a_split_plan_states_the_release_it_covers(self) -> None:
        self._first_release_split()
        client = self._client()

        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
        )

        prompt = client.requests[0][1].content
        self.assertIn("Bounded release scope (binding)", prompt)
        self.assertIn(
            "Release 1 of 2: Add a health endpoint — the health surface",
            prompt,
        )
        self.assertIn(
            "Later releases, in recorded order, out of scope for this "
            "release:",
            prompt,
        )
        self.assertLess(
            prompt.index(
                "Add a health endpoint — the health surface"
            ),
            prompt.index("- Add an index page — the index surface"),
        )
        plan_doc = self.layout.artifact(
            f"docs/program/plans/{result.plan_id}.md"
        ).read_text(encoding="utf-8")
        self.assertIn(
            "- Release: 1 of 2 — Add a health endpoint", plan_doc
        )
        self.assertIn("- Release scope: the health surface", plan_doc)
        release = load_release(self.layout, result.release_id)
        assert release is not None
        self.assertEqual(
            release["scope"]["release"]["title"], "Add a health endpoint"
        )
        self.assertEqual(
            [item["title"] for item in release["scope"]["later"]],
            ["Add an index page"],
        )
        release_plan = self.layout.artifact(
            f"docs/program/releases/{result.release_id}/plan.md"
        ).read_text(encoding="utf-8")
        self.assertIn("## Release scope", release_plan)
        self.assertIn(
            "Release 1 of 2: Add a health endpoint — the health surface",
            release_plan,
        )
        self.assertIn(
            "Add an index page — the index surface", release_plan
        )

    def test_a_replanned_release_reads_the_changed_roadmap(self) -> None:
        self._first_release_split()
        self._record_roadmap(
            [
                {
                    "title": "Add an index page",
                    "functionality": "the index surface",
                }
            ]
        )
        first = self._client()
        plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=first,
            log=lambda _m: None,
        )
        self.assertIn(
            "- Add an index page — the index surface",
            first.requests[0][1].content,
        )

        self._record_roadmap(
            [
                {
                    "title": "Add a search page",
                    "functionality": "the search surface",
                },
                {
                    "title": "Add an admin page",
                    "functionality": "the admin surface",
                },
            ]
        )
        second = self._client()
        plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=second,
            log=lambda _m: None,
        )
        prompt = second.requests[0][1].content
        scope = prompt.split("Bounded release scope", 1)[1]
        scope = scope.split("\n\nProject:", 1)[0]
        self.assertIn(
            "- Add a search page — the search surface", scope
        )
        self.assertIn(
            "- Add an admin page — the admin surface", scope
        )
        self.assertLess(
            scope.index("Add a search page"),
            scope.index("Add an admin page"),
        )
        self.assertNotIn("Add an index page", scope)

    def test_planning_the_same_recorded_release_twice_keeps_one_scope(
        self,
    ) -> None:
        settings = replace(self.settings, product_agent=True)
        self._first_release_split()
        self._record_roadmap(
            [
                {
                    "title": "Add an index page",
                    "functionality": "the index surface",
                }
            ]
        )
        stored = product.load(self.layout)
        sizing = stored["sizing"]
        roadmap = stored["roadmap"]["milestones"]
        scopes: list[str] = []
        for _ in range(2):
            client = self._client()
            with patch(
                "forgel.planner.product.needs_refresh", return_value=False
            ):
                plan_project(
                    settings,
                    self.ledger,
                    self.project,
                    "Bring the project to M1",
                    client=client,
                    log=lambda _m: None,
                )
            prompt = client.requests[0][1].content
            self.assertIn("Forgel's planner", client.requests[0][0].content)
            scopes.append(
                prompt.split("Bounded release scope", 1)[1].split(
                    "\n\nProject:", 1
                )[0]
            )
        self.assertEqual(scopes[0], scopes[1])
        self.assertIn(
            "Release 1 of 2: Add a health endpoint — the health surface",
            scopes[0],
        )
        self.assertIn(
            "Add an index page — the index surface", scopes[0]
        )
        stored = product.load(self.layout)
        self.assertEqual(stored["sizing"], sizing)
        self.assertEqual(stored["roadmap"]["milestones"], roadmap)

    def test_an_unsplit_request_is_planned_as_a_whole(self) -> None:
        self._store_sizing(
            "one_release",
            [
                {
                    "title": "Bring the project to M1",
                    "functionality": "the whole request",
                }
            ],
        )
        client = self._client()

        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
        )

        prompt = client.requests[0][1].content
        self.assertNotIn("Bounded release scope", prompt)
        self.assertIn("Bring the project to M1", prompt)
        plan_doc = self.layout.artifact(
            f"docs/program/plans/{result.plan_id}.md"
        ).read_text(encoding="utf-8")
        self.assertNotIn("- Release:", plan_doc)
        release = load_release(self.layout, result.release_id)
        assert release is not None
        self.assertEqual(release["scope"], {})
        release_plan = self.layout.artifact(
            f"docs/program/releases/{result.release_id}/plan.md"
        ).read_text(encoding="utf-8")
        self.assertIn("The whole recorded request.", release_plan)

    def _first_release_split(self) -> None:
        self._store_sizing(
            "several_releases",
            [
                {
                    "title": "Add a health endpoint",
                    "functionality": "the health surface",
                },
                {
                    "title": "Add an index page",
                    "functionality": "the index surface",
                },
            ],
        )

    def test_planning_keeps_the_recorded_later_releases_out_of_the_plan(
        self,
    ) -> None:
        settings = replace(self.settings, product_agent=True)
        stored = product.load(self.layout)
        product_response = json.dumps(
            {
                "goal": stored["goal"],
                "stacks": stored["stacks"],
                "repositories": stored["repositories"],
                "decisions": stored["decisions"],
                "roadmap": {"milestones": stored["roadmap"]["milestones"]},
            }
        )
        sizing = self._sizing_response(
            "several_releases",
            [
                {
                    "title": "Add a health endpoint",
                    "functionality": "the health surface",
                },
                {
                    "title": "Add an index page",
                    "functionality": "the index surface",
                },
            ],
        )
        payload = {
            "notes": "First release only.",
            "tasks": [
                {
                    "title": "Add a health endpoint",
                    "summary": "Expose GET /health",
                    "repo_id": "main",
                }
            ],
        }
        client = self._client(
            payload=payload, prefix=[product_response, sizing]
        )

        with patch(
            "forgel.planner.product.needs_refresh", return_value=True
        ):
            result = plan_project(
                settings,
                self.ledger,
                self.project,
                "Bring the project to M1",
                client=client,
                log=lambda _m: None,
            )

        roadmap = product.load(self.layout)["roadmap"]["milestones"]
        self.assertEqual(
            [item["title"] for item in roadmap], ["Add an index page"]
        )
        self.assertEqual(
            [item["functionality"] for item in roadmap],
            ["the index surface"],
        )
        self.assertEqual(
            [item["title"] for item in result.tasks],
            ["Add a health endpoint"],
        )
        plan_doc = self.layout.artifact(
            f"docs/program/plans/{result.plan_id}.md"
        ).read_text(encoding="utf-8")
        self.assertNotIn("Add an index page", plan_doc)

    def test_a_split_dry_run_specs_cover_the_first_release_only(self) -> None:
        self._first_release_split()
        payload = {
            "notes": "One step, first release only.",
            "tasks": [
                {
                    "title": "Add a health endpoint",
                    "summary": "Expose GET /health",
                    "repo_id": "main",
                }
            ],
        }
        client = self._client(payload=payload)

        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
            dry_run=True,
        )

        self.assertTrue(result.dry_run)
        spec_prompt = client.requests[1][1].content
        self.assertTrue(
            spec_prompt.startswith(
                "Product request:\nAdd a health endpoint\n\n"
            )
        )
        self.assertNotIn("Bring the project to M1", spec_prompt)

    def test_a_split_respec_stays_on_the_first_release(self) -> None:
        self._first_release_split()
        payload = {
            "notes": "One step, first release only.",
            "tasks": [
                {
                    "title": "Add a health endpoint",
                    "summary": "Expose GET /health",
                    "repo_id": "main",
                }
            ],
        }
        spec = _spec_for(payload["tasks"][0])
        revised = _spec_for(payload["tasks"][0])
        revised["requirements"] = ["Deliver the corrected result"]
        issue = "the result conflicts with the later release"
        client = ScriptedModelClient(
            [
                json.dumps(payload),
                json.dumps(spec),
                json.dumps(
                    {
                        "sufficient": False,
                        "findings": [
                            {"task": 0, "kind": "contradiction", "issue": issue}
                        ],
                    }
                ),
                json.dumps(
                    {
                        "plan_decision": "respec",
                        "respec": [{"task": 0, "issue": issue}],
                    }
                ),
                json.dumps(revised),
                json.dumps({"sufficient": True, "findings": []}),
            ]
        )

        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
        )

        self.assertFalse(result.blocked)
        rework = client.requests[4][1].content
        self.assertTrue(
            rework.startswith(
                "Product request:\nAdd a health endpoint\n\n"
            )
        )
        self.assertNotIn("Bring the project to M1", rework)

    def test_a_split_plan_revision_stays_on_the_first_release(self) -> None:
        self._first_release_split()
        payload = {
            "notes": "One step, first release only.",
            "tasks": [
                {
                    "title": "Add a health endpoint",
                    "summary": "Expose GET /health",
                    "repo_id": "main",
                }
            ],
        }
        spec = _spec_for(payload["tasks"][0])
        revised = _spec_for(payload["tasks"][0])
        revised["requirements"] = ["Deliver the revised outcome"]
        revised_plan = dict(payload)
        revised_plan["plan_decision"] = "revise"
        client = ScriptedModelClient(
            [
                json.dumps(payload),
                json.dumps(spec),
                json.dumps(
                    {
                        "sufficient": False,
                        "findings": [
                            {"task": 0, "issue": "the result is missing"}
                        ],
                    }
                ),
                json.dumps(revised_plan),
                json.dumps(revised),
                json.dumps({"sufficient": True, "findings": []}),
            ]
        )

        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
        )

        self.assertEqual(len(result.tasks), 1)
        rewritten = client.requests[4][1].content
        self.assertTrue(
            rewritten.startswith(
                "Product request:\nAdd a health endpoint\n\n"
            )
        )
        self.assertNotIn("Bring the project to M1", rewritten)

    def test_a_one_release_sizing_plans_the_whole_request(self) -> None:
        self._store_sizing(
            "one_release",
            [
                {
                    "title": "Bring the project to M1",
                    "functionality": "the whole request",
                }
            ],
        )

        result = self._plan()

        self.assertIn(
            "Sizing: this request is one release.",
            result.sizing_statement,
        )
        self.assertNotIn("later", result.sizing_statement)
        plan_doc = self.layout.artifact(
            f"docs/program/plans/{result.plan_id}.md"
        ).read_text(encoding="utf-8")
        self.assertTrue(
            plan_doc.startswith("# Plan: Bring the project to M1")
        )

    def test_sizing_happens_before_the_planner_and_is_recorded(self) -> None:
        settings = replace(self.settings, product_agent=True)
        sizing = self._sizing_response(
            "one_release",
            [
                {
                    "title": "Bring the project to M1",
                    "functionality": "the whole request",
                }
            ],
        )
        client = self._client(prefix=[sizing])
        with patch(
            "forgel.planner.product.needs_refresh", return_value=False
        ):
            result = plan_project(
                settings,
                self.ledger,
                self.project,
                "Bring the project to M1",
                client=client,
                log=lambda _m: None,
            )
        self.assertIn(
            "sizing one new product request", client.requests[0][0].content
        )
        self.assertIn(
            "Forgel's planner", client.requests[1][0].content
        )
        self.assertTrue(result.sizing_statement)
        stored = product.load(self.layout)
        self.assertEqual(stored["sizing"]["kind"], "one_release")

    def test_a_recorded_sizing_is_not_decided_again(self) -> None:
        settings = replace(self.settings, product_agent=True)
        self._store_sizing(
            "one_release",
            [{"title": "Bring the project to M1"}],
        )
        client = self._client()
        with patch(
            "forgel.planner.product.needs_refresh", return_value=False
        ):
            result = plan_project(
                settings,
                self.ledger,
                self.project,
                "Bring the project to M1",
                client=client,
                log=lambda _m: None,
            )
        self.assertIn(
            "Forgel's planner", client.requests[0][0].content
        )
        self.assertIn(
            "Sizing: this request is one release.",
            result.sizing_statement,
        )

    def test_the_owner_hears_the_sizing_before_any_plan_exists(self) -> None:
        settings = replace(self.settings, product_agent=True)
        self._store_sizing(
            "one_release",
            [{"title": "Bring the project to M1"}],
        )
        client = self._client()
        seen: list[tuple[str, str]] = []

        def announce(text: str) -> None:
            seen.append((text, plan_status(self.layout)["status"]))

        with patch(
            "forgel.planner.product.needs_refresh", return_value=False
        ):
            result = plan_project(
                settings,
                self.ledger,
                self.project,
                "Bring the project to M1",
                client=client,
                log=lambda _m: None,
                announce=announce,
            )

        self.assertEqual(len(seen), 1)
        self.assertIn("Sizing: this request is one release.", seen[0][0])
        # The owner was told the sizing while no plan for it existed yet.
        self.assertEqual(seen[0][1], "none")
        self.assertTrue(result.plan_id)

    def test_the_first_change_is_planned_without_a_unit_test_step(self) -> None:
        """A contract without a unit-test step is planned, not reported invalid.

        The description says how the project is prepared and exercised end to
        end; the planner reads it, records the first change as a task and
        attributes no failure to the description.
        """

        prepare = 'python -c "print(1)"'
        exercise = 'python -c "print(2)"'
        write_text(
            self.layout.control / "environment.yaml",
            "image: python:3.12-slim\n"
            f"setup:\n  - '{prepare}'\n"
            f"e2e:\n  - '{exercise}'\n",
        )

        result = self._plan()

        self.assertTrue(result.tasks)
        recorded = list_tasks(self.layout)
        self.assertTrue(recorded, "the plan recorded no task")
        self.assertEqual(
            [task["title"] for task in recorded],
            [task["title"] for task in result.tasks],
        )
        context = _context(self.layout, self.project, self.ledger)
        self.assertNotIn("invalid environment", context)
        self.assertIn(exercise, context)

    def test_plan_creates_ordered_tasks(self) -> None:
        result = self._plan()
        self.assertEqual(len(result.tasks), 2)
        created = list_tasks(self.layout)
        self.assertEqual(len(created), 2)
        first, second = created[0], created[1]
        self.assertEqual(first["order"], 1)
        self.assertEqual(second["order"], 2)
        self.assertNotIn("depends_on", second)
        self.assertEqual(first["plan_id"], result.plan_id)
        self.assertEqual(first["plan_goal"], "Bring the project to M1")
        self.assertTrue(result.release_id)
        self.assertEqual(first["release_id"], result.release_id)
        self.assertEqual(second["release_id"], result.release_id)
        self.assertEqual(first["release_class"], "minor")
        releases = list_releases(self.layout)
        self.assertEqual(len(releases), 1)
        self.assertEqual(releases[0]["id"], result.release_id)
        self.assertEqual(
            sorted(releases[0]["tasks"]), sorted(task["id"] for task in created)
        )
        self.assertTrue(
            (self.layout.root / result.artifact).exists()
        )
        stages = [
            event["stage"] for event in self.ledger.events(self.project_id)
        ]
        self.assertIn("plan", stages)

    def test_the_plan_carries_product_intent_and_experience(self) -> None:
        result = self._plan(
            product_intent="An interactive agent client.",
            user_experience="A terminal chat that shows task progress.",
            roadmap=["Session stream", "Chat surface", "Release"],
        )

        self.assertIn("Product intent:", result.notes)
        self.assertIn("An interactive agent client.", result.notes)
        self.assertIn("User experience:", result.notes)
        self.assertIn("Roadmap:", result.notes)
        self.assertIn("Chat surface", result.notes)
        artifact = (self.layout.root / result.artifact).read_text(
            encoding="utf-8"
        )
        self.assertIn("A terminal chat that shows task progress.", artifact)

    def test_plan_writes_formal_specs(self) -> None:
        result = self._plan()
        created = list_tasks(self.layout)
        self.assertEqual(len(created), 2)
        for task in created:
            spec_ref = str(task.get("spec") or "")
            self.assertTrue(spec_ref)
            path = self.layout.artifact(spec_ref)
            self.assertTrue(path.exists(), spec_ref)
            text = path.read_text(encoding="utf-8")
            self.assertIn("# Task Spec:", text)
            self.assertIn("## Functional Requirements", text)
            self.assertIn("## Acceptance Criteria", text)
            self.assertEqual(task.get("requirements"), [])
            self.assertEqual(task.get("acceptance"), [])
        self.assertIn("## Release review", result.notes)
        artifact = (self.layout.root / result.artifact).read_text(
            encoding="utf-8"
        )
        self.assertIn("spec:", artifact)

    def test_release_review_respecs_only_the_defective_task(self) -> None:
        specs = [_spec_for(item) for item in PLAN["tasks"]]
        revised = _spec_for(PLAN["tasks"][0])
        revised["requirements"] = ["Deliver the corrected result"]
        client = ScriptedModelClient(
            [
                json.dumps(PLAN),
                json.dumps(specs[0]),
                json.dumps(specs[1]),
                json.dumps(
                    {
                        "sufficient": False,
                        "findings": [
                            {
                                "task": 0,
                                "kind": "contradiction",
                                "issue": "the result conflicts with task 1",
                            }
                        ],
                    }
                ),
                json.dumps(
                    {
                        "plan_decision": "respec",
                        "respec": [
                            {
                                "task": 0,
                                "issue": "the result conflicts with task 1",
                            }
                        ],
                    }
                ),
                json.dumps(revised),
                json.dumps({"sufficient": True, "findings": []}),
            ]
        )
        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
        )
        self.assertFalse(result.blocked)
        tasks = list_tasks(self.layout)
        self.assertEqual(len(tasks), 2)
        first = (self.layout.artifact(tasks[0]["spec"])).read_text(
            encoding="utf-8"
        )
        second = (self.layout.artifact(tasks[1]["spec"])).read_text(
            encoding="utf-8"
        )
        self.assertIn("Deliver the corrected result", first)
        self.assertIn("Deliver: Add an index page", second)
        self.assertNotIn("Deliver the corrected result", second)
        correction = next(
            request[-1].content
            for request in client.requests
            if "Choose the smallest correction" in request[-1].content
        )
        self.assertIn(
            "Never choose a respec or revise that drops", correction
        )
        self.assertIn("recorded owner decision", correction)
        rework = client.requests[5][1].content
        self.assertIn("the result conflicts with task 1", rework)
        self.assertIn("The current specification is:", rework)
        self.assertIn("Deliver: Add a health endpoint", rework)

    def test_release_review_blocks_after_one_correction(self) -> None:
        specs = [_spec_for(item) for item in PLAN["tasks"]]
        revised = _spec_for(PLAN["tasks"][0])
        revised["requirements"] = ["Deliver the corrected result"]
        client = ScriptedModelClient(
            [
                json.dumps(PLAN),
                json.dumps(specs[0]),
                json.dumps(specs[1]),
                json.dumps(
                    {
                        "sufficient": False,
                        "findings": [
                            {
                                "task": 0,
                                "kind": "completeness",
                                "issue": "the result is missing",
                            }
                        ],
                    }
                ),
                json.dumps(
                    {
                        "plan_decision": "respec",
                        "respec": [
                            {
                                "task": 0,
                                "issue": "the result is missing",
                            }
                        ],
                    }
                ),
                json.dumps(revised),
                json.dumps(
                    {
                        "sufficient": False,
                        "findings": [
                            {
                                "task": 0,
                                "kind": "completeness",
                                "issue": "the result is still missing",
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
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
        )
        self.assertTrue(result.blocked)
        self.assertIn("the result is still missing", result.notes)
        tasks = list_tasks(self.layout)
        self.assertTrue(tasks)
        # A plan note is not a hold: the tasks run and the controlling
        # agent decides from the real attempt.
        self.assertTrue(
            all(task["status"] == "pending" for task in tasks)
        )

    def test_release_review_can_revise_the_plan(self) -> None:
        specs = [_spec_for(item) for item in PLAN["tasks"]]
        revised = _spec_for(PLAN["tasks"][0])
        revised["requirements"] = ["Deliver the revised outcome"]
        revised_plan = dict(PLAN)
        revised_plan["plan_decision"] = "revise"
        client = ScriptedModelClient(
            [
                json.dumps(PLAN),
                json.dumps(specs[0]),
                json.dumps(specs[1]),
                json.dumps(
                    {
                        "sufficient": False,
                        "findings": [
                            {"task": 0, "issue": "the result is missing"}
                        ],
                    }
                ),
                json.dumps(revised_plan),
                json.dumps(revised),
                json.dumps(specs[1]),
                json.dumps({"sufficient": True, "findings": []}),
            ]
        )
        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
        )
        self.assertEqual(len(result.tasks), 2)
        first = list_tasks(self.layout)[0]
        text = (self.layout.artifact(first["spec"])).read_text(
            encoding="utf-8"
        )
        self.assertIn("Deliver the revised outcome", text)

    def test_release_review_sees_every_spec_field(self) -> None:
        spec = _spec_for(PLAN["tasks"][0])
        spec.update(
            {
                "constraints": ["CONSTRAINT-MARKER"],
                "user_decisions": [
                    {
                        "decision": "DECISION-MARKER",
                        "source": "decision log",
                    }
                ],
                "product_intent": "PRODUCT-INTENT-MARKER",
                "user_experience": "USER-EXPERIENCE-MARKER",
                "work_packages": [
                    {
                        "title": "WORK-PACKAGE-MARKER",
                        "requirements": [0],
                        "acceptance": [0],
                    }
                ],
            }
        )
        requests_dir = self.layout.artifact("docs/program/requests")
        write_text(
            requests_dir / "20261101000000_request.md",
            "# Feature\n\n## Owner Statement\n\nOWNER-STATEMENT-MARKER\n",
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "sufficient": True,
                        "findings": [],
                        "coverage": [
                            {
                                "requirement": "COVERAGE-MARKER",
                                "tasks": [0],
                                "acceptance": ["AC-MARKER"],
                                "evidence": "tests pass",
                            }
                        ],
                    }
                )
            ]
        )

        review = specs.review_release(
            self.layout,
            "Bring the project to M1",
            "Plan notes",
            [spec],
            client,
            log=lambda _m: None,
        )

        self.assertTrue(review.sufficient)
        self.assertEqual(
            review.coverage[0]["requirement"], "COVERAGE-MARKER"
        )
        self.assertEqual(review.coverage[0]["tasks"], [0])
        prompt = client.requests[0][1].content
        self.assertIn("OWNER-STATEMENT-MARKER", prompt)
        for marker in (
            "CONSTRAINT-MARKER",
            "DECISION-MARKER",
            "PRODUCT-INTENT-MARKER",
            "USER-EXPERIENCE-MARKER",
            "WORK-PACKAGE-MARKER",
        ):
            self.assertIn(marker, prompt)

    def test_the_release_gate_sees_every_recorded_question_and_answer(
        self,
    ) -> None:
        answered = questions.ask(
            self.layout,
            questions.PRODUCT,
            "Where does the data live?",
            [
                {"label": "Local", "description": "One file"},
                {"label": "Server", "description": "A database"},
            ],
        )
        owner_words = "Keep it on the server."
        questions.answer(self.layout, answered.id, [], owner_words)
        pending = questions.ask(
            self.layout,
            questions.PRODUCT,
            "Which export format is needed?",
            ["CSV", "JSON"],
        )
        declined = questions.ask(
            self.layout,
            questions.PLANNER,
            "Which database is preferred?",
            ["SQLite", "Postgres"],
        )
        questions.decline(self.layout, declined.id)
        spec = _spec_for(PLAN["tasks"][0])
        client = ScriptedModelClient(
            [json.dumps({"sufficient": True, "findings": []})]
        )

        review = specs.review_release(
            self.layout,
            "Bring the project to M1",
            "Plan notes",
            [spec],
            client,
            log=lambda _m: None,
        )

        self.assertTrue(review.sufficient)
        prompt = client.requests[0][1].content
        for marker in (
            answered.id,
            "Where does the data live?",
            owner_words,
            "Status: answered",
            pending.id,
            "Which export format is needed?",
            "unanswered",
            declined.id,
            "Which database is preferred?",
            "Status: declined",
        ):
            self.assertIn(marker, prompt)
        gate_prompt = " ".join(specs.RELEASE_REVIEW_PROMPT.split())
        for rule in (
            "every ambiguity",
            "all of them rather than only the first",
            "recorded question and a recorded owner answer",
            "reported as unresolved",
        ):
            self.assertIn(rule, gate_prompt)

    def test_the_release_gate_rejects_an_ambiguity_closed_by_assumption(
        self,
    ) -> None:
        spec = _spec_for(PLAN["tasks"][0])
        issue = (
            "Unresolved ambiguity: the storage location was resolved by the "
            "planner's assumption without a recorded owner answer."
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "sufficient": False,
                        "findings": [
                            {"task": -1, "kind": "defect", "issue": issue}
                        ],
                    }
                )
            ]
        )

        review = specs.review_release(
            self.layout,
            "Bring the project to M1",
            "Plan notes",
            [spec],
            client,
            log=lambda _m: None,
        )

        self.assertFalse(review.sufficient)
        self.assertEqual(review.findings[0]["issue"], issue)

    def test_the_coverage_matrix_is_written_for_the_release(self) -> None:
        from forgel.planner import _write_coverage
        from forgel.specs import ReleaseReview

        review = ReleaseReview(
            True,
            [],
            [
                {
                    "requirement": "Install both",
                    "tasks": [0],
                    "acceptance": ["The pair installs"],
                    "evidence": "tests/test_install.py",
                },
                {
                    "requirement": "Minimum engine",
                    "tasks": [1, 2],
                    "acceptance": [],
                    "evidence": "",
                },
            ],
        )
        ref = _write_coverage(
            self.layout,
            "20261101000000_demo",
            "Install the pair",
            review,
        )
        text = (self.layout.root / ref).read_text(encoding="utf-8")
        self.assertIn(
            "| Owner requirement | Tasks | Acceptance | Evidence |",
            text,
        )
        self.assertIn("Install both", text)
        self.assertIn("tests/test_install.py", text)
        self.assertIn("Verdict: pass", text)

    def test_release_review_can_page_a_specification(self) -> None:
        spec = _spec_for(PLAN["tasks"][0])
        spec["problem"] = "A" * 9_000 + "PAGE-TWO-MARKER"
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "context_page",
                        "key": "spec:0",
                        "page": 2,
                    }
                ),
                json.dumps({"sufficient": True, "findings": []}),
            ]
        )

        review = specs.review_release(
            self.layout,
            "Bring the project to M1",
            "Plan notes",
            [spec],
            client,
            log=lambda _m: None,
        )

        self.assertTrue(review.sufficient)
        self.assertIn(
            "PAGE-TWO-MARKER", client.requests[1][-1].content
        )

    def test_release_review_keeps_every_context_page_it_reads(
        self,
    ) -> None:
        spec = _spec_for(PLAN["tasks"][0])
        spec["problem"] = (
            "PAGE-ONE-MARKER "
            + "A" * 8_800
            + " PAGE-TWO-MARKER "
            + "B" * 8_800
            + " PAGE-THREE-MARKER"
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "context_page",
                        "key": "spec:0",
                        "page": 2,
                    }
                ),
                json.dumps(
                    {
                        "action": "context_page",
                        "key": "spec:0",
                        "page": 3,
                    }
                ),
                json.dumps({"sufficient": True, "findings": []}),
            ]
        )

        review = specs.review_release(
            self.layout,
            "Bring the project to M1",
            "Plan notes",
            [spec],
            client,
            log=lambda _m: None,
        )

        self.assertTrue(review.sufficient)
        after = "\n".join(
            message.content for message in client.requests[2]
        )
        self.assertIn("PAGE-TWO-MARKER", after)
        self.assertIn("PAGE-THREE-MARKER", after)
        self.assertNotIn("previous context page was released", after)

    def test_planner_handles_a_batch_of_actions(self) -> None:
        batch = [
            {"action": "list_files", "path": "."},
            {"action": "read_file", "path": "README.md"},
            PLAN,
        ]
        client = ScriptedModelClient(
            [json.dumps(batch)]
            + [json.dumps(_spec_for(item)) for item in PLAN["tasks"]]
            + [json.dumps(CRITIC)]
        )
        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            dry_run=True,
            log=lambda _m: None,
        )
        self.assertEqual(len(result.tasks), 2)

    def test_an_invalid_plan_is_corrected_by_the_model(self) -> None:
        bad = dict(PLAN)
        bad["repositories"] = [
            {"id": "main", "create": False, "path": "."}
        ]
        client = ScriptedModelClient(
            [json.dumps(bad), json.dumps(PLAN)]
            + [json.dumps(_spec_for(item)) for item in PLAN["tasks"]]
            + [json.dumps(CRITIC)]
        )
        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            dry_run=True,
            log=lambda _m: None,
        )
        self.assertEqual(len(result.tasks), 2)
        correction = client.requests[1][-1].content
        self.assertIn("duplicates or already exists", correction)

    def test_spec_writer_handles_a_batch_of_actions(self) -> None:
        intent = {
            "title": "Add a health endpoint",
            "summary": "Expose GET /health",
            "repo_id": "main",
            "depends_on": [],
        }
        spec = _spec_for(intent)
        requests_dir = self.layout.artifact("docs/program/requests")
        write_text(
            requests_dir / "20261101000000_request.md",
            "# Feature\n\n## Owner Statement\n\nOWNER-STATEMENT-MARKER\n",
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    [
                        {"action": "list_files", "path": "."},
                        {"action": "read_file", "path": "README.md"},
                        spec,
                    ]
                )
            ]
        )
        written = specs.write_task_spec(
            self.settings,
            self.layout,
            "Bring the project to M1",
            "notes",
            intent,
            client,
        )
        self.assertEqual(written["requirements"], spec["requirements"])
        self.assertIn(
            "OWNER-STATEMENT-MARKER",
            client.requests[0][1].content,
        )

    def test_planner_records_external_dependencies(self) -> None:
        first = _spec_for(PLAN["tasks"][0])
        first["external_dependencies"] = [
            {
                "name": "weather",
                "interface": "HTTP forecast",
                "docs": "docs/weather.md",
            }
        ]
        scout = {
            "dependencies": [
                {
                    "name": "weather",
                    "mode": "direct",
                    "interface": "local fixture",
                    "docs": "docs/weather.md",
                    "evidence": "environment.yaml declares the fixture",
                    "stub": "",
                }
            ]
        }
        client = ScriptedModelClient(
            [
                json.dumps(PLAN),
                json.dumps(first),
                json.dumps(scout),
                json.dumps(_spec_for(PLAN["tasks"][1])),
                json.dumps(CRITIC),
            ]
        )
        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
        )
        self.assertEqual(
            result.tasks[0]["external_dependencies"][0]["mode"],
            "direct",
        )
        stored = list_tasks(self.layout)
        self.assertEqual(
            stored[0]["external_dependencies"][0]["mode"], "direct"
        )

    def test_an_unavailable_dependency_stops_the_plan(self) -> None:
        first = _spec_for(PLAN["tasks"][0])
        first["external_dependencies"] = [
            {
                "name": "weather",
                "interface": "HTTP forecast",
                "docs": "",
            }
        ]
        scout = {
            "dependencies": [
                {
                    "name": "weather",
                    "mode": "unavailable",
                    "interface": "HTTP forecast",
                    "docs": "",
                    "evidence": "",
                    "stub": "",
                }
            ]
        }
        client = ScriptedModelClient(
            [
                json.dumps(PLAN),
                json.dumps(first),
                json.dumps(scout),
                json.dumps(
                    {
                        "operation": "ask_user",
                        "question": (
                            "Where can the weather API contract be found?"
                        ),
                    }
                ),
            ]
        )
        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
        )
        self.assertTrue(result.blocked)
        blockers = " ".join(result.blockers)
        self.assertIn("needs the owner", blockers)
        self.assertIn("weather", blockers)
        self.assertEqual(
            result.questions,
            ["Where can the weather API contract be found?"],
        )
        self.assertNotIn(
            "external dependencies", " ".join(result.questions)
        )
        self.assertEqual(
            result.tasks[0]["open_questions"],
            ["Where can the weather API contract be found?"],
        )

    def test_a_dependency_respec_carries_the_controller_reason(self) -> None:
        first = _spec_for(PLAN["tasks"][0])
        first["external_dependencies"] = [
            {
                "name": "weather",
                "interface": "HTTP forecast",
                "docs": "",
            }
        ]
        revised = _spec_for(PLAN["tasks"][0])
        scout = {
            "dependencies": [
                {
                    "name": "weather",
                    "mode": "unavailable",
                    "interface": "HTTP forecast",
                    "docs": "",
                    "evidence": "",
                    "stub": "",
                }
            ]
        }
        client = ScriptedModelClient(
            [
                json.dumps(PLAN),
                json.dumps(first),
                json.dumps(scout),
                json.dumps(
                    {
                        "operation": "respec",
                        "reason": "REFERENCE-MARKER: copy the behaviour",
                    }
                ),
                json.dumps(revised),
                json.dumps(_spec_for(PLAN["tasks"][1])),
                json.dumps(CRITIC),
            ]
        )
        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            log=lambda _m: None,
        )
        self.assertFalse(result.blocked)
        request = client.requests[4][1].content
        self.assertIn("REFERENCE-MARKER", request)
        self.assertIn("not an external dependency", request)
        self.assertIn("Deliver: Add a health endpoint", request)
        self.assertEqual(result.tasks[0]["external_dependencies"], [])

    def test_spec_writer_recovers_from_tool_call_markup(self) -> None:
        markup = "<｜｜DSML｜｜ calls>"
        specs = [_spec_for(item) for item in PLAN["tasks"]]
        client = ScriptedModelClient(
            [
                json.dumps(PLAN),
                markup,
                json.dumps(specs[0]),
                json.dumps(specs[1]),
                json.dumps(CRITIC),
            ]
        )
        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            dry_run=True,
            log=lambda _m: None,
        )
        self.assertEqual(len(result.tasks), 2)

    def test_a_spec_failure_is_recorded_as_a_blocked_task(self) -> None:
        markup = "<｜｜DSML｜｜ calls>"
        client = ScriptedModelClient(
            [json.dumps(PLAN)] + [markup] * 12
        )
        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            dry_run=True,
            log=lambda _m: None,
        )
        text = " ".join(result.blockers) + " " + result.notes
        self.assertTrue(result.blocked)
        self.assertIn(PLAN["tasks"][0]["title"], text)
        self.assertEqual(result.tasks[0]["open_questions"], [])
        self.assertEqual(result.questions, [])
        self.assertIn("model call", text)


    def test_plan_status_follows_its_tasks(self) -> None:
        result = self._plan()
        summary = plan_status(self.layout, result.plan_id)
        self.assertEqual(summary["status"], "running")
        first, second = list_tasks(self.layout)
        update_task(self.layout, first["id"], status="failed")
        summary = plan_status(self.layout, result.plan_id)
        self.assertEqual(summary["status"], "running")
        self.assertEqual(summary["counts"].get("failed"), 1)
        update_task(self.layout, second["id"], status="failed")
        summary = plan_status(self.layout, result.plan_id)
        self.assertEqual(summary["status"], "stalled")
        update_task(self.layout, first["id"], status="done")
        update_task(self.layout, second["id"], status="review")
        summary = plan_status(self.layout, result.plan_id)
        self.assertEqual(summary["status"], "review")
        update_task(self.layout, second["id"], status="done")
        summary = plan_status(self.layout, result.plan_id)
        self.assertEqual(summary["status"], "done")

    def test_a_stopped_task_does_not_hold_the_rest_of_its_milestone(
        self,
    ) -> None:
        from forgel.release_train import eligible_pending_task

        stopped_reasons = {
            "failed": "blocked: the format is unclear",
            "blocked": "stopped by the controller: the format is unclear",
            "paused": "the owner paused it",
            "cancelled": "cancelled by the controller",
        }
        remaining: list[str] = []
        stopped: list[str] = []
        for index, status in enumerate(stopped_reasons):
            plan_id = f"milestone-{status}"
            first = create_task(
                self.layout,
                f"{status} task",
                ["A"],
                ["B"],
                repo_id="main",
                plan_id=plan_id,
                order=index * 2 + 1,
            )
            second = create_task(
                self.layout,
                f"{status} remainder",
                ["C"],
                ["D"],
                repo_id="main",
                plan_id=plan_id,
                order=index * 2 + 2,
            )
            update_task(
                self.layout,
                first["id"],
                status=status,
                result={"summary": stopped_reasons[status]},
            )
            stopped.append(first["id"])
            remaining.append(second["id"])

        taken: list[str] = []
        while True:
            task = eligible_pending_task(self.layout)
            if task is None:
                break
            taken.append(task["id"])
            update_task(self.layout, task["id"], status="done")
        self.assertEqual(taken, remaining)

        stored = {task["id"]: task for task in list_tasks(self.layout)}
        for task_id in remaining:
            self.assertEqual(stored[task_id]["status"], "done")
            self.assertEqual(stored[task_id]["requirements"], ["C"])
            self.assertEqual(stored[task_id]["acceptance"], ["D"])
        for task_id in stopped:
            self.assertIn(stored[task_id]["status"], stopped_reasons)
            self.assertEqual(
                stored[task_id]["result"]["summary"],
                stopped_reasons[stored[task_id]["status"]],
            )
        self.assertEqual(len(stored), len(remaining) + len(stopped))

    def test_dry_run_creates_nothing(self) -> None:
        result = self._plan(dry_run=True)
        self.assertTrue(result.dry_run)
        self.assertNotIn("task_id", result.tasks[0])
        self.assertEqual(result.artifact, "")
        self.assertEqual(list_tasks(self.layout), [])

    def test_unknown_repository_is_rejected(self) -> None:
        payload = {
            "tasks": [
                {
                    "title": "Bad",
                    "requirements": ["x"],
                    "acceptance": ["y"],
                    "repo_id": "other",
                }
            ]
        }
        with self.assertRaises(PlanningError):
            self._plan(payload)

    def test_plan_can_add_a_repository_before_tasks(self) -> None:
        payload = {
            "notes": "Add the frontend repository first.",
            "repositories": [
                {
                    "id": "web",
                    "role": "frontend",
                    "path": "/tmp/web",
                    "create": False,
                    "depends_on": ["main"],
                }
            ],
            "tasks": [
                {
                    "title": "Add a page",
                    "requirements": ["Add a page"],
                    "acceptance": ["The page exists"],
                    "repo_id": "web",
                    "checks": [
                        {
                            "criterion": "The page exists",
                            "verification": "review",
                        }
                    ],
                }
            ],
        }
        client = self._client(payload)
        from forgel.artifacts import write_text
        from forgel.environment import Environment, render_environment

        write_text(
            self.layout.control / "environment.yaml",
            render_environment(
                Environment(
                    image="python:3.12-slim",
                    e2e=("python -c \"print('e2e')\"",),
                )
            ),
        )
        with patch(
            "forgel.planner.add_repository"
        ) as add, patch(
            "forgel.planner.create_repository"
        ) as create:
            result = plan_project(
                self.settings,
                self.ledger,
                self.project,
                "Build the frontend",
                client=client,
                log=lambda _m: None,
            )
        add.assert_called_once()
        create.assert_not_called()
        self.assertEqual(result.repositories[0]["id"], "web")
        self.assertEqual(result.tasks[0]["repo_id"], "web")
        artifact = (self.layout.root / result.artifact).read_text(
            encoding="utf-8"
        )
        self.assertIn("## Repositories", artifact)
        self.assertIn("`web`", artifact)

    def test_a_plan_that_adds_an_interacting_repository_requires_e2e(
        self,
    ) -> None:
        payload = {
            "notes": "Add the frontend repository first.",
            "repositories": [
                {
                    "id": "web",
                    "role": "frontend",
                    "path": "/tmp/web",
                    "create": False,
                    "depends_on": ["main"],
                }
            ],
            "tasks": [
                {
                    "title": "Add a page",
                    "requirements": ["Add a page"],
                    "acceptance": ["The page exists"],
                    "repo_id": "web",
                    "checks": [
                        {
                            "criterion": "The page exists",
                            "verification": "review",
                        }
                    ],
                }
            ],
        }
        client = self._client(
            payload,
            specs=[_spec_for(payload["tasks"][0])] * 2,
        )
        with patch("forgel.planner.add_repository"), patch(
            "forgel.planner.create_repository"
        ):
            result = plan_project(
                self.settings,
                self.ledger,
                self.project,
                "Bring the project to M1",
                client=client,
                log=lambda _m: None,
            )
        self.assertFalse(result.blocked)
        self.assertIn("needs a real program e2e", result.notes)
        titles = " ".join(
            str(item.get("title") or "") for item in result.tasks
        )
        self.assertIn("Declare the program e2e", titles)

    def test_an_existing_interacting_project_requires_e2e(self) -> None:
        set_entries(
            self.layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                },
                {
                    "id": "code",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": ["main"],
                },
            ],
        )
        result = self._plan(
            specs=[_spec_for(PLAN["tasks"][0])] * 3
        )
        self.assertFalse(result.blocked)
        self.assertIn("needs a real program e2e", result.notes)
        titles = " ".join(
            str(item.get("title") or "") for item in result.tasks
        )
        self.assertIn("Declare the program e2e", titles)

    def test_the_project_flag_skips_e2e_planning(self) -> None:
        pin_peak_always(self.project["workspace"])
        set_entries(
            self.layout,
            [
                {
                    "id": "main",
                    "role": "frontend",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                }
            ],
        )
        config_store.set_project_value(
            self.layout.control, "e2e.enabled", "false"
        )
        result = self._plan()
        self.assertIn("E2E disabled", result.notes)
        self.assertNotIn("Integration work", result.notes)
        titles = " ".join(
            str(item.get("title") or "") for item in result.tasks
        )
        self.assertNotIn("Declare the program e2e", titles)

    def test_a_mobile_project_requires_e2e(self) -> None:
        set_entries(
            self.layout,
            [
                {
                    "id": "main",
                    "role": "mobile",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                }
            ],
        )
        result = self._plan(
            specs=[_spec_for(PLAN["tasks"][0])] * 3
        )
        self.assertIn("Integration work", result.notes)
        self.assertIn("real program e2e", result.notes)
        self.assertIn("simulator", result.notes)
        self.assertNotIn("deferred", result.notes.lower())
        titles = " ".join(
            str(item.get("title") or "") for item in result.tasks
        )
        self.assertIn("Declare the program e2e", titles)

    def test_too_many_tasks_are_rejected(self) -> None:
        payload = {
            "tasks": [
                {
                    "title": f"Task {index}",
                    "requirements": ["x"],
                    "acceptance": ["y"],
                    "repo_id": "main",
                }
                for index in range(3)
            ]
        }
        with self.assertRaises(PlanningError):
            self._plan(payload, max_tasks=2)

    def test_peak_hours_defer_planning(self) -> None:
        # Planning that needs the provider's own answers is held: no client is
        # supplied, so the run has no answers from outside the product.
        with (
            patch.dict(os.environ, {"FORGEL_MODEL_MODE": "auto"}),
            patch(
                "forgel.model_adapters.DeepSeekAdapter.defer", return_value=True
            ),
        ):
            with self.assertRaises(PlanningError) as ctx:
                plan_project(
                    self.settings,
                    self.ledger,
                    self.project,
                    "Bring the project to M1",
                    log=lambda _m: None,
                )
        self.assertIn("paused", str(ctx.exception))

    def test_locally_answered_planning_runs_while_the_pause_holds(self) -> None:
        # The answers come from a script, outside the product, so no provider
        # budget is at stake and the plan is written instead of held.
        with patch(
            "forgel.model_adapters.DeepSeekAdapter.defer", return_value=True
        ):
            result = self._plan()
        self.assertTrue(result.tasks)
        self.assertEqual(len(result.tasks), 2)


    def test_planner_retries_after_tool_markup(self) -> None:
        markup = (
            "<｜｜DSML｜｜ calls><｜｜DSML｜｜ invoke name=\"plan\">"
            "</｜｜DSML｜｜ invoke></｜｜DSML｜｜ calls>"
        )
        client = self._client(PLAN, prefix=[markup])
        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Bring the project to M1",
            client=client,
            dry_run=True,
            log=lambda _m: None,
        )
        self.assertEqual(len(result.tasks), 2)
        self.assertIn(
            "tool-call markup", client.requests[1][-1].content
        )

    def test_plan_works_for_an_adopted_linked_project(self) -> None:
        source = Path(self._tmp.name) / "linked-source"
        source.mkdir()
        (source / "README.md").write_text(
            "# Linked\n\nMilestone: ship M1.\n", encoding="utf-8"
        )
        subprocess.run(["git", "init", "-q"], cwd=source, check=True)
        subprocess.run(["git", "add", "-A"], cwd=source, check=True)
        subprocess.run(
            [
                "git",
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.com",
                "commit",
                "-q",
                "-m",
                "initial",
            ],
            cwd=source,
            check=True,
        )
        _add_origin(source)
        adopted = adopt_repository(
            self.settings, self.ledger, str(source), name="linked"
        )
        project = self.ledger.get_project(adopted.project_id)
        assert project is not None
        pin_peak_always(project["workspace"])
        client = self._client(
            PLAN,
            prefix=[
                json.dumps(
                    {"action": "read_file", "path": "README.md"}
                )
            ],
        )
        result = plan_project(
            self.settings,
            self.ledger,
            project,
            "Ship M1",
            client=client,
            log=lambda _m: None,
        )
        self.assertEqual(len(result.tasks), 2)
        self.assertTrue(
            (source / "docs" / "program" / "plans" / f"{result.plan_id}.md")
            .exists()
        )
        self.assertTrue(
            list((source / "docs" / "program" / "tasks").glob("*.json"))
        )
        observation = client.requests[1][-1].content
        self.assertIn("Milestone: ship M1", observation)

    def test_plan_research_cannot_escape_the_repository(self) -> None:
        source = Path(self._tmp.name) / "linked-source"
        source.mkdir()
        (source / "README.md").write_text("hello\n", encoding="utf-8")
        subprocess.run(["git", "init", "-q"], cwd=source, check=True)
        subprocess.run(["git", "add", "-A"], cwd=source, check=True)
        subprocess.run(
            [
                "git",
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.com",
                "commit",
                "-q",
                "-m",
                "initial",
            ],
            cwd=source,
            check=True,
        )
        _add_origin(source)
        adopted = adopt_repository(
            self.settings, self.ledger, str(source), name="linked"
        )
        project = self.ledger.get_project(adopted.project_id)
        assert project is not None
        pin_peak_always(project["workspace"])
        client = self._client(
            PLAN,
            prefix=[
                json.dumps(
                    {
                        "action": "read_file",
                        "path": "../../etc/passwd",
                    }
                )
            ],
        )
        plan_project(
            self.settings,
            self.ledger,
            project,
            "Ship M1",
            client=client,
            log=lambda _m: None,
        )
        observation = client.requests[1][-1].content
        self.assertIn("escapes the repository", observation)
        self.assertNotIn("root:", observation)


if __name__ == "__main__":
    unittest.main()


class PlanCoverageTest(unittest.TestCase):
    def test_the_plan_and_coverage_share_the_release(self) -> None:
        planner_test = PlannerTest('test_plan_creates_ordered_tasks')
        planner_test.setUp()
        try:
            result = planner_test._plan()
            self.assertTrue(result.release_id)
            release = load_release(planner_test.layout, result.release_id)
            assert release is not None
            self.assertEqual(release["plan_id"], result.plan_id)
            self.assertEqual(
                release["tasks"],
                [str(item.get("task_id") or item["id"]) for item in result.tasks],
            )
            coverage = planner_test.layout.artifact(
                f"docs/program/releases/{result.release_id}/coverage.md"
            )
            self.assertTrue(coverage.exists())
        finally:
            planner_test.doCleanups()


class ReviewMarkupTest(unittest.TestCase):
    def test_the_review_recovers_from_tool_call_markup(self) -> None:
        markup = (
            '<｜｜DSML｜｜ calls>'
            '<｜｜DSML｜｜ invoke name="context_page">'
            '</｜｜DSML｜｜ invoke></｜｜DSML｜｜ calls>'
        )
        planner_test = PlannerTest('test_plan_creates_ordered_tasks')
        planner_test.setUp()
        try:
            spec = _spec_for(PLAN["tasks"][0])
            client = ScriptedModelClient(
                [
                    markup,
                    json.dumps(
                        {
                            "sufficient": True,
                            "findings": [],
                            "coverage": [],
                        }
                    ),
                ]
            )
            review = specs.review_release(
                planner_test.layout,
                "Bring the project to M1",
                "Plan notes",
                [spec],
                client,
                log=lambda _m: None,
            )
            self.assertTrue(review.sufficient)
            self.assertGreaterEqual(len(client.requests), 2)
        finally:
            planner_test.doCleanups()
