"""Model client for project conversations.

Production uses an OpenAI-compatible endpoint (DeepSeek by default) with the
key and URL from the environment or the local secret store. Local runs and
tests can use a scripted client, which returns pre-generated responses; that is
how a subagent with the same prompt can stand in for a model call.
"""

from __future__ import annotations

import http.client
import json
import os
import time
import urllib.error
import urllib.request
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterator, Mapping, Protocol, Sequence

from .artifacts import write_json

from . import settings as settings_store
from .model_profiles import default_profile
from .secrets import get_secret

DEFAULT_MODEL = default_profile().default_model
# How many times an answer that arrived but cannot be used is asked for
# again before the engine gives up, whatever serves it.
BRIDGE_ATTEMPTS = 3
# Model modes whose answers come from outside the product: a scripted run, the
# file bridge and the external subagent driver. None of them asks the model
# provider, so none of them spends provider budget.
LOCAL_ANSWER_MODES = frozenset({"script", "bridge", "subagent"})


class ModelError(RuntimeError):
    """The model endpoint is not configured or returned an invalid answer."""


class _UnusableAnswer(ModelError):
    """An answer arrived but cannot be used, so the request is asked again.

    The engine asks for the answer again before it gives up, whatever serves
    the answer: a paid endpoint, or a driver outside the engine that answers
    through the file bridge.
    """


class ModelUnavailable(BaseException):
    """The model is unavailable: no answer came through.

    The liveness judge received no answer at all on five consecutive calls, or
    the call spent its whole budget without a check reaching the model. Calling
    it again cannot help: the provider accepts requests and never answers, and
    the judge that would decide liveness is stuck on the same provider. This is
    not a failed call to retry, so it is not a ``ModelError`` and no ordinary
    handler catches it: the process stops with its reason.

    A verdict of "hung" is not this case: that is a normal stop of one call
    and the runtime carries on with the next step.
    """

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


def _unavailable(seconds: float) -> ModelUnavailable:
    minutes = max(1, int(round(float(seconds) / 60.0)))
    return ModelUnavailable(
        "the model is unavailable: the call and every liveness check for "
        f"{minutes} minute(s) got no answer"
    )


KEY_ENDPOINT_FAILURE = "the model key and endpoint pair does not work"


def _key_endpoint_explanation(base_url: str, detail: str) -> str:
    address = (
        base_url.strip()
        if isinstance(base_url, str) and base_url.strip()
        else "(not set)"
    )
    return (
        f"{KEY_ENDPOINT_FAILURE}: one of the two is "
        "specified incorrectly; check "
        f"{settings_store.MODEL_KEY_SETTING} and "
        f"{settings_store.MODEL_ADDRESS_SETTING} "
        f"(address in use: {address}). {detail}"
    )


def _credential_refused_detail(status: int) -> str:
    return (
        "the endpoint refused the presented credential "
        f"(HTTP {status})"
    )


def _address_not_model_detail(status: int) -> str:
    return f"the address does not serve a model (HTTP {status})"


def _missing_address_detail() -> str:
    return (
        f"{settings_store.MODEL_ADDRESS_SETTING} is missing or not a "
        "usable address"
    )


def _answer_content(body: Mapping[str, Any]) -> str | None:
    """The text of the first answer, or ``None`` for an empty answer."""

    choices = body.get("choices")
    if not isinstance(choices, list) or not choices:
        return None
    message = choices[0]
    if not isinstance(message, Mapping):
        return None
    message = message.get("message")
    if not isinstance(message, Mapping):
        return None
    content = message.get("content")
    if isinstance(content, list):
        content = "".join(
            str(part.get("text", ""))
            for part in content
            if isinstance(part, dict)
        )
    if not isinstance(content, str) or not content.strip():
        return None
    return content


@dataclass(frozen=True)
class ToolCall:
    id: str
    name: str
    arguments: str


@dataclass(frozen=True)
class ModelReply:
    text: str
    tool_calls: tuple[ToolCall, ...] = ()
    finish_reason: str = ""


@dataclass(frozen=True)
class ModelMessage:
    role: str
    content: str
    tool_calls: tuple[ToolCall, ...] = ()
    tool_call_id: str = ""


def _message_payload(message: ModelMessage) -> dict[str, Any]:
    item: dict[str, Any] = {
        "role": message.role,
        "content": message.content,
    }
    if message.tool_calls:
        item["tool_calls"] = [
            {
                "id": call.id,
                "type": "function",
                "function": {
                    "name": call.name,
                    "arguments": call.arguments,
                },
            }
            for call in message.tool_calls
        ]
    if message.tool_call_id:
        item["tool_call_id"] = message.tool_call_id
    return item


def _reply(answer: Mapping[str, Any]) -> ModelReply:
    calls = tuple(
        ToolCall(
            id=str(item.get("id") or ""),
            name=str(item.get("name") or ""),
            arguments=str(item.get("arguments") or "{}"),
        )
        for item in (answer.get("tool_calls") or [])
        if isinstance(item, Mapping)
    )
    return ModelReply(
        text=str(answer.get("content") or ""),
        tool_calls=calls,
        finish_reason=str(answer.get("finish_reason") or ""),
    )


def _answer_message(body: Mapping[str, Any]) -> dict[str, Any] | None:
    """The first answer with text or tool calls, or ``None`` for empty."""

    choices = body.get("choices")
    if not isinstance(choices, list) or not choices:
        return None
    choice = choices[0]
    if not isinstance(choice, Mapping):
        return None
    message = choice.get("message")
    if not isinstance(message, Mapping):
        return None
    content = message.get("content")
    if isinstance(content, list):
        content = "".join(
            str(part.get("text", ""))
            for part in content
            if isinstance(part, dict)
        )
    if not isinstance(content, str):
        content = ""
    calls: list[dict[str, str]] = []
    raw_calls = message.get("tool_calls")
    if isinstance(raw_calls, list):
        for item in raw_calls:
            if not isinstance(item, Mapping):
                continue
            function = item.get("function")
            if not isinstance(function, Mapping):
                continue
            name = str(function.get("name") or "").strip()
            if not name:
                continue
            arguments = function.get("arguments")
            if not isinstance(arguments, str):
                arguments = json.dumps(
                    arguments or {}, ensure_ascii=False
                )
            calls.append(
                {
                    "id": str(item.get("id") or uuid.uuid4().hex),
                    "name": name,
                    "arguments": arguments,
                }
            )
    if not content.strip() and not calls:
        return None
    return {
        "content": content,
        "tool_calls": calls,
        "finish_reason": str(choice.get("finish_reason") or ""),
    }


# The longest one model call may run without a watchdog check reaching the
# endpoint. The watchdog renews it at every judge check, so a missing or
# invalid verdict never ends the call; the five-unanswered-call rule decides
# unavailability. The budget still bounds a call when no check reaches it.
MODEL_BUDGET_SECONDS = 3_600.0


class CallBudget:
    """The time one call may use without a watchdog check reaching the model.

    The watchdog renews the budget at every judge check. A watched call
    therefore has no deadline of its own: a missing or invalid verdict never
    ends it, and the judge's five consecutive unanswered calls decide
    unavailability instead.
    """

    def __init__(self, seconds: float) -> None:
        self.seconds = float(seconds or 0)
        self.deadline = 0.0
        self.start()

    def start(self) -> None:
        self.deadline = (
            time.monotonic() + self.seconds if self.seconds > 0 else 0.0
        )

    def remaining(self) -> float | None:
        if self.seconds <= 0:
            return None
        return max(0.0, self.deadline - time.monotonic())

    def renew(self) -> None:
        self.start()


@dataclass(frozen=True)
class ModelConfig:
    base_url: str
    api_key: str
    # A transport timeout for one HTTP request; 0 leaves it to the budget.
    timeout: float = 0.0
    # The length of the renewable budget described by ``CallBudget``; 0 means
    # no budget at all.
    total_timeout: float = MODEL_BUDGET_SECONDS
    retries: int = 5
    retry_backoff: tuple[float, ...] = (1.0, 3.0, 9.0)


class ModelClient(Protocol):
    """A client that answers one conversation turn.

    ``answers_local = True`` marks a client whose answers are supplied from
    outside the product; such a run spends nothing at the provider, so the
    provider's spending schedule never holds it.
    """

    def complete(
        self,
        messages: Sequence[ModelMessage],
        model: str | None = None,
    ) -> str: ...


def _slot_control() -> Path | None:
    """The control path of the project whose work this thread is running."""

    try:
        from . import preemption
    except Exception:  # noqa: BLE001 - a missing slot never stops a request
        return None
    try:
        slot = preemption.current_slot()
    except Exception:  # noqa: BLE001 - a missing slot never stops a request
        return None
    layout = getattr(slot, "layout", None)
    control = getattr(layout, "control", None)
    return Path(control) if control is not None else None


def _request_window(model: str | None, home: Path | None) -> int:
    """The context window of the model a request addresses.

    A project's configured window applies whenever the request names the
    project's model: the model name carries the project's control path, and
    the work running on a daemon project thread also names its project.
    """

    from .model_fit import context_window_for

    control = getattr(model, "control", None)
    if control is None:
        control = _slot_control()
    return context_window_for(
        str(model or DEFAULT_MODEL),
        home=home,
        control=control,
    )


def _fit_request(
    messages: Sequence[ModelMessage],
    model: str | None,
    home: Path | None,
    tools: Sequence[Mapping[str, Any]] | None = None,
) -> list[ModelMessage]:
    """The request condensed to fit the window of the model it addresses."""

    from .model_fit import fit_messages

    return fit_messages(
        messages,
        model=model or DEFAULT_MODEL,
        tools=tools,
        window=_request_window(model, home),
    )


class OpenAICompatibleClient:
    supports_tools = True
    # This client asks the model provider itself, so its answers are paid work.
    answers_local = False

    def __init__(
        self,
        config: ModelConfig,
        opener: Callable[..., Any] | None = None,
        budget: CallBudget | None = None,
        home: Path | None = None,
    ) -> None:
        self.config = config
        self._opener = opener or urllib.request.urlopen
        self.last_usage: dict[str, Any] | None = None
        self.last_stream_whole = False
        self.budget = budget or CallBudget(config.total_timeout)
        self.home = home

    def renew_deadline(self) -> None:
        """Extend the budget after a successful liveness verdict."""

        self.budget.renew()

    def _timeout_for_attempt(self) -> float | None:
        remaining = self.budget.remaining()
        if remaining is not None and remaining <= 0:
            raise _unavailable(self.budget.seconds)
        transport = float(self.config.timeout or 0)
        if remaining is None:
            return transport or None
        if transport > 0:
            return min(transport, remaining)
        return remaining

    def _raise_if_budget_spent(self, exc: BaseException) -> None:
        """A transport failure after the budget ended is model unavailability."""

        remaining = self.budget.remaining()
        if remaining is not None and remaining <= 0:
            raise _unavailable(self.budget.seconds) from exc

    def complete(
        self,
        messages: Sequence[ModelMessage],
        model: str | None = None,
    ) -> str:
        self.budget.start()
        return self._complete(messages, model)

    @staticmethod
    def _read_chunks(
        response: Any, progress: Any
    ) -> bytes:
        chunks: list[bytes] = []
        while True:
            chunk = response.read(65_536)
            if not chunk:
                break
            chunks.append(chunk)
            if progress is not None:
                progress.mark_read(len(chunk))
        return b"".join(chunks)

    @staticmethod
    def _progress() -> Any:
        """The guarded call's transfer counter, when one is watching."""

        try:
            from .watchdog import current_progress
        except Exception:  # noqa: BLE001 - watching is optional
            return None
        return current_progress()

    def _request(
        self,
        messages: Sequence[ModelMessage],
        model: str | None = None,
        tools: Sequence[Mapping[str, Any]] | None = None,
    ) -> dict[str, Any]:
        messages = _fit_request(messages, model, self.home, tools)
        payload: dict[str, Any] = {
            "model": model or DEFAULT_MODEL,
            "messages": [
                _message_payload(message) for message in messages
            ],
            "temperature": 0.2,
        }
        if tools:
            payload["tools"] = [dict(tool) for tool in tools]
            payload["tool_choice"] = "auto"
        if not settings_store.usable_address(self.config.base_url):
            raise ModelError(
                self._redact(
                    _key_endpoint_explanation(
                        self.config.base_url, _missing_address_detail()
                    )
                )
            )
        request_url = f"{self.config.base_url.rstrip('/')}/chat/completions"
        attempts = max(1, min(int(self.config.retries) + 1, 10))
        body: Any = None
        self.last_usage = None
        progress = self._progress()
        if progress is not None:
            progress.track()
        encoded = json.dumps(payload).encode("utf-8")
        for attempt in range(1, attempts + 1):
            timeout = self._timeout_for_attempt()
            request = urllib.request.Request(
                request_url,
                data=encoded,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self.config.api_key}",
                },
            )
            if progress is not None:
                progress.mark_written(len(encoded))
            try:
                with self._opener(request, timeout=timeout) as response:
                    try:
                        data = self._read_chunks(response, progress)
                    except TypeError:
                        # A response object that only offers read() without
                        # a size cannot be counted chunk by chunk.
                        data = response.read()
                        if isinstance(data, str):
                            data = data.encode("utf-8")
                        if progress is not None:
                            progress.mark_read(len(data))
                    body = json.loads(data.decode("utf-8"))
            except urllib.error.HTTPError as exc:
                exc.close()
                if exc.code in {401, 403}:
                    raise ModelError(
                        self._redact(
                            _key_endpoint_explanation(
                                self.config.base_url,
                                _credential_refused_detail(exc.code),
                            )
                        )
                    ) from exc
                if exc.code == 404:
                    raise ModelError(
                        self._redact(
                            _key_endpoint_explanation(
                                self.config.base_url,
                                _address_not_model_detail(exc.code),
                            )
                        )
                    ) from exc
                if exc.code in {429, 500, 502, 503, 504} and (
                    attempt < attempts
                ):
                    self._retry_sleep(attempt)
                    continue
                raise ModelError(
                    self._redact(
                        f"model request failed after {attempt} attempt(s): "
                        f"HTTP {exc.code}"
                    )
                ) from exc
            except http.client.HTTPException as exc:
                # A dropped chunked response (IncompleteRead), a reset stream
                # or a bad status line is a transport failure: retry a fresh
                # request instead of crashing the task as an external defect.
                if attempt < attempts:
                    self._retry_sleep(attempt)
                    continue
                raise ModelError(
                    self._redact(
                        "model request failed after "
                        f"{attempts} attempts: {exc}"
                    )
                ) from exc
            except (urllib.error.URLError, OSError) as exc:
                self._raise_if_budget_spent(exc)
                if attempt < attempts:
                    self._retry_sleep(attempt)
                    continue
                raise ModelError(
                    self._redact(
                        "model request failed after "
                        f"{attempts} attempts: {exc}"
                    )
                ) from exc
            except json.JSONDecodeError as exc:
                if attempt < attempts:
                    self._retry_sleep(attempt)
                    continue
                raise ModelError(
                    self._redact("model endpoint returned invalid JSON")
                ) from exc
            except UnicodeDecodeError as exc:
                if attempt < attempts:
                    self._retry_sleep(attempt)
                    continue
                raise ModelError(
                    self._redact(
                        "model endpoint returned an unreadable body"
                    )
                ) from exc
            if not isinstance(body, dict):
                if attempt < attempts:
                    self._retry_sleep(attempt)
                    continue
                raise ModelError(
                    self._redact(
                        "model endpoint returned an unexpected response"
                    )
                )
            usage = body.get("usage")
            if isinstance(usage, dict):
                self.last_usage = usage
            answer = _answer_message(body)
            if answer is not None:
                return answer
            # An empty answer is a transient provider failure, not a product
            # defect: ask again the same way as a dropped response.
            if attempt < attempts:
                self._retry_sleep(attempt)
                continue
            raise ModelError(
                self._redact("model endpoint returned an empty answer")
            )
        if body is None:
            raise ModelError(self._redact("model request failed"))
        raise ModelError(
            self._redact("model endpoint returned an empty answer")
        )

    def _complete(
        self,
        messages: Sequence[ModelMessage],
        model: str | None = None,
    ) -> str:
        answer = self._request(messages, model)
        return str(answer.get("content") or "")

    supports_stream = True

    def stream(
        self,
        messages: Sequence[ModelMessage],
        model: str | None = None,
    ) -> Iterator[str]:
        """One request whose answer is yielded as its source produces it.

        The endpoint's own deltas are passed on in the order it writes them;
        nothing is buffered until the answer is complete. A source that hands
        the whole answer over in one body yields it as one piece.
        """

        self.budget.start()
        messages = _fit_request(messages, model, self.home)
        if not settings_store.usable_address(self.config.base_url):
            raise ModelError(
                self._redact(
                    _key_endpoint_explanation(
                        self.config.base_url, _missing_address_detail()
                    )
                )
            )
        payload: dict[str, Any] = {
            "model": model or DEFAULT_MODEL,
            "messages": [
                _message_payload(message) for message in messages
            ],
            "temperature": 0.2,
            "stream": True,
            "stream_options": {"include_usage": True},
        }
        request_url = f"{self.config.base_url.rstrip('/')}/chat/completions"
        attempts = max(1, min(int(self.config.retries) + 1, 10))
        self.last_usage = None
        self.last_stream_whole = False
        for attempt in range(1, attempts + 1):
            timeout = self._timeout_for_attempt()
            request = urllib.request.Request(
                request_url,
                data=json.dumps(payload).encode("utf-8"),
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self.config.api_key}",
                },
            )
            produced = False
            progress = self._progress()
            if progress is not None:
                progress.track()
                progress.mark_written(
                    len(json.dumps(payload).encode("utf-8"))
                )
            try:
                with self._opener(request, timeout=timeout) as response:
                    for raw in response:
                        if progress is not None:
                            progress.mark_read(
                                len(raw)
                                if isinstance(raw, (bytes, bytearray))
                                else len(str(raw).encode("utf-8"))
                            )
                        line = (
                            raw.decode("utf-8")
                            if isinstance(raw, bytes)
                            else str(raw)
                        ).strip()
                        if not line or line.startswith(":"):
                            continue
                        if line.startswith("data:"):
                            line = line[5:].strip()
                        if line == "[DONE]":
                            break
                        try:
                            body = json.loads(line)
                        except json.JSONDecodeError:
                            continue
                        if not isinstance(body, Mapping):
                            continue
                        usage = body.get("usage")
                        if isinstance(usage, Mapping):
                            self.last_usage = dict(usage)
                        choices = body.get("choices")
                        if not isinstance(choices, list) or not choices:
                            continue
                        choice = choices[0]
                        if not isinstance(choice, Mapping):
                            continue
                        content: Any = None
                        whole = False
                        delta = choice.get("delta")
                        if isinstance(delta, Mapping):
                            content = delta.get("content")
                        else:
                            message = choice.get("message")
                            if isinstance(message, Mapping):
                                content = message.get("content")
                                whole = True
                        if isinstance(content, list):
                            content = "".join(
                                str(part.get("text", ""))
                                for part in content
                                if isinstance(part, dict)
                            )
                        if isinstance(content, str) and content:
                            produced = True
                            self.last_stream_whole = whole
                            yield content
            except urllib.error.HTTPError as exc:
                exc.close()
                if exc.code in {401, 403}:
                    raise ModelError(
                        self._redact(
                            _key_endpoint_explanation(
                                self.config.base_url,
                                _credential_refused_detail(exc.code),
                            )
                        )
                    ) from exc
                if exc.code == 404:
                    raise ModelError(
                        self._redact(
                            _key_endpoint_explanation(
                                self.config.base_url,
                                _address_not_model_detail(exc.code),
                            )
                        )
                    ) from exc
                if (
                    exc.code in {429, 500, 502, 503, 504}
                    and attempt < attempts
                    and not produced
                ):
                    self._retry_sleep(attempt)
                    continue
                raise ModelError(
                    self._redact(
                        f"model request failed after {attempt} attempt(s): "
                        f"HTTP {exc.code}"
                    )
                ) from exc
            except (
                http.client.HTTPException,
                urllib.error.URLError,
                OSError,
            ) as exc:
                self._raise_if_budget_spent(exc)
                if attempt < attempts and not produced:
                    self._retry_sleep(attempt)
                    continue
                raise ModelError(
                    self._redact(
                        "model request failed after "
                        f"{attempts} attempts: {exc}"
                    )
                ) from exc
            except UnicodeDecodeError as exc:
                if attempt < attempts and not produced:
                    self._retry_sleep(attempt)
                    continue
                raise ModelError(
                    self._redact(
                        "model endpoint returned an unreadable body"
                    )
                ) from exc
            if not produced:
                # An empty answer is a transient provider failure, not a
                # product defect: ask again the same way as a dropped
                # response, as a completed call does.
                if attempt < attempts:
                    self._retry_sleep(attempt)
                    continue
                raise ModelError(
                    self._redact(
                        "model endpoint returned an empty answer"
                    )
                )
            return
        raise ModelError(self._redact("model request failed"))

    def complete_with_tools(
        self,
        messages: Sequence[ModelMessage],
        tools: Sequence[Mapping[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        """One model turn with native tool definitions."""

        self.budget.start()
        answer = self._request(messages, model, tools)
        return _reply(answer)

    def _retry_sleep(self, attempt: int) -> None:
        backoff = self.config.retry_backoff or (1.0,)
        delay = backoff[min(attempt - 1, len(backoff) - 1)]
        if delay > 0:
            time.sleep(delay)

    def _redact(self, message: str) -> str:
        if self.config.api_key:
            return message.replace(self.config.api_key, "***")
        return message


class BridgeModelClient:
    """File bridge for local runs driven by an external subagent.

    Each call writes a request file and waits for a response file. The driver
    is outside Forgel; it can be an external subagent, another agent or a
    human. This keeps a local run from spending provider budget.
    """

    answers_local = True

    def __init__(
        self,
        directory: Path,
        timeout: float | None = None,
        poll_interval: float = 0.05,
        home: Path | None = None,
    ) -> None:
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)
        self.budget = CallBudget(
            MODEL_BUDGET_SECONDS if timeout is None else timeout
        )
        self.poll_interval = poll_interval
        self.last_stream_whole = False
        self.home = home

    def renew_deadline(self) -> None:
        """Extend the budget after a successful liveness verdict."""

        self.budget.renew()

    def _remaining(self) -> float | None:
        remaining = self.budget.remaining()
        if remaining is not None and remaining <= 0:
            raise _unavailable(self.budget.seconds)
        return remaining

    def complete(
        self,
        messages: Sequence[ModelMessage],
        model: str | None = None,
    ) -> str:
        self.budget.start()
        problem = ""
        for attempt in range(1, BRIDGE_ATTEMPTS + 1):
            try:
                return self._complete_once(messages, model)
            except _UnusableAnswer as exc:
                problem = str(exc)
                if attempt >= BRIDGE_ATTEMPTS:
                    break
                self._remaining()
                time.sleep(self.poll_interval)
        raise _UnusableAnswer(problem or "bridge response is empty")

    def _response_json(self, path: Path) -> Any:
        """The driver's response file, once its text has settled.

        A driver may create the response file before it has written the
        whole answer. While the text parses it is used at once; text that
        does not parse yet is given the time an answer file takes to stop
        changing, so a partly written answer is never read as an unusable
        one and asked for again.
        """

        text = self._read_text(path) or ""
        try:
            return json.loads(text)
        except json.JSONDecodeError as exc:
            error = exc
        quiet = max(0.2, self.poll_interval * 4)
        previous = text
        since = time.monotonic()
        while True:
            self._remaining()
            if time.monotonic() - since >= quiet:
                raise error
            time.sleep(self.poll_interval)
            current = self._read_text(path) or ""
            if current == previous:
                continue
            previous = current
            since = time.monotonic()
            try:
                return json.loads(current)
            except json.JSONDecodeError as exc:
                error = exc

    def _complete_once(
        self,
        messages: Sequence[ModelMessage],
        model: str | None = None,
    ) -> str:
        messages = _fit_request(messages, model, self.home)
        request_id = (
            datetime_stamp()
            + "-"
            + uuid.uuid4().hex[:8]
        )
        request = {
            "id": request_id,
            "model": model or "",
            "messages": [
                {"role": message.role, "content": message.content}
                for message in messages
            ],
            "created_at": unix_now(),
        }
        write_json(self.directory / f"{request_id}.request.json", request)
        response_path = self.directory / f"{request_id}.response.json"
        text_path = self.directory / f"{request_id}.response.txt"
        error_path = self.directory / f"{request_id}.error.json"
        while True:
            self._remaining()
            if text_path.exists():
                content = text_path.read_text(encoding="utf-8")
                if content.strip():
                    return content
            if response_path.exists():
                try:
                    data = self._response_json(response_path)
                except (OSError, json.JSONDecodeError) as exc:
                    raise _UnusableAnswer(
                        f"bridge response is invalid: {exc}"
                    ) from exc
                content = (
                    data.get("content")
                    if isinstance(data, dict)
                    else data
                )
                if not isinstance(content, str) or not content.strip():
                    raise _UnusableAnswer("bridge response is empty")
                return content
            if error_path.exists():
                try:
                    data = json.loads(
                        error_path.read_text(encoding="utf-8")
                    )
                    detail = (
                        data.get("error", data)
                        if isinstance(data, dict)
                        else data
                    )
                except (OSError, json.JSONDecodeError):
                    detail = "driver reported an error"
                raise _UnusableAnswer(f"bridge driver error: {detail}")
            time.sleep(self.poll_interval)

    supports_stream = True

    def stream(
        self,
        messages: Sequence[ModelMessage],
        model: str | None = None,
    ) -> Iterator[str]:
        """Read the driver's answer while it writes it into the bridge.

        The driver appends the answer to the response text file and finishes
        it with the response file. A driver that only writes the whole text
        file is read as one piece once that file stops growing. An answer
        that cannot be used is asked for again while none of it was
        delivered.
        """

        self.budget.start()
        self.last_stream_whole = False
        problem = ""
        for attempt in range(1, BRIDGE_ATTEMPTS + 1):
            delivered = False
            try:
                for piece in self._stream_once(messages, model):
                    delivered = True
                    yield piece
                return
            except _UnusableAnswer as exc:
                problem = str(exc)
                if delivered or attempt >= BRIDGE_ATTEMPTS:
                    break
                self._remaining()
                time.sleep(self.poll_interval)
        raise _UnusableAnswer(problem or "bridge response is empty")

    def _stream_once(
        self,
        messages: Sequence[ModelMessage],
        model: str | None = None,
    ) -> Iterator[str]:
        messages = _fit_request(messages, model, self.home)
        request_id = datetime_stamp() + "-" + uuid.uuid4().hex[:8]
        request = {
            "id": request_id,
            "model": model or "",
            "messages": [
                {"role": message.role, "content": message.content}
                for message in messages
            ],
            "stream": True,
            "created_at": unix_now(),
        }
        write_json(self.directory / f"{request_id}.request.json", request)
        text_path = self.directory / f"{request_id}.response.txt"
        response_path = self.directory / f"{request_id}.response.json"
        error_path = self.directory / f"{request_id}.error.json"
        emitted = 0
        quiet_since: float | None = None
        quiet = max(0.5, self.poll_interval * 4)
        while True:
            self._remaining()
            if error_path.exists():
                try:
                    data = json.loads(
                        error_path.read_text(encoding="utf-8")
                    )
                    detail = (
                        data.get("error", data)
                        if isinstance(data, dict)
                        else data
                    )
                except (OSError, json.JSONDecodeError):
                    detail = "driver reported an error"
                raise _UnusableAnswer(f"bridge driver error: {detail}")
            content = self._read_text(text_path)
            if content is not None:
                if len(content) > emitted:
                    piece = content[emitted:]
                    emitted = len(content)
                    quiet_since = None
                    yield piece
                elif quiet_since is None:
                    quiet_since = time.monotonic()
            if response_path.exists():
                try:
                    data = self._response_json(response_path)
                except (OSError, json.JSONDecodeError) as exc:
                    raise _UnusableAnswer(
                        f"bridge response is invalid: {exc}"
                    ) from exc
                content = (
                    data.get("content")
                    if isinstance(data, dict)
                    else data
                )
                if not isinstance(content, str):
                    raise _UnusableAnswer("bridge response is empty")
                if len(content) > emitted:
                    if emitted == 0:
                        # The driver finished the answer without ever writing
                        # it in parts: it is one whole answer.
                        self.last_stream_whole = True
                    yield content[emitted:]
                    return
                if not content.strip():
                    raise _UnusableAnswer("bridge response is empty")
                return
            if (
                content is not None
                and quiet_since is not None
                and time.monotonic() - quiet_since >= quiet
            ):
                return
            time.sleep(self.poll_interval)

    @staticmethod
    def _read_text(path: Path) -> str | None:
        try:
            return path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return None


def datetime_stamp() -> str:
    from datetime import datetime, timezone

    return datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")


def unix_now() -> float:
    return time.time()


def cache_tokens(usage: Mapping[str, Any]) -> tuple[int, int]:
    """Provider cache hit and miss tokens, whatever shape the usage takes."""

    try:
        hit = usage.get("prompt_cache_hit_tokens")
        if hit is None:
            details = usage.get("prompt_tokens_details")
            if isinstance(details, Mapping):
                hit = details.get("cached_tokens")
        hit = int(hit or 0)
        miss = usage.get("prompt_cache_miss_tokens")
        if miss is None:
            miss = max(0, int(usage.get("prompt_tokens") or 0) - hit)
        miss = int(miss or 0)
    except (TypeError, ValueError):
        return 0, 0
    return max(0, hit), max(0, miss)


class UsageCounter:
    """Wrap a client and total the provider usage of every call."""

    def __init__(self, client: ModelClient) -> None:
        self.client = client
        self.supports_tools = bool(
            getattr(client, "supports_tools", False)
        )
        self.supports_stream = bool(
            getattr(client, "supports_stream", False)
        )
        self.answers_local = bool(
            getattr(client, "answers_local", False)
        )
        self.calls = 0
        self.input_tokens = 0
        self.output_tokens = 0
        self.cache_hit_tokens = 0
        self.cache_miss_tokens = 0

    def _count_usage(self) -> None:
        usage = getattr(self.client, "last_usage", None)
        if isinstance(usage, dict):
            self.input_tokens += int(usage.get("prompt_tokens") or 0)
            self.output_tokens += int(
                usage.get("completion_tokens") or 0
            )
            hit, miss = cache_tokens(usage)
            self.cache_hit_tokens += hit
            self.cache_miss_tokens += miss

    def complete(
        self,
        messages: Sequence[ModelMessage],
        model: str | None = None,
    ) -> str:
        text = self.client.complete(messages, model=model)
        self.calls += 1
        self._count_usage()
        return text

    def stream(
        self,
        messages: Sequence[ModelMessage],
        model: str | None = None,
    ) -> Iterator[str]:
        stream = getattr(self.client, "stream", None)
        if stream is None:
            raise ModelError("the model client cannot stream an answer")
        self.calls += 1
        try:
            yield from stream(messages, model=model)
        finally:
            self._count_usage()

    def complete_with_tools(
        self,
        messages: Sequence[ModelMessage],
        tools: Sequence[Mapping[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        reply = self.client.complete_with_tools(
            messages, tools, model=model
        )
        self.calls += 1
        self._count_usage()
        return reply


class ScriptedModelClient:
    """Return canned responses and record the prompts for inspection."""

    answers_local = True

    def __init__(
        self,
        responses: Sequence[str],
        classification: str = "question",
        home: Path | None = None,
    ) -> None:
        self._responses = list(responses)
        self.classification = classification
        self.requests: list[list[ModelMessage]] = []
        self.home = home

    def complete(
        self,
        messages: Sequence[ModelMessage],
        model: str | None = None,
    ) -> str:
        messages = _fit_request(messages, model, self.home)
        self.requests.append(list(messages))
        if (
            messages
            and messages[0].role == "system"
            and "You classify the owner's message" in messages[0].content
        ):
            return json.dumps({"kind": self.classification})
        if not self._responses:
            raise ModelError("scripted model client has no response left")
        return self._responses.pop(0)


class ProjectModel(str):
    """The project's model name, carrying the project's control path.

    Every role names the model it addresses with the project's configured
    model. Carrying the project's control path on that name lets a model
    client measure the request against the project's configured context
    window without changing how any role calls its client.
    """

    control: Path | None

    def __new__(
        cls, value: str, control: Path | None = None
    ) -> "ProjectModel":
        model = super().__new__(cls, value)
        model.control = control
        return model


def project_model_name(
    control: Path, environ: Mapping[str, str] | None = None
) -> str:
    """The project's model: environment over project over the default.

    The returned name is the project's control path source for the context
    window its requests are measured against.
    """

    control_path = Path(control) if control is not None else None
    try:
        name = str(
            settings_store.value(
                "models.default", control=control_path, environ=environ
            )
        )
    except settings_store.SettingsError:
        name = DEFAULT_MODEL
    return ProjectModel(name, control_path)


def _model_env_value(
    setting_key: str, env: Mapping[str, str]
) -> str | None:
    """The non-empty environment value a model setting has, when any."""

    setting = settings_store.find(setting_key)
    for name in setting.aliases:
        raw = env.get(name)
        if raw is not None and str(raw).strip():
            return str(raw).strip()
    return None


def _model_mode(home: Path, env: Mapping[str, str]) -> str | None:
    """The model mode, keeping the reading existing environment values get."""

    try:
        return str(
            settings_store.value("models.mode", home=home, environ=env)
        )
    except settings_store.SettingsError:
        raw = _model_env_value("models.mode", env)
        if raw is None:
            return None
        mode = raw.strip().lower()
        choices = settings_store.find("models.mode").value.choices
        return mode if mode in choices else "auto"


def _model_retries(home: Path, env: Mapping[str, str]) -> int | None:
    """The retry count, keeping the tolerance existing environment values had."""

    try:
        return int(
            settings_store.value("models.retries", home=home, environ=env)
        )
    except settings_store.SettingsError:
        raw = _model_env_value("models.retries", env)
        if raw is None:
            return None
        try:
            retries = int(raw)
        except ValueError:
            retries = 5
        return max(0, min(retries, 10))


def _model_backoff(
    home: Path, env: Mapping[str, str]
) -> tuple[float, ...] | None:
    """The retry waits, skipping malformed or negative environment items."""

    try:
        return tuple(
            settings_store.value(
                "models.retry_backoff", home=home, environ=env
            )
        )
    except settings_store.SettingsError:
        raw = _model_env_value("models.retry_backoff", env)
        if raw is None:
            return None
        values: list[float] = []
        for item in raw.split(","):
            try:
                value = float(item.strip())
            except ValueError:
                continue
            if value >= 0:
                values.append(value)
        return tuple(values)


def _build_model_client(
    home: Path,
    environ: Mapping[str, str] | None = None,
    log: Callable[[str], None] | None = None,
) -> ModelClient | None:
    """Build the configured client, or return ``None`` when no model is set."""

    env = environ if environ is not None else os.environ
    mode = _model_mode(home, env)
    if mode is None:
        if log:
            log("[model] invalid model configuration: models.mode")
        return None
    if mode == "off":
        return None
    if mode in {"bridge", "subagent"}:
        try:
            bridge = str(
                settings_store.value(
                    "models.bridge_dir", home=home, environ=env
                )
            )
        except settings_store.SettingsError as exc:
            if log:
                log(f"[model] invalid model setting: {exc}")
            return None
        directory = Path(bridge) if bridge else home / "model-bridge"
        return BridgeModelClient(directory, home=home)
    if mode == "script":
        path = home / "model-script.json"
        if not path.exists():
            if log:
                log(f"[model] script mode: {path} does not exist")
            return None
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            if log:
                log(f"[model] cannot read {path}: {exc}")
            return None
        responses = data.get("responses", []) if isinstance(data, dict) else data
        if not isinstance(responses, list):
            if log:
                log(f"[model] {path} must contain a list of responses")
            return None
        return ScriptedModelClient(
            [str(item) for item in responses], home=home
        )

    key = get_secret(home, "model.api_key", env)
    if not key:
        return None
    try:
        base_url = str(
            settings_store.value("models.base_url", home=home, environ=env)
        )
    except settings_store.SettingsError as exc:
        if log:
            log(f"[model] unusable model address: {exc}")
        base_url = ""
    retries = _model_retries(home, env)
    if retries is None:
        if log:
            log("[model] invalid model configuration: models.retries")
        return None
    backoff = _model_backoff(home, env)
    if backoff is None:
        if log:
            log("[model] invalid model configuration: models.retry_backoff")
        return None
    return OpenAICompatibleClient(
        ModelConfig(
            base_url=base_url,
            api_key=key,
            retries=retries,
            retry_backoff=tuple(backoff) or (1.0,),
        ),
        home=home,
    )


def answers_supplied_locally(
    client: object | None = None,
    environ: Mapping[str, str] | None = None,
) -> bool:
    """Whether this run's model answers are supplied from outside the product.

    A scripted run, a run driven through the file bridge and a run driven by an
    external subagent take their answers from a driver, not from the model
    provider, so they spend no provider budget. Work that needs the provider's
    own answers is live work and stays subject to the provider's spending
    schedule.
    """

    if client is not None and bool(getattr(client, "answers_local", False)):
        return True
    try:
        mode = str(settings_store.value("models.mode", environ=environ))
    except settings_store.SettingsError:
        return False
    return mode in LOCAL_ANSWER_MODES


def build_model_client(
    home: Path,
    environ: Mapping[str, str] | None = None,
    log: Callable[[str], None] | None = None,
    watch: bool = True,
    gate: Callable[[], None] | None = None,
) -> ModelClient | None:
    """Build the configured client, watched for liveness unless disabled.

    Every call a model makes through the client is watched: once it runs
    longer than the watchdog threshold, a judging agent decides whether it
    can finish by itself. ``watch=False`` builds the raw client the judge
    itself uses, so the judge never watches itself. ``gate`` is asked before
    every watched call; the model family's adapter uses it to hold the step
    while its own schedule says work must not start.
    """

    client = _build_model_client(home, environ=environ, log=log)
    if client is None or not watch:
        return client
    from .watchdog import WatchedModelClient

    return WatchedModelClient(client, log=log, gate=gate)
