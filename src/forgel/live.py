"""One interactive session's work, streamed as ordered events.

A session is opened for exactly one project and stays open across requests.
A caller sends a message and reads events while that request runs:

- ``request`` — the message was accepted as its own request;
- ``text`` — a piece of the assistant's answer, in production order;
- ``step`` — one step the agent took: ``action`` is what it did, ``target`` is
  what it acted on, ``ok`` says whether it succeeded and ``detail`` carries the
  reason when it did not;
- ``outcome`` — the single terminal event of the request: ``completed``,
  ``failed`` or ``interrupted``, with the reason of a failure.

Text pieces and steps share one stream, so their order matches the order in
which the work happened, and the outcome is the last event of its request.
Only the caller that opened the session reads its stream. A message sent while
a request runs is accepted into the same session and starts after the running
request's outcome; interrupting stops the running request and keeps the work it
already produced. The session survives completion, failure and interruption:
the dialogue it already has stays the context of the next request.
"""

from __future__ import annotations

import queue
import threading
from dataclasses import dataclass, field
from typing import Any, Callable, Iterator, Mapping

from . import language
from .agent import ProjectAgent, RequestInterrupted
from .chat import CommandRouter
from .config import Settings
from .i18n import t as _t
from .ledger import Ledger
from .model import ModelClient, build_model_client
from .outcome import handle_outcome
from .projects import resolve_project
from .session import ledger_key, set_session_project

REQUEST = "request"
TEXT = "text"
STEP = "step"
OUTCOME = "outcome"

COMPLETED = "completed"
FAILED = "failed"
INTERRUPTED = "interrupted"

# A piece of assistant text is released once this many characters are known.
# It is a release size, not a limit: nothing of an answer is ever dropped.
TEXT_PIECE_CHARS = 120


class LiveSessionError(RuntimeError):
    """A session cannot be opened or used as asked."""


@dataclass
class _Request:
    """One accepted message and its own stop signal."""

    id: str
    text: str
    stop: threading.Event = field(default_factory=threading.Event)


def _pieces(text: str) -> Iterator[str]:
    value = str(text or "")
    for start in range(0, len(value), TEXT_PIECE_CHARS):
        yield value[start : start + TEXT_PIECE_CHARS]


class LiveSession:
    """A long-lived session bound to one project with an ordered event stream."""

    def __init__(
        self,
        settings: Settings,
        project: Mapping[str, Any],
        session: str = "local",
        actor: str = "owner",
        client: ModelClient | None = None,
        client_factory: Callable[[], ModelClient | None] | None = None,
    ) -> None:
        self.settings = settings
        self.project = dict(project)
        self.session = session
        self.actor = actor
        self._client = client
        self._client_factory = client_factory
        self._key = ledger_key(session)
        self._requests: queue.Queue[_Request | None] = queue.Queue()
        self._events: queue.Queue[dict[str, Any] | None] = queue.Queue()
        self._lock = threading.Lock()
        self._current: _Request | None = None
        self._agent: ProjectAgent | None = None
        self._counter = 0
        self._closed = False
        self._worker: threading.Thread | None = None

    # ------------------------------------------------------------- lifecycle

    def __enter__(self) -> "LiveSession":
        return self.start()

    def __exit__(self, *_exc: object) -> None:
        self.close()

    def start(self) -> "LiveSession":
        """Start the worker that carries out this session's requests."""

        with self._lock:
            if self._closed:
                raise LiveSessionError("the session is closed")
            if self._worker is None:
                self._worker = threading.Thread(
                    target=self._work, name="forgel-live", daemon=True
                )
                self._worker.start()
        return self

    def close(self) -> None:
        """Stop accepting messages; queued work still finishes."""

        with self._lock:
            if self._closed:
                return
            self._closed = True
        self._requests.put(None)

    # -------------------------------------------------------------- requests

    def send(self, text: str) -> str:
        """Accept one message and return the id of the request it starts."""

        raw = str(text or "").strip()
        if not raw:
            raise LiveSessionError("a message needs text")
        with self._lock:
            if self._closed:
                raise LiveSessionError("the session is closed")
            self._counter += 1
            request = _Request(id=f"r{self._counter}", text=raw)
        self._events.put(
            {"event": REQUEST, "request": request.id, "text": raw}
        )
        self._requests.put(request)
        return request.id

    def interrupt(self, request: str = "") -> bool:
        """Stop the running request; its caller gets an interrupted outcome."""

        with self._lock:
            current = self._current
        if current is None or (request and request != current.id):
            return False
        current.stop.set()
        return True

    # ---------------------------------------------------------------- events

    def next_event(self, timeout: float | None = None) -> dict[str, Any] | None:
        """The next event, or ``None`` once the session has ended.

        ``TimeoutError`` means the session is alive but produced nothing yet.
        """

        try:
            event = self._events.get(timeout=timeout)
        except queue.Empty:
            raise TimeoutError("no live event arrived in time") from None
        return event

    def events(self) -> Iterator[dict[str, Any]]:
        """Every event of this session, in production order."""

        while True:
            event = self._events.get()
            if event is None:
                return
            yield event

    # ----------------------------------------------------------------- worker

    def _work(self) -> None:
        try:
            ledger = Ledger(self.settings.db_path)
            try:
                self._agent = self._make_agent(ledger)
                router = CommandRouter(
                    self.settings,
                    ledger,
                    daemon_enabled=True,
                    agent=self._agent,
                )
                while True:
                    request = self._requests.get()
                    if request is None:
                        return
                    with self._lock:
                        self._current = request
                    try:
                        self._run(router, request)
                    finally:
                        with self._lock:
                            self._current = None
            finally:
                ledger.close()
        finally:
            # The stream ends with the worker, after every queued request.
            self._events.put(None)

    def _make_agent(self, ledger: Ledger) -> ProjectAgent | None:
        client = self._client
        if client is None and self._client_factory is not None:
            client = self._client_factory()
        if client is None and self._client_factory is None:
            client = build_model_client(self.settings.home)
        if client is None:
            return None
        return ProjectAgent(self.settings, ledger, client)

    def _run(self, router: CommandRouter, request: _Request) -> None:
        agent = self._agent
        if agent is not None:
            agent.on_step = (
                lambda action, target, ok, detail: self._step(
                    request, action, target, ok, detail
                )
            )
            agent.should_stop = request.stop.is_set
        try:
            try:
                outcome = handle_outcome(
                    router, self._key, request.text, self.actor
                )
            except RequestInterrupted:
                self._finish(request, INTERRUPTED)
                return
            except Exception as exc:  # noqa: BLE001 - the request fails
                self._finish(
                    request,
                    FAILED,
                    self._failure_text(request.text, str(exc)),
                )
                return
            if request.stop.is_set():
                self._finish(request, INTERRUPTED)
                return
            if outcome.failed:
                self._finish(
                    request,
                    FAILED,
                    self._failure_text(request.text, outcome.text),
                )
                return
            for piece in _pieces(outcome.text):
                if request.stop.is_set():
                    self._finish(request, INTERRUPTED)
                    return
                self._events.put(
                    {"event": TEXT, "request": request.id, "text": piece}
                )
            if request.stop.is_set():
                self._finish(request, INTERRUPTED)
                return
            self._finish(request, COMPLETED, kind=outcome.kind)
        finally:
            if agent is not None:
                agent.on_step = None
                agent.should_stop = None

    def _step(
        self,
        request: _Request,
        action: str,
        target: str,
        ok: bool,
        detail: str,
    ) -> None:
        if request.stop.is_set():
            return
        event: dict[str, Any] = {
            "event": STEP,
            "request": request.id,
            "action": str(action),
            "ok": bool(ok),
        }
        if target:
            event["target"] = str(target)
        if detail:
            event["detail"] = str(detail)
        self._events.put(event)

    def _finish(
        self, request: _Request, outcome: str, reason: str = "", kind: str = ""
    ) -> None:
        event: dict[str, Any] = {
            "event": OUTCOME,
            "request": request.id,
            "outcome": outcome,
        }
        if kind:
            event["kind"] = kind
        if reason:
            event["reason"] = reason
        self._events.put(event)

    @staticmethod
    def _failure_text(message: str, error: str) -> str:
        """What happened and the next step, in the message's language."""

        lang = language.detect(message)
        detail = str(error or "").strip() or _t(lang, "chat_error_word")
        return _t(lang, "failure_default", error=detail)


def open_session(
    settings: Settings,
    ledger: Ledger,
    project_id: str,
    session: str = "local",
    actor: str = "owner",
    client: ModelClient | None = None,
) -> LiveSession:
    """Open a session bound to one project for its whole lifetime."""

    project = resolve_project(ledger, str(project_id or "").strip())
    set_session_project(ledger, session, project["id"])
    return LiveSession(
        settings,
        project,
        session=session,
        actor=actor,
        client=client,
    ).start()
