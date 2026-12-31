"""Deterministic local OpenAI-compatible chat-completions endpoint (test stub).

The model service is genuinely external: the environment contract keeps every
run off the network (environment.yaml: "No scenario touches the network, Docker
or cloud resources"), so this single external call is stubbed. The stub is
stdlib-only, binds 127.0.0.1 on an ephemeral port, performs no network access,
no sleeps and no randomness, and answers exactly the wire contract the engine
speaks in src/forgel/model.py:

* request URL: f"{base_url.rstrip('/')}/chat/completions" (model.py:0369)
* headers: Content-Type: application/json, Authorization: Bearer <key>
  (model.py:0382-0385)
* body: {"model", "messages", "temperature"} plus "tools"/"tool_choice"
  (model.py:0359-0368) and "stream"/"stream_options" when streaming
  (model.py:0498-0506)
* success: choices[0].message.content / tool_calls, finish_reason, usage
  (model.py:0164-0215, 0079-0100, 0459-0461); SSE deltas ending in [DONE]
  (model.py:0544-0582)
* 401 (wrong key) and 404 (address not served) are not retried by the engine -
  only 429/500/502/503/504 are (model.py:0402-0413, 0584-0596) - so a broken
  key/endpoint pair fails on the first request.
* no credential is ever echoed: the stub never puts one into a response body.

Keep this file out of product code; tests import it only.
"""

from __future__ import annotations

import json
import threading
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Mapping, Sequence

DEFAULT_ANSWER = "stub answer"
DEFAULT_USAGE: dict[str, int] = {
    "prompt_tokens": 4,
    "completion_tokens": 2,
    "total_tokens": 6,
}
COMPLETION_ID = "chatcmpl-stub"


def _error(message: str, code: str) -> dict[str, Any]:
    return {
        "error": {
            "message": message,
            "type": "invalid_request_error",
            "code": code,
        }
    }


@dataclass
class _State:
    expected_key: str
    base_path: str
    answers: list[str] = field(default_factory=list)
    tool_calls: list[Mapping[str, Any]] = field(default_factory=list)
    usage: dict[str, int] = field(default_factory=lambda: dict(DEFAULT_USAGE))
    received: list[dict[str, Any]] = field(default_factory=list)

    @property
    def endpoint_path(self) -> str:
        return self.base_path.rstrip("/") + "/chat/completions"

    def next_answer(self) -> str:
        if self.answers:
            return self.answers.pop(0)
        return DEFAULT_ANSWER

    def next_tool_calls(self) -> list[Mapping[str, Any]]:
        if self.tool_calls:
            return [self.tool_calls.pop(0)]
        return []


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "forgel-model-stub"
    sys_version = ""

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        """Silent: the run stays deterministic and quiet."""

    def _send(self, status: int, payload: Mapping[str, Any]) -> None:
        body = json.dumps(payload, sort_keys=True).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_stream(self, pieces: Sequence[Mapping[str, Any]]) -> None:
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Connection", "close")
        self.end_headers()
        self.close_connection = True
        for piece in pieces:
            self.wfile.write(
                b"data: "
                + json.dumps(piece, sort_keys=True).encode("utf-8")
                + b"\n\n"
            )
        self.wfile.write(b"data: [DONE]\n\n")
        self.wfile.flush()

    def do_POST(self) -> None:  # noqa: N802 - stdlib naming
        state: _State = self.server.state  # type: ignore[attr-defined]
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b""
        try:
            payload: Any = json.loads(raw.decode("utf-8")) if raw else {}
        except (UnicodeDecodeError, ValueError):
            payload = None
        state.received.append(
            {
                "path": self.path,
                "authorization": self.headers.get("Authorization", ""),
                "payload": payload,
            }
        )
        if self.path != state.endpoint_path:
            self._send(
                404, _error("Resource not found: " + self.path, "not_found")
            )
            return
        if self.headers.get("Authorization", "") != (
            "Bearer " + state.expected_key
        ):
            self._send(
                401, _error("Incorrect API key provided.", "invalid_api_key")
            )
            return
        if not isinstance(payload, Mapping):
            self._send(
                400,
                _error("The request body is not a JSON object.", "invalid_json"),
            )
            return
        model_name = str(payload.get("model") or "")
        content = state.next_answer()
        calls = state.next_tool_calls()
        message: dict[str, Any] = {"role": "assistant", "content": content}
        finish = "stop"
        if calls:
            message["content"] = content or None
            message["tool_calls"] = [
                {
                    "id": str(call.get("id") or f"call_{index}"),
                    "type": "function",
                    "function": {
                        "name": str(call.get("name") or ""),
                        "arguments": (
                            call.get("arguments")
                            if isinstance(call.get("arguments"), str)
                            else json.dumps(
                                call.get("arguments") or {}, sort_keys=True
                            )
                        ),
                    },
                }
                for index, call in enumerate(calls)
            ]
            finish = "tool_calls"
        if payload.get("stream"):
            self._send_stream(
                [
                    {
                        "id": COMPLETION_ID,
                        "object": "chat.completion.chunk",
                        "model": model_name,
                        "choices": [
                            {
                                "index": 0,
                                "delta": {"content": content},
                                "finish_reason": None,
                            }
                        ],
                    },
                    {
                        "id": COMPLETION_ID,
                        "object": "chat.completion.chunk",
                        "model": model_name,
                        "choices": [
                            {
                                "index": 0,
                                "delta": {},
                                "finish_reason": finish,
                            }
                        ],
                        "usage": dict(state.usage),
                    },
                ]
            )
            return
        self._send(
            200,
            {
                "id": COMPLETION_ID,
                "object": "chat.completion",
                "model": model_name,
                "choices": [
                    {
                        "index": 0,
                        "message": message,
                        "finish_reason": finish,
                    }
                ],
                "usage": dict(state.usage),
            },
        )


class _Server(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True
    state: _State


class LocalModelEndpoint:
    """A running local endpoint standing in for the external model service.

    ``base_url`` is used as the model's base URL for the success path,
    ``expected_key`` for the credential the service accepts; a call with any
    other key receives 401, and ``wrong_base_url`` addresses the same server
    at a path it does not serve and receives 404.
    """

    def __init__(
        self,
        expected_key: str = "test-model-key",
        *,
        base_path: str = "/v1",
        answers: Sequence[str] = (),
        tool_calls: Sequence[Mapping[str, Any]] = (),
    ) -> None:
        self._state = _State(
            expected_key=expected_key,
            base_path=base_path,
            answers=list(answers),
            tool_calls=list(tool_calls),
        )
        self._server = _Server(("127.0.0.1", 0), _Handler)
        self._server.state = self._state
        self._thread = threading.Thread(
            target=self._server.serve_forever,
            kwargs={"poll_interval": 0.01},
            daemon=True,
        )

    def start(self) -> "LocalModelEndpoint":
        self._thread.start()
        return self

    def close(self) -> None:
        if self._thread.is_alive():
            self._server.shutdown()
        self._server.server_close()
        self._thread.join(5)

    def __enter__(self) -> "LocalModelEndpoint":
        return self.start()

    def __exit__(self, *exc_info: object) -> None:
        self.close()

    @property
    def host(self) -> str:
        return "127.0.0.1"

    @property
    def port(self) -> int:
        return int(self._server.server_address[1])

    @property
    def base_path(self) -> str:
        return self._state.base_path

    @property
    def expected_key(self) -> str:
        return self._state.expected_key

    @property
    def base_url(self) -> str:
        return (
            f"http://{self.host}:{self.port}"
            f"{self._state.base_path.rstrip('/')}"
        )

    @property
    def wrong_base_url(self) -> str:
        """The same endpoint at a path it does not serve: the 404 case."""
        return (
            f"http://{self.host}:{self.port}"
            f"{self._state.base_path.rstrip('/')}-other"
        )

    @property
    def requests(self) -> list[dict[str, Any]]:
        return self._state.received