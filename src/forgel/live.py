"""One interactive session's work, streamed as ordered events.

A session is opened for exactly one project and stays open across requests.
A caller sends a message and reads events while that request runs:

- ``request`` — the message was accepted as its own request;
- ``text`` — a piece of the assistant's answer, in production order;
- ``step`` — one step the agent took: ``action`` is what it did, ``target`` is
  what it acted on, ``ok`` says whether it succeeded and ``detail`` carries the
  reason when it did not;
- ``proposal`` — the file changes the request intends to make, as one
  reviewable proposal: every affected file with its nature and the lines it
  adds and removes, and the fact that it awaits the owner's decision;
- ``decision`` — the outcome of a decision: ``decision`` is what was decided,
  ``ok`` says whether it took effect, ``text`` states the outcome for the owner
  and ``files`` reports every file of the proposal as it actually is;
- ``outcome`` — the single terminal event of the request: ``completed``,
  ``failed``, ``interrupted`` or ``awaiting_confirmation``, which says the
  request produced a proposal that is not decided and therefore not done.

Text pieces and steps share one stream, so their order matches the order in
which the work happened, and the outcome is the last event of its request.
Only the caller that opened the session reads its stream. A message sent while
a request runs is accepted into the same session and starts after the running
request's outcome; interrupting stops the running request and keeps the work it
already produced. The session survives completion, failure and interruption:
the dialogue it already has stays the context of the next request.

A request that would change the project's files writes nothing by itself. The
engine states it as a proposal, the caller confirms or rejects the whole
proposal with :meth:`LiveSession.decide`, and only a confirmation applies
exactly what the proposal showed. The pending proposal is kept with the session
record, so a caller that restarts receives it again and can still decide it; a
proposal that was already decided reports its recorded outcome instead of
changing anything a second time.
"""

from __future__ import annotations

import queue
import threading
from dataclasses import dataclass, field
from typing import Any, Callable, Iterator, Mapping

from . import language
from .agent import ProjectAgent, RequestInterrupted, append_history
from .chat import CommandRouter
from .config import Settings
from .file_changes import (
    ACCEPTED,
    PENDING,
    REJECTED,
    SUPERSEDED,
    ChangeError,
    Proposal,
    apply_proposal,
    create_proposal,
    describe,
    load_proposals,
    refresh_proposal,
    repo_for,
    save_proposals,
)
from .file_changes import FAILED as PROPOSAL_FAILED
from .i18n import t as _t
from .layout import ProjectLayout
from .ledger import Ledger
from .model import ModelClient, build_model_client
from .outcome import handle_outcome
from .projects import resolve_project
from .session import ledger_key, set_session_project

REQUEST = "request"
TEXT = "text"
STEP = "step"
PROPOSAL = "proposal"
DECISION = "decision"
OUTCOME = "outcome"

COMPLETED = "completed"
FAILED = "failed"
INTERRUPTED = "interrupted"
# The request produced a proposal and is not done until the owner decides it.
AWAITING = PENDING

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


@dataclass
class _Decision:
    """One answer to a proposal, taken in this session."""

    proposal: str
    accepted: bool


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
        self._store = str(self._key)
        self.layout = ProjectLayout.detect(self.project["workspace"])
        counter, total, recorded = load_proposals(self.layout, self._store)
        self._work: queue.Queue[_Request | _Decision | None] = queue.Queue()
        self._events: queue.Queue[dict[str, Any] | None] = queue.Queue()
        self._lock = threading.Lock()
        self._current: _Request | None = None
        self._agent: ProjectAgent | None = None
        self._counter = counter
        self._proposal_counter = total
        self._proposals: dict[str, Proposal] = {
            item.id: item for item in recorded
        }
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
                    target=self._work_loop, name="forgel-live", daemon=True
                )
                self._worker.start()
        return self

    def close(self) -> None:
        """Stop accepting messages; queued work still finishes."""

        with self._lock:
            if self._closed:
                return
            self._closed = True
        self._work.put(None)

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
        self._work.put(request)
        return request.id

    def decide(self, proposal: str, accepted: bool = True) -> bool:
        """Confirm or reject one proposal of this session.

        The decision is carried out in the same order as the session's
        requests, so it is applied after the work that produced the proposal.
        """

        with self._lock:
            if self._closed:
                raise LiveSessionError("the session is closed")
        self._work.put(
            _Decision(proposal=str(proposal or "").strip(), accepted=bool(accepted))
        )
        return True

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

    # -------------------------------------------------------------- proposals

    def pending_proposals(self) -> list[Proposal]:
        """The proposals of this session that still await a decision."""

        pending = [item for item in self._proposals.values() if item.pending]
        return sorted(pending, key=lambda item: _number(item.id))

    def proposal(self, proposal_id: str) -> Proposal | None:
        """One recorded proposal of this session, decided or not."""

        return self._proposals.get(str(proposal_id or "").strip())

    # ----------------------------------------------------------------- worker

    def _work_loop(self) -> None:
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
                for proposal in self.pending_proposals():
                    self._events.put(self._proposal_event(proposal))
                while True:
                    item = self._work.get()
                    if item is None:
                        return
                    if isinstance(item, _Decision):
                        self._decide(ledger, item)
                        continue
                    with self._lock:
                        self._current = item
                    try:
                        self._run(router, item)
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
        agent = ProjectAgent(self.settings, ledger, client)
        agent.change_proposals = True
        return agent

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
            if outcome.kind == "file_changes":
                self._propose(request, outcome)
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

    def _propose(self, request: _Request, outcome: Any) -> None:
        """State the request's file changes, or answer when nothing changes."""

        changes = list(outcome.payload.get("changes") or [])
        repo = str(outcome.payload.get("repo") or "")
        try:
            proposal = create_proposal(
                self.layout,
                self.session,
                request.id,
                repo,
                changes,
                lang=language.detect(request.text),
                number=self._proposal_counter + 1,
            )
        except ChangeError as exc:
            self._finish(
                request, FAILED, self._failure_text(request.text, str(exc))
            )
            return
        if proposal is None:
            for piece in _pieces(outcome.text):
                self._events.put(
                    {"event": TEXT, "request": request.id, "text": piece}
                )
            self._finish(request, COMPLETED, kind=outcome.kind)
            return
        self._proposal_counter += 1
        self._proposals[proposal.id] = proposal
        try:
            self._save()
        except OSError as exc:
            self._proposals.pop(proposal.id, None)
            self._proposal_counter -= 1
            self._finish(
                request, FAILED, self._failure_text(request.text, str(exc))
            )
            return
        for piece in _pieces(outcome.text):
            if request.stop.is_set():
                self._finish(request, INTERRUPTED)
                return
            self._events.put(
                {"event": TEXT, "request": request.id, "text": piece}
            )
        self._events.put(self._proposal_event(proposal))
        self._finish(request, AWAITING, proposal=proposal.id)

    def _decide(self, ledger: Ledger, decision: _Decision) -> None:
        """Carry out one decision on exactly what the proposal showed."""

        proposal = self._proposals.get(decision.proposal)
        if proposal is None:
            self._events.put(
                self._decision_event(
                    decision.proposal,
                    "",
                    "none",
                    False,
                    _t(
                        "en",
                        "proposal_unknown",
                        proposal=decision.proposal or "—",
                    ),
                )
            )
            return
        if not proposal.pending:
            text = _t(
                proposal.lang,
                "proposal_already",
                status=_t(
                    proposal.lang, f"proposal_status_{proposal.status}"
                ),
                proposal=proposal.id,
            )
            self._events.put(
                self._decision_event(
                    proposal.id,
                    proposal.request,
                    proposal.status,
                    False,
                    text,
                )
            )
            return
        if not decision.accepted:
            self._settle(proposal.decided(REJECTED))
            text = _t(
                proposal.lang,
                "proposal_rejected",
                files=len(proposal.files),
            )
            self._record(ledger, proposal, "rejected", text)
            self._events.put(
                self._decision_event(
                    proposal.id,
                    proposal.request,
                    "rejected",
                    True,
                    text,
                    [item.view() for item in proposal.files],
                )
            )
            return
        try:
            result = apply_proposal(self.layout, proposal)
        except Exception as exc:  # noqa: BLE001 - the session stays open
            self._failed(ledger, proposal, str(exc))
            return
        if result["stale"]:
            try:
                self._retire(ledger, proposal, result["stale"])
            except Exception as exc:  # noqa: BLE001 - the session stays open
                self._failed(ledger, proposal, str(exc))
            return
        if result["failures"]:
            failed = result["failures"][0]
            text = _t(
                proposal.lang,
                "proposal_failed",
                error=f"{failed['path']}: {failed['error']}",
                state=_state_text(result["files"]),
            )
            self._settle(proposal.decided(PROPOSAL_FAILED))
            self._record(ledger, proposal, "failed", text)
            self._events.put(
                self._decision_event(
                    proposal.id,
                    proposal.request,
                    "accepted",
                    False,
                    text,
                    result["files"],
                )
            )
            return
        text = _t(
            proposal.lang,
            "proposal_applied",
            files=len(proposal.files),
            paths=", ".join(result["applied"]),
        )
        self._settle(proposal.decided(ACCEPTED))
        self._record(ledger, proposal, "accepted", text)
        self._events.put(
            self._decision_event(
                proposal.id,
                proposal.request,
                "accepted",
                True,
                text,
                result["files"],
            )
        )

    def _failed(self, ledger: Ledger, proposal: Proposal, error: str) -> None:
        """Report an application that could not be carried out at all."""

        try:
            files = describe(self.layout, proposal)
        except Exception:  # noqa: BLE001 - the failure is the report
            files = []
        text = _t(
            proposal.lang,
            "proposal_failed",
            error=error,
            state=_state_text(files),
        )
        self._settle(proposal.decided(PROPOSAL_FAILED))
        self._record(ledger, proposal, "failed", text)
        self._events.put(
            self._decision_event(
                proposal.id,
                proposal.request,
                "accepted",
                False,
                text,
                files,
            )
        )

    def _retire(self, ledger: Ledger, proposal: Proposal, stale: list[str]) -> None:
        """Drop a proposal that no longer matches, and show a fresh one."""

        _, root = repo_for(self.layout, proposal.repo_id)
        fresh = refresh_proposal(proposal, root)
        superseded = proposal.decided(SUPERSEDED)
        if fresh is None:
            text = _t(
                proposal.lang,
                "proposal_no_change",
                paths=", ".join(stale),
            )
            self._settle(superseded)
            self._record(ledger, proposal, "superseded", text)
            self._events.put(
                self._decision_event(
                    proposal.id,
                    proposal.request,
                    "superseded",
                    False,
                    text,
                )
            )
            return
        text = _t(
            proposal.lang, "proposal_stale", paths=", ".join(stale)
        )
        self._proposal_counter += 1
        renewed = Proposal(
            id=f"p{self._proposal_counter}",
            session=fresh.session,
            request=fresh.request,
            repo_id=fresh.repo_id,
            status=PENDING,
            lang=fresh.lang,
            created=fresh.created,
            files=fresh.files,
        )
        self._proposals[renewed.id] = renewed
        self._settle(superseded)
        self._record(ledger, proposal, "superseded", text)
        self._events.put(
            self._decision_event(
                proposal.id,
                proposal.request,
                "superseded",
                False,
                text,
            )
        )
        self._events.put(self._proposal_event(renewed))

    def _settle(self, proposal: Proposal) -> None:
        """Keep the decided proposal in place of the pending one."""

        self._proposals[proposal.id] = proposal
        try:
            self._save()
        except OSError:
            pass

    def _record(
        self, ledger: Ledger, proposal: Proposal, decision: str, text: str
    ) -> None:
        """Record the accepted result as the engine's own work."""

        append_history(
            self.layout, "assistant", text, self.actor, session=self._store
        )
        try:
            project_id = str(self.project["id"])
            ledger.append_event(
                project_id,
                "proposal",
                status=decision,
                idempotency_key=(
                    f"{project_id}:proposal:{proposal.id}:{decision}"
                ),
                payload={
                    "proposal": proposal.id,
                    "request": proposal.request,
                    "session": self.session,
                    "decision": decision,
                    "files": proposal.paths,
                },
                generation=ledger.current_generation(project_id),
            )
        except Exception:  # noqa: BLE001 - the artifact is the record
            pass

    def _save(self) -> None:
        save_proposals(
            self.layout,
            self._store,
            self._counter,
            self._proposal_counter,
            list(self._proposals.values()),
        )

    def _proposal_event(self, proposal: Proposal) -> dict[str, Any]:
        event = {"event": PROPOSAL}
        event.update(proposal.view())
        return event

    @staticmethod
    def _decision_event(
        proposal: str,
        request: str,
        decision: str,
        ok: bool,
        text: str,
        files: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        event: dict[str, Any] = {
            "event": DECISION,
            "proposal": proposal,
            "request": request,
            "decision": decision,
            "ok": bool(ok),
            "text": text,
        }
        if files is not None:
            event["files"] = files
        return event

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
        self,
        request: _Request,
        outcome: str,
        reason: str = "",
        kind: str = "",
        proposal: str = "",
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
        if proposal:
            event["proposal"] = proposal
        self._events.put(event)

    @staticmethod
    def _failure_text(message: str, error: str) -> str:
        """What happened and the next step, in the message's language."""

        lang = language.detect(message)
        detail = str(error or "").strip() or _t(lang, "chat_error_word")
        return _t(lang, "failure_default", error=detail)


def _number(proposal_id: str) -> int:
    digits = "".join(
        character for character in proposal_id if character.isdigit()
    )
    return int(digits) if digits else 0


def _state_text(files: list[dict[str, Any]]) -> str:
    """Every file of a failed proposal, reported as it actually is."""

    return "; ".join(
        f"{item['path']}: {item['state']}" for item in files
    ) or "unknown"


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
