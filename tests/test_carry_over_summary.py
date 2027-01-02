from __future__ import annotations

import re
import tempfile
import unittest
from pathlib import Path

from forgel import settings as settings_store
from forgel.carry_over import carry_over_summary
from forgel.context_window import CONTEXT_ACTION, PAGE_CHARS, ContextWindow

KEY = re.compile(r"condensed-[0-9a-f]{12}")

STATE = (
    "# Session State: the superseded work\n\n"
    "- Task: `old-task`\n"
    "- Session: 2\n"
    "- Status: in progress\n\n"
    "## Actions\n\n"
    "- edited calc.py\n"
    "- ran the unit tests\n\n"
    "## Last Test Outcome\n\n"
    "failed: python -m unittest\n\n"
    "## Failing Check\n\n"
    "python -m unittest\n\n"
    "## Next Step\n\n"
    "- finish tests/test_calc.py\n"
)


def _key(text: str) -> str:
    found = KEY.search(text)
    if found is None:
        raise AssertionError(f"no stored key named in: {text[:400]}")
    return found.group(0)


class CarryOverSummaryTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        use = settings_store.use_home(Path(self._tmp.name))
        use.__enter__()
        self.addCleanup(use.__exit__, None, None, None)

    def _huge_record(self) -> dict[str, object]:
        return {
            "from_tasks": ["old-task", "older-task"],
            "files": ["calc.py", "tests/test_calc.py"],
            "spec": "SPEC-BEGIN\n"
            + ("Earlier requirement text.\n" * 60_000)
            + "SPEC-END\n",
            "state": STATE,
            "diff": "DIFF-BEGIN\n"
            + ("diff line of the earlier work\n" * 120_000)
            + "DIFF-END\n",
        }

    def test_a_huge_record_reaches_the_role_as_a_usable_summary(self) -> None:
        record = self._huge_record()
        summary = carry_over_summary(record)
        self.assertIn("old-task", summary)
        self.assertIn("older-task", summary)
        self.assertIn("calc.py", summary)
        self.assertIn("tests/test_calc.py", summary)
        self.assertIn("edited calc.py", summary)
        self.assertIn("ran the unit tests", summary)
        self.assertIn("in progress", summary)
        self.assertIn("finish tests/test_calc.py", summary)
        self.assertIn("python -m unittest", summary)
        self.assertNotIn("diff line of the earlier work\n" * 20, summary)
        self.assertNotIn("Earlier requirement text.\n" * 20, summary)
        self.assertIn("DIFF-BEGIN", summary)
        self.assertIn("DIFF-END", summary)
        self.assertIn(f"{len(str(record['diff']))} chars", summary)
        key = _key(summary)
        self.assertIn(CONTEXT_ACTION.replace("<item key>", key), summary)
        stored = ContextWindow([])
        whole = "\n\n".join(
            [
                "## Superseded specification\n" + str(record["spec"]),
                "## Recorded state\n" + STATE,
                "## Current diff\n" + str(record["diff"]),
            ]
        )
        self.assertIn("SPEC-BEGIN", stored.read(key, 1))
        pages = (len(whole) + PAGE_CHARS - 1) // PAGE_CHARS
        self.assertTrue(stored.read(key, pages).endswith("DIFF-END\n"))

    def test_a_later_replan_handover_gets_the_same_summary(self) -> None:
        summary = carry_over_summary(
            {
                "from_tasks": ["source-task"],
                "files": ["page.py"],
                "diff": "DIFF-BEGIN\n"
                + ("escalated change line\n" * 60_000)
                + "DIFF-END\n",
            }
        )
        self.assertIn("source-task", summary)
        self.assertIn("page.py", summary)
        self.assertNotIn("escalated change line\n" * 20, summary)
        self.assertIn("DIFF-END", summary)
        self.assertIn("Carried files", summary)
        self.assertIn("condensed-", summary)
        self.assertIn("context_page", summary)

    def test_a_short_record_is_shown_as_recorded(self) -> None:
        summary = carry_over_summary(
            {
                "from_tasks": ["old"],
                "files": ["carry.py"],
                "spec": "OLD-SPEC",
                "state": "OLD-STATE",
                "diff": "OLD-DIFF",
            }
        )
        for text in ("OLD-SPEC", "OLD-STATE", "OLD-DIFF", "carry.py"):
            self.assertIn(text, summary)
        self.assertNotIn("condensed-", summary)

    def test_an_empty_record_produces_no_summary(self) -> None:
        self.assertEqual(carry_over_summary(None), "")
        self.assertEqual(carry_over_summary({}), "")

    def test_the_stated_page_count_counts_the_stored_text(self) -> None:
        spec = "s" * PAGE_CHARS
        summary = carry_over_summary(
            {"from_tasks": ["old"], "files": ["a.py"], "spec": spec}
        )
        stored = "## Superseded specification\n" + spec
        pages = (len(stored) + PAGE_CHARS - 1) // PAGE_CHARS
        self.assertEqual(pages, 2)
        self.assertIn(f"{pages} page(s)", summary)
        reader = ContextWindow([])
        key = _key(summary)
        self.assertTrue(reader.has(key))
        self.assertEqual(
            reader.read(key, pages).split("\n", 1)[1],
            stored[(pages - 1) * PAGE_CHARS :],
        )


if __name__ == "__main__":
    unittest.main()
