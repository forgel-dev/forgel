from __future__ import annotations

import json
import re
import tempfile
import unittest
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence
from unittest import mock

from forgel import (
    adopt_layout,
    agent as agent_module,
    controller as controller_module,
    dependencies,
    planner,
    product,
    repo_init,
    repo_tools,
    specs,
    task_review,
)
from forgel.config import Settings
from forgel.context_window import PAGE_CHARS, ContextWindow
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import (
    ModelError,
    ModelMessage,
    ModelReply,
    ToolCall,
)
from forgel.program_manifest import set_entries
from forgel.projects import create_project

REPO_ROOT = Path(__file__).resolve().parents[1]
MANIFEST = [{"id": "main", "role": "application"}]


def _project_settings(root: Path) -> Settings:
    return Settings(
        home=root,
        registry_path=REPO_ROOT / "registry" / "recipes.json",
        templates_path=REPO_ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=REPO_ROOT / "jurisdiction",
        qa_runtime="local",
    )


def _body(tag: str, repeat: int = 1) -> str:
    parts = [f"BEGIN-{tag}"]
    for index in range(repeat):
        parts.append("a" * PAGE_CHARS)
        parts.append(f"-MIDDLE-{tag}-{index}-")
        parts.append("b" * PAGE_CHARS)
    parts.append(f"-TAIL-{tag}")
    return "\n".join(parts)


def _page_count(text: str) -> int:
    return max(1, (len(text) + PAGE_CHARS - 1) // PAGE_CHARS)


def _tail_page(text: str) -> str:
    total = _page_count(text)
    return text[(total - 1) * PAGE_CHARS :]


def _manifest(text: str) -> tuple[str, int]:
    keys = re.findall(r'"key": "([^"]+)"', text)
    pages = re.findall(r"(\d+) page\(s\)", text)
    if not keys or not pages:
        raise AssertionError(f"no paging manifest in: {text[:400]!r}")
    return keys[-1], int(pages[-1])


def _last_tool(messages: Sequence[ModelMessage]) -> str:
    for message in reversed(messages):
        if message.role == "tool":
            return message.content
    raise AssertionError("no tool result in the conversation")


def _last_content(messages: Sequence[ModelMessage]) -> str:
    return str(messages[-1].content) if messages else ""


class _ToolClient:
    supports_tools = True
    answers_local = True

    def __init__(
        self,
        responder: Callable[
            [Sequence[ModelMessage], Sequence[Mapping[str, Any]]],
            ModelReply,
        ],
        classification: str = "question",
    ) -> None:
        self.responder = responder
        self.classification = classification
        self.requests: list[
            tuple[list[ModelMessage], list[dict[str, Any]]]
        ] = []
        self.text_requests: list[list[ModelMessage]] = []
        self.last_usage: dict[str, Any] | None = None

    def complete(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ) -> str:
        self.text_requests.append(list(messages))
        if (
            messages
            and messages[0].role == "system"
            and "You classify the owner's message" in messages[0].content
        ):
            return json.dumps({"kind": self.classification})
        if (
            messages
            and messages[0].role == "system"
            and "The runtime executed these actions" in messages[0].content
        ):
            return "Done."
        raise AssertionError("a tool-capable client must not take the text path")

    def complete_with_tools(
        self,
        messages: Sequence[ModelMessage],
        tools: Sequence[Mapping[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        self.requests.append((list(messages), list(tools)))
        return self.responder(messages, tools)


class _TextClient:
    supports_tools = False
    answers_local = True

    def __init__(
        self,
        responder: Callable[[Sequence[ModelMessage]], str],
        classification: str = "question",
    ) -> None:
        self.responder = responder
        self.classification = classification
        self.requests: list[list[ModelMessage]] = []
        self.last_usage: dict[str, Any] | None = None

    def complete(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ) -> str:
        self.requests.append(list(messages))
        if (
            messages
            and messages[0].role == "system"
            and "You classify the owner's message" in messages[0].content
        ):
            return json.dumps({"kind": self.classification})
        return self.responder(messages)

    def complete_with_tools(
        self,
        messages: Sequence[ModelMessage],
        tools: Sequence[Mapping[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        raise AssertionError("a text-only client cannot call tools")


def _tool_reply(
    call_id: str, name: str, arguments: Mapping[str, Any] | None = None
) -> ModelReply:
    return ModelReply(
        "",
        (ToolCall(call_id, name, json.dumps(arguments or {})),),
    )


class RepoInspectionBoundsTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.layout = ProjectLayout(root=self.root, kind="legacy")
        self.repo = self.root / "main"
        self.repo.mkdir()

    def _act(self, action: Mapping[str, Any]) -> str:
        return repo_tools.execute_repo_action(
            self.layout, MANIFEST, action
        )

    def test_listing_returns_every_entry_without_a_hidden_remainder(self) -> None:
        for index in range(260):
            (self.repo / f"entry_{index:03d}.txt").write_text(
                "x", encoding="utf-8"
            )
        (self.repo / "zz_last_entry.txt").write_text("last", encoding="utf-8")
        (self.repo / ".env").write_text("TOKEN=secret\n", encoding="utf-8")
        (self.repo / "private.pem").write_text("key", encoding="utf-8")
        (self.repo / "docs" / "program").mkdir(parents=True)
        (self.repo / "docs" / "program" / "state.json").write_text(
            "{}", encoding="utf-8"
        )
        (self.repo / "node_modules").mkdir()
        (self.repo / "node_modules" / "dep.js").write_text(
            "x", encoding="utf-8"
        )
        (self.repo / "binary.pyc").write_bytes(b"\x00")

        result = self._act({"action": "list_files", "path": "."})

        self.assertIn("entry_000.txt", result)
        self.assertIn("entry_259.txt", result)
        self.assertIn("zz_last_entry.txt", result)
        self.assertNotIn("list truncated", result)
        self.assertNotIn("truncated", result)
        self.assertNotIn("state.json", result)
        self.assertNotIn("node_modules", result)
        self.assertNotIn("binary.pyc", result)
        self.assertNotIn(".env", result)
        self.assertNotIn("private.pem", result)

    def test_search_returns_every_match_and_every_character_of_a_long_line(
        self,
    ) -> None:
        lines = [f"needle line {index}" for index in range(130)]
        lines[-1] = "needle line 129 LAST-MATCH"
        (self.repo / "many.txt").write_text(
            "\n".join(lines) + "\n", encoding="utf-8"
        )
        long_line = "needle " + "L" * 18_000 + "-LONG-LINE-END"
        (self.repo / "long.txt").write_text(
            long_line + "\n", encoding="utf-8"
        )
        (self.repo / ".env").write_text(
            "needle secret-value\n", encoding="utf-8"
        )
        (self.repo / "docs" / "program").mkdir(parents=True)
        (self.repo / "docs" / "program" / "record.md").write_text(
            "needle process-record\n", encoding="utf-8"
        )

        result = self._act(
            {"action": "search_files", "pattern": "needle", "path": "."}
        )

        self.assertIn("needle line 0", result)
        self.assertIn("needle line 129 LAST-MATCH", result)
        self.assertIn(long_line, result)
        self.assertTrue(
            any(line.endswith("-LONG-LINE-END") for line in result.splitlines())
        )
        self.assertNotIn("search truncated", result)
        self.assertNotIn("truncated", result)
        self.assertNotIn("secret-value", result)
        self.assertNotIn("process-record", result)
        matches = [
            line
            for line in result.splitlines()
            if line.startswith(("many.txt:", "long.txt:"))
        ]
        self.assertEqual(len(matches), 131)


class ObservationPagingTest(unittest.TestCase):
    def test_a_small_observation_is_whole_and_a_large_one_is_paged(
        self,
    ) -> None:
        window = ContextWindow([])
        short = "one small observation"
        self.assertEqual(
            window.store("search_files observation", short), short
        )

        body = _body("paging")
        pages = _page_count(body)
        self.assertGreater(pages, 1)
        large = ContextWindow([])
        delivered = large.store("search_files observation", body)

        self.assertIn(body[:PAGE_CHARS], delivered)
        self.assertIn(_tail_page(body), delivered)
        self.assertIn(f"{len(body)} chars", delivered)
        self.assertIn(f"{pages} page(s)", delivered)
        self.assertIn('"key": "obs-1"', delivered)
        self.assertIn("context_page", delivered)
        self.assertNotIn("-MIDDLE-paging-0-", delivered)

        joined = ""
        for number in range(1, pages + 1):
            page = large.read("obs-1", number)
            self.assertIn(f"(page {number}/{pages})", page)
            joined += page.split("\n", 1)[1]
        self.assertEqual(joined, body)
        self.assertTrue(joined.endswith("-TAIL-paging"))

    def test_a_line_longer_than_one_page_is_reachable_end_included(
        self,
    ) -> None:
        window = ContextWindow([])
        line = "MATCH-START-" + "x" * 20_000 + "-MATCH-END"
        delivered = window.store("search_files observation", line)
        key, pages = _manifest(delivered)
        self.assertGreater(pages, 1)
        self.assertIn("MATCH-START-", delivered)
        self.assertIn("-MATCH-END", delivered)
        joined = ""
        for number in range(1, pages + 1):
            joined += window.read(key, number).split("\n", 1)[1]
        self.assertEqual(joined, line)
        self.assertTrue(joined.endswith("-MATCH-END"))


class _RoleCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.settings = _project_settings(Path(self._tmp.name))
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)

    def _project(self, name: str) -> tuple[dict[str, Any], ProjectLayout, Path]:
        project_id = create_project(
            self.settings,
            self.ledger,
            name,
            "A brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        set_entries(
            layout,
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
        repo = layout.repo_path("main")
        repo.mkdir(parents=True, exist_ok=True)
        return project, layout, repo


class PlannerInspectionPagingTest(_RoleCase):
    def test_the_planner_receives_a_paged_listing_and_reads_any_page_once(
        self,
    ) -> None:
        project, _layout, _repo = self._project("Planner pages")
        body = _body("planner", repeat=30)
        pages = _page_count(body)
        self.assertGreater(len(body), 200_000)
        state = {"step": 0}

        def responder(
            messages: Sequence[ModelMessage],
            _tools: Sequence[Mapping[str, Any]],
        ) -> ModelReply:
            if state["step"] == 0:
                state["step"] = 1
                return _tool_reply(
                    "c1", "list_files", {"path": ".", "repo_id": "main"}
                )
            if state["step"] == 1:
                key, manifest_pages = _manifest(_last_tool(messages))
                self.assertEqual(manifest_pages, pages)
                state["step"] = 2
                return _tool_reply(
                    "c2",
                    "context_page",
                    {"key": key, "page": manifest_pages},
                )
            raise ModelError("stop after the evidence")

        client = _ToolClient(responder)
        with mock.patch.object(
            planner, "execute_repo_action", side_effect=lambda *_a, **_k: body
        ) as executed:
            with self.assertRaises(planner.PlanningError):
                planner.plan_project(
                    self.settings,
                    self.ledger,
                    project,
                    "Ship M1",
                    client=client,
                    log=lambda _m: None,
                )

        self.assertEqual(executed.call_count, 1)
        tool_names = {
            tool["function"]["name"] for tool in client.requests[0][1]
        }
        self.assertIn("context_page", tool_names)
        first_tool = _last_tool(client.requests[1][0])
        self.assertIn(body[:PAGE_CHARS], first_tool)
        self.assertIn(_tail_page(body), first_tool)
        self.assertIn(f"{len(body)} chars", first_tool)
        self.assertIn(f"{pages} page(s)", first_tool)
        self.assertIn("context_page", first_tool)
        self.assertNotIn("-MIDDLE-planner-0-", first_tool)
        page_result = _last_tool(client.requests[2][0])
        self.assertIn(f"(page {pages}/{pages})", page_result)
        self.assertIn(_tail_page(body), page_result)
        self.assertTrue(page_result.endswith("-TAIL-planner"))
        self.assertEqual(executed.call_count, 1)

    def test_the_planner_text_path_pages_its_observation(self) -> None:
        project, _layout, _repo = self._project("Planner text pages")
        body = _body("planner-text")
        pages = _page_count(body)
        state = {"step": 0}

        def responder(messages: Sequence[ModelMessage]) -> str:
            if state["step"] == 0:
                state["step"] = 1
                return json.dumps(
                    {
                        "action": "list_files",
                        "path": ".",
                        "repo_id": "main",
                    }
                )
            if state["step"] == 1:
                key, manifest_pages = _manifest(_last_content(messages))
                self.assertEqual(manifest_pages, pages)
                state["step"] = 2
                return json.dumps(
                    {
                        "action": "context_page",
                        "key": key,
                        "page": manifest_pages,
                    }
                )
            raise ModelError("stop after the evidence")

        client = _TextClient(responder)
        with mock.patch.object(
            planner, "execute_repo_action", side_effect=lambda *_a, **_k: body
        ) as executed:
            with self.assertRaises(planner.PlanningError):
                planner.plan_project(
                    self.settings,
                    self.ledger,
                    project,
                    "Ship M1",
                    client=client,
                    log=lambda _m: None,
                )

        self.assertEqual(executed.call_count, 1)
        self.assertIn(f"{len(body)} chars", client.requests[1][-1].content)
        self.assertIn(_tail_page(body), client.requests[1][-1].content)
        self.assertIn(
            f"(page {pages}/{pages})", client.requests[2][-1].content
        )
        self.assertIn("-TAIL-planner-text", client.requests[2][-1].content)


SPEC = {
    "problem": "No health endpoint",
    "outcome": "GET /health returns 200",
    "product_intent": "Operations can probe the service.",
    "user_experience": "The service reports readiness.",
    "scope": ["the health endpoint"],
    "non_goals": ["authentication"],
    "requirements": ["Expose a health check"],
    "acceptance": ["The health check reports readiness"],
    "constraints": ["No external service is required"],
    "e2e": [],
    "assumptions": ["The endpoint is unauthenticated"],
    "external_dependencies": [],
    "risks": ["A probe may be cached"],
    "goals": ["Readiness is observable"],
    "user_decisions": [
        {"decision": "The probe stays local", "source": "owner message"}
    ],
    "user_stories": ["As an operator I want readiness"],
    "open_questions": [],
    "related_documents": ["PLAN.md"],
    "revision_history": ["1.0.0 — initial"],
}


class RequirementsWriterInspectionPagingTest(_RoleCase):
    def _write(
        self,
        name: str,
        body: str,
        client: Any,
        *,
        expected_calls: int,
    ) -> tuple[Any, int]:
        _project, layout, _repo = self._project(name)
        with mock.patch.object(
            specs, "execute_repo_action", side_effect=lambda *_a, **_k: body
        ) as executed:
            written = specs.write_task_spec(
                self.settings,
                layout,
                "Ship M1",
                "One small step.",
                {
                    "title": "Add a health endpoint",
                    "summary": "Expose GET /health",
                    "repo_id": "main",
                },
                client,
                log=lambda _m: None,
            )
            self.assertEqual(executed.call_count, expected_calls)
            return written, executed.call_count

    def test_the_requirements_writer_lists_and_pages_without_a_char_cut(
        self,
    ) -> None:
        body = _body("specs")
        pages = _page_count(body)
        state = {"step": 0}

        def responder(
            messages: Sequence[ModelMessage],
            _tools: Sequence[Mapping[str, Any]],
        ) -> ModelReply:
            if state["step"] == 0:
                state["step"] = 1
                return _tool_reply(
                    "s1",
                    "search_files",
                    {"pattern": "needle", "repo_id": "main"},
                )
            if state["step"] == 1:
                key, manifest_pages = _manifest(_last_tool(messages))
                self.assertEqual(manifest_pages, pages)
                state["step"] = 2
                return _tool_reply(
                    "s2",
                    "context_page",
                    {"key": key, "page": manifest_pages},
                )
            return ModelReply(json.dumps(SPEC))

        client = _ToolClient(responder)
        _project, layout, _repo = self._project("Specs pages")
        with mock.patch.object(
            specs, "execute_repo_action", side_effect=lambda *_a, **_k: body
        ) as executed:
            written = specs.write_task_spec(
                self.settings,
                layout,
                "Ship M1",
                "One small step.",
                {
                    "title": "Add a health endpoint",
                    "summary": "Expose GET /health",
                    "repo_id": "main",
                },
                client,
                log=lambda _m: None,
            )
        self.assertEqual(executed.call_count, 2)
        self.assertEqual(
            written["requirements"], SPEC["requirements"]
        )
        initial = "\n".join(
            message.content for message in client.requests[0][0]
        )
        self.assertIn(_tail_page(body), initial)
        self.assertIn(f"{len(body)} chars", initial)
        self.assertIn("context_page", initial)
        first_tool = _last_tool(client.requests[1][0])
        self.assertIn(body[:PAGE_CHARS], first_tool)
        self.assertIn(_tail_page(body), first_tool)
        self.assertIn(f"{len(body)} chars", first_tool)
        self.assertIn(f"{pages} page(s)", first_tool)
        self.assertNotIn("-MIDDLE-specs-0-", first_tool)
        page_result = _last_tool(client.requests[2][0])
        self.assertIn(f"(page {pages}/{pages})", page_result)
        self.assertIn(_tail_page(body), page_result)
        self.assertEqual(executed.call_count, 2)

    def test_the_requirements_writer_text_path_pages_its_observation(
        self,
    ) -> None:
        body = _body("specs-text")
        pages = _page_count(body)
        state = {"step": 0}

        def responder(messages: Sequence[ModelMessage]) -> str:
            if state["step"] == 0:
                state["step"] = 1
                return json.dumps(
                    {
                        "action": "search_files",
                        "pattern": "needle",
                        "repo_id": "main",
                    }
                )
            if state["step"] == 1:
                text = "\n".join(m.content for m in messages)
                key, manifest_pages = _manifest(text)
                self.assertEqual(manifest_pages, pages)
                state["step"] = 2
                return json.dumps(
                    {
                        "action": "context_page",
                        "key": key,
                        "page": manifest_pages,
                    }
                )
            return json.dumps(SPEC)

        client = _TextClient(responder)
        written, calls = self._write(
            "Specs text pages", body, client, expected_calls=2
        )
        self.assertEqual(written["requirements"], SPEC["requirements"])
        self.assertEqual(calls, 2)
        after_action = "\n".join(
            m.content for m in client.requests[1]
        )
        self.assertIn(f"{pages} page(s)", after_action)
        self.assertIn(_tail_page(body), after_action)
        after_page = "\n".join(m.content for m in client.requests[2])
        self.assertIn(f"(page {pages}/{pages})", after_page)
        self.assertIn("-TAIL-specs-text", after_page)


class ProductInspectionPagingTest(_RoleCase):
    def test_the_product_agent_pages_a_listing_and_serves_any_page_once(
        self,
    ) -> None:
        project, layout, _repo = self._project("Product pages")
        data = {
            "goal": "A product with one goal.",
            "stacks": [{"name": "Python", "parts": ["engine"]}],
            "repositories": [
                {
                    "id": "main",
                    "role": "application",
                    "function": "the product",
                }
            ],
            "decisions": [],
            "roadmap": {"milestones": []},
        }
        product.save(layout, data)
        body = _body("product")
        pages = _page_count(body)
        state = {"step": 0}

        def responder(
            messages: Sequence[ModelMessage],
            _tools: Sequence[Mapping[str, Any]],
        ) -> ModelReply:
            if state["step"] == 0:
                state["step"] = 1
                return _tool_reply(
                    "p1", "list_files", {"path": ".", "repo_id": "main"}
                )
            if state["step"] == 1:
                key, manifest_pages = _manifest(_last_tool(messages))
                self.assertEqual(manifest_pages, pages)
                state["step"] = 2
                return _tool_reply(
                    "p2",
                    "context_page",
                    {"key": key, "page": manifest_pages},
                )
            state["step"] = 3
            return _tool_reply("p3", product.UPDATE_PRODUCT, data)

        client = _ToolClient(responder)
        with mock.patch.object(
            product, "execute_repo_action", side_effect=lambda *_a, **_k: body
        ) as executed:
            saved = product.refresh(
                self.settings,
                self.ledger,
                project,
                "Keep the goal.",
                client,
                log=lambda _m: None,
            )
        self.assertEqual(saved["goal"], data["goal"])
        self.assertEqual(executed.call_count, 1)
        first_tool = _last_tool(client.requests[1][0])
        self.assertIn(body[:PAGE_CHARS], first_tool)
        self.assertIn(_tail_page(body), first_tool)
        self.assertIn(f"{len(body)} chars", first_tool)
        self.assertIn(f"{pages} page(s)", first_tool)
        self.assertNotIn("-MIDDLE-product-0-", first_tool)
        page_result = _last_tool(client.requests[2][0])
        self.assertIn(f"(page {pages}/{pages})", page_result)
        self.assertIn(_tail_page(body), page_result)
        self.assertTrue(page_result.endswith("-TAIL-product"))
        self.assertEqual(executed.call_count, 1)


class ControllerInspectionPagingTest(_RoleCase):
    def test_the_controller_pages_an_inspection_and_serves_any_page_once(
        self,
    ) -> None:
        project, layout, _repo = self._project("Controller pages")
        body = _body("controller")
        pages = _page_count(body)
        state = {"step": 0}

        def responder(
            messages: Sequence[ModelMessage],
            _tools: Sequence[Mapping[str, Any]],
        ) -> ModelReply:
            if state["step"] == 0:
                state["step"] = 1
                return _tool_reply(
                    "k1",
                    "search_files",
                    {"pattern": "needle", "repo_id": "main"},
                )
            if state["step"] == 1:
                key, manifest_pages = _manifest(_last_tool(messages))
                self.assertEqual(manifest_pages, pages)
                state["step"] = 2
                return _tool_reply(
                    "k2",
                    "context_page",
                    {"key": key, "page": manifest_pages},
                )
            state["step"] = 3
            return _tool_reply(
                "k3",
                "finish",
                {"reason": "done", "summary": "the work is complete"},
            )

        client = _ToolClient(responder)
        with mock.patch.object(
            controller_module,
            "execute_repo_action",
            side_effect=lambda *_a, **_k: body,
        ) as executed:
            decision = controller_module.decide(
                self.settings,
                self.ledger,
                project,
                layout,
                "task_progress",
                {"failure": {"kind": "code", "message": "checkpoint"}},
                client,
                log=lambda _m: None,
            )
        self.assertEqual(decision.operation, "finish")
        self.assertEqual(executed.call_count, 1)
        first_tool = _last_tool(client.requests[1][0])
        self.assertIn(body[:PAGE_CHARS], first_tool)
        self.assertIn(_tail_page(body), first_tool)
        self.assertIn(f"{len(body)} chars", first_tool)
        self.assertIn(f"{pages} page(s)", first_tool)
        self.assertNotIn("-MIDDLE-controller-0-", first_tool)
        page_result = _last_tool(client.requests[2][0])
        self.assertIn(f"(page {pages}/{pages})", page_result)
        self.assertIn(_tail_page(body), page_result)
        self.assertTrue(page_result.endswith("-TAIL-controller"))
        self.assertEqual(executed.call_count, 1)

    def test_the_controller_text_path_pages_an_inspection(self) -> None:
        project, layout, _repo = self._project("Controller text pages")
        body = _body("controller-text")
        pages = _page_count(body)
        state = {"step": 0}

        def responder(messages: Sequence[ModelMessage]) -> str:
            if state["step"] == 0:
                state["step"] = 1
                return json.dumps(
                    {
                        "action": "search_files",
                        "pattern": "needle",
                        "repo_id": "main",
                    }
                )
            if state["step"] == 1:
                key, manifest_pages = _manifest(_last_content(messages))
                self.assertEqual(manifest_pages, pages)
                state["step"] = 2
                return json.dumps(
                    {
                        "action": "context_page",
                        "key": key,
                        "page": manifest_pages,
                    }
                )
            return json.dumps(
                {
                    "operation": "finish",
                    "reason": "done",
                    "summary": "complete",
                }
            )

        client = _TextClient(responder)
        with mock.patch.object(
            controller_module,
            "execute_repo_action",
            side_effect=lambda *_a, **_k: body,
        ) as executed:
            decision = controller_module.decide(
                self.settings,
                self.ledger,
                project,
                layout,
                "task_progress",
                {"failure": {"kind": "code", "message": "checkpoint"}},
                client,
                log=lambda _m: None,
            )
        self.assertEqual(decision.operation, "finish")
        self.assertEqual(executed.call_count, 1)
        self.assertIn(f"{pages} page(s)", client.requests[1][-1].content)
        self.assertIn(_tail_page(body), client.requests[1][-1].content)
        self.assertIn(
            f"(page {pages}/{pages})", client.requests[2][-1].content
        )
        self.assertIn("-TAIL-controller-text", client.requests[2][-1].content)


class ReviewInspectionPagingTest(_RoleCase):
    def test_the_reviewer_pages_an_inspection_and_reads_any_page_once(
        self,
    ) -> None:
        _project, layout, _repo = self._project("Review pages")
        body = _body("review")
        pages = _page_count(body)
        task = {"id": "task-1", "title": "Read the repository"}
        window = ContextWindow([])
        with mock.patch.object(
            task_review,
            "execute_repo_action",
            side_effect=lambda *_a, **_k: body,
        ) as executed:
            delivered = task_review._review_observation(
                layout,
                task,
                "list_files",
                {"path": ".", "repo_id": "main"},
                check_window=window,
            )
            self.assertEqual(executed.call_count, 1)
            key, manifest_pages = _manifest(delivered)
            self.assertEqual(manifest_pages, pages)
            self.assertIn(body[:PAGE_CHARS], delivered)
            self.assertIn(_tail_page(body), delivered)
            self.assertIn(f"{len(body)} chars", delivered)
            self.assertNotIn("-MIDDLE-review-0-", delivered)
            page = task_review._review_observation(
                layout,
                task,
                "context_page",
                {"key": key, "page": manifest_pages},
                check_window=window,
            )
        self.assertIn(f"(page {pages}/{pages})", page)
        self.assertIn(_tail_page(body), page)
        self.assertTrue(page.endswith("-TAIL-review"))
        self.assertEqual(executed.call_count, 1)


class DependencyInspectionPagingTest(_RoleCase):
    def test_the_dependency_scout_pages_a_listing_and_reads_any_page_once(
        self,
    ) -> None:
        _project, layout, _repo = self._project("Dependency pages")
        body = _body("dependency")
        pages = _page_count(body)
        state = {"step": 0}

        def responder(
            messages: Sequence[ModelMessage],
            _tools: Sequence[Mapping[str, Any]],
        ) -> ModelReply:
            if state["step"] == 0:
                state["step"] = 1
                return _tool_reply(
                    "d1", "list_files", {"path": ".", "repo_id": "main"}
                )
            if state["step"] == 1:
                key, manifest_pages = _manifest(_last_tool(messages))
                self.assertEqual(manifest_pages, pages)
                state["step"] = 2
                return _tool_reply(
                    "d2",
                    "context_page",
                    {"key": key, "page": manifest_pages},
                )
            state["step"] = 3
            return _tool_reply(
                "d3",
                dependencies.DEPENDENCY_DECISION,
                {
                    "dependencies": [
                        {
                            "name": "weather",
                            "mode": "direct",
                            "interface": "local fixture",
                            "docs": "docs/weather.md",
                            "evidence": "docs/weather.md declares the fixture",
                            "stub": "",
                        }
                    ]
                },
            )

        client = _ToolClient(responder)
        with mock.patch.object(
            dependencies,
            "execute_repo_action",
            side_effect=lambda *_a, **_k: body,
        ) as executed:
            report = dependencies.investigate(
                layout,
                {"title": "Use weather", "summary": "Forecast"},
                {
                    "title": "Use the weather service",
                    "repo_id": "main",
                    "external_dependencies": [
                        {
                            "name": "weather",
                            "interface": "HTTP forecast",
                            "docs": "docs/weather.md",
                        }
                    ],
                },
                client,
                log=lambda _m: None,
            )
        self.assertEqual(report[0]["mode"], "direct")
        self.assertEqual(executed.call_count, 1)
        first_tool = _last_tool(client.requests[1][0])
        self.assertIn(body[:PAGE_CHARS], first_tool)
        self.assertIn(_tail_page(body), first_tool)
        self.assertIn(f"{len(body)} chars", first_tool)
        self.assertIn(f"{pages} page(s)", first_tool)
        self.assertNotIn("-MIDDLE-dependency-0-", first_tool)
        page_result = _last_tool(client.requests[2][0])
        self.assertIn(f"(page {pages}/{pages})", page_result)
        self.assertIn(_tail_page(body), page_result)
        self.assertTrue(page_result.endswith("-TAIL-dependency"))
        self.assertEqual(executed.call_count, 1)


class AdoptionInspectionPagingTest(unittest.TestCase):
    def test_repository_init_pages_its_file_listing_and_reads_any_page_once(
        self,
    ) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        repo = Path(self._tmp.name)
        for index in range(500):
            (repo / f"top-level-entry-{index:04d}.txt").write_text(
                "x", encoding="utf-8"
            )
        (repo / "folder").mkdir()
        for index in range(40):
            (repo / "folder" / f"child-entry-{index:02d}.txt").write_text(
                "x", encoding="utf-8"
            )
        state = {"step": 0}

        def responder(
            messages: Sequence[ModelMessage],
            _tools: Sequence[Mapping[str, Any]],
        ) -> ModelReply:
            if state["step"] == 0:
                prompt = "\n".join(m.content for m in messages)
                key, pages = _manifest(prompt)
                state["step"] = 1
                return _tool_reply(
                    "i1", "context_page", {"key": key, "page": pages}
                )
            state["step"] = 2
            return _tool_reply("i2", "done", {"test": []})

        client = _ToolClient(responder)
        agent = repo_init.RepoInitAgent(client, "model", log=lambda _m: None)
        with mock.patch.object(
            repo_init.RepoInitAgent,
            "_tree",
            autospec=True,
            wraps=repo_init.RepoInitAgent._tree,
        ) as walked:
            commands = agent.commands(repo, "main", allow_write=False)
        self.assertEqual(commands, [])
        self.assertEqual(walked.call_count, 1)
        prompt = "\n".join(
            message.content for message in client.requests[0][0]
        )
        self.assertIn("top-level-entry-0000.txt", prompt)
        self.assertIn("top-level-entry-0499.txt", prompt)
        self.assertIn("child-entry-39.txt", prompt)
        self.assertIn("context_page", prompt)
        self.assertNotIn("truncated", prompt)
        page_result = _last_tool(client.requests[1][0])
        self.assertIn("top-level-entry-0499.txt", page_result)
        self.assertIn("child-entry-39.txt", page_result)
        self.assertIn("(page ", page_result)

    def test_adoption_layout_pages_its_repository_listing(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        root = Path(self._tmp.name)
        for index in range(600):
            (root / f"top-level-entry-{index:04d}.txt").write_text(
                "x", encoding="utf-8"
            )
        (root / "folder").mkdir()
        for index in range(30):
            (root / "folder" / f"child-entry-{index:02d}.txt").write_text(
                "x", encoding="utf-8"
            )
        state = {"step": 0}

        def responder(
            messages: Sequence[ModelMessage],
            _tools: Sequence[Mapping[str, Any]],
        ) -> ModelReply:
            if state["step"] == 0:
                prompt = "\n".join(
                    message.content for message in messages
                )
                key, pages = _manifest(prompt)
                state["step"] = 1
                return _tool_reply(
                    "a1", "context_page", {"key": key, "page": pages}
                )
            state["step"] = 2
            return _tool_reply(
                "a2",
                adopt_layout.ADOPTION_DECISION,
                {"control": ".forgel/control", "e2e": "e2e-suite"},
            )

        client = _ToolClient(responder)
        paths = adopt_layout.choose_paths(
            root, "model", client, log=lambda _m: None
        )
        self.assertEqual(paths["control"], ".forgel/control")
        self.assertEqual(paths["e2e"], "e2e-suite")
        prompt = "\n".join(
            message.content for message in client.requests[0][0]
        )
        self.assertIn("top-level-entry-0599.txt", prompt)
        self.assertIn("child-entry-29.txt", prompt)
        self.assertIn("context_page", prompt)
        page_result = _last_tool(client.requests[1][0])
        self.assertIn("top-level-entry-0599.txt", page_result)
        self.assertIn("(page ", page_result)


class ChatInspectionPagingTest(_RoleCase):
    def test_the_chat_agent_pages_an_inspection_and_serves_any_page_once(
        self,
    ) -> None:
        project, _layout, _repo = self._project("Chat pages")
        body = _body("chat")
        pages = _page_count(body)
        state = {"step": 0}

        def responder(
            messages: Sequence[ModelMessage],
            _tools: Sequence[Mapping[str, Any]],
        ) -> ModelReply:
            if state["step"] == 0:
                state["step"] = 1
                return _tool_reply(
                    "h1", "list_files", {"path": ".", "repo_id": "main"}
                )
            if state["step"] == 1:
                key, manifest_pages = _manifest(_last_tool(messages))
                self.assertEqual(manifest_pages, pages)
                state["step"] = 2
                return _tool_reply(
                    "h2",
                    "context_page",
                    {"key": key, "page": manifest_pages},
                )
            state["step"] = 3
            return ModelReply("The repository was inspected.")

        client = _ToolClient(responder)
        agent = agent_module.ProjectAgent(self.settings, self.ledger, client)
        with mock.patch.object(
            agent_module,
            "execute_repo_action",
            side_effect=lambda *_a, **_k: body,
        ) as executed:
            result = agent.handle(project, "What is here?", "@tester")
        self.assertEqual(result.kind, "answer")
        self.assertEqual(executed.call_count, 1)
        first_tool = _last_tool(client.requests[1][0])
        self.assertIn(body[:PAGE_CHARS], first_tool)
        self.assertIn(_tail_page(body), first_tool)
        self.assertIn(f"{len(body)} chars", first_tool)
        self.assertIn(f"{pages} page(s)", first_tool)
        self.assertNotIn("-MIDDLE-chat-0-", first_tool)
        page_result = _last_tool(client.requests[2][0])
        self.assertIn(f"(page {pages}/{pages})", page_result)
        self.assertIn(_tail_page(body), page_result)
        self.assertTrue(page_result.endswith("-TAIL-chat"))
        self.assertEqual(executed.call_count, 1)

    def test_the_chat_text_path_pages_an_inspection(self) -> None:
        project, _layout, _repo = self._project("Chat text pages")
        body = _body("chat-text")
        pages = _page_count(body)
        state = {"step": 0}

        def responder(messages: Sequence[ModelMessage]) -> str:
            if state["step"] == 0:
                state["step"] = 1
                return json.dumps(
                    {
                        "kind": "action",
                        "action": "list_files",
                        "action_args": {"path": ".", "repo_id": "main"},
                    }
                )
            if state["step"] == 1:
                key, manifest_pages = _manifest(_last_content(messages))
                self.assertEqual(manifest_pages, pages)
                state["step"] = 2
                return json.dumps(
                    {
                        "kind": "action",
                        "action": "context_page",
                        "action_args": {
                            "key": key,
                            "page": manifest_pages,
                        },
                    }
                )
            return json.dumps(
                {"kind": "answer", "reply": "The repository was inspected."}
            )

        client = _TextClient(responder)
        agent = agent_module.ProjectAgent(self.settings, self.ledger, client)
        with mock.patch.object(
            agent_module,
            "execute_repo_action",
            side_effect=lambda *_a, **_k: body,
        ) as executed:
            result = agent.handle(project, "What is here?", "@tester")
        self.assertEqual(result.kind, "answer")
        self.assertEqual(executed.call_count, 1)
        self.assertIn(f"{pages} page(s)", client.requests[2][-1].content)
        self.assertIn(_tail_page(body), client.requests[2][-1].content)
        self.assertIn(
            f"(page {pages}/{pages})", client.requests[3][-1].content
        )
        self.assertIn("-TAIL-chat-text", client.requests[3][-1].content)


if __name__ == "__main__":
    unittest.main()
