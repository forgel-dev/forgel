from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
import unittest
from pathlib import Path
from typing import Any, Mapping, Sequence
from unittest import mock

from forgel import native_tools
from forgel import specs
from forgel.config import Settings
from forgel.context_window import (
    CONTEXT_ACTION,
    PAGE_CHARS,
    ContextWindow,
    read_page,
)
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import (
    ModelError,
    ModelMessage,
    ScriptedModelClient,
)
from forgel.model_fit import (
    RequestTooLarge,
    context_window_for,
    fit_messages,
    request_tokens,
    usable_tokens,
)
from forgel.program_manifest import set_entries
from forgel.projects import create_project

REPO_ROOT = Path(__file__).resolve().parents[1]
KEY = re.compile(r"condensed-[0-9a-f]{12}")


def _key_in(text: str) -> str:
    found = KEY.search(text)
    if found is None:
        raise AssertionError(f"no stored key named in: {text[:400]}")
    return found.group(0)


def _fits(messages: Sequence[Any], window: int, model: str = "") -> bool:
    return request_tokens(messages, model) <= usable_tokens(window)


class FittingRequestTest(unittest.TestCase):
    def test_a_request_inside_the_window_is_sent_unchanged(self) -> None:
        messages = [
            ModelMessage("system", "You are a role."),
            ModelMessage("user", "Do the small thing."),
        ]
        fitted = fit_messages(messages, window=4096)
        self.assertEqual([m.content for m in fitted], [
            m.content for m in messages
        ])
        self.assertIs(fitted[0], messages[0])

    def test_the_reply_keeps_room_inside_the_window(self) -> None:
        self.assertEqual(usable_tokens(1_000_000), 800_000)
        self.assertLess(usable_tokens(4096), 4096)
        self.assertGreater(usable_tokens(4096), 2_048)

    def test_the_window_is_the_model_family_window(self) -> None:
        self.assertEqual(context_window_for("deepseek-flash"), 1_000_000)
        with mock.patch.dict(os.environ, {"FORGEL_CONTEXT_WINDOW": "4096"}):
            self.assertEqual(context_window_for("deepseek-flash"), 4096)

    def test_an_oversized_material_is_condensed_with_its_tail(self) -> None:
        body = "DIFF-BEGIN\n" + ("a line of the diff\n" * 20_000) + "DIFF-END"
        messages = [
            ModelMessage("system", "ROLE-INSTRUCTIONS"),
            ModelMessage("user", "TASK: finish the work\n" + body),
        ]
        fitted = fit_messages(messages, window=4096)
        self.assertTrue(_fits(fitted, 4096))
        self.assertEqual(fitted[0].content, "ROLE-INSTRUCTIONS")
        self.assertTrue(fitted[1].content.startswith("TASK: finish the work"))
        self.assertNotIn(body, fitted[1].content)
        self.assertLess(len(fitted[1].content), len(messages[1].content) // 10)
        self.assertIn("DIFF-BEGIN", fitted[1].content)
        self.assertIn("DIFF-END", fitted[1].content)
        self.assertIn(f"{len(messages[1].content)} chars", fitted[1].content)
        key = _key_in(fitted[1].content)
        self.assertIn(CONTEXT_ACTION.replace("<item key>", key), fitted[1].content)
        stored = ContextWindow([])
        whole = messages[1].content
        self.assertEqual(stored.read(key, 1).split("\n", 1)[1], whole[:PAGE_CHARS])
        last = stored.read(key, len(whole) // PAGE_CHARS + 1)
        self.assertTrue(last.endswith("DIFF-END"))
        self.assertIn(whole[-50:], last)

    def test_tools_are_measured_with_the_messages(self) -> None:
        messages = [
            ModelMessage("system", "ROLE-INSTRUCTIONS"),
            ModelMessage("user", "Do the work."),
        ]
        tools = [
            {
                "type": "function",
                "function": {
                    "name": "huge",
                    "description": "x" * 200_000,
                    "parameters": {},
                },
            }
        ]
        with self.assertRaises(RequestTooLarge) as raised:
            fit_messages(messages, model="", tools=tools, window=4096)
        self.assertIn("tool definitions", str(raised.exception))
        self.assertGreater(raised.exception.tokens, 1_000)

    def test_a_request_that_cannot_be_fitted_names_the_part_and_size(self) -> None:
        messages = [
            ModelMessage("system", "SENTENCE OF INSTRUCTIONS. " * 500),
            ModelMessage("user", "Do the work."),
        ]
        with self.assertRaises(RequestTooLarge) as raised:
            fit_messages(messages, window=1000, usable=40)
        error = raised.exception
        self.assertIsInstance(error, ModelError)
        self.assertLessEqual(error.limit, 40)
        self.assertGreater(error.tokens, 40)
        self.assertIn("instructions", error.part)
        self.assertIn(f"{error.tokens} tokens", str(error))
        self.assertIn(f"{error.window}-token window", str(error))

    def test_the_client_reports_the_oversized_part_instead_of_sending(self) -> None:
        client = ScriptedModelClient(
            [json.dumps({"action": "done", "summary": "ok"})]
        )
        with mock.patch(
            "forgel.model._request_window", return_value=256
        ):
            with self.assertRaises(RequestTooLarge) as raised:
                client.complete(
                    [
                        ModelMessage("system", "Instructions"),
                        ModelMessage("user", "Do the work."),
                    ]
                )
        self.assertIn("tokens", str(raised.exception))
        self.assertEqual(client.requests, [])

    def test_the_role_continues_from_condensed_material(self) -> None:
        declaration = native_tools.ActionDeclaration(
            [
                native_tools.Action("inspect", "Read the thing"),
                native_tools.context_page_action(),
            ]
        )
        observation = (
            "OBSERVATION-BEGIN "
            + ("a reported detail\n" * 20_000)
            + "OBSERVATION-END"
        )
        whole = "Result of inspect:\n" + observation
        key = (
            "condensed-"
            + hashlib.sha1(whole.encode("utf-8", "replace")).hexdigest()[:12]
        )
        dispatched: list[str] = []

        def dispatch(name: str, arguments: Mapping[str, Any]) -> str:
            dispatched.append(name)
            if name == "inspect":
                return observation
            return read_page(
                ContextWindow([]),
                arguments.get("key"),
                arguments.get("page"),
                label="observation",
            )

        client = ScriptedModelClient(
            [
                json.dumps({"action": "inspect"}),
                json.dumps(
                    {"action": "context_page", "key": key, "page": 2}
                ),
                "the work is done",
            ]
        )
        with mock.patch.dict(
            os.environ,
            {"FORGEL_CONTEXT_WINDOW": "4096", "FORGEL_TOKENIZER": "heuristic"},
        ):
            answer = native_tools.run_role(
                client,
                [
                    ModelMessage("system", "ROLE-INSTRUCTIONS"),
                    ModelMessage("user", "TASK: inspect the thing"),
                ],
                declaration,
                dispatch,
            )
        self.assertEqual(answer, "the work is done")
        self.assertEqual(dispatched, ["inspect", "context_page"])
        self.assertEqual(len(client.requests), 3)
        for request in client.requests:
            self.assertTrue(_fits(request, 4096))
        second = client.requests[1]
        self.assertEqual(second[0].content, "ROLE-INSTRUCTIONS")
        self.assertTrue(second[1].content.startswith("TASK: inspect"))
        delivered = second[3].content
        self.assertIn("OBSERVATION-BEGIN", delivered)
        self.assertIn("OBSERVATION-END", delivered)
        self.assertEqual(_key_in(delivered), key)
        self.assertNotIn(observation, delivered)
        page_request = client.requests[2][-1].content
        self.assertIn(whole[PAGE_CHARS : 2 * PAGE_CHARS], page_request)
        self.assertEqual(dispatched.count("inspect"), 1)
        stored = ContextWindow([])
        self.assertEqual(
            stored.read(key, 2).split("\n", 1)[1],
            whole[PAGE_CHARS : 2 * PAGE_CHARS],
        )
        last_page = stored.read(
            key, (len(whole) + PAGE_CHARS - 1) // PAGE_CHARS
        )
        self.assertTrue(last_page.endswith("OBSERVATION-END"))

    def test_a_long_role_session_returns_its_result(self) -> None:
        rounds = 300
        declaration = native_tools.ActionDeclaration(
            [native_tools.Action("work", "Take one more step")]
        )

        def dispatch(name: str, arguments: Mapping[str, Any]) -> str:
            number = arguments.get("step", 0)
            return (
                f"STEP {number} BEGIN " + ("y" * 2_500) + f" STEP {number} END"
            )

        responses = [
            json.dumps({"action": "work", "step": number})
            for number in range(rounds)
        ] + ["final result of the session"]
        client = ScriptedModelClient(responses)
        with mock.patch.dict(
            os.environ,
            {"FORGEL_CONTEXT_WINDOW": "4096", "FORGEL_TOKENIZER": "heuristic"},
        ):
            answer = native_tools.run_role(
                client,
                [
                    ModelMessage("system", "ROLE-INSTRUCTIONS"),
                    ModelMessage("user", "TASK: run the long session"),
                ],
                declaration,
                dispatch,
            )
        self.assertEqual(answer, "final result of the session")
        self.assertEqual(len(client.requests), rounds + 1)
        for request in client.requests:
            self.assertTrue(_fits(request, 4096), "a request exceeded the window")
        for request in client.requests:
            self.assertEqual(request[0].content, "ROLE-INSTRUCTIONS")
            self.assertTrue(
                request[1].content.startswith("TASK: run the long session")
            )
        last = client.requests[-1]
        self.assertTrue(any("compacted" in m.content for m in last))
        self.assertTrue(
            any(f"STEP {rounds - 1} END" in m.content for m in last)
        )

    def test_a_compacted_session_keeps_the_way_to_its_material(self) -> None:
        messages = [
            ModelMessage("system", "ROLE-INSTRUCTIONS"),
            ModelMessage("user", "TASK: keep going"),
        ]
        for number in range(80):
            messages.append(
                ModelMessage("assistant", json.dumps({"action": "step"}))
            )
            messages.append(
                ModelMessage(
                    "user",
                    f"step {number}: "
                    + ("z" * 2_000)
                    + f" tail of step {number}",
                )
            )
        messages.append(ModelMessage("assistant", "done"))
        fitted = fit_messages(messages, window=4096, model="")
        self.assertTrue(_fits(fitted, 4096, ""))
        self.assertEqual(fitted[0].content, "ROLE-INSTRUCTIONS")
        self.assertTrue(fitted[1].content.startswith("TASK: keep going"))
        summary = fitted[2].content
        self.assertIn("compacted", summary)
        self.assertIn("step 0:", summary)
        self.assertIn("The end of the last compacted message reads:", summary)
        self.assertIn("tail of step", summary)
        self.assertTrue(fitted[-1].content == "done")
        key = _key_in(
            " ".join(
                match.group(0) for match in KEY.finditer(summary)
            )
        )
        self.assertTrue(ContextWindow([]).has(key))


class _SpecsCase(unittest.TestCase):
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
            self.settings, self.ledger, "Long writer", "A brief."
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        self.layout = ProjectLayout.detect(project["workspace"])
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
        repo = self.layout.repo_path("main")
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "module.py").write_text("VALUE = 1\n", encoding="utf-8")


class LongRequirementsSessionTest(_SpecsCase):
    def test_a_long_correction_session_still_produces_its_spec(self) -> None:
        valid = {
            "problem": "No health endpoint",
            "outcome": "GET /health returns 200",
            "scope": ["the health endpoint"],
            "non_goals": [],
            "requirements": ["Expose a health check"],
            "acceptance": ["The health check reports readiness"],
            "constraints": [],
            "e2e": [],
            "assumptions": [],
            "risks": [],
            "goals": ["Readiness is observable"],
            "user_decisions": [],
            "user_stories": [],
            "open_questions": [],
            "related_documents": [],
            "revision_history": ["1.0.0 — initial"],
            "external_dependencies": [],
        }
        draft = json.dumps(
            {"draft": "not a specification yet " + ("filler text " * 300)}
        )
        client = ScriptedModelClient([draft] * 60 + [json.dumps(valid)])
        window = 20_000
        with mock.patch.dict(
            os.environ,
            {
                "FORGEL_CONTEXT_WINDOW": str(window),
                "FORGEL_TOKENIZER": "heuristic",
            },
        ):
            spec = specs.write_task_spec(
                self.settings,
                self.layout,
                "Bring the project to M1",
                "One small step.",
                {
                    "title": "Add a health endpoint",
                    "summary": "Expose GET /health",
                    "repo_id": "main",
                },
                client,
                log=lambda _m: None,
            )
        self.assertEqual(spec["requirements"], ["Expose a health check"])
        self.assertEqual(len(client.requests), 61)
        for request in client.requests:
            self.assertTrue(_fits(request, window), "a request exceeded the window")
        first = client.requests[0]
        self.assertEqual(first[0].content, specs.SPEC_SYSTEM_PROMPT)
        self.assertIn("Product request:", first[1].content)
        compacted = client.requests[-1]
        self.assertEqual(compacted[0].content, specs.SPEC_SYSTEM_PROMPT)
        self.assertIn("Product request:", compacted[1].content)
        self.assertTrue(any("compacted" in m.content for m in compacted))


if __name__ == "__main__":
    unittest.main()
