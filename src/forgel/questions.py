"""Structured decision questions an agent puts to the owner.

An agent that needs a decision the owner alone can make does not guess: it
puts one question with a short prompt, an ordered set of ready-made options
carrying a label and a short description, and an always-available free-text
answer. A multi-select question accepts more than one option plus the owner's
own words. Several pending questions are read as one ordered list, and every
answer is attached to the question it answers and to the agent that asked it.

The capability is granted per agent: only an agent that holds it can ask and
only it receives an answer. Answers and declines are delivered back to the
asking agent, keyed by the question, so an answer is never applied to another
question. The questions an agent waits on together form one delivery: an
answer is handed over only once every question of it is settled, and an answer
already handed over is never handed over again.
"""

from __future__ import annotations

import json
import threading
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Sequence

from .artifacts import read_json, write_json
from .layout import ProjectLayout

# Questions are engine state, like the conversations they appear in: they
# live in the project's ignored state folder, not in a committed artifact.
STATE_DIR = ".forgel"
QUESTION_DIR = "questions"
QUESTION_CAPABILITY = "ask_owner"

PENDING = "pending"
ANSWERED = "answered"
DECLINED = "declined"

# The events a follower receives when a question starts or stops waiting.
QUESTION = "question"
QUESTION_SETTLED = "question_settled"
# How often a follower re-reads the questions its scope waits on.
QUESTION_INTERVAL = 0.2

PRODUCT = "product"
PLANNER = "planner"

# The capability each agent holds. An agent granted the question capability
# later only needs an entry here; the mechanism itself does not change.
AGENT_CAPABILITIES: Mapping[str, frozenset[str]] = {
    PRODUCT: frozenset({QUESTION_CAPABILITY}),
    PLANNER: frozenset({QUESTION_CAPABILITY}),
    "project": frozenset(),
    "coding": frozenset(),
    "controller": frozenset(),
    "reviewer": frozenset(),
    "qa": frozenset(),
    "release audit": frozenset(),
}


class QuestionError(Exception):
    """A question cannot be asked, read or answered."""


class QuestionNotAllowed(QuestionError):
    """The agent does not hold the question capability."""


class QuestionNotFound(QuestionError):
    """No question of this project carries the asked id."""


class AnswerError(QuestionError):
    """The answer does not fit the question."""


class EmptyAnswer(AnswerError):
    """A multi-select answer with nothing chosen and no own words."""


@dataclass(frozen=True)
class Option:
    label: str
    description: str = ""

    def payload(self) -> dict[str, str]:
        return {"label": self.label, "description": self.description}


@dataclass
class Question:
    id: str
    agent: str
    session: str
    prompt: str
    options: tuple[Option, ...]
    multi_select: bool
    asked_at: str
    status: str = PENDING
    answer: dict[str, Any] | None = None
    file: str = ""

    @property
    def pending(self) -> bool:
        return self.status == PENDING

    def payload(self) -> dict[str, Any]:
        """The question as the owner's client reads it."""

        return {
            "id": self.id,
            "agent": self.agent,
            "session": self.session,
            "prompt": self.prompt,
            "options": [option.payload() for option in self.options],
            "multi_select": self.multi_select,
            "free_text": True,
            "asked_at": self.asked_at,
            "status": self.status,
            "answer": dict(self.answer) if self.answer else None,
        }


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _stamp(moment: datetime) -> str:
    return moment.strftime("%Y%m%d%H%M%S%f")


def _at(moment: datetime) -> str:
    return moment.isoformat(timespec="microseconds")


def questions_dir(layout: ProjectLayout) -> Path:
    return layout.root / STATE_DIR / QUESTION_DIR


def capabilities(agent: str) -> frozenset[str]:
    return AGENT_CAPABILITIES.get(str(agent).strip(), frozenset())


def granted(agent: str) -> bool:
    """Whether this agent may put a question to the owner."""

    return QUESTION_CAPABILITY in capabilities(agent)


def granted_agents() -> list[str]:
    return sorted(name for name in AGENT_CAPABILITIES if granted(name))


def _require(agent: str) -> None:
    if not granted(agent):
        raise QuestionNotAllowed(
            f"{agent or 'this agent'} does not hold the question capability"
        )


def option_items(values: Iterable[Any] | None) -> list[Option]:
    """Read options from a model answer or a caller, keeping their text.

    An option is a label with a short description. A bare label is accepted so
    an older answer stays usable; it then carries no description.
    """

    options: list[Option] = []
    seen: set[str] = set()
    for item in values or []:
        if isinstance(item, Option):
            label = item.label.strip()
            description = item.description.strip()
        elif isinstance(item, Mapping):
            label = str(item.get("label") or item.get("option") or "").strip()
            description = str(
                item.get("description") or item.get("detail") or ""
            ).strip()
        else:
            label = str(item).strip()
            description = ""
        if not label:
            continue
        key = label.casefold()
        if key in seen:
            raise AnswerError(f"two options carry the label {label!r}")
        seen.add(key)
        options.append(Option(label=label, description=description))
    return options


def ask(
    layout: ProjectLayout,
    agent: str,
    prompt: str,
    options: Iterable[Any],
    multi_select: bool = False,
    session: str = "",
    actor: str = "",
) -> Question:
    """Record one decision question the owner has to answer."""

    _require(agent)
    prompt = str(prompt or "").strip()
    if not prompt:
        raise QuestionError("a question needs a short prompt")
    items = option_items(options)
    if not items:
        raise QuestionError("a question needs at least one ready-made option")
    moment = _now()
    question_id = "q-" + uuid.uuid4().hex[:12]
    question = Question(
        id=question_id,
        agent=str(agent).strip(),
        session=str(session or ""),
        prompt=prompt,
        options=tuple(items),
        multi_select=bool(multi_select),
        asked_at=_at(moment),
        status=PENDING,
        answer=None,
        file=f"{_stamp(moment)}-{question_id}.json",
    )
    _save(layout, question)
    return question


def _save(layout: ProjectLayout, question: Question) -> None:
    write_json(
        questions_dir(layout) / question.file,
        {
            "id": question.id,
            "agent": question.agent,
            "session": question.session,
            "prompt": question.prompt,
            "options": [option.payload() for option in question.options],
            "multi_select": question.multi_select,
            "asked_at": question.asked_at,
            "status": question.status,
            "answer": question.answer,
        },
    )


def _read(path: Path) -> Question | None:
    try:
        data = read_json(path)
    except (OSError, ValueError):
        return None
    if not isinstance(data, Mapping):
        return None
    prompt = str(data.get("prompt") or "").strip()
    question_id = str(data.get("id") or "").strip()
    if not prompt or not question_id:
        return None
    try:
        options = option_items(data.get("options") or [])
    except AnswerError:
        options = []
    answer = data.get("answer")
    return Question(
        id=question_id,
        agent=str(data.get("agent") or "").strip(),
        session=str(data.get("session") or ""),
        prompt=prompt,
        options=tuple(options),
        multi_select=bool(data.get("multi_select")),
        asked_at=str(data.get("asked_at") or ""),
        status=str(data.get("status") or PENDING),
        answer=dict(answer) if isinstance(answer, Mapping) else None,
        file=path.name,
    )


class Reader:
    """The questions of one project, re-read only when a record changed."""

    def __init__(self, layout: ProjectLayout) -> None:
        self.layout = layout
        self._records: dict[
            str, tuple[tuple[int, int], Question | None]
        ] = {}

    def questions(self) -> list[Question]:
        """Every question of the project, oldest first, in the order asked."""

        directory = questions_dir(self.layout)
        if not directory.is_dir():
            self._records.clear()
            return []
        result: list[Question] = []
        seen: set[str] = set()
        for path in sorted(directory.glob("*.json")):
            key = str(path)
            seen.add(key)
            try:
                info = path.stat()
            except OSError:
                continue
            signature = (info.st_mtime_ns, info.st_size)
            cached = self._records.get(key)
            if cached is not None and cached[0] == signature:
                question = cached[1]
            else:
                question = _read(path)
                if question is None and cached is not None:
                    # A record caught being written is not a state of the
                    # question: the last state read stays in force.
                    question = cached[1]
                self._records[key] = (signature, question)
            if question is not None:
                result.append(question)
        for key in list(self._records):
            if key not in seen:
                del self._records[key]
        result.sort(key=lambda item: (item.asked_at, item.id))
        return result


def all_questions(layout: ProjectLayout) -> list[Question]:
    """Every question of the project, oldest first, in the order asked."""

    return Reader(layout).questions()


def pending(
    layout: ProjectLayout, agent: str = "", session: str | None = None
) -> list[Question]:
    """The questions still waiting for the owner, in the order asked."""

    return [
        question
        for question in all_questions(layout)
        if question.pending
        and (not agent or question.agent == agent)
        and (session is None or question.session == session)
    ]


def get(layout: ProjectLayout, question_id: str) -> Question:
    wanted = str(question_id or "").strip()
    for question in all_questions(layout):
        if question.id == wanted:
            return question
    raise QuestionNotFound(f"no question with id {wanted or '(empty)'}")


def deliveries(
    layout: ProjectLayout, agent: str, session: str | None = None
) -> list[Question]:
    """Answered and declined questions this agent has not received yet.

    An answer is handed over only once every question pending with it in the
    same delivery is settled, so a question still waiting holds the delivery of
    that whole set. Only an agent granted the capability receives an answer
    through this mechanism, and an answer already handed over is never
    returned again, however often and however late it is asked for.
    """

    if not granted(agent):
        return []
    known = {question.id: question for question in all_questions(layout)}
    ready: list[Question] = []
    for question in known.values():
        if question.agent != agent:
            continue
        if question.status not in {ANSWERED, DECLINED}:
            continue
        if (question.answer or {}).get("delivered_at"):
            continue
        if session is not None and question.session != session:
            continue
        if not _delivery_settled(question, known):
            continue
        ready.append(question)
    return ready


def _delivery_settled(
    question: Question, known: Mapping[str, Question]
) -> bool:
    """Whether every question waiting with this answer is settled.

    The questions waiting with an answer are recorded when the answer is
    taken; a question asked before that change carries its own id alone.
    """

    recorded = (question.answer or {}).get("delivery")
    ids = (
        [str(item) for item in recorded]
        if isinstance(recorded, list)
        else [question.id]
    )
    for item in ids:
        other = known.get(item)
        if other is not None and other.pending:
            return False
    return True


def deliver(layout: ProjectLayout, questions: Iterable[Question]) -> None:
    """Mark answers as handed to the asking agent."""

    moment = _at(_now())
    for question in questions:
        if not question.answer:
            continue
        question.answer["delivered_at"] = moment
        _save(layout, question)


def answer(
    layout: ProjectLayout,
    question_id: str,
    choices: Sequence[Any] = (),
    text: str = "",
    actor: str = "owner",
) -> Question:
    """Record the owner's answer and attach it to its own question."""

    question = get(layout, question_id)
    if not question.pending and question.status != DECLINED:
        raise AnswerError(
            f"the question {question.id} already has an answer"
        )
    picked = _resolve(question, choices)
    words = "" if text is None else str(text)
    given = bool(words.strip())
    if question.multi_select:
        if not picked and not given:
            raise EmptyAnswer(
                "a multi-select answer needs at least one option or your "
                "own words"
            )
    else:
        if picked and given:
            raise AnswerError(
                "a single-select answer is one thing: an option or your "
                "own words, not both"
            )
        if not picked and not given:
            raise AnswerError(
                "a single-select answer needs one option or your own words"
            )
    delivery = _waiting_together(layout, question.agent)
    question.status = ANSWERED
    question.answer = _record(
        choices=[option.payload() for option in picked],
        text=words,
        declined=False,
        actor=actor,
        delivery=delivery,
    )
    _save(layout, question)
    return question


def _waiting_together(layout: ProjectLayout, agent: str) -> list[str]:
    """The questions this agent waits on now, in the order they were asked.

    They are answered as one delivery: the answer of one of them is handed to
    the agent only after every one of them is settled.
    """

    return [question.id for question in pending(layout, agent)]


def decline(
    layout: ProjectLayout, question_id: str, actor: str = "owner"
) -> Question:
    """Record that the owner gave no decision for this question."""

    question = get(layout, question_id)
    if not question.pending:
        raise AnswerError(
            f"the question {question.id} already has an answer"
        )
    delivery = _waiting_together(layout, question.agent)
    question.status = DECLINED
    question.answer = _record(
        choices=[],
        text="",
        declined=True,
        actor=actor,
        delivery=delivery,
    )
    _save(layout, question)
    return question


def _record(
    choices: Iterable[Mapping[str, str]],
    text: str,
    declined: bool,
    actor: str,
    delivery: Sequence[str] = (),
) -> dict[str, Any]:
    return {
        "choices": [dict(choice) for choice in choices],
        "text": text,
        "own_text": bool(text.strip()),
        "declined": bool(declined),
        "at": _at(_now()),
        "actor": str(actor or "owner"),
        "delivery": [str(item) for item in delivery],
    }


def _resolve(
    question: Question, choices: Sequence[Any]
) -> list[Option]:
    """The offered options the owner named, in the order they were offered."""

    wanted: set[str] = set()
    for value in choices or ():
        token = str(value).strip()
        if not token:
            continue
        match = next(
            (
                option
                for option in question.options
                if option.label == token
            ),
            None,
        )
        if match is None and token.lstrip("-").isdigit():
            index = int(token)
            if 0 <= index < len(question.options):
                match = question.options[index]
        if match is None:
            raise AnswerError(
                f"{token!r} is not an option of this question"
            )
        wanted.add(match.label)
    if not question.multi_select and len(wanted) > 1:
        raise AnswerError("a single-select answer is exactly one option")
    return [option for option in question.options if option.label in wanted]


def decision(question: Question) -> dict[str, Any]:
    """The answer as it is handed to the asking agent.

    The chosen options keep their label and description and the owner's own
    text is carried exactly as written. A declined or unanswered question is
    reported as no decision.
    """

    data = question.answer or {}
    declined = bool(data.get("declined")) or question.pending
    return {
        "question": question.id,
        "agent": question.agent,
        "prompt": question.prompt,
        "multi_select": question.multi_select,
        "declined": declined,
        "choices": []
        if declined
        else [dict(choice) for choice in data.get("choices") or []],
        "text": "" if declined else str(data.get("text") or ""),
        "own_text": False if declined else bool(data.get("own_text")),
    }


def decision_text(question: Question) -> str:
    """A plain report of the decision, for a person reading the record."""

    data = question.answer or {}
    if question.pending:
        return "No decision was given yet."
    if data.get("declined"):
        return "No decision was given: the owner declined the question."
    lines: list[str] = []
    choices = [
        item
        for item in (data.get("choices") or [])
        if isinstance(item, Mapping)
    ]
    if choices:
        parts = []
        for item in choices:
            label = str(item.get("label") or "")
            description = str(item.get("description") or "")
            parts.append(
                f"{label} — {description}" if description else label
            )
        lines.append("The owner chose: " + "; ".join(parts) + ".")
    if data.get("own_text"):
        # The owner's own words are carried exactly, on their own line.
        lines.append(str(data.get("text") or ""))
    return "\n".join(lines)


def conversation_items(layout: ProjectLayout) -> list[dict[str, Any]]:
    """Question, answer and decline turns for the project's history view."""

    items: list[dict[str, Any]] = []
    for question in all_questions(layout):
        asked: dict[str, Any] = {
            "role": "question",
            "text": question.prompt,
            "at": question.asked_at,
            "agent": question.agent,
            "question": question.id,
            "options": [option.payload() for option in question.options],
            "multi_select": question.multi_select,
        }
        items.append(asked)
        data = question.answer
        if not data:
            continue
        answer: dict[str, Any] = {
            "role": "answer",
            "text": decision_text(question),
            "at": str(data.get("at") or ""),
            "agent": question.agent,
            "question": question.id,
            "choices": [
                str(item.get("label") or "")
                for item in (data.get("choices") or [])
                if isinstance(item, Mapping)
            ],
            "own_text": bool(data.get("own_text")),
            "declined": bool(data.get("declined")),
        }
        items.append(answer)
    return items


def decision_json(question: Question) -> str:
    """The delivered decision as JSON, so the words stay exactly as written."""

    return json.dumps(decision(question), ensure_ascii=False, indent=2)


def record_text(question: Question) -> str:
    """One recorded question with its answer or its unresolved state."""

    lines = [
        f"Question [{question.id}] asked by {question.agent or 'agent'}: "
        f"{question.prompt}",
    ]
    if question.options:
        lines.append(
            "Options: "
            + "; ".join(
                f"{option.label} — {option.description}"
                if option.description
                else option.label
                for option in question.options
            )
        )
    if question.multi_select:
        lines.append("The owner may choose more than one option.")
    data = question.answer or {}
    if question.pending:
        lines.append(
            "Status: unanswered — the owner has not answered this question yet."
        )
    elif data.get("declined"):
        lines.append(
            "Status: declined — the owner gave no decision for this question."
        )
    else:
        lines.append("Status: answered")
        lines.append(decision_text(question))
    return "\n".join(lines)


def history_text(layout: ProjectLayout) -> str:
    """Every recorded question of the project with its answer or state."""

    items = all_questions(layout)
    if not items:
        return "(no recorded owner questions)"
    return "\n\n".join(record_text(question) for question in items)


class QuestionWatch:
    """Report the agent questions a follower's scope waits on.

    A waiting question is reported once when the follower starts following and
    again when it starts waiting while the follower is open, so an owner who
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
