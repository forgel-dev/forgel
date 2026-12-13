from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from forgel import conversation
from forgel.layout import ProjectLayout


class ConversationStreamTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.layout = ProjectLayout.detect(self.root)

    def test_one_stream_ignores_client_sessions(self) -> None:
        conversation.append(self.layout, "user", "one", session="a")
        conversation.append(self.layout, "assistant", "two", session="b")
        rows = conversation.history(self.layout)
        self.assertEqual([row["text"] for row in rows], ["one", "two"])

    def test_window_is_recent_and_pages_reach_earlier(self) -> None:
        for index in range(30):
            conversation.append(
                self.layout, "user", f"message-{index}-" + "x" * 500
            )
        window = conversation.dialogue(self.layout, chars=3_000)
        self.assertLess(len(window), 30)
        first = int(window[0]["seq"])
        rows, page_first = conversation.page(
            self.layout, first, chars=3_000
        )
        self.assertTrue(rows)
        self.assertLess(page_first, first)
        self.assertLess(int(rows[-1]["seq"]), first)

    def test_context_has_summary_and_a_page_manifest(self) -> None:
        conversation.append(self.layout, "user", "EARLIER-MARKER")
        conversation.append(self.layout, "assistant", "ANSWER-MARKER")
        conversation.save_state(
            self.layout, {"summary": "SUMMARY-MARKER", "compacted": 0}
        )
        text = conversation.context(self.layout)
        self.assertIn("SUMMARY-MARKER", text)
        self.assertIn("EARLIER-MARKER", text)
        self.assertIn("conversation_page", text)
        first = int(conversation.dialogue(self.layout)[0]["seq"])
        request = json.dumps(
            {"action": "conversation_page", "before_seq": first}
        )
        self.assertEqual(conversation.page_request(request), first)
        self.assertIn(
            "No earlier messages.",
            conversation.page_reply(self.layout, first),
        )

    def test_migration_imports_the_legacy_stream_once(self) -> None:
        legacy = self.root / ".forgel" / "conversations"
        legacy.mkdir(parents=True)
        (legacy / "0.jsonl").write_text(
            json.dumps(
                {
                    "role": "user",
                    "text": "LEGACY-USER",
                    "at": "2026-01-01T00:00:00+00:00",
                }
            )
            + "\n"
            + json.dumps(
                {
                    "role": "tool",
                    "text": "TOOL-MARKER",
                    "at": "2026-01-01T00:00:01+00:00",
                    "tool": "read_file",
                    "path": "x",
                }
            )
            + "\n"
            + json.dumps(
                {
                    "role": "assistant",
                    "text": "LEGACY-ASSISTANT",
                    "at": "2026-01-01T00:00:02+00:00",
                }
            )
            + "\n",
            encoding="utf-8",
        )
        (legacy / "0.session.json").write_text(
            json.dumps({"summary": "LEGACY-SUMMARY", "compacted": 1}),
            encoding="utf-8",
        )
        rows = conversation.history(self.layout)
        self.assertEqual(
            [row["text"] for row in rows],
            ["LEGACY-USER", "TOOL-MARKER", "LEGACY-ASSISTANT"],
        )
        state = conversation.load_state(self.layout)
        self.assertEqual(state["summary"], "LEGACY-SUMMARY")
        text = conversation.context(self.layout)
        self.assertIn("LEGACY-USER", text)
        self.assertNotIn("TOOL-MARKER", text)
        conversation.append(self.layout, "user", "AFTER-MIGRATION")
        self.assertEqual(
            conversation.history(self.layout)[-1]["text"],
            "AFTER-MIGRATION",
        )


if __name__ == "__main__":
    unittest.main()
