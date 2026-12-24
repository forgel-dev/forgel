from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from typing import Any

from forgel import product, questions
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import (
    ModelMessage,
    ModelReply,
    ScriptedModelClient,
    ToolCall,
)
from forgel.native_tools import NATIVE_TOOL_INSTRUCTION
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


class _ToolClient:
    """A model service that reports native tool-calling support."""

    supports_tools = True

    def __init__(
        self,
        replies: list[ModelReply] | tuple[ModelReply, ...] = (),
        text_replies: list[str] | tuple[str, ...] = (),
    ) -> None:
        self.replies = list(replies)
        self.text_replies = list(text_replies)
        self.requests: list[
            tuple[list[ModelMessage], list[dict[str, Any]]]
        ] = []
        self.text_requests: list[list[ModelMessage]] = []

    def complete(
        self, messages: list[ModelMessage], model: str | None = None
    ) -> str:
        self.text_requests.append(list(messages))
        if not self.text_replies:
            raise AssertionError(
                "the native client must not take the text path"
            )
        return self.text_replies.pop(0)

    def complete_with_tools(
        self,
        messages: list[ModelMessage],
        tools: list[dict[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        self.requests.append((list(messages), list(tools)))
        if not self.replies:
            raise AssertionError("no native reply left")
        return self.replies.pop(0)


class _PlainClient:
    """A model service that reports no tool-calling support."""

    supports_tools = False

    def __init__(self, replies: list[str] | tuple[str, ...] = ()) -> None:
        self.replies = list(replies)
        self.requests: list[list[ModelMessage]] = []
        self.tool_attempts = 0

    def complete(
        self, messages: list[ModelMessage], model: str | None = None
    ) -> str:
        self.requests.append(list(messages))
        if not self.replies:
            raise AssertionError("no reply left")
        return self.replies.pop(0)

    def complete_with_tools(
        self,
        messages: list[ModelMessage],
        tools: list[dict[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        self.tool_attempts += 1
        raise AssertionError("the free-text path must not attempt a tool call")


def _tool_reply(*calls: tuple[str, str, dict[str, Any]]) -> ModelReply:
    return ModelReply(
        "",
        tool_calls=tuple(
            ToolCall(call_id, name, json.dumps(arguments))
            for call_id, name, arguments in calls
        ),
    )


class ProductNativeToolTest(unittest.TestCase):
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
        self.project = self._project("Native tools", "A product with one goal.")
        self.layout = ProjectLayout.detect(self.project["workspace"])

    def _project(self, name: str, goal: str) -> dict[str, Any]:
        project_id = create_project(
            self.settings, self.ledger, name, goal
        )
        record = self.ledger.get_project(project_id)
        assert record is not None
        layout = ProjectLayout.detect(record["workspace"])
        product.save(
            layout,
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
                "decisions": [
                    {
                        "id": "D-001",
                        "decision": "The product stays local.",
                        "source": "owner",
                    }
                ],
                "roadmap": {"milestones": []},
            },
        )
        return record

    def _layout(self, project: dict[str, Any]) -> ProjectLayout:
        return ProjectLayout.detect(project["workspace"])

    def _data(self, decisions: list[dict[str, Any]] | None = None) -> dict:
        return {
            "goal": "A product with one goal.",
            "stacks": [{"name": "Python", "parts": ["engine"]}],
            "repositories": [
                {
                    "id": "main",
                    "role": "application",
                    "function": "the product",
                }
            ],
            "decisions": decisions
            if decisions is not None
            else [
                {
                    "id": "D-001",
                    "decision": "The product stays local.",
                    "source": "owner",
                }
            ],
            "roadmap": {"milestones": []},
        }

    def _refresh(
        self,
        client,
        project=None,
        goal="Record the owner decision.",
        **kwargs,
    ):
        return product.refresh(
            self.settings,
            self.ledger,
            project or self.project,
            goal,
            client,
            log=lambda _m: None,
            **kwargs,
        )

    def _size(
        self,
        client,
        project=None,
        request="Build the billing system.",
        **kwargs,
    ):
        return product.size(
            self.settings,
            self.ledger,
            project or self.project,
            request,
            client,
            log=lambda _m: None,
            **kwargs,
        )

    def test_the_offered_actions_are_the_product_stage_actions(self) -> None:
        declaration = product.product_declaration()
        names = list(declaration.names)
        self.assertEqual(
            names,
            [
                "list_files",
                "read_file",
                "search_files",
                "web_search",
                "web_fetch",
                product.UPDATE_PRODUCT,
                product.SIZE_REQUEST,
                "context_page",
                questions.QUESTION_CAPABILITY,
            ],
        )
        self.assertEqual(
            set(names),
            set(product.RESEARCH_ACTIONS)
            | {
                product.UPDATE_PRODUCT,
                product.SIZE_REQUEST,
                "context_page",
                questions.QUESTION_CAPABILITY,
            },
        )
        for foreign in ("runtime", "roadmap", "write_file"):
            self.assertNotIn(foreign, names)

        client = _ToolClient(
            [_tool_reply(("c1", product.UPDATE_PRODUCT, self._data()))]
        )
        self._refresh(client)
        offered = client.requests[0][1]
        self.assertEqual(
            [tool["function"]["name"] for tool in offered], names
        )
        self.assertEqual(offered, declaration.tool_specs())
        messages = client.requests[0][0]
        prompt = messages[1].content
        self.assertIn("declared natively", prompt)
        self.assertIn("calling the declared actions", prompt)
        self.assertIn("state your final answer as plain text", prompt)
        self.assertNotIn("Return exactly one JSON object", prompt)
        self.assertNotIn("Return the complete product JSON", prompt)
        self.assertIn(
            NATIVE_TOOL_INSTRUCTION,
            [
                message.content
                for message in messages
                if message.role == "user"
            ],
        )
        self.assertEqual(client.text_requests, [])

        size_client = _ToolClient(
            [
                _tool_reply(
                    (
                        "c2",
                        product.SIZE_REQUEST,
                        {
                            "kind": "one_release",
                            "releases": [
                                {"title": "One", "functionality": "one"}
                            ],
                        },
                    )
                )
            ]
        )
        self._size(size_client)
        self.assertEqual(
            [tool["function"]["name"] for tool in size_client.requests[0][1]],
            names,
        )
        size_prompt = size_client.requests[0][0][1].content
        self.assertIn("declared natively", size_prompt)
        self.assertIn("calling the declared actions", size_prompt)
        self.assertNotIn("Return JSON only", size_prompt)
        self.assertEqual(size_client.text_requests, [])

    def test_an_unoffered_or_unusable_call_is_reported_with_the_offered_actions(
        self,
    ) -> None:
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "c1",
                            "roadmap",
                            json.dumps({"operation": "add", "title": "Later"}),
                        ),
                        ToolCall("c2", product.UPDATE_PRODUCT, "{not json"),
                        ToolCall(
                            "c3",
                            product.UPDATE_PRODUCT,
                            json.dumps({"goal": "Only a goal."}),
                        ),
                    ),
                ),
                _tool_reply(("c4", product.UPDATE_PRODUCT, self._data())),
            ]
        )
        saved = self._refresh(client)
        self.assertEqual(saved["goal"], "A product with one goal.")
        self.assertEqual(saved["roadmap"]["milestones"], [])
        self.assertEqual(
            [item["id"] for item in saved["decisions"]], ["D-001"]
        )
        results = {
            message.tool_call_id: message.content
            for message in client.requests[1][0]
            if message.role == "tool"
        }
        for call_id in ("c1", "c2", "c3"):
            self.assertIn("call failed", results[call_id])
            self.assertIn("available actions", results[call_id])
            for name in product.product_declaration().names:
                self.assertIn(name, results[call_id])
        self.assertIn("unknown action 'roadmap'", results["c1"])
        self.assertIn("not valid JSON", results["c2"])
        self.assertIn("decision D-001 disappeared", results["c3"])
        self.assertEqual(len(client.requests), 2)

    def test_a_native_product_update_records_the_same_state_as_free_text(
        self,
    ) -> None:
        other = self._project("Plain update", "A product with one goal.")
        decisions = [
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
        native_client = _ToolClient(
            [
                _tool_reply(
                    (
                        "c1",
                        product.UPDATE_PRODUCT,
                        self._data(decisions),
                    )
                )
            ]
        )
        native_saved = self._refresh(native_client)
        self.assertEqual(native_client.text_requests, [])
        plain_client = _PlainClient(
            [json.dumps(self._data(decisions))]
        )
        plain_saved = self._refresh(plain_client, project=other)
        self.assertEqual(plain_client.tool_attempts, 0)
        self.assertEqual(native_saved, plain_saved)
        self.assertEqual(
            product.load(self.layout),
            product.load(self._layout(other)),
        )
        stored = product.load(self.layout)
        self.assertEqual(
            [item["id"] for item in stored["decisions"]],
            ["D-001", "D-002"],
        )
        self.assertEqual(
            stored["decisions"][0]["decision"],
            "The product stays local.",
        )
        self.assertEqual(stored["goal"], "A product with one goal.")
        self.assertEqual(stored["stacks"][0]["name"], "Python")
        self.assertEqual(stored["repositories"][0]["function"], "the product")

    def test_a_native_update_cannot_rewrite_an_existing_decision(self) -> None:
        rewritten = self._data(
            [
                {
                    "id": "D-001",
                    "decision": "The product moves to a browser.",
                    "source": "owner",
                }
            ]
        )
        corrected = self._data(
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
        client = _ToolClient(
            [
                _tool_reply(("c1", product.UPDATE_PRODUCT, rewritten)),
                _tool_reply(("c2", product.UPDATE_PRODUCT, corrected)),
            ]
        )
        saved = self._refresh(client)
        self.assertEqual(len(saved["decisions"]), 2)
        self.assertEqual(
            saved["decisions"][0]["decision"], "The product stays local."
        )
        self.assertEqual(len(client.requests), 2)
        failure = next(
            message
            for message in client.requests[1][0]
            if message.role == "tool"
        )
        self.assertIn("D-001 was rewritten", failure.content)
        self.assertIn("available actions", failure.content)

    def test_a_native_explicit_replacement_is_recorded_without_a_question(
        self,
    ) -> None:
        data = self._data(
            [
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
            ]
        )
        client = _ToolClient(
            [_tool_reply(("c1", product.UPDATE_PRODUCT, data))]
        )
        saved = self._refresh(
            client,
            goal="Replace the local-only decision: it may run hosted.",
        )
        self.assertNotIn("question", saved)
        self.assertEqual(len(saved["decisions"]), 2)
        self.assertEqual(
            questions.pending(self.layout, questions.PRODUCT), []
        )
        text = product.context(self.layout)
        self.assertIn("D-002: The product may run hosted.", text)
        self.assertNotIn("D-001: The product stays local.", text)

    def test_a_native_contradiction_records_one_question_with_options(
        self,
    ) -> None:
        client = _ToolClient(
            [
                _tool_reply(
                    (
                        "c1",
                        questions.QUESTION_CAPABILITY,
                        {
                            "question": "Local or hosted?",
                            "options": [
                                {
                                    "label": "local",
                                    "description": "Runs locally",
                                },
                                {
                                    "label": "hosted",
                                    "description": "Runs on a server",
                                },
                            ],
                            "multi_select": False,
                        },
                    )
                )
            ]
        )
        asked = self._refresh(client)
        self.assertEqual(asked["question"], "Local or hosted?")
        self.assertEqual(asked["options"], ["local", "hosted"])
        pending = questions.pending(self.layout, questions.PRODUCT)
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0].prompt, "Local or hosted?")
        self.assertEqual(
            [item.label for item in pending[0].options],
            ["local", "hosted"],
        )
        self.assertEqual(
            len(product.load(self.layout)["decisions"]), 1
        )
        self.assertEqual(len(client.requests), 1)

    def test_a_native_sizing_as_one_release_matches_the_free_text_path(
        self,
    ) -> None:
        other = self._project("Plain sizing", "A product with one goal.")
        one = {
            "kind": "one_release",
            "releases": [
                {
                    "title": "Add the thin client",
                    "functionality": "one command surface",
                }
            ],
        }
        native_client = _ToolClient(
            [_tool_reply(("c1", product.SIZE_REQUEST, one))]
        )
        native_sized = self._size(native_client)
        self.assertEqual(native_client.text_requests, [])
        plain_client = _PlainClient(
            [json.dumps({"sizing": one, "reason": "volume"})]
        )
        plain_sized = self._size(plain_client, project=other)
        self.assertEqual(plain_client.tool_attempts, 0)
        self.assertEqual(native_sized, plain_sized)
        self.assertEqual(native_sized["kind"], "one_release")
        self.assertEqual(len(native_sized["releases"]), 1)
        self.assertEqual(
            product.load(self.layout)["roadmap"]["milestones"], []
        )
        self.assertEqual(
            product.load(self.layout),
            product.load(self._layout(other)),
        )

    def test_a_native_sizing_as_several_releases_records_the_roadmap(
        self,
    ) -> None:
        other = self._project("Plain split", "A product with one goal.")
        split = {
            "kind": "several_releases",
            "releases": [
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
        }
        native_client = _ToolClient(
            [_tool_reply(("c1", product.SIZE_REQUEST, split))]
        )
        native_sized = self._size(native_client)
        plain_client = _PlainClient(
            [json.dumps({"sizing": split, "reason": "volume"})]
        )
        plain_sized = self._size(plain_client, project=other)
        self.assertEqual(native_sized, plain_sized)
        self.assertEqual(native_sized["kind"], "several_releases")
        roadmap = product.load(self.layout)["roadmap"]["milestones"]
        self.assertEqual(
            [item["title"] for item in roadmap],
            ["Billing reports", "Billing settings"],
        )
        self.assertEqual(
            [item["functionality"] for item in roadmap],
            ["statements and exports", "owner-editable billing rules"],
        )
        self.assertEqual(
            {item["status"] for item in roadmap},
            {product.RECORDED_RELEASE},
        )
        self.assertEqual(
            roadmap,
            product.load(self._layout(other))["roadmap"]["milestones"],
        )
        self.assertIn(
            "Only the first release is planned now.",
            product.sizing_statement(native_sized),
        )

    def test_every_research_action_is_carried_out_natively_in_order(
        self,
    ) -> None:
        repo = self.layout.repo_path("api")
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "README.md").write_text(
            "PROJECT-FACT: the decoder already exists.\n",
            encoding="utf-8",
        )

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

        client = _ToolClient(
            [
                _tool_reply(
                    ("c1", "list_files", {"path": ".", "repo_id": "api"}),
                    (
                        "c2",
                        "read_file",
                        {"path": "README.md", "repo_id": "api"},
                    ),
                    (
                        "c3",
                        "search_files",
                        {"pattern": "PROJECT-FACT", "repo_id": "api"},
                    ),
                    ("c4", "web_search", {"query": "formats"}),
                    (
                        "c5",
                        "web_fetch",
                        {"url": "https://reference.test/spec"},
                    ),
                ),
                _tool_reply(
                    (
                        "c6",
                        product.SIZE_REQUEST,
                        {
                            "kind": "one_release",
                            "releases": [
                                {
                                    "title": "Extend the decoder",
                                    "functionality": "one",
                                }
                            ],
                        },
                    )
                ),
            ]
        )
        sized = self._size(client, research=Provider())
        self.assertEqual(sized["kind"], "one_release")
        self.assertEqual(client.text_requests, [])
        self.assertEqual(len(client.requests), 2)
        tool_messages = [
            message
            for message in client.requests[1][0]
            if message.role == "tool"
        ]
        self.assertEqual(
            [message.tool_call_id for message in tool_messages],
            ["c1", "c2", "c3", "c4", "c5"],
        )
        self.assertIn("README.md", tool_messages[0].content)
        self.assertIn("PROJECT-FACT", tool_messages[1].content)
        self.assertIn("PROJECT-FACT", tool_messages[2].content)
        self.assertIn("WEB-FACT", tool_messages[3].content)
        self.assertIn("https://reference.test/spec", tool_messages[3].content)
        self.assertIn("WEB-FACT", tool_messages[4].content)

    def test_a_service_without_tool_support_uses_structured_action_objects(
        self,
    ) -> None:
        decisions = [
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
        update = {
            "action": product.UPDATE_PRODUCT,
            **self._data(decisions),
        }
        client = _PlainClient([json.dumps(update)])
        saved = self._refresh(client)
        self.assertEqual(client.tool_attempts, 0)
        self.assertEqual(len(client.requests), 1)
        self.assertEqual(
            [item["id"] for item in saved["decisions"]],
            ["D-001", "D-002"],
        )
        self.assertEqual(
            saved["decisions"][1]["decision"], "The client is a thin UI."
        )

        other = self._project("Plain action sizing", "A product with one goal.")
        split = {
            "kind": "several_releases",
            "releases": [
                {
                    "title": "The billing core",
                    "functionality": "accounts and invoices",
                },
                {
                    "title": "Billing reports",
                    "functionality": "statements and exports",
                },
            ],
        }
        size_client = _PlainClient(
            [json.dumps({"action": product.SIZE_REQUEST, **split})]
        )
        sized = self._size(size_client, project=other)
        self.assertEqual(size_client.tool_attempts, 0)
        self.assertEqual(sized["kind"], "several_releases")
        self.assertEqual(
            [
                item["title"]
                for item in product.load(self._layout(other))["roadmap"][
                    "milestones"
                ]
            ],
            ["Billing reports"],
        )

        third = self._project(
            "Plain action question", "A product with one goal."
        )
        question_client = _PlainClient(
            [
                json.dumps(
                    {
                        "action": questions.QUESTION_CAPABILITY,
                        "question": "Local or hosted?",
                        "options": [
                            {"label": "local", "description": "Runs locally"},
                            {
                                "label": "hosted",
                                "description": "Runs on a server",
                            },
                        ],
                        "multi_select": False,
                    }
                )
            ]
        )
        asked = self._refresh(question_client, project=third)
        self.assertEqual(question_client.tool_attempts, 0)
        self.assertEqual(asked["question"], "Local or hosted?")
        pending = questions.pending(
            self._layout(third), questions.PRODUCT
        )
        self.assertEqual(len(pending), 1)
        self.assertEqual(
            [item.label for item in pending[0].options],
            ["local", "hosted"],
        )

    def test_a_free_text_undeclared_action_object_names_the_offered_actions(
        self,
    ) -> None:
        client = _PlainClient(
            [
                json.dumps({"action": "deploy", "target": "production"}),
                json.dumps(self._data()),
            ]
        )
        saved = self._refresh(client)
        self.assertEqual(len(client.requests), 2)
        self.assertEqual(len(saved["decisions"]), 1)
        result = client.requests[1][-1].content
        self.assertIn("Result of deploy", result)
        self.assertIn("call failed", result)
        self.assertIn("unknown action 'deploy'", result)
        self.assertIn("available actions", result)
        for name in product.product_declaration().names:
            self.assertIn(name, result)

    def test_repeated_calls_continue_without_a_counter_until_the_model_decides(
        self,
    ) -> None:
        repo = self.layout.repo_path("api")
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "README.md").write_text(
            "PROJECT-FACT: the decoder already exists.\n",
            encoding="utf-8",
        )
        replies = [
            _tool_reply(
                (
                    f"c{index}",
                    "read_file",
                    {"path": "README.md", "repo_id": "api"},
                )
            )
            for index in range(25)
        ]
        replies.append(
            _tool_reply(
                (
                    "final",
                    product.SIZE_REQUEST,
                    {
                        "kind": "one_release",
                        "releases": [
                            {
                                "title": "Extend the decoder",
                                "functionality": "one",
                            }
                        ],
                    },
                )
            )
        )
        native_client = _ToolClient(replies)
        sized = self._size(native_client)
        self.assertEqual(sized["kind"], "one_release")
        self.assertEqual(len(native_client.requests), 26)
        tool_results = [
            message
            for message in native_client.requests[-1][0]
            if message.role == "tool"
        ]
        self.assertEqual(
            [message.tool_call_id for message in tool_results],
            [f"c{index}" for index in range(25)],
        )

        other = self._project("Plain repeat", "A product with one goal.")
        plain_replies = [
            json.dumps(
                {
                    "action": "read_file",
                    "path": "README.md",
                    "repo_id": "api",
                }
            )
            for _index in range(25)
        ]
        plain_replies.append(
            json.dumps(
                {
                    "sizing": {
                        "kind": "one_release",
                        "releases": [
                            {
                                "title": "Extend the decoder",
                                "functionality": "one",
                            }
                        ],
                    },
                    "reason": "volume",
                }
            )
        )
        plain_client = _PlainClient(plain_replies)
        layout = self._layout(other)
        repo = layout.repo_path("api")
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "README.md").write_text(
            "PROJECT-FACT: the decoder already exists.\n",
            encoding="utf-8",
        )
        plain_sized = self._size(plain_client, project=other)
        self.assertEqual(plain_client.tool_attempts, 0)
        self.assertEqual(plain_sized["kind"], "one_release")
        self.assertEqual(len(plain_client.requests), 26)


if __name__ == "__main__":
    unittest.main()
