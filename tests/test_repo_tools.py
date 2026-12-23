from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from forgel.layout import ProjectLayout
from forgel.repo_tools import execute_repo_action, read_text_page


class RepoToolsOutputTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.layout = ProjectLayout(root=self.root, kind="legacy")
        self.repo = self.layout.repo_path("main")
        self.repo.mkdir(parents=True)
        self.repos = [{"id": "main"}]

    def _action(self, **action: object) -> str:
        return execute_repo_action(
            self.layout, self.repos, {"action": "x", **action}
        )

    def test_a_long_line_is_delivered_whole(self) -> None:
        tail = "-LONG-LINE-TAIL"
        path = self.repo / "long.txt"
        path.write_text(
            "BEGIN-" + ("a" * 250_000) + tail + "\n", encoding="utf-8"
        )
        text = read_text_page(path, 1, 10, display="long.txt")
        self.assertIn("lines 1-1 of 1", text)
        self.assertIn(tail, text)
        self.assertNotIn("truncated", text)

    def test_list_files_returns_every_entry(self) -> None:
        for index in range(205):
            (self.repo / f"file_{index:03d}.txt").write_text(
                "x", encoding="utf-8"
            )
        text = self._action(action="list_files", path=".")
        self.assertIn("file_000.txt", text)
        self.assertIn("file_204.txt", text)
        self.assertNotIn("truncated", text)

    def test_search_files_returns_every_match_and_full_lines(self) -> None:
        tail = "-LONG-SEARCH-TAIL"
        lines = [f"match line {index}" for index in range(110)]
        lines.append("match " + ("m" * 500) + tail)
        (self.repo / "many.txt").write_text(
            "\n".join(lines) + "\n", encoding="utf-8"
        )
        text = self._action(
            action="search_files", pattern="match", path="many.txt"
        )
        self.assertIn("match line 0", text)
        self.assertIn("match line 109", text)
        self.assertIn(tail, text)
        self.assertNotIn("truncated", text)


if __name__ == "__main__":
    unittest.main()
