"""A broken model key/endpoint pair explained from real model calls."""

from __future__ import annotations

import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest.mock import patch

from forgel import model
from forgel.model import (
    ModelConfig,
    ModelError,
    ModelMessage,
    ModelUnavailable,
    OpenAICompatibleClient,
)
from tests.model_endpoint_stub import LocalModelEndpoint

PAIR_PHRASE = "model key and endpoint pair does not work"
SPECIFIED_PHRASE = "one of the two is specified incorrectly"


class BrokenPairFromRealEndpointTest(unittest.TestCase):
    """AC-4, AC-5 and AC-10: real requests through the unaltered request path."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name) / "home"
        self.home.mkdir()

    def _client(self, env: dict[str, str]):
        client = model.build_model_client(self.home, env, watch=False)
        self.assertIsNotNone(client)
        return client

    def test_a_real_credential_refusal_is_explained_and_attempted_once(
        self,
    ) -> None:
        with LocalModelEndpoint(expected_key="local-key") as endpoint:
            client = self._client(
                {
                    "FORGEL_MODEL_API_KEY": "wrong-key",
                    "FORGEL_MODEL_BASE_URL": endpoint.base_url,
                }
            )
            with self.assertRaises(ModelError) as raised:
                client.complete([ModelMessage("user", "hello")])
        error = raised.exception
        text = str(error)
        self.assertNotIsInstance(error, ModelUnavailable)
        self.assertIn(PAIR_PHRASE, text)
        self.assertIn(SPECIFIED_PHRASE, text)
        self.assertIn("model.api_key", text)
        self.assertIn("models.base_url", text)
        self.assertIn(endpoint.base_url, text)
        self.assertIn("refused the presented credential", text)
        self.assertNotIn("wrong-key", text)
        self.assertEqual(len(endpoint.requests), 1)
        request = endpoint.requests[0]
        self.assertEqual(request["path"], "/v1/chat/completions")
        self.assertEqual(request["authorization"], "Bearer wrong-key")
        self.assertEqual(request["payload"]["model"], model.DEFAULT_MODEL)
        self.assertEqual(
            request["payload"]["messages"],
            [{"role": "user", "content": "hello"}],
        )

    def test_a_real_address_serving_no_model_is_explained(
        self,
    ) -> None:
        with LocalModelEndpoint(expected_key="local-key") as endpoint:
            client = self._client(
                {
                    "FORGEL_MODEL_API_KEY": "local-key",
                    "FORGEL_MODEL_BASE_URL": endpoint.wrong_base_url,
                }
            )
            with self.assertRaises(ModelError) as raised:
                client.complete([ModelMessage("user", "hello")])
        error = raised.exception
        text = str(error)
        self.assertNotIsInstance(error, ModelUnavailable)
        self.assertIn(PAIR_PHRASE, text)
        self.assertIn(SPECIFIED_PHRASE, text)
        self.assertIn("model.api_key", text)
        self.assertIn("models.base_url", text)
        self.assertIn(endpoint.wrong_base_url, text)
        self.assertIn("does not serve a model", text)
        self.assertNotIn("local-key", text)
        self.assertEqual(len(endpoint.requests), 1)
        self.assertEqual(
            endpoint.requests[0]["authorization"], "Bearer local-key"
        )

    def test_the_streamed_request_explains_the_broken_pair_once(self) -> None:
        with LocalModelEndpoint(expected_key="local-key") as endpoint:
            client = self._client(
                {
                    "FORGEL_MODEL_API_KEY": "wrong-key",
                    "FORGEL_MODEL_BASE_URL": endpoint.base_url,
                }
            )
            with self.assertRaises(ModelError) as raised:
                list(client.stream([ModelMessage("user", "hello")]))
        text = str(raised.exception)
        self.assertIn(PAIR_PHRASE, text)
        self.assertNotIn("wrong-key", text)
        self.assertEqual(len(endpoint.requests), 1)

    def test_the_corrected_pair_reaches_the_model_after_a_failure(self) -> None:
        with LocalModelEndpoint(expected_key="local-key") as endpoint:
            wrong = self._client(
                {
                    "FORGEL_MODEL_API_KEY": "wrong-key",
                    "FORGEL_MODEL_BASE_URL": endpoint.base_url,
                }
            )
            with self.assertRaises(ModelError):
                wrong.complete([ModelMessage("user", "hello")])
            corrected = self._client(
                {
                    "FORGEL_MODEL_API_KEY": "local-key",
                    "FORGEL_MODEL_BASE_URL": endpoint.base_url,
                }
            )
            answer = corrected.complete([ModelMessage("user", "hello")])
        self.assertEqual(answer, "stub answer")
        self.assertEqual(len(endpoint.requests), 2)
        self.assertEqual(
            endpoint.requests[1]["authorization"], "Bearer local-key"
        )

    def test_the_key_never_appears_when_the_address_contains_it(self) -> None:
        secret = "sk-in-address-12345"
        with LocalModelEndpoint(expected_key="local-key") as endpoint:
            base_url = endpoint.base_url + "?key=" + secret
            client = OpenAICompatibleClient(
                ModelConfig(base_url=base_url, api_key=secret)
            )
            with self.assertRaises(ModelError) as raised:
                client.complete([ModelMessage("user", "hello")])
        text = str(raised.exception)
        self.assertIn(PAIR_PHRASE, text)
        self.assertNotIn(secret, text)
        self.assertIn("***", text)
        self.assertEqual(len(endpoint.requests), 1)


class UnusableAddressTest(unittest.TestCase):
    """AC-6: a present key with no usable address is not 'no model'."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name) / "home"
        self.home.mkdir()

    def test_a_present_key_with_an_unusable_address_explains_the_pair(
        self,
    ) -> None:
        client = model.build_model_client(
            self.home,
            {
                "FORGEL_MODEL_API_KEY": "sk-present-key",
                "FORGEL_MODEL_BASE_URL": "ftp://bad.example/v1",
            },
            watch=False,
        )
        self.assertIsNotNone(client)
        assert client is not None
        with self.assertRaises(ModelError) as raised:
            client.complete([ModelMessage("user", "hello")])
        text = str(raised.exception)
        self.assertNotIsInstance(raised.exception, ModelUnavailable)
        self.assertIn(PAIR_PHRASE, text)
        self.assertIn("model.api_key", text)
        self.assertIn("models.base_url", text)
        self.assertIn("missing or not a usable address", text)
        self.assertNotIn("no model is configured", text)
        self.assertNotIn("sk-present-key", text)

    def test_an_absent_or_malformed_address_is_not_reported_as_no_model(
        self,
    ) -> None:
        for address in ("", "not-an-address", "http://"):
            with self.subTest(address=address):
                client = OpenAICompatibleClient(
                    ModelConfig(base_url=address, api_key="sk-present-key")
                )
                with self.assertRaises(ModelError) as raised:
                    client.complete([ModelMessage("user", "hello")])
                text = str(raised.exception)
                self.assertIn(PAIR_PHRASE, text)
                self.assertIn("model.api_key", text)
                self.assertIn("models.base_url", text)
                self.assertIn("missing or not a usable address", text)
                self.assertNotIn("sk-present-key", text)

    def test_a_stored_empty_address_is_not_reported_as_no_model(
        self,
    ) -> None:
        (self.home / "config.toml").write_text(
            '[models]\nbase_url = ""\n', encoding="utf-8"
        )
        client = model.build_model_client(
            self.home,
            {"FORGEL_MODEL_API_KEY": "sk-present-key"},
            watch=False,
        )
        self.assertIsNotNone(client)
        assert client is not None
        with self.assertRaises(ModelError) as raised:
            client.complete([ModelMessage("user", "hello")])
        text = str(raised.exception)
        self.assertIn(PAIR_PHRASE, text)
        self.assertIn("models.base_url", text)
        self.assertIn("missing or not a usable address", text)


class OtherFailureWordingTest(unittest.TestCase):
    """AC-8: failures outside the pair keep their wording and retry policy."""

    def _client(self, opener, retries: int = 2):
        return OpenAICompatibleClient(
            ModelConfig(
                base_url="https://example.test/v1",
                api_key="secret-key",
                retries=retries,
                retry_backoff=(0, 0, 0),
            ),
            opener=opener,
        )

    def test_a_temporary_service_failure_keeps_its_retries_and_wording(
        self,
    ) -> None:
        calls: list[int] = []

        def opener(_request, timeout=None):
            calls.append(1)
            raise urllib.error.HTTPError(
                "https://example.test", 503, "Unavailable", {}, None
            )

        client = self._client(opener)
        with patch("forgel.model.time.sleep"):
            with self.assertRaises(ModelError) as raised:
                client.complete([ModelMessage("user", "hi")])
        text = str(raised.exception)
        self.assertEqual(len(calls), 3)
        self.assertEqual(
            text, "model request failed after 3 attempt(s): HTTP 503"
        )
        self.assertNotIn(PAIR_PHRASE, text)

    def test_a_bad_request_keeps_its_single_attempt_and_wording(self) -> None:
        calls: list[int] = []

        def opener(_request, timeout=None):
            calls.append(1)
            raise urllib.error.HTTPError(
                "https://example.test", 400, "Bad Request", {}, None
            )

        client = self._client(opener)
        with self.assertRaises(ModelError) as raised:
            client.complete([ModelMessage("user", "hi")])
        text = str(raised.exception)
        self.assertEqual(len(calls), 1)
        self.assertEqual(
            text, "model request failed after 1 attempt(s): HTTP 400"
        )
        self.assertNotIn(PAIR_PHRASE, text)

    def test_existing_redaction_stays_in_force_for_other_failures(
        self,
    ) -> None:
        def opener(_request, timeout=None):
            raise urllib.error.URLError(
                "the connection to secret-key was refused"
            )

        client = self._client(opener, retries=0)
        with patch("forgel.model.time.sleep"):
            with self.assertRaises(ModelError) as raised:
                client.complete([ModelMessage("user", "hi")])
        text = str(raised.exception)
        self.assertNotIn("secret-key", text)
        self.assertIn("***", text)


if __name__ == "__main__":
    unittest.main()
