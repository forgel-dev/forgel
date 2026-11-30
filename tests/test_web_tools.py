from __future__ import annotations

import unittest
from unittest.mock import patch

from forgel import repo_tools, web_tools


class _Response:
    def __init__(
        self,
        body: str,
        content_type: str = "text/html",
        url: str = "https://example.com/",
    ) -> None:
        self._body = body.encode("utf-8")
        self.headers = {"Content-Type": content_type}
        self._url = url

    def __enter__(self) -> "_Response":
        return self

    def __exit__(self, *exc_info: object) -> None:
        return None

    def read(self, size: int = -1) -> bytes:
        return self._body if size < 0 else self._body[:size]

    def geturl(self) -> str:
        return self._url


class WebToolsTest(unittest.TestCase):
    def test_search_returns_title_url_and_snippet(self) -> None:
        page = (
            '<a class="result__a" '
            'href="//duckduckgo.com/l/?uddg=https%3A%2F%2Fdocs.example'
            '%2Fclaude">Claude docs</a>'
            '<a class="result__snippet">A coding agent.</a>'
        )

        def opener(_request, timeout=None):
            return _Response(page)

        results = web_tools.search_web("claude code", opener=opener)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["url"], "https://docs.example/claude")
        self.assertEqual(results[0]["title"], "Claude docs")
        self.assertIn("coding agent", results[0]["snippet"])

    def test_fetch_strips_html_and_keeps_the_source(self) -> None:
        page = (
            "<html><title>Docs</title><body><script>bad()</script>"
            "<p>Hello world</p></body></html>"
        )

        def opener(_request, timeout=None):
            return _Response(
                page, url="https://93.184.216.34/docs"
            )

        text = web_tools.fetch_web(
            "https://93.184.216.34/docs", opener=opener
        )
        self.assertIn("Hello world", text)
        self.assertNotIn("bad()", text)
        self.assertIn("93.184.216.34", text)
        self.assertIn("untrusted evidence", text)

    def test_private_hosts_are_refused(self) -> None:
        with self.assertRaises(web_tools.WebError):
            web_tools.fetch_web("http://127.0.0.1/")

    def test_repo_action_routes_web_search(self) -> None:
        with patch(
            "forgel.repo_tools.search_web",
            return_value=[
                {
                    "title": "T",
                    "url": "https://e.test",
                    "snippet": "S",
                }
            ],
        ):
            text = repo_tools.execute_repo_action(
                None, [], {"action": "web_search", "query": "q"}
            )
        self.assertIn("https://e.test", text)
        self.assertIn("untrusted evidence", text)

    def test_repo_action_routes_web_fetch(self) -> None:
        with patch(
            "forgel.repo_tools.fetch_web",
            return_value="URL: https://e.test\n\nbody",
        ):
            text = repo_tools.execute_repo_action(
                None,
                [],
                {"action": "web_fetch", "url": "https://e.test"},
            )
        self.assertIn("body", text)
