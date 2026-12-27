"""One interactive session's work, streamed as ordered events.

A session is opened with an explicit scope: exactly one project its reader
names, or all projects. A session opened for one project is bound to it and
stays open across requests. A session opened for all projects carries the
reports of every project's work and nothing else: a message belongs to one
project, so it is sent on the session opened for that project.

Every event states the project it belongs to in ``project``. The events of a
session opened for one project all state that project. The work reports of a
session opened for all projects state the project whose work produced them,
so messages of different projects stay distinguishable in one order, and the
statement that nothing runs belongs to no single project and carries an empty
``project``.

A caller that names a project that does not exist is told so and receives no
event. A session never takes its scope from the engine's current or active
project, and reading a session changes neither which project the engine treats
as active nor any work.

A session opened for one project sends a message and reads events while that
request runs:

- ``request`` — the message was accepted as its own request;
- ``text`` — a piece of the assistant's answer, in production order. It
  carries ``live``: ``True`` when the piece is the answer's own text as its
  source produced it, and ``False`` when the source could only hand the
  answer over whole, in which case the answer arrives at once as one such
  piece and nothing waits for a reader;
- ``step`` — one step the agent takes: ``action`` is what it does, ``target``
  is what it acts on, ``step`` names the step, and ``state`` is ``running``
  when it begins and ``completed`` or ``failed`` when it finishes; ``detail``
  carries the reason when it failed;
- ``proposal`` — one file change the request intends to make: the file it
  touches with its nature and the lines it adds and removes, and the fact that
  it awaits the owner's decision. A request that changes several files raises
  one proposal per file, in the order the answer declared them;
- ``decision`` — the outcome of one decision: ``decision`` is what was decided,
  ``ok`` says whether it took effect, ``text`` states the outcome for the owner
  and ``files`` reports the file of the proposal as it actually is;
- ``outcome`` — the request's own event: ``awaiting_confirmation`` while one of
  its changes still awaits a decision, then ``completed`` or ``failed`` once
  every change of it is decided, naming each change's decision and state, or
  ``failed`` or ``interrupted`` for a request with no change to decide.
  ``incomplete`` marks a failed request whose answer was already readable in
  part when it stopped;
- ``progress`` — the work the engine is doing for a project on the stream of a
  caller that follows it: ``work`` is ``task`` or ``release``, ``project`` is
  the project whose work it is, ``id`` and ``title`` name it, ``stage`` is the
  state the work itself recorded, ``activity`` says what it is doing there, and
  ``final`` says the work has stopped in that state. A task report carries
   ``task_stage``, the concrete stage the task is at, and a release report
   carries ``release_stage``, the concrete stage the release is at; both carry
   the release's finished and total task counts when they apply. The stage
  already reached is reported when the caller starts following, every later
  state follows it in
  the order the work recorded them, and the state that ends the work is reported
  once;
- ``activity`` — one actual action of a model role or of the runtime, in the
  order it happened: ``actor`` names the role or ``runtime``, ``stage`` names
  the stage of the work, ``action`` and ``target`` say what was done, ``state``
  says whether it is ``running``, ``completed`` or ``failed``, and ``detail``
  carries the result or cause. The same ``id`` marks the start and the end of
  one action, and a retried action names the failed one in ``retry_of``;
- ``activity_progress`` — on-going progress for an action whose ``id`` is still
  running, so work in progress is distinguishable from a stall;
- ``history`` — when the caller starts following a release that is already
  under way: ``release`` and ``title`` name it, and ``entries`` lists the
  release's stages, its tasks' state changes and the actions taken on it in the
  order they happened, in the same form as the progress and activity reports;
- ``idle`` — nothing is running for this session's project, both when the caller
  starts following and again when the last work stops. No report ever carries
  another project's work. A session opened for all projects instead states that
  nothing runs when no project has work, both when the caller starts following
  and again when the last work of the last project stops, and that statement
  carries an empty ``project``.

Text pieces and steps share one stream, so their order matches the order in
which the work happened. A piece of the source's own answer is passed on while
it is written, and the request waits for the caller to read it before taking
the next, so a caller can interrupt an answer while it is still arriving. Only
the caller that opened the session reads its stream. A message sent while a
request runs is accepted into the same session and starts after the running
request's outcome; a message sent while a change decision is outstanding is
held and starts once that decision is settled. Interrupting stops the running
request and keeps the text it already passed on. The session survives
completion, failure and interruption: the dialogue it already has stays the
context of the next request, and the conversation record keeps each answer —
marked interrupted when only part of it was delivered — the steps it took and
the outcomes of the decisions taken in it.

A request that would change the project's files writes nothing by itself. The
engine states each change as its own proposal, the caller confirms or rejects
each proposal with :meth:`LiveSession.decide`, and only a confirmation applies
exactly what that proposal showed. Pending proposals are kept with the session
record, so a caller that restarts receives them again and can still decide
them; a proposal that was already decided reports its recorded outcome instead
of changing anything a second time.

A session opened for one project also follows the work the engine does for it —
the task it is working on and, while one runs, its release — on the same stream,
so the reports share one order with the session's own events. Following only
reads what that work itself records: the work is not advanced, delayed or
altered by a reader that stops reading, stalls or never reads, and another
project's work is never part of this session's reports. A session opened for
all projects follows the work of every project, because that is the only thing
it carries; its reports state each work's own project.

A session also reports the questions an agent waits on for its scope, so an
owner sitting at the prompt learns of a question without sending anything:

- ``question`` — a question an agent waits on, in the order the questions were
  asked. It carries the question's text, its project, whether it takes one
  answer or several, every option's label and description in the order the
  agent offered them, and the fact that the owner's own typed answer is
  available too. A session opened for one project reports only that project's
  questions; a session opened for every project reports each question with the
  project it was asked in. The question is reported when the session starts
  following and again when it starts waiting while the session is open, and
  never changes what waits;
- ``question_settled`` — the question stopped waiting because an answer was
  recorded for it, naming the question and the state it reached.

Reporting a question never answers it and never hands an answer to an agent, and
an approval or staging gate of the engine is never reported as a question.
Questions never displace the task and release progress already reported for the
same project and session: each is its own event on the same stream.
"""

from __future__ import annotations

import queue
import threading
from dataclasses import dataclass, field
from typing import Any, Callable, Iterable, Iterator, Mapping

from . import activity, language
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
    create_proposals,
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
from .progress import INTERVAL, AllProjectsWatch, ProgressWatch
from .projects import resolve_project
from .questions import Question, Reader
from .session import ledger_key, set_session_project

REQUEST = "request"
TEXT = "text"
STEP = "step"
PROPOSAL = "proposal"
DECISION = "decision"
OUTCOME = "outcome"
QUESTION = "question"
QUESTION_SETTLED = "question_settled"
# A question is reported with the same cadence as the work it accompanies.
QUESTION_INTERVAL = INTERVAL

COMPLETED = "completed"
FAILED = "failed"
INTERRUPTED = "interrupted"
# The request produced a proposal and is not done until the owner decides it.
AWAITING = PENDING

# How one answer reached its reader.
DELIVERED = "delivered"
PARTIAL = "partial"
ANSWER_FAILED = "answer_failed"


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


class LiveSession:
    """A long-lived session with an ordered event stream.

    A session is opened for exactly one project or for all projects. One
    project gives it a conversation and that project's work reports; all
    projects give it the work reports of every project and no conversation.
    """

    def __init__(
        self,
        settings: Settings,
        project: Mapping[str, Any] | None,
        session: str = "local",
        actor: str = "owner",
        client: ModelClient | None = None,
        client_factory: Callable[[], ModelClient | None] | None = None,
        progress: bool = False,
        projects: Iterable[tuple[str, ProjectLayout]] | None = None,
    ) -> None:
        self.settings = settings
        self.project = dict(project) if project is not None else None
        self.session = session
        self.actor = actor
        self.progress = bool(progress)
        # The projects whose work this stream reports when it is opened for
        # all projects.
        self.projects = list(projects or [])
        self._client = client
        self._client_factory = client_factory
        self._key = ledger_key(session)
        self._store = str(self._key)
        self.layout = (
            ProjectLayout.detect(self.project["workspace"])
            if self.project is not None
            else None
        )
        counter: int
        total: int
        recorded: list[Proposal]
        if self.layout is not None:
            counter, total, recorded = load_proposals(self.layout, self._store)
        else:
            counter, total, recorded = 0, 0, []
        self._work: queue.Queue[_Request | _Decision | None] = queue.Queue()
        self._events: queue.Queue[dict[str, Any] | None] = queue.Queue()
        # One answer piece is in flight at a time: the request waits for the
        # caller to read it before producing the next, so the caller can
        # interrupt an answer while it is still arriving.
        self._read = threading.Event()
        self._read.set()
        self._lock = threading.Lock()
        self._current: _Request | None = None
        self._agent: ProjectAgent | None = None
        self._streamed: list[str] = []
        self._answer_live = False
        self._step_number = 0
        self._step_open = ""
        self._counter = counter
        self._proposal_counter = total
        self._proposals: dict[str, Proposal] = {
            item.id: item for item in recorded
        }
        # The changes of each request still awaiting a decision, by proposal id
        # in the order the answer declared them. A request completes once all
        # of them are decided. Restored for a session that reopens with a
        # pending change.
        self._changes: dict[str, list[str]] = {}
        for item in sorted(
            (item for item in recorded if item.pending), key=lambda it: _number(it.id)
        ):
            self._changes.setdefault(item.request, []).append(item.id)
        # Messages accepted while a change decision is outstanding run after it.
        self._held: list[_Request] = []
        # The text of each decision taken, so a failed change can state its cause.
        self._notes: dict[str, str] = {}
        self._closed = False
        self._worker: threading.Thread | None = None
        self._watch: ProgressWatch | AllProjectsWatch | None = None
        self._questions: QuestionWatch | None = None

    # ------------------------------------------------------------- lifecycle

    def __enter__(self) -> "LiveSession":
        return self.start()

    def __exit__(self, *_exc: object) -> None:
        self.close()

    def start(self) -> "LiveSession":
        """Start the worker that carries out this session's requests.

        A session opened for one project follows its work when ``progress``
        asks for it. A session opened for all projects always follows every
        project's work: those reports are what it carries. Every session also
        reports the agent questions its scope waits on, so a pending question
        reaches the owner without a message.
        """

        with self._lock:
            if self._closed:
                raise LiveSessionError("the session is closed")
            if self._worker is None:
                watch: ProgressWatch | AllProjectsWatch | None = None
                if self.layout is not None and self.progress:
                    watch = ProgressWatch(
                        self.layout,
                        self._emit,
                        project=self.project_id,
                        history_event=True,
                    )
                elif self.project is None:
                    watch = AllProjectsWatch(
                        self.projects, self._emit, history_event=True
                    )
                if watch is not None:
                    # The stream opens with the stage the work already reached,
                    # or with the statement that nothing runs.
                    watch.attach()
                self._watch = watch
                asking = QuestionWatch(
                    [(self.project_id, self.layout)]
                    if self.layout is not None
                    else self.projects,
                    self._emit,
                )
                # The questions already waiting follow the work reports, so
                # they never displace what the session already states.
                asking.attach()
                self._questions = asking
                self._worker = threading.Thread(
                    target=self._work_loop, name="forgel-live", daemon=True
                )
                self._worker.start()
                if watch is not None:
                    watch.start()
                asking.start()
        return self

    @property
    def project_id(self) -> str:
        """The project this stream belongs to, or empty when it belongs to none."""

        return str(self.project["id"]) if self.project is not None else ""

    def _emit(self, event: dict[str, Any]) -> None:
        """Put one event on the stream, stating the project it belongs to."""

        event.setdefault("project", self.project_id)
        self._events.put(event)

    def close(self) -> None:
        """Stop accepting messages; queued work still finishes."""

        with self._lock:
            if self._closed:
                return
            self._closed = True
        self._work.put(None)

    # -------------------------------------------------------------- requests

    def send(self, text: str) -> str:
        """Accept one message and return the id of the request it starts.

        The message is kept exactly as it was given — its line breaks and
        formatting included — and no size limit is applied to it. A session
        opened for all projects has no project a message could belong to, so
        it refuses a message instead of guessing one.
        """

        raw = str(text or "")
        if not raw.strip():
            raise LiveSessionError("a message needs text")
        with self._lock:
            if self._closed:
                raise LiveSessionError("the session is closed")
            if self.project is None:
                raise LiveSessionError(
                    "this stream is opened for all projects and takes no "
                    "message; open it for the project the message belongs to"
                )
            self._counter += 1
            request = _Request(id=f"r{self._counter}", text=raw)
        self._emit({"event": REQUEST, "request": request.id, "text": raw})
        if self.layout is not None:
            activity.step(
                self.layout,
                actor=activity.ACTOR_RUNTIME,
                stage="intake and control",
                action="accept the request",
                target=raw[:200],
                detail=request.id,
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
            if self.project is None:
                raise LiveSessionError(
                    "this stream is opened for all projects and has no "
                    "change to decide"
                )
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
        # The caller has seen the previous event: the request may produce the
        # next answer piece.
        self._read.set()
        return event

    def events(self) -> Iterator[dict[str, Any]]:
        """Every event of this session, in production order."""

        while True:
            event = self._events.get()
            self._read.set()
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
            if self.layout is None:
                # A stream opened for all projects carries no conversation of
                # its own, so there is no work item it could carry out.
                self._drain_requests()
                return
            ledger = Ledger(self.settings.db_path)
            try:
                self._agent = self._make_agent(ledger)
                router = CommandRouter(
                    self.settings,
                    ledger,
                    daemon_enabled=True,
                    agent=self._agent,
                    announce=self._announce,
                )
                for proposal in self.pending_proposals():
                    self._emit(self._proposal_event(proposal))
                while True:
                    item = self._work.get()
                    if item is None:
                        return
                    if isinstance(item, _Decision):
                        proposal = self._proposals.get(item.proposal)
                        self._decide(ledger, item)
                        if proposal is not None:
                            self._settle_request(proposal.request)
                        self._resume(ledger, router)
                        continue
                    if self._awaiting_decision():
                        # The message is accepted and kept; it runs once the
                        # change decision raised before it is settled.
                        self._held.append(item)
                        continue
                    self._carry(router, item)
            finally:
                ledger.close()
        finally:
            # Progress stops with the session, so no report follows the
            # stream's own end; the stream ends after every queued request.
            if self._watch is not None:
                flush = getattr(self._watch, "flush", None)
                if callable(flush):
                    flush()
                self._watch.stop()
            if self._questions is not None:
                self._questions.stop()
            self._events.put(None)

    def _drain_requests(self) -> None:
        """Wait for the end of a stream that carries no conversation."""

        while self._work.get() is not None:
            continue

    def _awaiting_decision(self) -> bool:
        """Whether any change of this session still awaits a decision."""

        return any(item.pending for item in self._proposals.values())

    def _carry(self, router: CommandRouter, item: _Request) -> None:
        """Run one accepted message as the session's current request."""

        with self._lock:
            self._current = item
        try:
            self._run(router, item)
        finally:
            with self._lock:
                self._current = None

    def _resume(self, ledger: Ledger, router: CommandRouter) -> None:
        """Run the messages held behind a decision, in submission order."""

        while self._held and not self._awaiting_decision():
            self._carry(router, self._held.pop(0))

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
        self._step_number = 0
        self._step_open = ""
        self._streamed = []
        self._answer_live = False
        if agent is not None:
            agent.on_step = (
                lambda action, target, state, detail: self._step(
                    request, action, target, state, detail
                )
            )
            agent.on_text = (
                lambda piece, live: self._text(request, piece, live)
            )
            agent.should_stop = request.stop.is_set
        try:
            try:
                outcome = handle_outcome(
                    router, self._key, request.text, self.actor
                )
            except RequestInterrupted:
                self._keep_partial()
                self._finish(request, INTERRUPTED)
                return
            except Exception as exc:  # noqa: BLE001 - the request fails
                self._fail(request, str(exc))
                return
            if request.stop.is_set():
                self._keep_partial()
                self._finish(request, INTERRUPTED)
                return
            if outcome.failed:
                self._fail(request, outcome.text)
                return
            if outcome.kind == "file_changes":
                self._propose(request, outcome)
                return
            # A routed command records its own reply; an answer does not.
            delivered = self._answer(
                request, outcome.text, record=outcome.kind != "action"
            )
            if delivered == ANSWER_FAILED:
                return
            if delivered != DELIVERED:
                self._finish(request, INTERRUPTED)
                return
            self._finish(request, COMPLETED, kind=outcome.kind)
        finally:
            if agent is not None:
                agent.on_step = None
                agent.on_text = None
                agent.should_stop = None

    def _propose(self, request: _Request, outcome: Any) -> None:
        """State each file change of the request, or answer when nothing changes.

        The answer is delivered first, so an interrupted answer never leaves a
        change standing that was never shown in full. Each file change then
        becomes its own proposal and is shown in the order the answer named it.
        """

        changes = list(outcome.payload.get("changes") or [])
        repo = str(outcome.payload.get("repo") or "")
        try:
            proposals = create_proposals(
                self.layout,
                self.session,
                request.id,
                repo,
                changes,
                lang=language.detect(request.text),
                number=self._proposal_counter + 1,
            )
        except ChangeError as exc:
            self._fail(request, str(exc))
            return
        if not proposals:
            delivered = self._answer(request, outcome.text)
            if delivered == ANSWER_FAILED:
                return
            self._finish(
                request,
                COMPLETED if delivered == DELIVERED else INTERRUPTED,
                kind=outcome.kind,
            )
            return
        delivered = self._answer(request, outcome.text)
        if delivered == ANSWER_FAILED:
            return
        if delivered != DELIVERED:
            self._finish(request, INTERRUPTED)
            return
        for proposal in proposals:
            self._proposals[proposal.id] = proposal
        self._proposal_counter += len(proposals)
        self._changes[request.id] = [item.id for item in proposals]
        try:
            self._save()
        except OSError as exc:
            for proposal in proposals:
                self._proposals.pop(proposal.id, None)
            self._proposal_counter -= len(proposals)
            self._changes.pop(request.id, None)
            self._fail(request, str(exc))
            return
        for proposal in proposals:
            self._emit(self._proposal_event(proposal))
        self._finish(
            request,
            AWAITING,
            proposal=proposals[0].id,
            proposals=[item.id for item in proposals],
        )

    def _answer(self, request: _Request, text: str, record: bool = True) -> str:
        """Pass on the answer's text and say how it reached its reader.

        The text the source already produced is delivered live. Whatever the
        runtime adds to it, and an answer the source could only hand over
        whole, follows as one more piece with no pause added.
        """

        value = str(text or "")
        streamed = "".join(self._streamed)
        if streamed and not value.startswith(streamed):
            # The answer changed after part of it was read. Keep that part and
            # never splice the changed answer onto it.
            self._fail(
                request, "the answer changed while it was being written"
            )
            return ANSWER_FAILED
        if request.stop.is_set():
            self._keep_partial()
            return PARTIAL
        remaining = value[len(streamed) :]
        if remaining:
            self._deliver(request, remaining, live=self._answer_live)
            streamed += remaining
        if record and streamed.strip():
            self._record_answer(streamed, False)
        return DELIVERED

    def _text(self, request: _Request, piece: str, live: bool) -> None:
        """Pass one piece of the answer on while it is still being written."""

        if request.stop.is_set():
            raise RequestInterrupted("the caller interrupted the request")
        if not piece:
            return
        if live:
            self._answer_live = True
        self._streamed.append(piece)
        self._deliver(request, piece, live=live)

    def _announce(self, _chat_id: int, text: str) -> None:
        """Pass one message to the client while its request still runs."""

        with self._lock:
            current = self._current
        if current is None or not text:
            return
        self._emit(
            {
                "event": TEXT,
                "request": current.id,
                "text": text + "\n\n",
                "live": False,
            }
        )

    def _deliver(self, request: _Request, piece: str, live: bool) -> None:
        """Release one readable piece and let the caller read it."""

        if not piece:
            return
        self._read.clear()
        self._emit(
            {
                "event": TEXT,
                "request": request.id,
                "text": piece,
                "live": bool(live),
            }
        )
        # Wait for the caller to read this piece before producing the next
        # one, so the answer can be interrupted while it arrives.
        self._read.wait(timeout=5)

    def _keep_partial(self) -> None:
        """Keep the text an interrupted answer already passed on."""

        partial = "".join(self._streamed)
        if partial.strip():
            self._record_answer(partial, True)

    def _fail(self, request: _Request, error: str) -> None:
        """Report a request that could not be answered, and keep it readable."""

        partial = "".join(self._streamed)
        incomplete = bool(partial.strip())
        if incomplete:
            self._record_answer(partial, False, state="incomplete")
        text = self._failure_text(request.text, error)
        self._record_answer(text, False)
        self._finish(request, FAILED, text, incomplete=incomplete)

    def _record_answer(
        self, text: str, interrupted: bool, state: str = ""
    ) -> None:
        """Keep the answer this session delivered in the conversation record."""

        if self.layout is None or not text.strip():
            return
        try:
            append_history(
                self.layout,
                "assistant",
                text,
                self.actor,
                session=self._store,
                interrupted=interrupted,
                state=state,
            )
        except OSError:
            pass

    def _decide(self, ledger: Ledger, decision: _Decision) -> None:
        """Carry out one decision on exactly what the proposal showed."""

        proposal = self._proposals.get(decision.proposal)
        if proposal is None:
            self._emit(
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
            self._emit(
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
            self._emit(
                self._decision_event(
                    proposal.id,
                    proposal.request,
                    "rejected",
                    True,
                    text,
                    [
                        dict(item.view(), state="unchanged")
                        for item in proposal.files
                    ],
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
            self._emit(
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
        self._emit(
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
        self._emit(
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
            self._emit(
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
        ids = self._changes.get(proposal.request)
        if ids:
            self._changes[proposal.request] = [
                renewed.id if item == proposal.id else item for item in ids
            ]
        self._settle(superseded)
        self._record(ledger, proposal, "superseded", text)
        self._emit(
            self._decision_event(
                proposal.id,
                proposal.request,
                "superseded",
                False,
                text,
            )
        )
        self._emit(self._proposal_event(renewed))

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

        self._notes[proposal.id] = text
        append_history(
            self.layout, "assistant", text, self.actor, session=self._store
        )
        try:
            project_id = self.project_id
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

    def _settle_request(self, request: str) -> None:
        """Report the request's completion once every change of it is decided."""

        ids = self._changes.get(request)
        if not ids:
            return
        known = [self._proposals.get(item) for item in ids]
        if any(item is None or item.pending for item in known):
            return
        settled = [item for item in known if item is not None]
        del self._changes[request]
        changes = [
            {
                "proposal": item.id,
                "path": item.paths[0] if item.paths else "",
                "decision": item.status,
                "state": self._change_state(item),
            }
            for item in settled
        ]
        failed = next(
            (
                self._notes.get(item.id, "")
                for item in settled
                if item.status == PROPOSAL_FAILED
            ),
            "",
        )
        event: dict[str, Any] = {
            "event": OUTCOME,
            "request": request,
            "outcome": FAILED if failed else COMPLETED,
            "kind": "file_changes",
            "changes": changes,
            "text": _changes_report(settled),
        }
        if failed:
            event["reason"] = failed
        self._emit(event)

    def _change_state(self, proposal: Proposal) -> str:
        """What the file of a decided proposal actually is now."""

        if proposal.status in (REJECTED, SUPERSEDED):
            return "unchanged"
        try:
            files = describe(self.layout, proposal)
        except Exception:  # noqa: BLE001 - the state is the report
            return "unknown"
        return files[0]["state"] if files else "unknown"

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
        state: str,
        detail: str,
    ) -> None:
        """Report one step as it begins and again when it finishes."""

        # Once a request is interrupted, an action that had not been reported
        # as begun is not reported as finished either.
        if request.stop.is_set() and (state == "running" or not self._step_open):
            return
        if state == "running":
            self._step_number += 1
            self._step_open = f"{request.id}.{self._step_number}"
        event: dict[str, Any] = {
            "event": STEP,
            "request": request.id,
            "step": self._step_open or f"{request.id}.{self._step_number}",
            "actor": "project agent",
            "stage": "intake and control",
            "action": str(action),
            "state": str(state),
        }
        if target:
            event["target"] = str(target)
        if state != "running":
            event["ok"] = state == "completed"
            if detail:
                event["detail"] = str(detail)
            self._step_open = ""
        self._emit(event)

    def _finish(
        self,
        request: _Request,
        outcome: str,
        reason: str = "",
        kind: str = "",
        proposal: str = "",
        proposals: list[str] | None = None,
        incomplete: bool = False,
    ) -> None:
        watcher = self._watch
        if watcher is not None:
            # Report the request's own actions and state changes before its
            # outcome, so none is left behind the closing event.
            flush = getattr(watcher, "flush", None)
            if callable(flush):
                flush()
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
        if proposals:
            event["proposals"] = list(proposals)
        if incomplete:
            event["incomplete"] = True
        self._emit(event)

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


def _changes_report(proposals: list[Proposal]) -> str:
    """What happened to each change of one request, in the order they were shown."""

    return ", ".join(
        f"{item.paths[0]}: {_t(item.lang, f'proposal_status_{item.status}')}"
        for item in proposals
        if item.paths
    )


class QuestionWatch:
    """Report the agent questions a session's scope waits on.

    A waiting question is reported once when the session starts following and
    again when it starts waiting while the session is open, so an owner who
    sends nothing still sees it, and once more when it stops waiting. Reporting
    reads the question records only: it never answers a question, never hands
    an answer to an agent and never changes what waits.
    """

    def __init__(
        self,
        projects: Iterable[tuple[str, ProjectLayout]],
        emit: Callable[[dict[str, Any]], None],
        interval: float = QUESTION_INTERVAL,
    ) -> None:
        self._targets = [
            (str(project), layout) for project, layout in projects
        ]
        self._readers = {
            project: Reader(layout) for project, layout in self._targets
        }
        self._emit = emit
        self._interval = interval
        self._waiting: set[str] = set()
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    # ------------------------------------------------------------- lifecycle

    def attach(self) -> None:
        """Report every question that already waits for this scope."""

        self._cycle()

    def start(self) -> None:
        if self._thread is not None:
            return
        self._thread = threading.Thread(
            target=self._run, name="forgel-questions", daemon=True
        )
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        thread = self._thread
        if thread is not None and thread is not threading.current_thread():
            thread.join(timeout=max(1.0, self._interval * 10))
        self._thread = None

    def _run(self) -> None:
        while not self._stop.wait(self._interval):
            try:
                self._cycle()
            except Exception:  # noqa: BLE001 - reporting never stops the session
                continue

    # --------------------------------------------------------------- reports

    def _asked(self) -> list[tuple[str, Question]]:
        """Every question of this scope, in the order they were asked."""

        items = [
            (project, question)
            for project, _layout in self._targets
            for question in self._readers[project].questions()
        ]
        items.sort(key=lambda item: (item[1].asked_at, item[1].id))
        return items

    def _cycle(self) -> None:
        """Report each question that started or stopped waiting."""

        waiting: set[str] = set()
        for project, question in self._asked():
            if question.pending:
                waiting.add(question.id)
                if question.id in self._waiting:
                    continue
                self._waiting.add(question.id)
                event = question.payload()
                event.update(
                    {"event": QUESTION, "project": project, "pending": True}
                )
                self._emit(event)
                continue
            if question.id not in self._waiting:
                continue
            self._waiting.discard(question.id)
            self._emit(
                {
                    "event": QUESTION_SETTLED,
                    "project": project,
                    "id": question.id,
                    "status": question.status,
                }
            )
        # A question whose record is gone waits no more.
        self._waiting &= waiting


def open_session(
    settings: Settings,
    ledger: Ledger,
    project_id: str = "",
    session: str = "local",
    actor: str = "owner",
    client: ModelClient | None = None,
    progress: bool = False,
) -> LiveSession:
    """Open a stream for exactly one named project, or for every project.

    A project id opens the session for that one project and gives it a
    conversation there. Naming no project opens the session for every project:
    it carries the work reports of all of them and has no conversation of its
    own. A named project that does not exist is an error that opens nothing.
    """

    token = str(project_id or "").strip()
    if not token:
        return LiveSession(
            settings,
            None,
            session=session,
            actor=actor,
            client=client,
            progress=progress,
            projects=[
                (str(item["id"]), ProjectLayout.detect(item["workspace"]))
                for item in ledger.list_projects()
            ],
        ).start()
    project = resolve_project(ledger, token)
    set_session_project(ledger, session, project["id"])
    return LiveSession(
        settings,
        project,
        session=session,
        actor=actor,
        client=client,
        progress=progress,
    ).start()
