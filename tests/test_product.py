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

    def _size_response(
        self, kind: str, releases: list[dict[str, str]]
    ) -> str:
        return json.dumps(
            {
                "sizing": {"kind": kind, "releases": releases},
                "reason": "volume estimate",
            }
        )

    def _size(self, request: str, client, **kwargs) -> dict:
        return product.size(
            self.settings,
            self.ledger,
            self.project,
            request,
            client,
            log=lambda _m: None,
            **kwargs,
        )

    def test_a_compact_request_is_sized_as_one_release(self) -> None:
        client = ScriptedModelClient(
            [
                self._size_response(
                    "one_release",
                    [
                        {
                            "title": "Add the thin client",
                            "functionality": "one compact command surface",
                        }
                    ],
                )
            ]
        )
        sized = self._size("Add the thin client.", client)
        self.assertEqual(sized["kind"], "one_release")
        self.assertEqual(
            [item["title"] for item in sized["releases"]],
            ["Add the thin client"],
        )
        statement = product.sizing_statement(sized)
        self.assertIn("one release", statement)
        self.assertNotIn("later", statement)
        stored = product.load(self.layout)
        self.assertEqual(stored["sizing"]["kind"], "one_release")
        self.assertEqual(
            stored["sizing"]["request_digest"],
            product.request_digest("Add the thin client."),
        )
        doc = self.layout.artifact(product.PRODUCT_DOC).read_text(
            encoding="utf-8"
        )
        self.assertIn("## Release sizing", doc)
        self.assertIn("this request is one release", doc)
        self.assertIn(
            "Release sizing (binding until the owner asks for another):",
            product.context(self.layout),
        )

    def test_a_request_that_needs_several_iterations_names_its_later_releases(
        self,
    ) -> None:
        client = ScriptedModelClient(
            [
                self._size_response(
                    "several_releases",
                    [
                        {
                            "title": "The billing core",
                            "functionality": "accounts and invoices",
                        },
                        {
                            "title": "Billing reports",
                            "functionality": "statements and exports",
                        },
                        {
                            "title": "Billing settings",
                            "functionality": "owner-editable billing rules",
                        },
                    ],
                )
            ]
        )
        sized = self._size("Build a full billing system.", client)
        statement = product.sizing_statement(sized)
        self.assertIn("several releases", statement)
        self.assertIn(
            "Release 1 (planned now): The billing core — accounts and "
            "invoices",
            statement,
        )
        self.assertIn(
            "Release 2 (later): Billing reports — statements and exports",
            statement,
        )
        self.assertIn(
            "Release 3 (later): Billing settings — owner-editable billing "
            "rules",
            statement,
        )
        self.assertIn("Only the first release is planned now.", statement)

    def test_several_unrelated_compact_features_stay_one_release(self) -> None:
        client = ScriptedModelClient(
            [
                self._size_response(
                    "one_release",
                    [
                        {
                            "title": "The owner tools",
                            "functionality": "exports, filters and a "
                            "settings page",
                        }
                    ],
                )
            ]
        )
        sized = self._size(
            "Add exports, filters and a settings page.", client
        )
        self.assertEqual(sized["kind"], "one_release")
        self.assertEqual(len(sized["releases"]), 1)
        self.assertNotIn(
            "later", product.sizing_statement(sized)
        )

    def test_the_sizer_reads_the_project_before_deciding(self) -> None:
        repo = self.layout.repo_path("api")
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "README.md").write_text(
            "PROJECT-FACT: the decoder already exists.\n", encoding="utf-8"
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "read_file",
                        "path": "README.md",
                        "repo_id": "api",
                    }
                ),
                self._size_response(
                    "one_release",
                    [{"title": "Extend the decoder", "functionality": "one"}],
                ),
            ]
        )
        sized = self._size("Extend the decoder.", client)
        self.assertEqual(sized["kind"], "one_release")
        self.assertEqual(len(client.requests), 2)
        observations = client.requests[1][-1].content
        self.assertIn("PROJECT-FACT", observations)

    def test_the_sizer_reads_the_public_web_before_deciding(self) -> None:
        class Provider:
            name = "fake-web"

            def search(self, query, limit=8):
                return [
                    {
                        "title": "Reference",
                        "url": "https://reference.test/spec",
                        "snippet": "WEB-FACT: three formats are standard.",
                    }
                ]

            def fetch(self, url):
                return "WEB-FACT: three formats are standard."

        client = ScriptedModelClient(
            [
                json.dumps(
                    {"action": "web_search", "query": "formats"}
                ),
                self._size_response(
                    "one_release",
                    [{"title": "Support the formats"}],
                ),
            ]
        )
        self._size("Support the formats.", client, research=Provider())
        self.assertEqual(len(client.requests), 2)
        observations = client.requests[1][-1].content
        self.assertIn("WEB-FACT", observations)
        self.assertIn("https://reference.test/spec", observations)

    def test_a_sized_request_keeps_its_sizing_until_asked_again(self) -> None:
        client = ScriptedModelClient(
            [
                self._size_response(
                    "one_release",
                    [{"title": "One compact change"}],
                ),
                self._size_response(
                    "several_releases",
                    [
                        {"title": "First", "functionality": "first"},
                        {"title": "Second", "functionality": "second"},
                    ],
                ),
            ]
        )
        first = self._size("One compact change.", client)
        again = self._size("One compact change.", client)
        self.assertEqual(first, again)
        self.assertEqual(len(client.requests), 1)
        self.assertEqual(
            product.current_sizing(self.layout, "One compact change."),
            first,
        )
        self.assertEqual(
            product.current_sizing(self.layout, "Another request."), {}
        )
        resized = self._size("One compact change.", client, force=True)
        self.assertEqual(resized["kind"], "several_releases")
        self.assertEqual(len(client.requests), 2)

    SPLIT = [
        {
            "title": "The billing core",
            "functionality": "accounts and invoices",
        },
        {
            "title": "Billing reports",
            "functionality": "statements and exports",
        },
        {
            "title": "Billing settings",
            "functionality": "owner-editable billing rules",
        },
    ]

    def _roadmap(self) -> list[dict]:
        return product.load(self.layout)["roadmap"]["milestones"]

    def _split_request(self) -> str:
        return "Build a full billing system."

    def _record_split(self) -> None:
        client = ScriptedModelClient(
            [self._size_response("several_releases", self.SPLIT)]
        )
        self._size(self._split_request(), client)

    def test_a_split_request_records_its_later_releases_on_the_roadmap(
        self,
    ) -> None:
        self._record_split()
        roadmap = self._roadmap()
        self.assertEqual(
            [item["title"] for item in roadmap],
            ["Billing reports", "Billing settings"],
        )
        self.assertEqual(
            [item["functionality"] for item in roadmap],
            ["statements and exports", "owner-editable billing rules"],
        )
        self.assertEqual(
            {item["status"] for item in roadmap}, {product.RECORDED_RELEASE}
        )
        self.assertEqual(
            {item["request_digest"] for item in roadmap},
            {product.request_digest(self._split_request())},
        )

    def test_a_one_release_request_records_no_later_release(self) -> None:
        client = ScriptedModelClient(
            [
                self._size_response(
                    "one_release",
                    [
                        {
                            "title": "Add the thin client",
                            "functionality": "one compact command surface",
                        }
                    ],
                )
            ]
        )
        self._size("Add the thin client.", client)
        self.assertEqual(self._roadmap(), [])

    def test_every_part_of_a_split_request_belongs_to_one_release(
        self,
    ) -> None:
        self._record_split()
        roadmap = [item["title"] for item in self._roadmap()]
        self.assertEqual(len(roadmap), len(set(roadmap)))
        planned = self.SPLIT[0]["title"]
        self.assertNotIn(planned, roadmap)
        self.assertEqual(
            set(roadmap) | {planned},
            {item["title"] for item in self.SPLIT},
        )

    def test_the_product_description_shows_the_recorded_releases(
        self,
    ) -> None:
        self._record_split()
        doc = self.layout.artifact(product.PRODUCT_DOC).read_text(
            encoding="utf-8"
        )
        self.assertIn("## Roadmap", doc)
        reports = doc.index("**Billing reports**: statements and exports")
        settings = doc.index(
            "**Billing settings**: owner-editable billing rules"
        )
        self.assertLess(reports, settings)
        text = product.context(self.layout)
        self.assertIn(
            "- Billing reports: statements and exports "
            f"[{product.RECORDED_RELEASE}]",
            text,
        )
        self.assertLess(
            text.index("Billing reports"), text.index("Billing settings")
        )

    def test_sizing_the_same_request_again_keeps_one_record(self) -> None:
        client = ScriptedModelClient(
            [
                self._size_response("several_releases", self.SPLIT),
                self._size_response("several_releases", self.SPLIT),
            ]
        )
        self._size(self._split_request(), client)
        recorded = self._roadmap()
        self._size(self._split_request(), client)
        self.assertEqual(self._roadmap(), recorded)
        self.assertEqual(len(client.requests), 1)
        self._size(self._split_request(), client, force=True)
        self.assertEqual(len(client.requests), 2)
        self.assertEqual(self._roadmap(), recorded)

    def test_the_recorded_releases_survive_reopening_the_project(self) -> None:
        self._record_split()
        recorded = self._roadmap()
        reopened = ProjectLayout.detect(self.project["workspace"])
        self.assertEqual(
            product.load(reopened)["roadmap"]["milestones"], recorded
        )

    def test_a_recorded_split_sizing_reaches_the_roadmap(self) -> None:
        stored = product.load(self.layout)
        stored["sizing"] = {
            "kind": "several_releases",
            "request_digest": product.request_digest(self._split_request()),
            "releases": self.SPLIT,
        }
        product.save(self.layout, stored)
        self.assertEqual(self._roadmap(), [])
        client = ScriptedModelClient([])
        sized = self._size(self._split_request(), client)
        self.assertEqual(sized["kind"], "several_releases")
        self.assertEqual(len(client.requests), 0)
        self.assertEqual(
            [item["title"] for item in self._roadmap()],
            ["Billing reports", "Billing settings"],
        )

    def test_each_split_request_keeps_its_own_recorded_releases(self) -> None:
        client = ScriptedModelClient(
            [
                self._size_response("several_releases", self.SPLIT),
                self._size_response(
                    "several_releases",
                    [
                        {
                            "title": "The report core",
                            "functionality": "reports",
                        },
                        {
                            "title": "Report exports",
                            "functionality": "exports",
                        },
                    ],
                ),
            ]
        )
        self._size(self._split_request(), client)
        first = self._roadmap()
        self._size("Build reporting.", client)
        roadmap = self._roadmap()
        self.assertEqual(roadmap[: len(first)], first)
        self.assertEqual(
            [item["title"] for item in roadmap[len(first) :]],
            ["Report exports"],
        )

    def test_resizing_a_split_request_as_one_release_clears_it(self) -> None:
        client = ScriptedModelClient(
            [
                self._size_response("several_releases", self.SPLIT),
                self._size_response(
                    "one_release",
                    [
                        {
                            "title": "The billing core",
                            "functionality": "accounts and invoices",
                        }
                    ],
                ),
            ]
        )
        self._size(self._split_request(), client)
        self.assertTrue(self._roadmap())
        self._size(self._split_request(), client, force=True)
        self.assertEqual(self._roadmap(), [])

    def test_a_split_request_has_a_bounded_scope_per_release(self) -> None:
        self._record_split()
        scope = product.release_scope(
            self.layout, self._split_request()
        )
        self.assertEqual(scope["release"]["title"], "The billing core")
        self.assertEqual(
            scope["release"]["functionality"], "accounts and invoices"
        )
        self.assertEqual(scope["release"]["position"], 1)
        self.assertEqual(scope["release"]["count"], 3)
        self.assertEqual(
            [item["title"] for item in scope["later"]],
            ["Billing reports", "Billing settings"],
        )
        self.assertEqual(
            [item["functionality"] for item in scope["later"]],
            ["statements and exports", "owner-editable billing rules"],
        )
        statement = product.scope_statement(scope)
        self.assertIn(
            "Release 1 of 3: The billing core — accounts and invoices",
            statement,
        )
        self.assertLess(
            statement.index("Billing reports"),
            statement.index("Billing settings"),
        )

    def test_a_later_release_has_its_own_bounded_scope(self) -> None:
        self._record_split()
        scope = product.release_scope(
            self.layout, self._split_request(), "Billing settings"
        )
        self.assertEqual(scope["release"]["title"], "Billing settings")
        self.assertEqual(scope["release"]["position"], 3)
        self.assertEqual(
            [item["title"] for item in scope["later"]],
            ["Billing reports"],
        )

    def test_a_one_release_request_has_no_bounded_scope(self) -> None:
        self.assertFalse(
            product.release_scope(self.layout, self._split_request())
        )
        client = ScriptedModelClient(
            [
                self._size_response(
                    "one_release",
                    [
                        {
                            "title": "Add the thin client",
                            "functionality": "one command surface",
                        }
                    ],
                )
            ]
        )
        request = "Add the thin client."
        self._size(request, client)
        self.assertEqual(product.release_scope(self.layout, request), {})
        self.assertEqual(product.scope_statement({}), "")

    def test_a_sizing_of_another_request_has_no_bounded_scope(self) -> None:
        self._record_split()
        self.assertEqual(
            product.release_scope(self.layout, "Build reporting."), {}
        )
        self.assertEqual(
            product.release_scope(self.layout),
            product.release_scope(self.layout, self._split_request()),
        )

    def test_the_bounded_scope_reads_the_current_roadmap(self) -> None:
        self._record_split()
        stored = product.load(self.layout)
        digest = product.request_digest(self._split_request())
        stored["roadmap"] = {
            "milestones": [
                {
                    "title": "Billing exports",
                    "status": product.RECORDED_RELEASE,
                    "release": "",
                    "functionality": "exports of statements",
                    "request_digest": digest,
                }
            ]
        }
        product.save(self.layout, stored)
        scope = product.release_scope(
            self.layout, self._split_request()
        )
        self.assertEqual(
            [item["title"] for item in scope["later"]], ["Billing exports"]
        )
        self.assertEqual(
            [item["functionality"] for item in scope["later"]],
            ["exports of statements"],
        )
        self.assertNotIn("Billing reports", product.scope_statement(scope))

    def test_the_product_agent_cannot_change_a_recorded_release(self) -> None:
        self._record_split()
        recorded = self._roadmap()

        def proposal(milestones: list[dict]) -> str:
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

        renamed = [
            dict(item, title="Billing exports") for item in recorded
        ]
        client = ScriptedModelClient(
            [proposal([]), proposal(renamed), proposal(recorded)]
        )
        product.refresh(
            self.settings,
            self.ledger,
            self.project,
            "Ask about the billing work.",
            client,
            log=lambda _m: None,
        )
        self.assertEqual(len(client.requests), 3)
        self.assertIn(
            product.RECORDED_RELEASE, client.requests[1][-1].content
        )
        self.assertEqual(self._roadmap(), recorded)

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
