from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from forgel import product
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.projects import create_project

REPO_ROOT = Path(__file__).resolve().parents[1]


class ProductTest(unittest.TestCase):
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
            self.settings, self.ledger, "product", "A product."
        )
        self.project = self.ledger.get_project(project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])

    def test_project_creation_seeds_the_product(self) -> None:
        stored = product.load(self.layout)
        self.assertEqual(stored["goal"], "A product.")
        self.assertEqual(
            [item["id"] for item in stored["repositories"]],
            ["api", "web", "infra", "e2e"],
        )
        self.assertTrue(
            self.layout.artifact(product.PRODUCT_FILE).is_file()
        )

    def _save(self, decisions: list[dict]) -> None:
        product.save(
            self.layout,
            {
                "goal": "A product with one goal.",
                "stacks": [{"name": "Python", "parts": ["engine"]}],
                "repositories": [
                    {
                        "id": "main",
                        "role": "application",
                        "function": "the product",
                    }
                ],
                "decisions": decisions,
                "roadmap": {"milestones": []},
            },
        )

    def test_the_product_is_one_description_with_binding_decisions(
        self,
    ) -> None:
        self._save(
            [
                {
                    "id": "D-001",
                    "decision": "The product stays local.",
                    "source": "owner",
                }
            ]
        )
        text = product.context(self.layout)
        self.assertIn("A product with one goal.", text)
        self.assertIn("Python", text)
        self.assertIn("the product", text)
        self.assertIn("D-001: The product stays local.", text)
        self.assertTrue(
            self.layout.artifact(product.PRODUCT_DOC).is_file()
        )
        self.assertIn(
            "| D-001 | The product stays local. | owner |",
            self.layout.artifact(product.DECISIONS_FILE).read_text(
                encoding="utf-8"
            ),
        )

    def test_a_large_product_block_is_delivered_whole(self) -> None:
        decisions = [
            {
                "id": f"D-{number:03d}",
                "decision": "d" * 1_000 + f" END-{number}",
                "source": "owner",
            }
            for number in range(1, 31)
        ]
        self._save(decisions)
        text = product.context(self.layout)
        self.assertGreater(len(text), 24_000)
        self.assertEqual(text, product.context(self.layout))
        self.assertIn("END-30", text)

    def _response(self, decisions: list[dict]) -> str:
        return json.dumps(
            {
                "goal": "A product with one goal.",
                "stacks": [{"name": "Python", "parts": ["engine"]}],
                "repositories": [
                    {
                        "id": "main",
                        "role": "application",
                        "function": "the product",
                    }
                ],
                "decisions": decisions,
                "roadmap": {"milestones": []},
                "question": None,
                "reason": "recorded",
            }
        )

    def test_the_product_agent_appends_a_new_decision(self) -> None:
        self._save(
            [
                {
                    "id": "D-001",
                    "decision": "The product stays local.",
                    "source": "owner",
                }
            ]
        )
        client = ScriptedModelClient(
            [
                self._response(
                    [
                        {
                            "id": "D-001",
                            "decision": "The product stays local.",
                            "source": "owner",
                        },
                        {
                            "id": "D-002",
                            "decision": "The client is a thin UI.",
                            "source": "owner",
                        },
                    ]
                )
            ]
        )
        updated = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Add a thin client.",
            client,
            log=lambda _m: None,
        )
        self.assertEqual(len(updated["decisions"]), 2)
        stored = product.load(self.layout)
        self.assertEqual(
            [item["id"] for item in stored["decisions"]],
            ["D-001", "D-002"],
        )
        self.assertTrue(stored["request_digest"])

    def test_the_product_agent_cannot_rewrite_history(self) -> None:
        self._save(
            [
                {
                    "id": "D-001",
                    "decision": "The product stays local.",
                    "source": "owner",
                }
            ]
        )
        client = ScriptedModelClient(
            [
                self._response(
                    [
                        {
                            "id": "D-001",
                            "decision": "The product moves to a browser.",
                            "source": "owner",
                        }
                    ]
                ),
                self._response(
                    [
                        {
                            "id": "D-001",
                            "decision": "The product stays local.",
                            "source": "owner",
                        },
                        {
                            "id": "D-002",
                            "decision": "The client is a thin UI.",
                            "source": "owner",
                        },
                    ]
                ),
            ]
        )
        product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Add a client.",
            client,
            log=lambda _m: None,
        )
        self.assertEqual(len(client.requests), 2)
        stored = product.load(self.layout)
        self.assertEqual(stored["decisions"][0]["decision"], "The product stays local.")

    def test_a_replacement_keeps_history_and_binds_only_the_new_decision(
        self,
    ) -> None:
        self._save(
            [
                {
                    "id": "D-001",
                    "decision": "The product stays local.",
                    "source": "owner",
                }
            ]
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "goal": "A product with one goal.",
                        "stacks": [],
                        "repositories": [],
                        "decisions": [
                            {
                                "id": "D-001",
                                "decision": "The product stays local.",
                                "source": "owner",
                            },
                            {
                                "id": "D-002",
                                "decision": "The product may run hosted.",
                                "source": "owner replaced D-001",
                                "supersedes": "D-001",
                            },
                        ],
                        "roadmap": {"milestones": []},
                        "question": None,
                        "reason": "replacement recorded",
                    }
                )
            ]
        )
        updated = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Replace the local-only decision: it may run hosted.",
            client,
            log=lambda _m: None,
        )
        self.assertEqual(len(updated["decisions"]), 2)
        text = product.context(self.layout)
        self.assertIn("D-002: The product may run hosted.", text)
        self.assertNotIn("D-001: The product stays local.", text)
        decisions = self.layout.artifact(
            product.DECISIONS_FILE
        ).read_text(encoding="utf-8")
        self.assertIn("superseded by D-002", decisions)

    def test_an_explicit_owner_change_may_correct_a_decision(self) -> None:
        self._save(
            [
                {
                    "id": "D-001",
                    "decision": "The product stays local.",
                    "source": "owner",
                }
            ]
        )
        client = ScriptedModelClient(
            [
                self._response(
                    [
                        {
                            "id": "D-001",
                            "decision": "The product may run hosted.",
                            "source": "owner changed the earlier decision",
                        }
                    ]
                )
            ]
        )
        updated = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Change the decision: it may run hosted.",
            client,
            log=lambda _m: None,
            allow_correction=True,
        )
        self.assertEqual(
            updated["decisions"][0]["decision"],
            "The product may run hosted.",
        )

    def test_a_contradiction_returns_a_question_and_keeps_the_list(
        self,
    ) -> None:
        self._save(
            [
                {
                    "id": "D-001",
                    "decision": "The product stays local.",
                    "source": "owner",
                }
            ]
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "goal": "A product with one goal.",
                        "stacks": [],
                        "repositories": [],
                        "decisions": [
                            {
                                "id": "D-001",
                                "decision": "The product stays local.",
                                "source": "owner",
                            }
                        ],
                        "roadmap": {"milestones": []},
                        "question": {
                            "question": "Local or hosted?",
                            "options": ["local", "hosted"],
                        },
                        "reason": "contradicts D-001",
                    }
                )
            ]
        )
        result = product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Make it hosted.",
            client,
            log=lambda _m: None,
        )
        self.assertEqual(result["question"], "Local or hosted?")
        self.assertEqual(result["options"], ["local", "hosted"])
        stored = product.load(self.layout)
        self.assertEqual(len(stored["decisions"]), 1)
        self.assertEqual(
            stored["decisions"][0]["decision"], "The product stays local."
        )


if __name__ == "__main__":
    unittest.main()
