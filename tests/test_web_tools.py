from __future__ import annotations

import json
import unittest
from types import SimpleNamespace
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

    def test_fetch_delivers_the_whole_page_including_the_tail(self) -> None:
        tail = "-FETCH-TAIL-MARKER"
        page = "<html><body><p>BEGIN" + (
            "w" * (web_tools.MAX_FETCH_CHARS + 5_000)
        ) + tail + "</p></body></html>"

        def opener(_request, timeout=None):
            return _Response(page, url="https://93.184.216.34/long")

        text = web_tools.fetch_web(
            "https://93.184.216.34/long", opener=opener
        )
        self.assertIn("BEGIN", text)
        self.assertIn(tail, text)
        self.assertNotIn("truncated", text)

    def test_private_hosts_are_refused(self) -> None:
        with self.assertRaises(web_tools.WebError):
            web_tools.fetch_web("http://127.0.0.1/")

    def test_repo_action_routes_web_search(self) -> None:
        with patch(
            "forgel.web_tools.search_web",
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
            "forgel.web_tools.fetch_web",
            return_value="URL: https://e.test\n\nbody",
        ):
            text = repo_tools.execute_repo_action(
                None,
                [],
                {"action": "web_fetch", "url": "https://e.test"},
            )
        self.assertIn("body", text)

    def test_repo_action_uses_the_selected_provider(self) -> None:
        class Provider:
            name = "fake"

            def search(self, query, limit=8):
                return [
                    {
                        "title": "Native",
                        "url": "https://native.test",
                        "snippet": "native result",
                    }
                ]

            def fetch(self, url):
                return "native body"

        text = repo_tools.execute_repo_action(
            None,
            [],
            {"action": "web_search", "query": "q"},
            Provider(),
        )
        self.assertIn("https://native.test", text)


class DeepSeekProviderTest(unittest.TestCase):
    def _opener(self, captured, body):
        def opener(request, timeout=None):
            captured["url"] = request.full_url
            captured["headers"] = dict(request.header_items())
            captured["body"] = json.loads(
                request.data.decode("utf-8")
            )
            return _Response(
                json.dumps(body), "application/json"
            )

        return opener

    def test_search_uses_the_native_tools_api(self) -> None:
        captured: dict = {}
        provider = web_tools.DeepSeekProvider(
            "https://api.deepseek.com/v1",
            "secret",
            opener=self._opener(
                captured,
                {
                    "results": [
                        {
                            "title": "T",
                            "url": "https://e.test",
                            "snippet": "S",
                            "summary": "Long",
                        }
                    ]
                },
            ),
        )
        results = provider.search("claude code", limit=3)
        self.assertEqual(
            captured["url"],
            "https://api.deepseek.com/v1/tools/search",
        )
        self.assertEqual(
            captured["body"],
            {
                "query": "claude code",
                "count": 3,
                "need_content": False,
            },
        )
        self.assertIn(
            "Bearer secret",
            captured["headers"].get("Authorization", ""),
        )
        self.assertEqual(results[0]["url"], "https://e.test")
        self.assertEqual(results[0]["snippet"], "S")

    def test_fetch_uses_the_native_fetch_api(self) -> None:
        captured: dict = {}
        provider = web_tools.DeepSeekProvider(
            "https://api.deepseek.com",
            "secret",
            opener=self._opener(
                captured,
                {"title": "Docs", "content": "# Hello"},
            ),
        )
        text = provider.fetch("https://e.test/docs")
        self.assertEqual(
            captured["url"],
            "https://api.deepseek.com/v1/tools/fetch",
        )
        self.assertEqual(captured["body"], {"url": "https://e.test/docs"})
        self.assertIn("Hello", text)
        self.assertIn("untrusted evidence", text)

    def test_the_deepseek_profile_selects_the_native_provider(self) -> None:
        client = SimpleNamespace(
            config=SimpleNamespace(
                base_url="https://api.deepseek.com/v1",
                api_key="secret",
            )
        )
        provider = web_tools.provider_for(
            None, "deepseek-flash", client
        )
        self.assertIsInstance(provider, web_tools.DeepSeekProvider)

    def test_other_models_fall_back_to_the_public_web(self) -> None:
        provider = web_tools.provider_for(None, "generic-model")
        self.assertIsInstance(
            provider, web_tools.DuckDuckGoProvider
        )
