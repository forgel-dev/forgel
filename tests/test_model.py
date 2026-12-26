from __future__ import annotations

import http.client
import json
import os
import tempfile
import threading
import time
import unittest
import urllib.error
from pathlib import Path
from unittest.mock import patch

from forgel.model import (
    BridgeModelClient,
    ModelConfig,
    ModelError,
    ModelMessage,
    ModelUnavailable,
    OpenAICompatibleClient,
    ScriptedModelClient,
    UsageCounter,
    answers_supplied_locally,
    build_model_client,
)
from forgel.watchdog import WatchedModelClient


class _Response:
    def __init__(self, body: dict) -> None:
        self._data = json.dumps(body).encode("utf-8")

    def __enter__(self) -> "_Response":
        return self

    def __exit__(self, *exc_info: object) -> None:
        return None

    def read(self) -> bytes:
        return self._data


class _BrokenResponse(_Response):
    def __init__(self) -> None:
        pass

    def read(self) -> bytes:
        raise http.client.IncompleteRead(b"")


class _GarbageResponse(_Response):
    def __init__(self) -> None:
        pass

    def read(self) -> bytes:
        return b"not json"


def _body(content: str = "ok") -> dict:
    return {
        "choices": [{"message": {"content": content}}],
        "usage": {"prompt_tokens": 11, "completion_tokens": 3},
    }


class NativeToolCallTest(unittest.TestCase):
    def test_complete_with_tools_sends_tools_and_parses_calls(self) -> None:
        captured: dict = {}

        def opener(request, timeout=None):
            captured["body"] = json.loads(request.data.decode("utf-8"))
            return _Response(
                {
                    "choices": [
                        {
                            "finish_reason": "tool_calls",
                            "message": {
                                "content": None,
                                "tool_calls": [
                                    {
                                        "id": "call_1",
                                        "type": "function",
                                        "function": {
                                            "name": "read_file",
                                            "arguments": json.dumps(
                                                {"path": "a.py"}
                                            ),
                                        },
                                    }
                                ],
                            },
                        }
                    ],
                    "usage": {
                        "prompt_tokens": 5,
                        "completion_tokens": 2,
                    },
                }
            )

        client = OpenAICompatibleClient(
            ModelConfig(
                base_url="https://example.test/v1",
                api_key="secret-key",
                timeout=1,
                retries=0,
            ),
            opener=opener,
        )
        tools = [
            {
                "type": "function",
                "function": {
                    "name": "read_file",
                    "description": "Read a file",
                    "parameters": {
                        "type": "object",
                        "properties": {"path": {"type": "string"}},
                    },
                },
            }
        ]
        reply = client.complete_with_tools(
            [ModelMessage("user", "hi")], tools, model="m"
        )
        self.assertEqual(len(reply.tool_calls), 1)
        self.assertEqual(reply.tool_calls[0].name, "read_file")
        self.assertEqual(
            json.loads(reply.tool_calls[0].arguments),
            {"path": "a.py"},
        )
        self.assertEqual(captured["body"]["tool_choice"], "auto")
        self.assertEqual(captured["body"]["tools"], tools)
        self.assertEqual(client.last_usage["prompt_tokens"], 5)


class ModelDeadlineTest(unittest.TestCase):
    def _client(self, total_timeout: float) -> OpenAICompatibleClient:
        return OpenAICompatibleClient(
            ModelConfig(
                base_url="https://example.test/v1",
                api_key="secret-key",
                total_timeout=total_timeout,
                retries=0,
            ),
            opener=lambda _request, timeout=None: _Response(
                _body("answered")
            ),
        )

    def test_a_call_without_a_verdict_hits_its_budget(self) -> None:
        client = self._client(0.05)
        client.budget.deadline = time.monotonic() - 1
        with self.assertRaises(ModelUnavailable) as ctx:
            client._timeout_for_attempt()
        self.assertIn("unavailable", str(ctx.exception))
        self.assertNotIsInstance(ctx.exception, ModelError)

    def test_a_verdict_renews_the_budget(self) -> None:
        client = self._client(0.2)
        client.budget.deadline = time.monotonic() - 1
        client.renew_deadline()
        self.assertGreater(client._timeout_for_attempt(), 0)

    def test_each_call_starts_with_a_fresh_budget(self) -> None:
        client = self._client(0.2)
        client.budget.deadline = time.monotonic() - 1
        self.assertEqual(
            client.complete([ModelMessage("user", "hello")]), "answered"
        )

    def test_a_transport_failure_after_the_budget_is_unavailability(self) -> None:
        client = self._client(0.05)
        client.budget.deadline = time.monotonic() - 1
        with self.assertRaises(ModelUnavailable):
            client._raise_if_budget_spent(OSError("timed out"))

    def test_ordinary_handlers_do_not_swallow_the_stop(self) -> None:
        try:
            raise ModelUnavailable("the model is unavailable")
        except ModelError:
            self.fail("a ModelError handler swallowed the stop")
        except Exception:
            self.fail("a generic handler swallowed the stop")
        except ModelUnavailable:
            pass

    def test_the_process_stops_with_the_reason(self) -> None:
        import contextlib
        import io

        from forgel import entry

        stderr = io.StringIO()
        with patch(
            "forgel.cli.main",
            side_effect=ModelUnavailable(
                "the model is unavailable: no answer came for 60 minute(s)"
            ),
        ), contextlib.redirect_stderr(stderr):
            code = entry.execute(["status", "p"])
        self.assertEqual(code, 1)
        self.assertIn("the model is unavailable", stderr.getvalue())
        self.assertIn("the run is stopped", stderr.getvalue())


class ModelRetryTest(unittest.TestCase):
    def _client(self, opener, retries: int = 3) -> OpenAICompatibleClient:
        return OpenAICompatibleClient(
            ModelConfig(
                base_url="https://example.test/v1",
                api_key="secret-key",
                timeout=1,
                retries=retries,
                retry_backoff=(0, 0, 0),
            ),
            opener=opener,
        )

    def test_one_timeout_is_retried(self) -> None:
        calls: list[int] = []

        def opener(_request, timeout=None):
            calls.append(1)
            if len(calls) == 1:
                raise TimeoutError("The read operation timed out")
            return _Response(_body())

        client = self._client(opener)
        with patch("forgel.model.time.sleep"):
            answer = client.complete([ModelMessage("user", "hi")])
        self.assertEqual(answer, "ok")
        self.assertEqual(len(calls), 2)
        self.assertEqual(client.last_usage["prompt_tokens"], 11)

    def test_repeated_timeouts_become_infrastructure_error(self) -> None:
        calls: list[int] = []

        def opener(_request, timeout=None):
            calls.append(1)
            raise TimeoutError("The read operation timed out")

        client = self._client(opener, retries=2)
        with patch("forgel.model.time.sleep"):
            with self.assertRaises(ModelError) as raised:
                client.complete([ModelMessage("user", "hi")])
        self.assertIn("after 3 attempts", str(raised.exception))
        self.assertEqual(len(calls), 3)

    def test_auth_error_is_not_retried(self) -> None:
        calls: list[int] = []

        def opener(_request, timeout=None):
            calls.append(1)
            raise urllib.error.HTTPError(
                "https://example.test", 401, "Unauthorized", {}, None
            )

        client = self._client(opener)
        with patch("forgel.model.time.sleep"):
            with self.assertRaises(ModelError):
                client.complete([ModelMessage("user", "hi")])
        self.assertEqual(len(calls), 1)

    def test_an_empty_answer_is_retried(self) -> None:
        calls: list[int] = []

        def opener(_request, timeout=None):
            calls.append(1)
            if len(calls) == 1:
                return _Response(_body(""))
            return _Response(_body())

        client = self._client(opener)
        with patch("forgel.model.time.sleep"):
            answer = client.complete([ModelMessage("user", "hi")])
        self.assertEqual(answer, "ok")
        self.assertEqual(len(calls), 2)

    def test_repeated_empty_answers_become_infrastructure_error(
        self,
    ) -> None:
        calls: list[int] = []

        def opener(_request, timeout=None):
            calls.append(1)
            return _Response(_body(""))

        client = self._client(opener, retries=2)
        with patch("forgel.model.time.sleep"):
            with self.assertRaises(ModelError) as raised:
                client.complete([ModelMessage("user", "hi")])
        self.assertIn("empty answer", str(raised.exception))
        self.assertEqual(len(calls), 3)

    def test_an_incomplete_read_is_retried(self) -> None:
        calls: list[int] = []

        def opener(_request, timeout=None):
            calls.append(1)
            if len(calls) == 1:
                return _BrokenResponse()
            return _Response(_body())

        client = self._client(opener)
        with patch("forgel.model.time.sleep"):
            answer = client.complete([ModelMessage("user", "hi")])
        self.assertEqual(answer, "ok")
        self.assertEqual(len(calls), 2)

    def test_repeated_incomplete_reads_become_infrastructure_error(
        self,
    ) -> None:
        calls: list[int] = []

        def opener(_request, timeout=None):
            calls.append(1)
            return _BrokenResponse()

        client = self._client(opener, retries=2)
        with patch("forgel.model.time.sleep"):
            with self.assertRaises(ModelError) as raised:
                client.complete([ModelMessage("user", "hi")])
        self.assertIn("after 3 attempts", str(raised.exception))
        self.assertEqual(len(calls), 3)

    def test_a_refused_response_is_retried(self) -> None:
        calls: list[int] = []

        def opener(_request, timeout=None):
            calls.append(1)
            if len(calls) == 1:
                raise urllib.error.HTTPError(
                    "https://example.test", 503, "Unavailable", {}, None
                )
            return _Response(_body())

        client = self._client(opener)
        with patch("forgel.model.time.sleep"):
            answer = client.complete([ModelMessage("user", "hi")])
        self.assertEqual(answer, "ok")
        self.assertEqual(len(calls), 2)

    def test_invalid_json_is_retried(self) -> None:
        calls: list[int] = []

        def opener(_request, timeout=None):
            calls.append(1)
            if len(calls) == 1:
                return _GarbageResponse()
            return _Response(_body())

        client = self._client(opener)
        with patch("forgel.model.time.sleep"):
            answer = client.complete([ModelMessage("user", "hi")])
        self.assertEqual(answer, "ok")
        self.assertEqual(len(calls), 2)


class _StreamResponse:
    def __init__(self, lines: list[bytes]) -> None:
        self._lines = list(lines)

    def __enter__(self) -> "_StreamResponse":
        return self

    def __exit__(self, *exc_info: object) -> None:
        return None

    def __iter__(self):
        yield from self._lines


def _sse(content: str) -> bytes:
    return (
        b"data: "
        + json.dumps({"choices": [{"delta": {"content": content}}]}).encode(
            "utf-8"
        )
        + b"\n\n"
    )


class ModelStreamTest(unittest.TestCase):
    def _client(self, opener) -> OpenAICompatibleClient:
        return OpenAICompatibleClient(
            ModelConfig(
                base_url="https://example.test/v1",
                api_key="secret-key",
                timeout=1,
                retries=0,
            ),
            opener=opener,
        )

    def test_one_stream_request_yields_the_source_s_own_pieces(self) -> None:
        captured: dict = {}
        calls: list[int] = []

        def opener(request, timeout=None):
            calls.append(1)
            captured["body"] = json.loads(request.data.decode("utf-8"))
            return _StreamResponse(
                [
                    _sse("Hello"),
                    _sse(", "),
                    _sse("world"),
                    (
                        b"data: "
                        + json.dumps(
                            {
                                "choices": [],
                                "usage": {
                                    "prompt_tokens": 7,
                                    "completion_tokens": 3,
                                },
                            }
                        ).encode("utf-8")
                        + b"\n\n"
                    ),
                    b"data: [DONE]\n\n",
                ]
            )

        client = self._client(opener)
        pieces = list(
            client.stream([ModelMessage("user", "hi")], model="m")
        )

        self.assertEqual(pieces, ["Hello", ", ", "world"])
        self.assertEqual(len(calls), 1)
        self.assertTrue(captured["body"]["stream"])
        self.assertFalse(client.last_stream_whole)
        self.assertEqual(client.last_usage["prompt_tokens"], 7)

    def test_a_whole_body_is_still_one_answer_piece(self) -> None:
        def opener(_request, timeout=None):
            return _StreamResponse(
                [json.dumps(_body("whole answer")).encode("utf-8")]
            )

        client = self._client(opener)
        pieces = list(client.stream([ModelMessage("user", "hi")]))
        self.assertEqual(pieces, ["whole answer"])
        self.assertTrue(client.last_stream_whole)

    def test_the_bridge_hands_an_answer_over_in_parts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / "model-bridge"
            client = BridgeModelClient(
                directory, timeout=5, poll_interval=0.01
            )
            written: dict = {}
            stop = threading.Event()

            def driver() -> None:
                deadline = time.monotonic() + 30
                while (
                    not list(directory.glob("*.request.json"))
                    and not stop.is_set()
                    and time.monotonic() < deadline
                ):
                    time.sleep(0.01)
                if stop.is_set():
                    return
                request_path = sorted(
                    directory.glob("*.request.json")
                )[-1]
                request = json.loads(
                    request_path.read_text(encoding="utf-8")
                )
                written.update(request)
                text_path = directory / f"{request['id']}.response.txt"
                text_path.write_text("part one", encoding="utf-8")
                time.sleep(0.2)
                with text_path.open("a", encoding="utf-8") as handle:
                    handle.write(" and two")
                final = directory / f"{request['id']}.response.tmp"
                final.write_text(
                    json.dumps({"content": "part one and two"}),
                    encoding="utf-8",
                )
                os.replace(
                    final,
                    directory / f"{request['id']}.response.json",
                )

            worker = threading.Thread(target=driver, daemon=True)
            worker.start()
            try:
                pieces = list(
                    client.stream([ModelMessage("user", "hello")])
                )
            finally:
                stop.set()
                worker.join(5)
                self.assertFalse(worker.is_alive())

            self.assertTrue(written["stream"])
            self.assertEqual(pieces, ["part one", " and two"])

    def test_the_stream_cost_is_recorded_like_a_completed_call(self) -> None:
        def opener(_request, timeout=None):
            return _StreamResponse(
                [
                    _sse("an answer"),
                    (
                        b"data: "
                        + json.dumps(
                            {
                                "choices": [],
                                "usage": {
                                    "prompt_tokens": 12,
                                    "completion_tokens": 5,
                                    "prompt_cache_hit_tokens": 4,
                                },
                            }
                        ).encode("utf-8")
                        + b"\n\n"
                    ),
                    b"data: [DONE]\n\n",
                ]
            )

        counter = UsageCounter(self._client(opener))
        self.assertEqual(
            list(counter.stream([ModelMessage("user", "hi")])),
            ["an answer"],
        )
        self.assertEqual(counter.calls, 1)
        self.assertEqual(counter.input_tokens, 12)
        self.assertEqual(counter.output_tokens, 5)
        self.assertEqual(counter.cache_hit_tokens, 4)
        self.assertEqual(counter.cache_miss_tokens, 8)


class AnnouncedModelBehaviourTest(unittest.TestCase):
    def _client(self, opener) -> OpenAICompatibleClient:
        return OpenAICompatibleClient(
            ModelConfig(
                base_url="https://example.test/v1",
                api_key="secret-key",
                timeout=1,
                retries=0,
            ),
            opener=opener,
        )

    def test_one_text_answer_is_worked_from_without_tools(self) -> None:
        captured: dict = {}

        def opener(request, timeout=None):
            captured["body"] = json.loads(request.data.decode("utf-8"))
            return _Response(
                {
                    "choices": [
                        {"message": {"role": "assistant", "content": "done"}}
                    ],
                    "usage": {"prompt_tokens": 4, "completion_tokens": 2},
                }
            )

        client = self._client(opener)
        answer = client.complete(
            [
                ModelMessage("system", "You are the developer."),
                ModelMessage("user", "Do the work."),
            ]
        )

        self.assertEqual(answer, "done")
        self.assertNotIn("tools", captured["body"])
        self.assertEqual(
            [item["role"] for item in captured["body"]["messages"]],
            ["system", "user"],
        )
        self.assertEqual(
            captured["body"]["messages"][0]["content"],
            "You are the developer.",
        )

    def test_the_run_cost_records_calls_tokens_and_cache_share(self) -> None:
        usages = [
            {
                "prompt_tokens": 10,
                "completion_tokens": 3,
                "prompt_cache_hit_tokens": 4,
            },
            {
                "prompt_tokens": 20,
                "completion_tokens": 5,
                "prompt_tokens_details": {"cached_tokens": 16},
            },
        ]

        def opener(_request, timeout=None):
            usage = usages.pop(0)
            return _Response(
                {
                    "choices": [{"message": {"content": "ok"}}],
                    "usage": usage,
                }
            )

        counter = UsageCounter(self._client(opener))
        counter.complete([ModelMessage("user", "one")])
        counter.complete([ModelMessage("user", "two")])

        self.assertEqual(counter.calls, 2)
        self.assertEqual(counter.input_tokens, 30)
        self.assertEqual(counter.output_tokens, 8)
        self.assertEqual(counter.cache_hit_tokens, 20)
        self.assertEqual(counter.cache_miss_tokens, 10)

    def test_an_unusable_answer_from_the_local_driver_is_asked_again(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / "model-bridge"
            client = BridgeModelClient(
                directory, timeout=5, poll_interval=0.01
            )

            stop = threading.Event()

            def driver() -> None:
                answered: set[str] = set()
                while not stop.is_set():
                    for path in sorted(
                        directory.glob("*.request.json")
                    ):
                        request_id = path.name[: -len(".request.json")]
                        if request_id in answered:
                            continue
                        answered.add(request_id)
                        text_path = (
                            directory / f"{request_id}.response.txt"
                        )
                        attempt = len(answered)
                        if attempt == 1:
                            # An empty answer, then an answer that cannot be
                            # read, then the usable one.
                            (
                                directory / f"{request_id}.response.json"
                            ).write_text(
                                json.dumps({"content": ""}),
                                encoding="utf-8",
                            )
                        elif attempt == 2:
                            (
                                directory / f"{request_id}.response.json"
                            ).write_text("not json", encoding="utf-8")
                        else:
                            text_path.write_text(
                                "served outside", encoding="utf-8"
                            )
                    time.sleep(0.01)

            worker = threading.Thread(target=driver, daemon=True)
            worker.start()
            try:
                answer = client.complete([ModelMessage("user", "hello")])
            finally:
                stop.set()
                worker.join(2)

            self.assertEqual(answer, "served outside")
            requests = sorted(directory.glob("*.request.json"))
            self.assertEqual(len(requests), 3, "the answer was asked again")

    def test_an_empty_streamed_answer_is_asked_again(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / "model-bridge"
            client = BridgeModelClient(
                directory, timeout=5, poll_interval=0.01
            )

            stop = threading.Event()

            def driver() -> None:
                answered: set[str] = set()
                while not stop.is_set():
                    for path in sorted(
                        directory.glob("*.request.json")
                    ):
                        request_id = path.name[: -len(".request.json")]
                        if request_id in answered:
                            continue
                        answered.add(request_id)
                        response = (
                            directory / f"{request_id}.response.json"
                        )
                        if len(answered) == 1:
                            response.write_text(
                                json.dumps({"content": ""}),
                                encoding="utf-8",
                            )
                        else:
                            response.write_text(
                                json.dumps({"content": "an answer"}),
                                encoding="utf-8",
                            )
                    time.sleep(0.01)

            worker = threading.Thread(target=driver, daemon=True)
            worker.start()
            try:
                pieces = list(
                    client.stream([ModelMessage("user", "hello")])
                )
            finally:
                stop.set()
                worker.join(2)

            self.assertEqual("".join(pieces), "an answer")
            self.assertEqual(
                len(sorted(directory.glob("*.request.json"))),
                2,
                "an empty streamed answer was asked again",
            )

    def test_a_partly_written_streamed_answer_is_not_asked_again(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / "model-bridge"
            client = BridgeModelClient(
                directory, timeout=5, poll_interval=0.01
            )

            stop = threading.Event()

            def driver() -> None:
                answered: set[str] = set()
                while not stop.is_set():
                    for path in sorted(directory.glob("*.request.json")):
                        request_id = path.name[: -len(".request.json")]
                        if request_id in answered:
                            continue
                        answered.add(request_id)
                        payload = json.dumps(
                            {
                                "content": (
                                    "an answer"
                                    if len(answered) > 1
                                    else ""
                                )
                            }
                        )
                        half = len(payload) // 2
                        response = (
                            directory / f"{request_id}.response.json"
                        )
                        response.write_text(payload[:half], encoding="utf-8")
                        time.sleep(0.05)
                        with response.open("a", encoding="utf-8") as handle:
                            handle.write(payload[half:])
                    time.sleep(0.01)

            worker = threading.Thread(target=driver, daemon=True)
            worker.start()
            try:
                pieces = list(
                    client.stream([ModelMessage("user", "hello")])
                )
            finally:
                stop.set()
                worker.join(2)

            self.assertEqual("".join(pieces), "an answer")
            self.assertEqual(
                len(sorted(directory.glob("*.request.json"))),
                2,
                "a partly written answer was not asked for again",
            )

    def test_a_partly_written_answer_is_not_asked_again(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / "model-bridge"
            client = BridgeModelClient(
                directory, timeout=5, poll_interval=0.01
            )

            stop = threading.Event()

            def driver() -> None:
                answered: set[str] = set()
                while not stop.is_set():
                    for path in sorted(directory.glob("*.request.json")):
                        request_id = path.name[: -len(".request.json")]
                        if request_id in answered:
                            continue
                        answered.add(request_id)
                        payload = json.dumps(
                            {
                                "content": (
                                    "served outside"
                                    if len(answered) > 1
                                    else ""
                                )
                            }
                        )
                        half = len(payload) // 2
                        response = (
                            directory / f"{request_id}.response.json"
                        )
                        response.write_text(payload[:half], encoding="utf-8")
                        time.sleep(0.05)
                        with response.open("a", encoding="utf-8") as handle:
                            handle.write(payload[half:])
                    time.sleep(0.01)

            worker = threading.Thread(target=driver, daemon=True)
            worker.start()
            try:
                answer = client.complete([ModelMessage("user", "hello")])
            finally:
                stop.set()
                worker.join(2)

            self.assertEqual(answer, "served outside")
            self.assertEqual(
                len(sorted(directory.glob("*.request.json"))),
                2,
                "a partly written answer was not asked for again",
            )

    def test_a_driver_that_never_answers_usably_gives_up(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / "model-bridge"
            client = BridgeModelClient(
                directory, timeout=5, poll_interval=0.01
            )

            stop = threading.Event()

            def driver() -> None:
                answered: set[str] = set()
                while not stop.is_set():
                    for path in sorted(
                        directory.glob("*.request.json")
                    ):
                        request_id = path.name[: -len(".request.json")]
                        if request_id in answered:
                            continue
                        answered.add(request_id)
                        (
                            directory / f"{request_id}.error.json"
                        ).write_text(
                            json.dumps({"error": "the provider refused"}),
                            encoding="utf-8",
                        )
                    time.sleep(0.01)

            worker = threading.Thread(target=driver, daemon=True)
            worker.start()
            try:
                with self.assertRaises(ModelError) as raised:
                    client.complete([ModelMessage("user", "hello")])
            finally:
                stop.set()
                worker.join(2)

            self.assertIn("the provider refused", str(raised.exception))
            self.assertEqual(
                len(sorted(directory.glob("*.request.json"))),
                3,
                "the engine asked again before it gave up",
            )

    def test_a_local_run_is_served_by_a_driver_outside_the_engine(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / "model-bridge"
            client = BridgeModelClient(
                directory, timeout=5, poll_interval=0.01
            )
            stop = threading.Event()

            def driver() -> None:
                deadline = time.monotonic() + 30
                while (
                    not list(directory.glob("*.request.json"))
                    and not stop.is_set()
                    and time.monotonic() < deadline
                ):
                    time.sleep(0.01)
                if stop.is_set():
                    return
                request_path = sorted(
                    directory.glob("*.request.json")
                )[-1]
                request = json.loads(
                    request_path.read_text(encoding="utf-8")
                )
                (
                    directory / f"{request['id']}.response.json"
                ).write_text(
                    json.dumps({"content": "served outside"}),
                    encoding="utf-8",
                )

            worker = threading.Thread(target=driver, daemon=True)
            worker.start()
            try:
                answer = client.complete([ModelMessage("user", "hello")])
            finally:
                stop.set()
                worker.join(5)
                self.assertFalse(worker.is_alive())

            self.assertEqual(answer, "served outside")
            request = json.loads(
                sorted(directory.glob("*.request.json"))[-1].read_text(
                    encoding="utf-8"
                )
            )
            self.assertEqual(
                request["messages"],
                [{"role": "user", "content": "hello"}],
            )

            configured = build_model_client(
                Path(tmp),
                {
                    "FORGEL_MODEL_MODE": "bridge",
                    "FORGEL_MODEL_BRIDGE_DIR": str(directory),
                },
            )
            self.assertIsInstance(configured.inner, BridgeModelClient)
            raw = build_model_client(
                Path(tmp),
                {
                    "FORGEL_MODEL_MODE": "bridge",
                    "FORGEL_MODEL_BRIDGE_DIR": str(directory),
                },
                watch=False,
            )
            self.assertIsInstance(raw, BridgeModelClient)


class LocalAnswersTest(unittest.TestCase):
    """Whether a run asks the provider for its answers.

    The provider's spending schedule applies only to work the provider
    answers itself: a run whose answers are supplied from outside the product
    spends nothing there.
    """

    def test_a_scripted_run_supplies_its_answers_locally(self) -> None:
        self.assertTrue(answers_supplied_locally(ScriptedModelClient([])))

    def test_a_bridged_run_supplies_its_answers_locally(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(
                answers_supplied_locally(BridgeModelClient(Path(tmp)))
            )

    def test_a_provider_client_is_live_work(self) -> None:
        client = OpenAICompatibleClient(
            ModelConfig(base_url="https://example.invalid", api_key="k")
        )
        with patch.dict(os.environ, {"FORGEL_MODEL_MODE": "auto"}):
            self.assertFalse(answers_supplied_locally(client))

    def test_the_answering_mode_is_read_from_the_environment(self) -> None:
        for mode in ("script", "bridge", "subagent"):
            with patch.dict(os.environ, {"FORGEL_MODEL_MODE": mode}):
                self.assertTrue(answers_supplied_locally(), mode)
        for mode in ("auto", "off"):
            with patch.dict(os.environ, {"FORGEL_MODEL_MODE": mode}):
                self.assertFalse(answers_supplied_locally(), mode)

    def test_a_watched_client_keeps_the_answers_of_the_client_it_wraps(
        self,
    ) -> None:
        watched = WatchedModelClient(ScriptedModelClient([]))
        self.assertTrue(answers_supplied_locally(watched))
        live = WatchedModelClient(
            OpenAICompatibleClient(
                ModelConfig(base_url="https://example.invalid", api_key="k")
            )
        )
        with patch.dict(os.environ, {"FORGEL_MODEL_MODE": "auto"}):
            self.assertFalse(answers_supplied_locally(live))


if __name__ == "__main__":
    unittest.main()
