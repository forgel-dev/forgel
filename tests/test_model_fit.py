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

from forgel import context_window, native_tools, settings as settings_store
from forgel import specs
from forgel.config import Settings
from forgel.context_window import (
    CONTEXT_ACTION,
    PAGE_CHARS,
    ContextWindow,
    read_page,
    read_stored_page,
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
from forgel.project_config import render_project_config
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
    def setUp(self) -> None:
        self._home = tempfile.TemporaryDirectory()
        self.addCleanup(self._home.cleanup)
        self.home = Path(self._home.name)
        use = settings_store.use_home(self.home)
        use.__enter__()
        self.addCleanup(use.__exit__, None, None, None)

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
        use = settings_store.use_home(Path(self._tmp.name))
        use.__enter__()
        self.addCleanup(use.__exit__, None, None, None)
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


VALID_SPEC = {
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


class ProjectConfiguredWindowTest(_SpecsCase):
    def _write_config(self, window: int) -> None:
        path = self.layout.control / "forgel.toml"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            render_project_config("Long writer", model_context_window=window),
            encoding="utf-8",
        )

    def test_the_client_reads_the_projects_configured_window(self) -> None:
        window = 8192
        self._write_config(window)
        from forgel.model import project_model_name

        model = project_model_name(self.layout.control)
        body = "BODY-BEGIN\n" + ("x" * 200_000) + "\nBODY-END"
        client = ScriptedModelClient(["done"])
        with mock.patch.dict(
            os.environ,
            {"FORGEL_CONTEXT_WINDOW": "", "FORGEL_TOKENIZER": "heuristic"},
        ):
            client.complete(
                [
                    ModelMessage("system", "ROLE-INSTRUCTIONS"),
                    ModelMessage("user", body),
                ],
                model=model,
            )
        self.assertTrue(client.requests)
        self.assertTrue(_fits(client.requests[0], window))
        self.assertIn("shortened", client.requests[0][1].content)

    def test_a_role_condenses_its_request_to_the_project_window(self) -> None:
        window = 8192
        self._write_config(window)
        client = ScriptedModelClient([json.dumps(VALID_SPEC)])
        huge = (
            "GOAL-BEGIN\n"
            + ("requirement text of the goal\n" * 30_000)
            + "GOAL-END"
        )
        with mock.patch.dict(
            os.environ,
            {"FORGEL_CONTEXT_WINDOW": "", "FORGEL_TOKENIZER": "heuristic"},
        ):
            spec = specs.write_task_spec(
                self.settings,
                self.layout,
                huge,
                "One small step.",
                {
                    "title": "Add a health endpoint",
                    "summary": "Expose GET /health",
                    "repo_id": "main",
                },
                client,
                log=lambda _m: None,
            )
        self.assertTrue(client.requests)
        self.assertEqual(spec["requirements"], ["Expose a health check"])
        for request in client.requests:
            self.assertTrue(
                _fits(request, window), "a request exceeded the project window"
            )
        prompt = client.requests[0][1].content
        self.assertNotIn(huge, prompt)
        self.assertLess(len(prompt), len(huge) // 10)
        self.assertIn("GOAL-BEGIN", prompt)
        self.assertIn("shortened", prompt)
        key = _key_in(prompt)
        reader = ContextWindow([])
        self.assertTrue(reader.has(key))
        self.assertIn("GOAL-BEGIN", reader.read(key, 1))
        # The end of the oversized request stays reachable in the store.
        item = reader._item(key)
        assert item is not None
        self.assertIn(
            "Write the formal specification now.",
            reader.read(key, item.pages),
        )


class ContextStoreTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name)
        self.addCleanup(self._reset_cache)
        self._reset_cache()

    @staticmethod
    def _reset_cache() -> None:
        context_window._CACHE.clear()
        context_window._CACHE_CHARS = 0

    def test_condensed_material_survives_a_process_restart(self) -> None:
        body = (
            "HEAD-MARKER\n"
            + ("a line of the stored record\n" * 3_000)
            + "TAIL-MARKER"
        )
        with settings_store.use_home(self.home):
            key = context_window.remember(body, "a long record")
            path = context_window.store_dir() / f"{key}.txt"
            self.assertTrue(path.is_file())
            # A new process has an empty memory cache; the store keeps it.
            self._reset_cache()
            reader = ContextWindow([])
            self.assertTrue(reader.has(key))
            pages = (len(body) + PAGE_CHARS - 1) // PAGE_CHARS
            self.assertIn("HEAD-MARKER", reader.read(key, 1))
            last = reader.read(key, pages)
            self.assertTrue(last.endswith("TAIL-MARKER"))
            self.assertEqual(
                reader.read(key, 2).split("\n", 1)[1],
                body[PAGE_CHARS : 2 * PAGE_CHARS],
            )
            self.assertEqual(reader.read(key, pages).split("\n", 1)[1],
                             body[(pages - 1) * PAGE_CHARS :])

    def test_the_memory_cache_stays_bounded(self) -> None:
        with settings_store.use_home(self.home):
            keys = [
                context_window.remember(
                    f"record {index}: " + ("y" * 9_000),
                    f"record {index}",
                )
                for index in range(30)
            ]
            self.assertLessEqual(
                len(context_window._CACHE), context_window.CACHE_ITEMS
            )
            self.assertLessEqual(
                context_window._CACHE_CHARS, context_window.CACHE_CHARS
            )
            self._reset_cache()
            reader = ContextWindow([])
            for key in keys:
                self.assertTrue(reader.has(key))
            self.assertTrue(reader.read(keys[0], 1).split("\n", 1)[1])

    def test_every_role_can_request_the_page_of_condensed_material(self) -> None:
        from forgel import planner, prerelease, questions, release_train
        from forgel import selection, task_review, watchdog

        declaration = questions.declaration(questions.PLANNER)
        self.assertIn("context_page", declaration)
        self.assertIn("context_page", planner.planner_correction_declaration())
        self.assertIn("context_page", selection.selection_declaration())
        self.assertIn("context_page", prerelease.PRERELEASE_DECLARATION)
        self.assertIn("context_page", watchdog.judge_declaration())
        self.assertIn("context_page", task_review.REVIEW_VERDICT_GATE_DECLARATION)
        self.assertIn("context_page", release_train.AUDIT_REVIEW_DECLARATION)

    def test_the_stored_page_is_read_without_repeating_the_step(self) -> None:
        body = "PAGE-ONE-" + ("m" * 20_000) + "-PAGE-END"
        with settings_store.use_home(self.home):
            key = context_window.remember(body, "an oversized observation")
            pages = (len(body) + PAGE_CHARS - 1) // PAGE_CHARS
            page = read_stored_page(key, pages)
        self.assertEqual(
            page.split("\n", 1)[1], body[(pages - 1) * PAGE_CHARS :]
        )
        self.assertTrue(page.endswith("-PAGE-END"))

    def test_the_liveness_judge_reads_the_condensed_page(self) -> None:
        from forgel import watchdog

        body = (
            "EVIDENCE-BEGIN\n"
            + ("process sample line\n" * 2_000)
            + "EVIDENCE-END"
        )
        context = watchdog.CallContext(
            kind="command", caller="test", detail="sleep"
        )
        evidence = {
            "elapsed_seconds": 600,
            "pid": 1,
            "pids": [1],
            "process_tree": "pid 1 S 0:01 sleep",
            "log_path": "",
        }
        with settings_store.use_home(self.home):
            key = context_window.remember(body, "the operation record")
            pages = (len(body) + PAGE_CHARS - 1) // PAGE_CHARS
            client = ScriptedModelClient(
                [
                    json.dumps(
                        {"action": "context_page", "key": key, "page": pages}
                    ),
                    json.dumps(
                        {"verdict": "alive", "reason": "it keeps progressing"}
                    ),
                ]
            )
            verdict = watchdog.Diagnoser(client)(context, evidence)
        self.assertIsInstance(verdict, watchdog.Verdict)
        self.assertFalse(verdict.hung)
        self.assertGreaterEqual(len(client.requests), 2)
        delivered = client.requests[1][-1].content
        self.assertIn(f"page {pages}/{pages}", delivered)
        self.assertTrue(delivered.endswith("EVIDENCE-END"))
        with settings_store.use_home(self.home):
            self.assertIn("EVIDENCE-BEGIN", read_stored_page(key, 1))


if __name__ == "__main__":
    unittest.main()
