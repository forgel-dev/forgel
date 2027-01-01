#!/usr/bin/env python3
"""One continuous interactive session, recorded as bounded evidence.

The driver is a plain program: it runs the real ``forgel live`` command as its
own child process for one fresh project and speaks the documented line-JSON
contract. The same scenario is carried twice: once over ordinary pipes, with no
terminal present on either side, and once with the session's input and output
attached to a real terminal device (a pseudo-terminal in raw mode, so no window
or terminal emulator is involved). The driver sends messages, interrupts an
answer, decides proposed file changes and restarts the process. The engine's
model requests are answered through its file bridge, so no network, provider
credential, container or cloud resource is used.

The scenario exercises, in order: an answer arriving in pieces, two messages
sent while that answer is still arriving, an interruption, a request with a
large multi-line body, actions reported as they begin and as they end (one of
them failing), one answer whose two file changes are each decided on their own
(one accepted, one rejected), a further change rejected, a change left undecided
when the session ends, a restart in which that change is offered again beside an
earlier decision that reports its recorded outcome, a message held by that
outstanding decision and answered once it is settled, the recorded conversation
read back, a continuation of it, and a request that fails followed by one that
is answered normally.

Every check names what was observed and the transport it was observed on, and
its observations are the evidence recorded with the project in
``docs/engine-behaviour-audit.md``. The gate is red when any behaviour is
missing.
"""

from __future__ import annotations

import json
import os
import pty
import queue
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import tty
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from forgel.artifacts import write_text  # noqa: E402
from forgel.config import Settings  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from forgel.ledger import Ledger  # noqa: E402
from forgel.program_manifest import set_entries  # noqa: E402
from forgel.project_config import render_project_config  # noqa: E402
from forgel.projects import create_project  # noqa: E402
from run_resources import keep_run_marker  # noqa: E402
import scenario_progress  # noqa: E402

CLASSIFY_MARKER = "You classify the owner's message"
NEW_MESSAGE_MARKER = "\n\nNew message:\n"

BRIEF = "A tiny fixture used to exercise one interactive session."
MAIN_ENTRY = {
    "id": "main",
    "role": "application",
    "provider": "local",
    "url": "",
    "depends_on": [],
}

README_BEFORE = "# app\n"
README_AFTER = "# the app\n\n## Greeting\n\nThe app greets a visitor.\n"
GREETING = "def greet() -> str:\n    return 'hi'\n"
NOTES_BEFORE = "notes\n"
NOTES_AFTER = "notes changed\n"
CHANGES = "# Changes\n\n- The greeting module is added.\n"

LONG_REQUEST = (
    "\n".join(
        f"Request line {number:03d}: " + "detail " * 8
        for number in range(100)
    )
    + "\n\n"
)
SHORT_REQUEST = "Answer the short version."
SECOND_REQUEST = "Answer the second version."
PARTIAL_REQUEST = "Write a very long report."
ACTIONS_REQUEST = "Which files are here?"
CHANGE_REQUEST = "Add a greeting module."
REJECT_REQUEST = "Rewrite the notes."
UNDECIDED_REQUEST = "Add a changelog entry."
HELD_REQUEST = "What is still waiting?"
CONTINUE_REQUEST = "What did we cover so far?"
FAIL_REQUEST = "Summarize the release."
RECOVER_REQUEST = "Answer once more."
# What the continuation must see of the earlier dialog in its own prompt.
EARLIER_MESSAGES = ("Rewrite the notes.", "Rejected", "Add a changelog entry.")

LONG_ANSWER = (
    "Here is the long answer.\n"
    + "\n".join(
        f"Answer line {number:03d}: " + "text " * 10 for number in range(160)
    )
    + "\nThat is the end of the long answer."
)
SHORT_ANSWER = "Brief answer."
SECOND_ANSWER = "Second answer."
PARTIAL_ANSWER = (
    "Report start.\n"
    + "\n".join(
        f"Report line {number:03d}: " + "data " * 12 for number in range(200)
    )
    + "\nReport end."
)
ACTIONS_ANSWER = "README.md is here; missing.py is not."
CONTINUE_ANSWER = "We asked a few questions and changed two files."
HELD_ANSWER = "One change was waiting for your decision."
RECOVER_ANSWER = "Recovered answer."
BROKEN = {"error": "bridge driver error: the provider refused the request"}


def _answer(text: str) -> dict[str, str]:
    return {"text": json.dumps({"kind": "answer", "reply": text})}


def _changes(reply: str, files: list[dict[str, Any]]) -> dict[str, str]:
    return {
        "text": json.dumps(
            {
                "kind": "file_changes",
                "reply": reply,
                "repo_id": "main",
                "files": files,
            }
        )
    }


def _action(name: str, path: str) -> dict[str, str]:
    return {
        "text": json.dumps(
            {"kind": "action", "action": name, "action_args": {"path": path}}
        )
    }


def plan() -> dict[str, list[dict[str, str]]]:
    """The answers the session's model requests receive, by new message."""

    return {
        LONG_REQUEST: [_answer(LONG_ANSWER)],
        SHORT_REQUEST: [_answer(SHORT_ANSWER)],
        SECOND_REQUEST: [_answer(SECOND_ANSWER)],
        PARTIAL_REQUEST: [_answer(PARTIAL_ANSWER)],
        ACTIONS_REQUEST: [
            _action("read_file", "README.md"),
            _action("read_file", "missing.py"),
            _answer(ACTIONS_ANSWER),
        ],
        CHANGE_REQUEST: [
            _changes(
                "Adds a greeting module and documents it.",
                [
                    {"path": "app/greeting.py", "content": GREETING},
                    {"path": "README.md", "content": README_AFTER},
                ],
            )
        ],
        REJECT_REQUEST: [
            _changes(
                "Rewrites the notes.",
                [{"path": "notes.txt", "content": NOTES_AFTER}],
            )
        ],
        UNDECIDED_REQUEST: [
            _changes(
                "Adds a changelog entry.",
                [{"path": "docs/changes.md", "content": CHANGES}],
            )
        ],
        HELD_REQUEST: [_answer(HELD_ANSWER)],
        CONTINUE_REQUEST: [_answer(CONTINUE_ANSWER)],
        FAIL_REQUEST: [BROKEN],
        RECOVER_REQUEST: [_answer(RECOVER_ANSWER)],
    }


class Bridge(threading.Thread):
    """Answer the engine's model requests through its file bridge."""

    def __init__(
        self, directory: Path, answers: dict[str, list[dict[str, str]]]
    ) -> None:
        super().__init__(daemon=True)
        self.directory = directory
        self.answers = answers
        self.prompts: list[str] = []
        self._stop = threading.Event()
        self._answered: set[str] = set()
        self._counts: dict[str, int] = {}
        self._current = ""

    def run(self) -> None:
        self.directory.mkdir(parents=True, exist_ok=True)
        while not self._stop.is_set():
            for path in sorted(self.directory.glob("*.request.json")):
                name = path.name[: -len(".request.json")]
                if name in self._answered:
                    continue
                try:
                    request = json.loads(path.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError):
                    continue
                self._answered.add(name)
                self._reply(name, request)
            time.sleep(0.01)

    def stop(self) -> None:
        self._stop.set()

    def _reply(self, name: str, request: dict[str, Any]) -> None:
        messages = request.get("messages") or []
        system = str(messages[0].get("content", "")) if messages else ""
        if CLASSIFY_MARKER in system:
            self._write(name, json.dumps({"kind": "question"}))
            return
        prompt = str(messages[-1].get("content", "")) if messages else ""
        self.prompts.append(prompt)
        for text in self.answers:
            if prompt.endswith(NEW_MESSAGE_MARKER + text):
                self._current = text
                break
        choices = self.answers.get(self._current) or [{"text": ""}]
        index = self._counts.get(self._current, 0)
        self._counts[self._current] = index + 1
        answer = choices[min(index, len(choices) - 1)]
        if "error" in answer:
            self._write(
                name, json.dumps({"error": answer["error"]}), suffix=".error.json"
            )
            return
        if request.get("stream"):
            self._write_parts(name, answer["text"])
            return
        self._write(name, answer["text"])

    def _write_parts(self, name: str, text: str) -> None:
        """Write an answer while it is produced, then finish it."""

        path = self.directory / f"{name}.response.txt"
        with path.open("w", encoding="utf-8") as handle:
            for start in range(0, len(text), 512):
                handle.write(text[start : start + 512])
                handle.flush()
                time.sleep(0.1)
        self._write(
            name,
            json.dumps({"content": text}),
            suffix=".response.json",
        )

    def _write(self, name: str, text: str, suffix: str = ".response.txt") -> None:
        path = self.directory / f"{name}{suffix}"
        temporary = self.directory / f"{name}.tmp"
        write_text(temporary, text)
        os.replace(temporary, path)


class Engine:
    """The real ``forgel live`` process as a plain program's child.

    The session's input and output are either ordinary pipes or one side of a
    real terminal device (a pseudo-terminal in raw mode), chosen by the caller:
    the driver writes one line of the documented contract to the child's input
    and reads the child's events from its output. No window, terminal emulator
    or interactive console is involved on either side, and the child runs in a
    session of its own. A message with many lines therefore reaches the engine
    whole, without a terminal's line-length limit, and the events read back are
    the session's own bytes.
    """

    def __init__(
        self, home: Path, project_id: str, terminal: bool = False
    ) -> None:
        environment = {
            key: value
            for key, value in os.environ.items()
            if not key.startswith(("FORGEL_", "GITHUB_"))
        }
        path = os.pathsep.join(
            item
            for item in (
                str(ROOT / "src"),
                environment.get("PYTHONPATH", ""),
            )
            if item
        )
        environment.update(
            {
                "FORGEL_MODEL_MODE": "bridge",
                "FORGEL_MODEL_BRIDGE_DIR": str(home / "bridge"),
                # The provider's pause is in effect for the whole run; every
                # answer comes through the bridge, outside the product, so no
                # step may be held.
                "FORGEL_PEAK_POLICY": "off_peak",
                "FORGEL_PEAK_HOURS": "0-24",
                "FORGEL_MODEL_API_KEY": "",
                "PYTHONIOENCODING": "utf-8",
                "PYTHONPATH": path,
            }
        )
        self.environment = keep_run_marker(environment)
        self._master: int | None = None
        self._terminal_name = ""
        self._terminal_attached = False
        self._buffer = ""
        command = [
            sys.executable,
            "-m",
            "forgel",
            "live",
            "--project",
            project_id,
            "--home",
            str(home),
        ]
        if terminal:
            master, slave = pty.openpty()
            # Raw input keeps the caller's line breaks and has no line-length
            # limit, so a large multi-line message reaches the session whole.
            tty.setraw(slave)
            self._master = master
            self._terminal_name = os.ttyname(slave)
            self._terminal_attached = os.isatty(slave)
            self.process = subprocess.Popen(
                command,
                cwd=str(ROOT),
                env=environment,
                stdin=slave,
                stdout=slave,
                stderr=subprocess.PIPE,
                text=True,
                encoding="utf-8",
                errors="replace",
                start_new_session=True,
            )
            os.close(slave)
        else:
            self.process = subprocess.Popen(
                command,
                cwd=str(ROOT),
                env=environment,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                encoding="utf-8",
                errors="replace",
                bufsize=1,
                start_new_session=True,
            )
        self.log: list[dict[str, Any]] = []
        self.errors = ""
        self._closed = False
        self._queue: queue.Queue[dict[str, Any] | None] = queue.Queue()
        self._cursor = 0
        self._reader = threading.Thread(target=self._read, daemon=True)
        self._reader.start()
        self._error_reader = threading.Thread(
            target=self._read_errors, daemon=True
        )
        self._error_reader.start()

    def terminal_free(self) -> bool:
        """Whether no terminal is attached to either side of the session."""

        stdin = self.process.stdin
        stdout = self.process.stdout
        if stdin is None or stdout is None:
            return False
        try:
            own_session = os.getsid(self.process.pid) == self.process.pid
        except OSError:
            return False
        return (
            not os.isatty(stdin.fileno())
            and not os.isatty(stdout.fileno())
            and own_session
        )

    def on_terminal(self) -> bool:
        """Whether the session's input and output were a real terminal."""

        return (
            self._terminal_attached
            and self._master is not None
            and bool(self._terminal_name)
        )

    def terminal_name(self) -> str:
        return self._terminal_name

    def _read(self) -> None:
        if self._master is not None:
            self._read_terminal()
            self._queue.put(None)
            return
        assert self.process.stdout is not None
        try:
            for line in self.process.stdout:
                self._event(line)
        except (OSError, ValueError):
            pass
        finally:
            self._queue.put(None)

    def _read_terminal(self) -> None:
        """Read the session's events from the master side of the terminal."""

        assert self._master is not None
        while True:
            try:
                chunk = os.read(self._master, 4096)
            except OSError:
                break
            if not chunk:
                break
            self._buffer += chunk.decode("utf-8", errors="replace")
            while "\n" in self._buffer:
                line, self._buffer = self._buffer.split("\n", 1)
                self._event(line)

    def _event(self, line: str) -> None:
        text = line.strip()
        if not text:
            return
        try:
            event = json.loads(text)
        except json.JSONDecodeError:
            event = {"event": "unreadable", "text": text}
        self._queue.put(event)

    def _read_errors(self) -> None:
        assert self.process.stderr is not None
        self.errors = self.process.stderr.read()

    def write(self, item: dict[str, Any]) -> None:
        line = json.dumps(item, ensure_ascii=False) + "\n"
        if self._master is not None:
            payload = line.encode("utf-8")
            while payload:
                payload = payload[os.write(self._master, payload) :]
            return
        assert self.process.stdin is not None
        self.process.stdin.write(line)
        self.process.stdin.flush()

    def send(self, text: str) -> None:
        self.write({"action": "send", "text": text})

    def interrupt(self) -> None:
        self.write({"action": "interrupt"})

    def decide(self, proposal: str, accepted: bool) -> None:
        self.write(
            {
                "action": "accept" if accepted else "reject",
                "proposal": proposal,
            }
        )

    def close(self) -> None:
        if self._closed:
            return
        self._closed = True
        try:
            self.write({"action": "close"})
        except (OSError, ValueError):
            pass
        try:
            self.process.wait(timeout=60)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait(timeout=10)
        self._reader.join(timeout=10)
        self._error_reader.join(timeout=10)
        while True:
            try:
                event = self._queue.get_nowait()
            except queue.Empty:
                break
            if event is None:
                break
            self.log.append(event)
        for stream in (
            self.process.stdin,
            self.process.stdout,
            self.process.stderr,
        ):
            try:
                if stream is not None:
                    stream.close()
            except (OSError, ValueError):
                pass
        if self._master is not None:
            try:
                os.close(self._master)
            except OSError:
                pass
            self._master = None

    def _pull(self, timeout: float) -> dict[str, Any]:
        try:
            event = self._queue.get(timeout=timeout)
        except queue.Empty:
            raise AssertionError("the session produced no event in time") from None
        if event is None:
            raise AssertionError(
                "the session ended unexpectedly: " + self.errors[-2000:]
            )
        self.log.append(event)
        return event

    def take(
        self, match: Callable[[dict[str, Any]], bool], timeout: float = 180
    ) -> dict[str, Any]:
        """The next event that matches, in the order the session produced it."""

        while True:
            while self._cursor < len(self.log):
                event = self.log[self._cursor]
                self._cursor += 1
                if match(event):
                    return event
            event = self._pull(timeout)
            if match(event):
                self._cursor = len(self.log)
                return event

    def request(self, text: str) -> str:
        for event in self.log:
            if event["event"] == "request" and event["text"] == text:
                return str(event["request"])
        return str(self.take(_is("request", text=text))["request"])

    def outcome(self, request: str) -> dict[str, Any]:
        return self.take(
            lambda event: event["event"] == "outcome"
            and event["request"] == request
        )

    def texts(self, request: str) -> str:
        return "".join(
            event["text"]
            for event in self.log
            if event["event"] == "text" and event["request"] == request
        )

    def proposal(self, request: str) -> dict[str, Any]:
        return self.take(
            lambda event: event["event"] == "proposal"
            and event["request"] == request
        )

    def decision(self, proposal: str) -> dict[str, Any]:
        return self.take(
            lambda event: event["event"] == "decision"
            and event["proposal"] == proposal
        )


def _is(kind: str, **fields: Any) -> Callable[[dict[str, Any]], bool]:
    return lambda event: event.get("event") == kind and all(
        event.get(key) == value for key, value in fields.items()
    )


def _history(home: Path) -> list[dict[str, Any]]:
    environment = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith(("FORGEL_", "GITHUB_"))
    }
    environment["PYTHONPATH"] = str(ROOT / "src")
    keep_run_marker(environment)
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "forgel",
            "history",
            "--session",
            "local",
            "--limit",
            "200",
            "--json",
            "--home",
            str(home),
        ],
        cwd=str(ROOT),
        env=environment,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    payload = json.loads(completed.stdout or "{}")
    rows = payload.get("history")
    return list(rows or [])


def _roles(rows: list[dict[str, Any]]) -> list[str]:
    return [str(item.get("role") or "") for item in rows]


def _add(
    checks: list[tuple[str, bool, str]],
    name: str,
    ok: bool,
    detail: str = "",
) -> None:
    checks.append((name, bool(ok), detail))


def _prepare(home: Path) -> tuple[Ledger, str, Path]:
    settings = Settings(
        home=home,
        registry_path=ROOT / "registry" / "recipes.json",
        templates_path=ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=ROOT / "jurisdiction",
        qa_runtime="local",
        sandbox="local",
        # The provider's pause is in effect; every answer of this run comes
        # from outside the product, so no step may be held.
        peak_policy="off_peak",
    )
    ledger = Ledger(settings.db_path)
    project_id = create_project(
        settings, ledger, "session e2e", BRIEF, mode="brownfield"
    )
    project = ledger.get_project(project_id)
    if project is None:
        raise AssertionError("the project is missing from the ledger")
    layout = ProjectLayout.detect(project["workspace"])
    set_entries(layout, [MAIN_ENTRY])
    repo = layout.repo_path("main")
    repo.mkdir(parents=True, exist_ok=True)
    (repo / "README.md").write_text(README_BEFORE, encoding="utf-8")
    (repo / "notes.txt").write_text(NOTES_BEFORE, encoding="utf-8")
    write_text(
        layout.control / "forgel.toml",
        render_project_config("session e2e"),
    )
    return ledger, project_id, repo


def run(checks: list[tuple[str, bool, str]], terminal: bool = False) -> None:
    label = "terminal: " if terminal else "pipes: "
    collected = checks
    checks = []
    home = Path(tempfile.mkdtemp(prefix="forgel-session-e2e-"))
    bridge = Bridge(home / "bridge", plan())
    bridge.start()
    ledger, project_id, repo = _prepare(home)
    engines: list[Engine] = []
    try:
        engine = Engine(home, project_id, terminal=terminal)
        engines.append(engine)
        fresh = _history(home)
        if terminal:
            _add(
                checks,
                "a fresh session runs on a real terminal, without network, "
                "container or paid model",
                engine.on_terminal()
                and engine.process.poll() is None
                and engine.environment.get("FORGEL_MODEL_MODE") == "bridge"
                and not engine.environment.get("FORGEL_MODEL_API_KEY")
                and fresh == [],
                "the session ran as another process's child with its input and "
                f"output on a real terminal device "
                f"({engine.terminal_name()}), with no window or terminal "
                "emulator; the project began with no earlier dialog; model "
                "requests were answered through the file bridge with no "
                "provider credential",
            )
        else:
            _add(
                checks,
                "a fresh session runs for a caller that is not a terminal, "
                "without network, container or paid model",
                engine.terminal_free()
                and engine.environment.get("FORGEL_MODEL_MODE") == "bridge"
                and not engine.environment.get("FORGEL_MODEL_API_KEY")
                and engine.process.poll() is None
                and fresh == [],
                "the session ran as another process's child over pipes of its "
                "own, with no terminal on either side and no controlling "
                "terminal for it; the project began with no earlier dialog; "
                "model requests were answered through the file bridge with no "
                "provider credential",
            )
        # 1. A long answer arrives in pieces while a message is submitted.
        engine.send(LONG_REQUEST)
        long_request = engine.request(LONG_REQUEST)
        first_piece = engine.take(_is("text", request=long_request))
        engine.send(SHORT_REQUEST)
        engine.send(SECOND_REQUEST)
        long_outcome = engine.outcome(long_request)
        long_text = engine.texts(long_request)
        pieces = [
            event
            for event in engine.log
            if event["event"] == "text" and event["request"] == long_request
        ]
        _add(
            checks,
            "answer arrives in pieces before its end",
            len(pieces) > 1
            and all(piece.get("live") for piece in pieces)
            and long_outcome["outcome"] == "completed"
            and long_text == LONG_ANSWER,
            f"{len(pieces)} live pieces, first piece "
            f"{first_piece['text'][:24]!r}, assembled {len(long_text)} "
            "characters equal to the answer",
        )
        _add(
            checks,
            "the end of an answer is reported separately",
            long_outcome["event"] == "outcome"
            and long_outcome["request"] == long_request
            and long_outcome["outcome"] == "completed",
            f"outcome completed for {long_request} after its last piece",
        )
        end = engine.log.index(long_outcome)
        _add(
            checks,
            "no piece arrives after the end is reported",
            not [
                event
                for event in engine.log[end + 1 :]
                if event.get("request") == long_request
            ],
            f"no event of {long_request} after its outcome",
        )

        # 2. Both messages submitted during that answer run after it, in order.
        short_request = engine.request(SHORT_REQUEST)
        second_request = engine.request(SECOND_REQUEST)
        short_outcome = engine.outcome(short_request)
        second_outcome = engine.outcome(second_request)

        def accepted(request: str) -> int:
            return next(
                index
                for index, event in enumerate(engine.log)
                if event["event"] == "request"
                and event.get("request") == request
            )

        def first_work(request: str) -> int:
            return min(
                index
                for index, event in enumerate(engine.log)
                if event.get("request") == request
                and event["event"] != "request"
            )

        _add(
            checks,
            "two messages sent during an answer survive and run after it "
            "in the order they were sent",
            accepted(short_request) < end
            and accepted(second_request) < end
            and first_work(short_request) > end
            and first_work(second_request) > engine.log.index(short_outcome)
            and short_outcome["outcome"] == "completed"
            and second_outcome["outcome"] == "completed"
            and engine.texts(short_request) == SHORT_ANSWER
            and engine.texts(second_request) == SECOND_ANSWER
            and long_text == LONG_ANSWER,
            f"{short_request} and {second_request} were accepted during "
            f"{long_request}, then answered in that order after its outcome",
        )
        _add(
            checks,
            "a long and a short request are handled the same way",
            long_outcome["outcome"] == "completed"
            and short_outcome["outcome"] == "completed"
            and second_outcome["outcome"] == "completed"
            and len(LONG_REQUEST) > 100 * len(SHORT_REQUEST),
            f"{len(LONG_REQUEST)} and {len(SHORT_REQUEST)} characters, all "
            "completed and answered in full",
        )

        # 3. The multi-line request reached the work unaltered.
        wanted = NEW_MESSAGE_MARKER + LONG_REQUEST
        _add(
            checks,
            "a multi-line request reaches the work unaltered",
            any(prompt.endswith(wanted) for prompt in bridge.prompts),
            f"{len(LONG_REQUEST)} characters with line breaks reached the "
            "model unchanged",
        )
        rows = _history(home)
        users = [row for row in rows if row["role"] == "user"]
        _add(
            checks,
            "the submitted request reads back unaltered",
            [
                row["text"] for row in users[:3]
            ] == [LONG_REQUEST, SHORT_REQUEST, SECOND_REQUEST],
            f"recorded user text {len(users[0]['text'])} characters equal to "
            "the submitted text",
        )

        # 4. An answer in progress is interrupted and keeps its partial text.
        engine.send(PARTIAL_REQUEST)
        partial_request = engine.request(PARTIAL_REQUEST)
        engine.take(_is("text", request=partial_request))
        engine.interrupt()
        partial_outcome = engine.outcome(partial_request)
        partial = engine.texts(partial_request)
        rows = _history(home)
        marked = [
            row
            for row in rows
            if row["role"] == "assistant"
            and row.get("interrupted")
            and row["text"] == partial
        ]
        _add(
            checks,
            "an interrupted answer keeps its delivered part and is marked",
            partial_outcome["outcome"] == "interrupted"
            and 0 < len(partial) < len(PARTIAL_ANSWER) - 120
            and bool(marked),
            f"interrupted after {len(partial)} of "
            f"{len(PARTIAL_ANSWER)} characters; the recorded answer carries "
            "the interrupted mark",
        )

        # 5. Actions are reported as they begin and as they end.
        engine.send(ACTIONS_REQUEST)
        actions_request = engine.request(ACTIONS_REQUEST)
        actions_outcome = engine.outcome(actions_request)
        steps = [
            event
            for event in engine.log
            if event["event"] == "step"
            and event["request"] == actions_request
        ]
        _add(
            checks,
            "each action appears as it begins, naming its target",
            len(steps) == 4
            and steps[0]["state"] == "running"
            and steps[0]["target"] == "README.md"
            and steps[2]["state"] == "running"
            and steps[2]["target"] == "missing.py",
            "began on README.md then missing.py, in that order",
        )
        _add(
            checks,
            "each action's state moves to its outcome",
            steps[0]["step"] == steps[1]["step"]
            and steps[1]["state"] == "completed"
            and steps[1]["ok"]
            and steps[2]["step"] == steps[3]["step"]
            and steps[3]["state"] == "failed"
            and not steps[3]["ok"]
            and bool(steps[3].get("detail")),
            "README.md completed, missing.py failed with the reason",
        )
        _add(
            checks,
            "a failed action does not end the session",
            actions_outcome["outcome"] == "completed"
            and engine.texts(actions_request) == ACTIONS_ANSWER,
            "the answer continued after the failed action",
        )
        _add(
            checks,
            "the action of one answer stays before that answer",
            max(
                index
                for index, event in enumerate(engine.log)
                if event["event"] == "step"
                and event["request"] == actions_request
            )
            < min(
                index
                for index, event in enumerate(engine.log)
                if event["event"] == "text"
                and event["request"] == actions_request
            ),
            "both action states arrived before the answer text",
        )
        rows = _history(home)
        recorded = [
            row
            for row in rows
            if row.get("tool") == "read_file"
            or (row["role"] == "assistant" and row["text"] == ACTIONS_ANSWER)
        ]
        _add(
            checks,
            "reported actions stay in the recorded conversation in order",
            [row["role"] for row in recorded]
            == ["tool", "tool", "assistant"]
            and [row.get("state") for row in recorded[:2]]
            == ["completed", "failed"],
            "completed README.md, failed missing.py, then the answer, in that "
            "order",
        )
        _add(
            checks,
            "a request that only reads state produces no proposal",
            not [
                event
                for event in engine.log
                if event.get("event") == "proposal"
                and event.get("request") == actions_request
            ],
            "the question about files raised no proposal",
        )

        # 6. Each change of one answer is shown and decided on its own.
        engine.send(CHANGE_REQUEST)
        change_request = engine.request(CHANGE_REQUEST)
        first = engine.proposal(change_request)
        second = engine.proposal(change_request)
        greeting_change = first["files"][0]
        readme_change = second["files"][0]
        _add(
            checks,
            "each change of one answer appears before it is applied",
            first["status"] == "awaiting_confirmation"
            and second["status"] == "awaiting_confirmation"
            and greeting_change["path"] == "app/greeting.py"
            and greeting_change["change"] == "created"
            and greeting_change["added"] == GREETING.splitlines()
            and readme_change["path"] == "README.md"
            and readme_change["change"] == "modified"
            and "# the app" in readme_change["added"]
            and "# app" in readme_change["removed"],
            "one proposal per change, in order: app/greeting.py created and "
            "README.md modified, each with its added and removed lines",
        )
        _add(
            checks,
            "nothing changes before the decisions are recorded",
            not (repo / "app/greeting.py").exists()
            and (repo / "README.md").read_text(encoding="utf-8")
            == README_BEFORE,
            "both files still as they were while their changes awaited a "
            "decision",
        )
        engine.decide(first["proposal"], accepted=True)
        accepted = engine.decision(first["proposal"])
        _add(
            checks,
            "accepting one change applies only that change",
            accepted["ok"]
            and accepted["decision"] == "accepted"
            and (repo / "app/greeting.py").read_text(encoding="utf-8")
            == GREETING
            and (repo / "README.md").read_text(encoding="utf-8")
            == README_BEFORE
            and [item["state"] for item in accepted.get("files", [])]
            == ["applied"],
            "app/greeting.py applied and README.md left as it was",
        )
        before = (
            (repo / "app/greeting.py").read_text(encoding="utf-8"),
            (repo / "README.md").read_text(encoding="utf-8"),
        )
        engine.decide(first["proposal"], accepted=True)
        repeated = engine.decision(first["proposal"])
        after = (
            (repo / "app/greeting.py").read_text(encoding="utf-8"),
            (repo / "README.md").read_text(encoding="utf-8"),
        )
        _add(
            checks,
            "a repeated decision changes nothing",
            not repeated["ok"]
            and repeated["decision"] == "accepted"
            and before == after,
            f"the second decision reported {repeated.get('decision')!r} with "
            f"ok={repeated.get('ok')} and the files are unchanged: "
            f"{before == after}",
        )
        engine.decide(second["proposal"], accepted=False)
        rejected_change = engine.decision(second["proposal"])
        _add(
            checks,
            "rejecting one change leaves its file as it was and says so",
            rejected_change["ok"]
            and rejected_change["decision"] == "rejected"
            and [
                item["state"] for item in rejected_change.get("files", [])
            ]
            == ["unchanged"]
            and (repo / "README.md").read_text(encoding="utf-8")
            == README_BEFORE,
            "README.md reported unchanged and left as it was, with its "
            "rejection stated",
        )
        change_outcome = engine.outcome(change_request)
        _add(
            checks,
            "the request completes with an outcome naming each change",
            change_outcome["outcome"] == "completed"
            and [
                (item["path"], item["decision"], item["state"])
                for item in change_outcome.get("changes", [])
            ]
            == [
                ("app/greeting.py", "accepted", "applied"),
                ("README.md", "rejected", "unchanged"),
            ],
            "the request completed naming the accepted and the rejected "
            "change with the state of each file",
        )

        # 7. A further change is rejected and leaves the file as it was.
        engine.send(REJECT_REQUEST)
        reject_request = engine.request(REJECT_REQUEST)
        rejected_proposal = engine.proposal(reject_request)
        engine.decide(rejected_proposal["proposal"], accepted=False)
        rejected = engine.decision(rejected_proposal["proposal"])
        rejected_states = {
            item["path"]: item["state"] for item in rejected.get("files", [])
        }
        rejected_outcome = engine.outcome(reject_request)
        _add(
            checks,
            "a rejected change is absent from the files",
            rejected["ok"]
            and rejected["decision"] == "rejected"
            and rejected_states == {"notes.txt": "unchanged"}
            and (repo / "notes.txt").read_text(encoding="utf-8")
            == NOTES_BEFORE
            and rejected_outcome["outcome"] == "completed"
            and [
                (item["path"], item["decision"])
                for item in rejected_outcome.get("changes", [])
            ]
            == [("notes.txt", "rejected")],
            "notes.txt reported unchanged, left as it was, and named as "
            "rejected in the request's outcome",
        )

        # 8. A change is proposed and left undecided when the session ends.
        engine.send(UNDECIDED_REQUEST)
        undecided_request = engine.request(UNDECIDED_REQUEST)
        undecided = engine.proposal(undecided_request)
        _add(
            checks,
            "a change is still undecided when the session ends",
            undecided["status"] == "awaiting_confirmation"
            and undecided["files"][0]["path"] == "docs/changes.md"
            and undecided["files"][0]["change"] == "created"
            and undecided["files"][0]["added"] == CHANGES.splitlines()
            and not (repo / "docs/changes.md").exists(),
            f"{undecided['proposal']} proposed docs/changes.md with its added "
            "lines and wrote nothing before the session ended",
        )

        # 9. The recorded conversation is readable and in order.
        before_restart = _history(home)
        roles = _roles(before_restart)
        _add(
            checks,
            "the conversation keeps messages, answers, actions and decisions",
            roles[:2] == ["user", "assistant"]
            and roles.count("tool") >= 2
            and any(row.get("interrupted") for row in before_restart)
            and any(
                row["role"] == "assistant"
                and "accepted" in row["text"].lower()
                for row in before_restart
            )
            and any(
                row["role"] == "assistant"
                and "rejected" in row["text"].lower()
                for row in before_restart
            ),
            f"{len(before_restart)} recorded turns: messages, answers, "
            "actions, an interrupted answer and both decisions",
        )
        first_log = list(engine.log)
        engine.close()
        first_log = list(engine.log)

        # 10. A restart keeps the conversation and continues it.
        engine = Engine(home, project_id, terminal=terminal)
        engines.append(engine)
        after_restart = _history(home)
        _add(
            checks,
            "the conversation survives a restart",
            after_restart == before_restart,
            f"all {len(before_restart)} turns read back unchanged",
        )

        # 11. The undecided change is offered again, and an earlier decision
        # reports its recorded outcome instead of applying a second time.
        restored = engine.take(
            lambda event: event.get("event") == "proposal"
            and event.get("request") == undecided_request
        )
        untouched = not (repo / "docs/changes.md").exists()
        before_repeat = (repo / "app/greeting.py").read_text(encoding="utf-8")
        engine.decide(first["proposal"], accepted=True)
        repeated_after = engine.decision(first["proposal"])
        _add(
            checks,
            "after reopening a decided change reports its recorded outcome",
            not repeated_after["ok"]
            and repeated_after["decision"] == "accepted"
            and bool(repeated_after["text"])
            and (repo / "app/greeting.py").read_text(encoding="utf-8")
            == before_repeat
            == GREETING,
            "the earlier accepted change reported its recorded outcome and its "
            "file was not written again",
        )

        # 12. A message sent while the reopened change is undecided is held.
        engine.send(HELD_REQUEST)
        held_request = engine.request(HELD_REQUEST)
        held_accepted = next(
            index
            for index, event in enumerate(engine.log)
            if event["event"] == "request"
            and event.get("request") == held_request
        )
        engine.decide(restored["proposal"], accepted=True)
        applied = engine.decision(restored["proposal"])
        undecided_outcome = engine.outcome(undecided_request)
        _add(
            checks,
            "a change left undecided is offered again after reopening and "
            "applied exactly",
            restored["proposal"] == undecided["proposal"]
            and restored["status"] == "awaiting_confirmation"
            and restored["files"][0]["path"] == "docs/changes.md"
            and restored["files"][0]["added"] == CHANGES.splitlines()
            and untouched
            and applied["ok"]
            and applied["decision"] == "accepted"
            and (repo / "docs/changes.md").read_text(encoding="utf-8") == CHANGES
            and undecided_outcome["outcome"] == "completed"
            and [
                (item["path"], item["decision"], item["state"])
                for item in undecided_outcome.get("changes", [])
            ]
            == [("docs/changes.md", "accepted", "applied")],
            f"{undecided['proposal']} was shown again unchanged as "
            f"{restored['proposal']} with no file on disk, and confirming it "
            "wrote exactly its added lines and completed the request",
        )
        held_outcome = engine.outcome(held_request)
        first_held_work = min(
            index
            for index, event in enumerate(engine.log)
            if event.get("request") == held_request
            and event["event"] != "request"
        )
        _add(
            checks,
            "a message held by an outstanding decision is answered after it",
            held_accepted < engine.log.index(applied)
            and first_held_work > engine.log.index(applied)
            and first_held_work > engine.log.index(undecided_outcome)
            and held_outcome["outcome"] == "completed"
            and engine.texts(held_request) == HELD_ANSWER,
            f"the message was accepted while {restored['proposal']} awaited "
            "its decision and its answer began after that request completed",
        )

        # 13. A message after the restart continues the same dialog.
        settled = _history(home)
        engine.send(CONTINUE_REQUEST)
        continue_request = engine.request(CONTINUE_REQUEST)
        engine.take(_is("text", request=continue_request))
        during = _history(home)
        _add(
            checks,
            "earlier history stays readable while a new answer is produced",
            during[: len(settled)] == settled,
            f"all {len(settled)} earlier turns readable while "
            f"{continue_request} was answering",
        )
        continue_outcome = engine.outcome(continue_request)
        continued = [
            prompt
            for prompt in bridge.prompts
            if prompt.endswith(NEW_MESSAGE_MARKER + CONTINUE_REQUEST)
        ]
        _add(
            checks,
            "a message after a restart is answered in the earlier context",
            continue_outcome["outcome"] == "completed"
            and bool(continued)
            and all(
                marker in (continued[-1] if continued else "")
                for marker in EARLIER_MESSAGES
            ),
            "the answer used the earlier messages and decisions as context",
        )
        grown = _history(home)
        _add(
            checks,
            "the continuation is appended without altering earlier entries",
            grown[: len(settled)] == settled
            and [row["text"] for row in grown[len(settled) :]]
            == [CONTINUE_REQUEST, CONTINUE_ANSWER],
            f"{len(settled)} earlier turns unchanged and the new "
            "message and answer appended",
        )

        # 14. A failure keeps the session open and the next message is answered.
        engine.send(FAIL_REQUEST)
        fail_request = engine.request(FAIL_REQUEST)
        fail_outcome = engine.outcome(fail_request)
        intact = _history(home)
        _add(
            checks,
            "a failure keeps the session open and explains itself",
            fail_outcome["outcome"] == "failed"
            and "refused" in str(fail_outcome.get("reason", ""))
            and "try" in str(fail_outcome.get("reason", "")).lower()
            and intact[: len(grown)] == grown,
            "the failure names the cause and the next step, and the earlier "
            "dialog is intact",
        )
        engine.send(RECOVER_REQUEST)
        recover_request = engine.request(RECOVER_REQUEST)
        recover_outcome = engine.outcome(recover_request)
        _add(
            checks,
            "the next message after a failure is answered normally",
            recover_outcome["outcome"] == "completed"
            and engine.texts(recover_request) == RECOVER_ANSWER,
            "the following message was accepted and answered",
        )
        engine.close()
        _add(
            checks,
            "the observation finishes without leaving a session process behind",
            all(item.process.poll() is not None for item in engines),
            f"all {len(engines)} session processes ended after their session "
            "closed",
        )

        # 15. One session produced all of it, in the recorded order.
        outcomes = [
            f"{event['request']}:{event['outcome']}"
            for event in first_log + engine.log
            if event["event"] == "outcome"
        ]
        _add(
            checks,
            "one continuous session exercises the whole set in order",
            outcomes
            == [
                "r1:completed",
                "r2:completed",
                "r3:completed",
                "r4:interrupted",
                "r5:completed",
                "r6:awaiting_confirmation",
                "r6:completed",
                "r7:awaiting_confirmation",
                "r7:completed",
                "r8:awaiting_confirmation",
                "r8:completed",
                "r9:completed",
                "r10:completed",
                "r11:failed",
                "r12:completed",
            ],
            "outcomes in order: " + ", ".join(outcomes),
        )
    finally:
        for item in engines:
            item.close()
        bridge.stop()
        ledger.close()
        shutil.rmtree(home, ignore_errors=True)
        collected.extend(
            (label + name, ok, detail) for name, ok, detail in checks
        )


def main() -> int:
    checks: list[tuple[str, bool, str]] = []
    failure = ""
    script = Path(__file__).name
    for name, terminal in (("pipes_session", False), ("terminal_session", True)):
        test = f"{script}::{name}"
        scenario_progress.start(test)
        reported = len(checks)
        try:
            run(checks, terminal=terminal)
        except Exception as exc:  # noqa: BLE001 - report the failure, never crash
            failure = f"{type(exc).__name__}: {exc}"
            scenario_progress.finish(test, False)
            break
        scenario_progress.finish(
            test,
            bool(checks[reported:])
            and all(ok for _n, ok, _d in checks[reported:]),
        )
    print("=== SESSION E2E ===")
    for name, ok, detail in checks:
        suffix = f" [{detail}]" if detail else ""
        print(f"{'PASS' if ok else 'FAIL'} {name}{suffix}")
    if failure:
        print(f"FAIL driver crashed: {failure}")
        return 1
    failed = [name for name, ok, _detail in checks if not ok]
    if not checks:
        print("FAIL no gate was evaluated")
        return 1
    if failed:
        print("FAIL session e2e is red: " + ", ".join(failed))
        return 1
    print("PASS session e2e is green")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
