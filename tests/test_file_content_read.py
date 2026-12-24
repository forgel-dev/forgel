from __future__ import annotations

import hashlib
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from forgel.coding_agent import CodingAgent, _context_page, _prompt_observation
from forgel.config import Settings
from forgel.context_window import PAGE_CHARS, Item
from forgel.layout import ProjectLayout
from forgel.model import ScriptedModelClient
from forgel.repo_tools import (
    READ_DEFAULT_LINES,
    execute_repo_action,
    read_text_page,
)
from forgel.task_review import (
    _REVIEW_RESEARCH_ACTIONS,
    _review_observation,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
MANIFEST = [{"id": "main", "role": "application"}]


def _read_only(layout: ProjectLayout, path: Path) -> str:
    return execute_repo_action(
        layout,
        MANIFEST,
        {"action": "read_file", "path": path.name},
    )


def _pages_from_read(layout: ProjectLayout, path: Path) -> list[str]:
    """Follow the continuation a read-only file read reports."""

    results: list[str] = []
    action: dict[str, object] = {
        "action": "read_file",
        "path": path.name,
    }
    seen: set[int] = set()
    while True:
        result = execute_repo_action(layout, MANIFEST, action)
        results.append(result)
        match = re.search(r"page=(\d+)", result)
        if not match:
            return results
        wanted = int(match.group(1))
        if wanted in seen:
            raise AssertionError("the continuation did not advance")
        seen.add(wanted)
        offset = re.search(r"offset=(\d+)", result)
        limit = re.search(r"limit=(\d+)", result)
        action = {
            "action": "read_file",
            "path": path.name,
            "page": wanted,
        }
        if offset:
            action["offset"] = int(offset.group(1))
        if limit:
            action["limit"] = int(limit.group(1))


def _pages_from_reviewer(
    layout: ProjectLayout, path: Path
) -> list[str]:
    """Follow the continuation the reviewer's read action reports."""

    results: list[str] = []
    arguments: dict[str, object] = {"path": path.name}
    seen: set[int] = set()
    while True:
        result = _review_observation(
            layout,
            {"id": "task-1", "title": "read"},
            "read_file",
            arguments,
        )
        results.append(result)
        match = re.search(r"page=(\d+)", result)
        if not match:
            return results
        wanted = int(match.group(1))
        if wanted in seen:
            raise AssertionError("the reviewer continuation did not advance")
        seen.add(wanted)
        offset = re.search(r"offset=(\d+)", result)
        limit = re.search(r"limit=(\d+)", result)
        arguments = {"path": path.name, "page": wanted}
        if offset:
            arguments["offset"] = int(offset.group(1))
        if limit:
            arguments["limit"] = int(limit.group(1))


def _line_chunks(
    pages: list[str], working: bool = False
) -> tuple[dict[int, str], list[tuple[int, int, int]]]:
    chunks: dict[int, str] = {}
    extents: list[tuple[int, int, int]] = []
    for page in pages:
        lines = page.splitlines()
        index = 1 if working else 0
        if working:
            if not lines[0].startswith("sha256:"):
                raise AssertionError(f"missing digest line: {lines[0]}")
        header = lines[index]
        extent = re.search(r"lines (\d+)-(\d+) of (\d+)", header)
        if extent is None:
            raise AssertionError(f"missing stated extent: {header}")
        first, last, total = (int(value) for value in extent.groups())
        extents.append((first, last, total))
        for line in lines[index + 1 :]:
            if line.startswith("... "):
                continue
            match = re.match(r"^(\d+)\| (.*)$", line)
            if match is None:
                raise AssertionError(f"unnumbered content line: {line!r}")
            number = int(match.group(1))
            chunks[number] = chunks.get(number, "") + match.group(2)
    return chunks, extents


def _working_pages(
    agent: CodingAgent,
    layout: ProjectLayout,
    repo: Path,
    path: Path,
) -> list[str]:
    """Follow the continuation the working agent's read reports."""

    results: list[str] = []
    action: dict[str, object] = {
        "action": "read_file",
        "path": path.name,
    }
    seen: set[int] = {1}
    while True:
        result, _ = agent._execute(layout, repo, action, set())
        results.append(result)
        match = re.search(r"page=(\d+)", result)
        if not match:
            return results
        wanted = int(match.group(1))
        if wanted in seen:
            raise AssertionError("the working continuation did not advance")
        seen.add(wanted)
        offset = re.search(r"offset=(\d+)", result)
        limit = re.search(r"limit=(\d+)", result)
        action = {
            "action": "read_file",
            "path": path.name,
            "page": wanted,
        }
        if offset:
            action["offset"] = int(offset.group(1))
        if limit:
            action["limit"] = int(limit.group(1))


class FileContentReadTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.layout = ProjectLayout(root=self.root, kind="legacy")
        self.repo = self.root / "main"
        self.repo.mkdir()
        self.settings = Settings(
            home=self.root,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
        )

    def test_a_long_line_is_obtainable_page_by_page_end_included(self) -> None:
        body = (
            "START-"
            + "x" * 9_000
            + "-MIDDLE-"
            + "y" * 9_000
            + "-END"
        )
        path = self.repo / "long.txt"
        path.write_text(body, encoding="utf-8")

        page = 1
        results: list[str] = []
        seen: set[int] = set()
        while True:
            result = read_text_page(
                path,
                1,
                READ_DEFAULT_LINES,
                display="long.txt",
                page=page,
            )
            results.append(result)
            self.assertNotIn("line truncated", result)
            self.assertNotIn("unavailable", result.lower())
            self.assertRegex(
                result.splitlines()[0], r"^long\.txt: lines 1-1 of 1"
            )
            match = re.search(r"page=(\d+)", result)
            if match is None:
                break
            page = int(match.group(1))
            self.assertNotIn(page, seen)
            seen.add(page)

        self.assertGreater(len(results), 1)
        chunks, extents = _line_chunks(results)
        self.assertEqual(list(chunks), [1])
        self.assertEqual(chunks[1], body)
        self.assertTrue(results[0].splitlines()[1].startswith("0001| START-"))
        last_body = [
            line for line in results[-1].splitlines() if line.startswith("0001| ")
        ]
        self.assertTrue(last_body and last_body[-1].endswith("END"))
        for first, last, total in extents:
            self.assertEqual((first, last, total), (1, 1, 1))
        for result in results:
            content = [
                line
                for line in result.splitlines()
                if not line.startswith("... ")
                and not result.splitlines()[0] == line
            ]
            self.assertLessEqual(
                sum(len(line) for line in content) + max(0, len(content) - 1),
                PAGE_CHARS,
            )

    def test_numbering_and_extent_stay_correct_when_pages_split_a_line(
        self,
    ) -> None:
        long_line = "L" * 20_000 + "-LONG-END"
        body = "alpha\n" + long_line + "\nomega\n"
        path = self.repo / "mixed.txt"
        path.write_text(body, encoding="utf-8")

        pages = _pages_from_read(self.layout, path)
        self.assertGreater(len(pages), 2)
        chunks, extents = _line_chunks(pages)
        self.assertEqual(chunks[1], "alpha")
        self.assertEqual(chunks[2], long_line)
        self.assertEqual(chunks[3], "omega")
        for first, last, total in extents:
            self.assertLessEqual(first, last)
            self.assertEqual(total, 3)
        split_pages = [
            page
            for page in pages
            if page.splitlines()[1].startswith("0002| ")
        ]
        self.assertGreaterEqual(len(split_pages), 2)
        self.assertTrue(any("omega" in page for page in pages[-1:]))
        self.assertNotIn("line truncated", "".join(pages))
        self.assertTrue(pages[-1].splitlines()[-1].startswith("0003| omega")
                        or "0003| omega" in pages[-1])

    def test_read_only_roles_get_the_same_complete_content_as_working_role(
        self,
    ) -> None:
        long_line = "A" * 12_000 + "-OVERLONG-END"
        body = "first\n" + long_line + "\nlast\n"
        path = self.repo / "same.txt"
        path.write_text(body, encoding="utf-8")

        agent = CodingAgent(
            self.settings,
            None,  # type: ignore[arg-type]
            ScriptedModelClient([]),
        )
        working_pages = _working_pages(
            agent, self.layout, self.repo, path
        )
        self.assertGreater(len(working_pages), 1)
        working_chunks, _ = _line_chunks(working_pages, working=True)
        self.assertEqual(working_chunks[1], "first")
        self.assertEqual(working_chunks[2], long_line)
        self.assertEqual(working_chunks[3], "last")
        self.assertTrue(working_chunks[2].endswith("-OVERLONG-END"))
        for page in working_pages:
            content = [
                line
                for line in page.splitlines()[1:]
                if not line.startswith("... ")
                and not line.startswith("same.txt: ")
            ]
            self.assertLessEqual(
                sum(len(line) for line in content) + max(0, len(content) - 1),
                PAGE_CHARS,
            )

        read_only_pages = _pages_from_read(self.layout, path)
        read_only_chunks, _ = _line_chunks(read_only_pages)
        self.assertEqual(working_chunks, read_only_chunks)

        (self.root / "project.json").write_text(
            '{"repos": [{"id": "main", "role": "application", '
            '"provider": "local"}]}',
            encoding="utf-8",
        )
        reviewer_pages = _pages_from_reviewer(self.layout, path)
        reviewer_chunks, _ = _line_chunks(reviewer_pages)
        self.assertEqual(working_chunks, reviewer_chunks)
        self.assertTrue(reviewer_chunks[2].endswith("-OVERLONG-END"))

        declared = {
            action.name: action.properties
            for action in _REVIEW_RESEARCH_ACTIONS
        }
        self.assertIn("page", declared["read_file"])
        for pages in (working_pages, read_only_pages, reviewer_pages):
            self.assertNotIn("line truncated", "".join(pages))

    def test_a_file_that_fits_one_page_arrives_whole(self) -> None:
        path = self.repo / "small.txt"
        path.write_text("one\ntwo\nthree\n", encoding="utf-8")
        expected = read_text_page(
            path, 1, 2000, display="small.txt"
        )
        self.assertEqual(_read_only(self.layout, path), expected)
        self.assertIn("lines 1-3 of 3", expected)
        self.assertIn("0001| one", expected)
        self.assertIn("0003| three", expected)
        self.assertNotIn("page=", expected)
        self.assertNotIn("more exists", expected)

        digest = hashlib.sha256(path.read_bytes()).hexdigest()[:16]
        agent = CodingAgent(
            self.settings,
            None,  # type: ignore[arg-type]
            ScriptedModelClient([]),
        )
        working, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "read_file", "path": path.name},
            set(),
        )
        self.assertTrue(working.startswith(f"sha256:{digest}\n"))
        self.assertEqual(working.split("\n", 1)[1], expected)

    def test_a_file_content_observation_is_delivered_paged_and_complete(
        self,
    ) -> None:
        body = "BEGIN-" + "z" * 7_966 + "-TAIL-MARKER"
        self.assertLessEqual(len(body) + 6, PAGE_CHARS)
        path = self.repo / "obs.txt"
        path.write_text(body, encoding="utf-8")
        agent = CodingAgent(
            self.settings,
            None,  # type: ignore[arg-type]
            ScriptedModelClient([]),
        )
        observation, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "read_file", "path": path.name},
            set(),
        )
        self.assertIn(body, observation)
        self.assertNotIn("page=", observation)
        pages = Item("obs-1", "the observation of this step", observation).pages
        self.assertGreaterEqual(pages, 2)
        delivered = _prompt_observation("read_file", observation, "obs-1")
        self.assertIn("BEGIN-", delivered)
        self.assertIn("-TAIL-MARKER", delivered)
        self.assertIn(f"{len(observation)} chars", delivered)
        self.assertIn(f"{pages} page(s)", delivered)
        self.assertIn("context_page", delivered)
        self.assertIn('"key": "obs-1"', delivered)

        entries = [
            {
                "step": 1,
                "action": "read_file",
                "observation": observation,
            }
        ]
        joined = ""
        for number in range(1, pages + 1):
            page = _context_page(entries, "obs-1", number)
            self.assertIn(
                f"### obs-1 — step 1 read_file observation "
                f"(page {number}/{pages})",
                page,
            )
            joined += page.split("\n", 1)[1]
        self.assertEqual(joined, observation)
        self.assertIn(body, joined)
        self.assertTrue(joined.splitlines()[-1].endswith("-TAIL-MARKER"))

    def test_page_requests_do_not_repeat_the_read_and_versions_are_stable(
        self,
    ) -> None:
        body = "HEAD-" + "q" * 7_950 + "-END"
        self.assertLessEqual(len(body) + 6, PAGE_CHARS)
        path = self.repo / "stable.txt"
        path.write_text(body, encoding="utf-8")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()[:16]
        agent = CodingAgent(
            self.settings,
            None,  # type: ignore[arg-type]
            ScriptedModelClient([]),
        )
        with (
            mock.patch.object(
                Path, "read_bytes", autospec=True, wraps=Path.read_bytes
            ) as byte_reads,
            mock.patch.object(
                Path, "read_text", autospec=True, wraps=Path.read_text
            ) as text_reads,
        ):
            first, _ = agent._execute(
                self.layout,
                self.repo,
                {"action": "read_file", "path": path.name},
                set(),
            )
            second, _ = agent._execute(
                self.layout,
                self.repo,
                {"action": "read_file", "path": path.name},
                set(),
            )
            self.assertEqual(first, second)
            self.assertTrue(first.startswith(f"sha256:{digest}\n"))
            observation_pages = Item(
                "obs-1", "the observation of this step", first
            ).pages
            self.assertGreaterEqual(observation_pages, 2)
            entries = [
                {
                    "step": 1,
                    "action": "read_file",
                    "observation": first,
                }
            ]
            before_bytes = byte_reads.call_count
            before_text = text_reads.call_count
            joined = ""
            for number in range(1, observation_pages + 1):
                page = _context_page(entries, "obs-1", number)
                joined += page.split("\n", 1)[1]
            self.assertEqual(joined, first)
            self.assertEqual(byte_reads.call_count, before_bytes)
            self.assertEqual(text_reads.call_count, before_text)
        path.write_text(body + "CHANGED", encoding="utf-8")
        changed, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "read_file", "path": path.name},
            set(),
        )
        self.assertNotEqual(
            changed.splitlines()[0], first.splitlines()[0]
        )


if __name__ == "__main__":
    unittest.main()
