"""The real terminal the client gate drives: an X display, xterm and its events.

``Xvfb`` provides a display of the run's own and ``xterm`` the terminal. The
client's own screen handling runs inside it, the pointer selects over what the
terminal drew, the terminal's own copy key copies that selection, and the
terminal tells the session about a resized window. The screen is read back by
selecting the window with a real pointer drag and reading the selection the
terminal published, so what is judged is what the terminal shows and holds.

Only the external model service's answers are supplied from outside the local
stack, through the engine's documented file bridge; the terminal events are the
terminal's own.
"""

from __future__ import annotations

import ctypes
import ctypes.util
import json
import os
import shutil
import signal
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Sequence

PROMPT = "forgel> "
# A line the session writes once per state of the work; it must never be
# printed again while that state is unchanged.
STATE_MARK = "state:"
WORKING = "the agent is working"

# What the owner sends.
MESSAGE = "Describe the fixture briefly."
MARKED_MESSAGE = "Show the fixture as a Markdown summary."
CODE_MESSAGE = "Show the greeting module as code."
DIFF_MESSAGE = "Change the greeting into a friendly one."
MULTI_LINE = "Summarize the fixture\nin two lines\nfor the owner."
COMMAND = "/resume"
SLOW_MESSAGE = "Write the long report again."
LONG_MESSAGE = "Write the long report."
AFTER_INTERRUPT = "Answer again after the interruption."
CONTINUE_MESSAGE = "What did we cover so far?"
ACTIVITY_MESSAGE = "Show the fixture notes as the actions you took."
ACTIVITY_AGAIN = "Show the fixture notes once more."
EDIT_MESSAGE = "Describe the whole fixture briefly."
MULTI_COMPOSED = "Summarize\nin two lines\nfor the owner."
MULTI_EDITED = (
    "Summarize the fixture briefly\nin two lines still\nfor the owner!"
)
# A message longer than one row of the input window, so the session wraps it
# over several rows. Every marker the scenario inserts goes at a caret the
# wrapped line can only reach with Up and Down.
LONG_LINE = (
    "Summarize the fixture for the owner in one long sentence that runs well "
    "past the width of the input window, so that the session wraps it over "
    "several rows and its later part can only be reached with the arrow keys "
    "that move the caret between those rows."
)
# A message whose answer the model service holds, so the session is working
# while the engine's recorded work moves under it.
LIVE_MESSAGE = "Describe the fixture while the work moves."
# A message whose answer the model service holds while the window is resized,
# so a resize is judged while an answer is being drawn.
RESIZE_MESSAGE = "Describe the fixture while the window changes size."
# The request whose actions and delayed answer prove successive live work
# entries, the persistent current-action indicator and clean redraws while
# work content is on screen.
WORK_MESSAGE = "Read the fixture notes and search the greeting module."
WORK_ANSWER = "I read the fixture notes and searched the greeting module."
INDICATOR_MESSAGE = "Read the fixture notes and search the greeting module once more."
INDICATOR_ANSWER = "I read the notes and searched the greeting again."
RESIZE_WORK_MESSAGE = "Read the fixture notes while the window changes size."
RESIZE_WORK_ANSWER = "The fixture notes stayed readable across the resizes."
CHECK_MESSAGE = "Run the verification checks for the fixture task."
CHECK_ANSWER = "The verification checks passed."
# A change of the fixture note, decided by the owner, so an edit and its
# result are shown in the live work session without touching the greeting.
NOTE_EDIT_MESSAGE = "Change the fixture note into an edited one."
NOTE_EDIT_REPLY = "Replace the fixture note with the edited one."
NOTE_EDIT_PATH = "app/note.txt"
NOTE_EDIT_BEFORE = "A plain fixture note.\n"
NOTE_EDIT_AFTER = "An edited fixture note.\n"
# The status question answered by the chat agent from the live state the engine
# gives it, and the deliberately oversized code change whose diff is longer
# than one visible page.
STATUS_QUESTION = "Tell me where the work stands right now."
BIG_DIFF_MESSAGE = "Rewrite the big fixture notes."
BIG_DIFF_PATH = "app/big_notes.txt"
BIG_DIFF_REPLY = "Rewrite the big notes file with sixty lines."
BIG_DIFF_CONTENT = "".join(
    f"line {number:03d} of the changed notes\n" for number in range(1, 61)
)
BIG_DIFF_LAST = "line 060 of the changed notes"
# The block the run pastes into the session as a genuine terminal paste. Every
# line is short enough to stand on one row of the input window, so the block can
# be read back exactly as it was pasted.
PASTED_TEXT = (
    "First line of the pasted block.\n"
    "Second line, kept whole.\n"
    "Third line of the block."
)

# The action the engine takes for the activity message, and what it reads. The
# path is longer than one row of the ordinary view, so the whole target is only
# on the terminal once the detailed view is opened.
ACTIVITY_PATH = (
    "app/fixture_notes/for_the_owner/written_for_the_activity_view/"
    "and_kept_for_the_detail/notes_about_the_whole_target.md"
)
ACTIVITY_CONTENT = "The activity view shows the whole target of this read.\n"
ACTIVITY_NAME = "read_file"
# The client's own label before the whole target of an expanded action entry.
ACTION_TARGET_LABEL = "target:"

# What the model service answers, outside the stack.
ANSWER = "The fixture is a single repository with two files."
DIFF_REPLY = "Change the greeting into a friendly one."
COMMAND_ANSWER = "Daemon resumed"
MARKED_ANSWER = (
    "## Fixture summary\n"
    "\n"
    "The fixture keeps **one** repository.\n"
    "\n"
    "- the readme\n"
    "- the greeting module\n"
    "\n"
    "Run it with `python -m fixture`.\n"
)
CODE_ANSWER = (
    "The greeting module:\n"
    "\n"
    "```python\n"
    "def greet() -> str:\n"
    "    return 'hello'\n"
    "```\n"
)
DIFF_ANSWER = (
    "Change the greeting to a friendly one:\n"
    "\n"
    "```diff\n"
    "--- a/app/greeting.py\n"
    "+++ b/app/greeting.py\n"
    "@@ -1,2 +1,2 @@\n"
    " def greet() -> str:\n"
    "-    return 'hello'\n"
    "+    return 'hello there'\n"
    "```\n"
)
LONG_ANSWER = (
    "Report start.\n"
    "\n"
    + "\n\n".join(
        f"Section {number:03d} of the report, written to be read on a "
        "terminal that scrolls."
        for number in range(120)
    )
    + "\n\nReport end."
)
MULTI_LINE_ANSWER = "Two lines: the fixture has a readme and a module."
AFTER_INTERRUPT_ANSWER = "The answer after the interruption."
CONTINUE_ANSWER = "We described the fixture and interrupted one answer."
ACTIVITY_ANSWER = "I read the fixture notes for you."
ACTIVITY_AGAIN_ANSWER = "I read the fixture notes once more."
EDIT_ANSWER = "The whole fixture is described in one line."
MULTI_EDITED_ANSWER = "Two lines still: the fixture has a readme and a module."
LIVE_ANSWER = "The fixture kept moving while this answer was written."
RESIZE_ANSWER = "The fixture is still one repository after the resize."
PASTED_ANSWER = "The pasted block arrived whole."
ORDINARY_MESSAGE = "Keep this ordinary message out of the command list."
# The typing-latency scenario's messages and scripted answers. Every measured
# message holds only visible characters, so the character a keystroke produces
# is the one judged on the terminal's own screen.
TYPING_MESSAGE = "TypingLatencyProbe"
HISTORY_MESSAGE = "HistoryTurn"
HISTORY_ANSWER = "The history turn is recorded."
STREAM_MESSAGE = "StreamTheAnswer"
STREAM_ANSWER = (
    "streamed-answer-begin "
    "the-answer-arrives-piece-by-piece "
    "streamed-answer-middle "
    + " ".join(f"streamedpart{number:03d}" for number in range(1, 25))
    + " streamed-answer-end"
)
STREAM_FIRST = "streamed-answer-begin"
STREAM_MIDDLE = "streamed-answer-middle"
STREAM_END = "streamed-answer-end"
TYPING_STREAM_MESSAGE = "TypingWhileStreaming"
TYPING_WORK_MESSAGE = "ShowLiveWork"
TYPING_WORK_ANSWER = "The live work ran while the message was typed."
TYPING_LIVE_MESSAGE = "TypingWhileWorkRunsDuringLiveWork"
# The release's input-path scenarios: one Enter sends the typed message, free
# text reaches the engine as a model request, and a session-exit word ends the
# client session locally while a phrase merely containing it does not.
ENTER_MESSAGE = "Describe the fixture after one Enter."
ENTER_ANSWER = "The fixture was described after one Enter."
TASK_ID_TEXT = "20260101000104_tern-task"
TASK_ID_ANSWER = "The task identifier reached the model."
ACTION_TEXT = "Accept task 20260101000104_tern-task and resume the work."
ACTION_ANSWER = "The action-like sentence reached the model."
EXIT_PHRASE = "Please exit the task discussion and describe the fixture."
EXIT_PHRASE_ANSWER = "The sentence with the exit word reached the model."
# The message typed in the real terminal of the remote-daemon scenario, and the
# answer the external model service supplies to the remotely addressed daemon.
REMOTE_MESSAGE = "Describe the fixture through the remote daemon."
REMOTE_ANSWER = "The remote daemon answered through the protected channel."

GREETING_BEFORE = "def greet() -> str:\n    return 'hello'\n"
GREETING_AFTER = "def greet() -> str:\n    return 'hello there'\n"
DIFF_PATH = "app/greeting.py"

# The external model service's answer for each message of the scenario, in the
# shape the engine reads. A request to change the product is answered as a
# change proposal, so the engine shows the diff and asks for the decision; every
# other message is answered with text.
REPLIES: dict[str, dict[str, Any]] = {
    MESSAGE: {"kind": "answer", "reply": ANSWER},
    MARKED_MESSAGE: {"kind": "answer", "reply": MARKED_ANSWER},
    CODE_MESSAGE: {"kind": "answer", "reply": CODE_ANSWER},
    DIFF_MESSAGE: {
        "kind": "file_changes",
        "repo_id": "main",
        "reply": DIFF_REPLY,
        "files": [{"path": DIFF_PATH, "content": GREETING_AFTER}],
    },
    LONG_MESSAGE: {"kind": "answer", "reply": LONG_ANSWER},
    SLOW_MESSAGE: {"kind": "answer", "reply": LONG_ANSWER},
    MULTI_LINE: {"kind": "answer", "reply": MULTI_LINE_ANSWER},
    MULTI_EDITED: {"kind": "answer", "reply": MULTI_EDITED_ANSWER},
    AFTER_INTERRUPT: {"kind": "answer", "reply": AFTER_INTERRUPT_ANSWER},
    CONTINUE_MESSAGE: {"kind": "answer", "reply": CONTINUE_ANSWER},
    ACTIVITY_MESSAGE: {"kind": "answer", "reply": ACTIVITY_ANSWER},
    ACTIVITY_AGAIN: {"kind": "answer", "reply": ACTIVITY_AGAIN_ANSWER},
    EDIT_MESSAGE: {"kind": "answer", "reply": EDIT_ANSWER},
    LIVE_MESSAGE: {"kind": "answer", "reply": LIVE_ANSWER},
    RESIZE_MESSAGE: {"kind": "answer", "reply": RESIZE_ANSWER},
    PASTED_TEXT: {"kind": "answer", "reply": PASTED_ANSWER},
    ORDINARY_MESSAGE: {"kind": "answer", "reply": ANSWER},
    ENTER_MESSAGE: {"kind": "answer", "reply": ENTER_ANSWER},
    TYPING_MESSAGE: {"kind": "answer", "reply": ANSWER},
    HISTORY_MESSAGE: {"kind": "answer", "reply": HISTORY_ANSWER},
    STREAM_MESSAGE: {"kind": "answer", "reply": STREAM_ANSWER},
    TYPING_STREAM_MESSAGE: {"kind": "answer", "reply": ANSWER},
    TYPING_WORK_MESSAGE: {"kind": "answer", "reply": TYPING_WORK_ANSWER},
    TYPING_LIVE_MESSAGE: {"kind": "answer", "reply": ANSWER},
    TASK_ID_TEXT: {"kind": "answer", "reply": TASK_ID_ANSWER},
    ACTION_TEXT: {"kind": "answer", "reply": ACTION_ANSWER},
    EXIT_PHRASE: {"kind": "answer", "reply": EXIT_PHRASE_ANSWER},
    REMOTE_MESSAGE: {"kind": "answer", "reply": REMOTE_ANSWER},
    WORK_MESSAGE: {"kind": "answer", "reply": WORK_ANSWER},
    INDICATOR_MESSAGE: {"kind": "answer", "reply": INDICATOR_ANSWER},
    RESIZE_WORK_MESSAGE: {"kind": "answer", "reply": RESIZE_WORK_ANSWER},
    CHECK_MESSAGE: {"kind": "answer", "reply": CHECK_ANSWER},
    NOTE_EDIT_MESSAGE: {
        "kind": "file_changes",
        "repo_id": "main",
        "reply": NOTE_EDIT_REPLY,
        "files": [
            {"path": NOTE_EDIT_PATH, "content": NOTE_EDIT_AFTER}
        ],
    },
    STATUS_QUESTION: {"kind": "answer", "reply": ""},
    BIG_DIFF_MESSAGE: {
        "kind": "file_changes",
        "repo_id": "main",
        "reply": BIG_DIFF_REPLY,
        "files": [{"path": BIG_DIFF_PATH, "content": BIG_DIFF_CONTENT}],
    },
}

# A request the model answers with an action of its own first. The engine takes
# the action, reports it to the session as it begins and as it ends, and asks
# the model again with the result; the second answer closes the request.
SEQUENCES: dict[str, list[dict[str, Any]]] = {
    ACTIVITY_MESSAGE: [
        {
            "kind": "action",
            "action": ACTIVITY_NAME,
            "action_args": {"path": ACTIVITY_PATH},
        },
        {"kind": "answer", "reply": ACTIVITY_ANSWER},
    ],
    ACTIVITY_AGAIN: [
        {
            "kind": "action",
            "action": ACTIVITY_NAME,
            "action_args": {"path": ACTIVITY_PATH},
        },
        {"kind": "answer", "reply": ACTIVITY_AGAIN_ANSWER},
    ],
    WORK_MESSAGE: [
        {
            "kind": "action",
            "action": "read_file",
            "action_args": {"path": ACTIVITY_PATH},
        },
        {
            "kind": "action",
            "action": "search_files",
            "action_args": {"pattern": "greet", "path": "app"},
        },
        {
            "kind": "action",
            "action": "list_files",
            "action_args": {"path": "app"},
        },
        {"kind": "answer", "reply": WORK_ANSWER},
    ],
    INDICATOR_MESSAGE: [
        {
            "kind": "action",
            "action": "read_file",
            "action_args": {"path": ACTIVITY_PATH},
        },
        {
            "kind": "action",
            "action": "search_files",
            "action_args": {"pattern": "greet", "path": "app"},
        },
        {"kind": "answer", "reply": INDICATOR_ANSWER},
    ],
    RESIZE_WORK_MESSAGE: [
        {
            "kind": "action",
            "action": "read_file",
            "action_args": {"path": ACTIVITY_PATH},
        },
        {"kind": "answer", "reply": RESIZE_WORK_ANSWER},
    ],
}

# How long the pointer rests before it presses and after it moves: the terminal
# anchors a selection where the button went down, and reads its own pointer
# position between two events.
DRAG_SETTLE = 0.02
DRAG_STEP = 0.003
# How long the model service takes for the answer that gets interrupted.
SLOW_SECONDS = 25


class GateError(RuntimeError):
    """The client could not be driven on a real terminal."""


def _process_table() -> list[tuple[int, int, str]]:
    """The live processes of the machine: pid, parent and state."""

    try:
        completed = subprocess.run(
            ["ps", "-axo", "pid=,ppid=,stat="],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return []
    rows: list[tuple[int, int, str]] = []
    for line in completed.stdout.splitlines():
        parts = line.split()
        if len(parts) < 3:
            continue
        try:
            rows.append((int(parts[0]), int(parts[1]), parts[2]))
        except ValueError:
            continue
    return rows


def session_processes(leader: int) -> list[int]:
    """Every live process of the tree started under leader."""

    if leader <= 1:
        return []
    rows = _process_table()
    if not rows:
        return []
    members = {
        pid
        for pid, _parent, state in rows
        if not state.startswith("Z") and pid == leader
    }
    changed = True
    while changed:
        changed = False
        for pid, parent, state in rows:
            if state.startswith("Z") or pid in members:
                continue
            if parent in members:
                members.add(pid)
                changed = True
    current = os.getpid()
    members.discard(current)
    return sorted(members)


def terminate_process_tree(leader: int, grace: float = 10.0) -> None:
    """End the leader and every process of the session it started, bounded."""

    if leader <= 1:
        return
    members = session_processes(leader)
    if leader not in members and leader != os.getpid():
        members.append(leader)
    for pid in sorted(members, reverse=True):
        try:
            os.kill(pid, signal.SIGTERM)
        except OSError:
            pass
    deadline = time.monotonic() + max(0.0, grace)
    while time.monotonic() < deadline:
        if not [
            pid
            for pid in session_processes(leader)
            if pid != os.getpid()
        ]:
            return
        time.sleep(0.1)
    for pid in session_processes(leader):
        if pid == os.getpid():
            continue
        try:
            os.kill(pid, signal.SIGKILL)
        except OSError:
            pass


def tail(text: str, limit: int = 400) -> str:
    return " ".join(str(text).split())[-limit:]


def _start_logged(
    command: Sequence[str], **options: Any
) -> subprocess.Popen[str]:
    """Start a process whose own output goes to a file that never fills.

    A pipe nobody drains fills and blocks the process writing to it, and a
    display or terminal that stops answering stalls every client of it. The
    program's output is collected in a file that is read when the run needs
    to say what the program reported.
    """

    handle, name = tempfile.mkstemp(prefix="forgel-terminal-", suffix=".log")
    os.close(handle)
    stream = open(name, "w", encoding="utf-8")
    try:
        process = subprocess.Popen(
            command,
            stdout=stream,
            stderr=subprocess.STDOUT,
            **options,
        )
    except BaseException:
        stream.close()
        try:
            os.unlink(name)
        except OSError:
            pass
        raise
    stream.close()
    process.output_log = Path(name)  # type: ignore[attr-defined]
    return process


def _remove_output_log(process: subprocess.Popen[str] | None) -> None:
    """Remove the output file of a process that has been stopped."""

    path = getattr(process, "output_log", None)
    if path is None:
        return
    try:
        Path(path).unlink()
    except OSError:
        pass


def _display_endpoints(name: str) -> list[tuple[int, Any]]:
    """Where a local display listens: its unix socket or its TCP address."""

    host, separator, rest = name.rpartition(":")
    if not separator:
        return []
    number_text = rest.split(".", 1)[0]
    if not number_text.isdigit():
        return []
    number = int(number_text)
    if host in ("", "unix"):
        return [
            (socket.AF_UNIX, f"/tmp/.X11-unix/X{number}"),
            (socket.AF_INET, ("127.0.0.1", 6000 + number)),
        ]
    return [(socket.AF_INET, (host, 6000 + number))]


def _x11_answers(name: str, timeout: float = 1.0) -> bool:
    """Whether the display answers the X handshake within a bounded budget.

    The probe uses a socket of its own with a deadline instead of the X
    library's open call, which has no bound and would hold the whole run on a
    display that accepts a connection and never answers.
    """

    little = sys.byteorder == "little"
    order = "<" if little else ">"
    byte_order = b"l" if little else b"B"
    setup = struct.pack(order + "cxHHHHxx", byte_order, 11, 0, 0, 0)
    for family, address in _display_endpoints(name):
        sock = socket.socket(family, socket.SOCK_STREAM)
        try:
            sock.settimeout(timeout)
            try:
                sock.connect(address)
            except OSError:
                continue
            sock.sendall(setup)
            header = b""
            while len(header) < 8:
                piece = sock.recv(8 - len(header))
                if not piece:
                    return False
                header += piece
            return header[0] in (0, 1, 2)
        except OSError:
            return False
        finally:
            sock.close()
    return False


def lines(screen: str) -> list[str]:
    return [line.rstrip() for line in screen.splitlines()]


def state_count(screen: str) -> int:
    return screen.count(STATE_MARK)


@dataclass(frozen=True)
class ProgressiveAnswer:
    """A scripted answer the model service writes piece by piece."""

    reply: dict[str, Any]
    first_piece: int = 40
    step: int = 4
    interval: float = 0.25


class _ProgressiveState:
    """How one progressive answer is being revealed, and whether it ends."""

    def __init__(self) -> None:
        self.condition = threading.Condition()
        self.advances = 0
        self.finish = False
        self.cancel = False
        self.written = 0


class Bridge(threading.Thread):
    """Answer the engine's model requests from outside the local stack.

    The engine owns everything else: the project, the conversation, the file
    proposals and the decisions. Nothing here touches the terminal.
    """

    CLASSIFY = "You classify the owner's message"
    CLASSIFY_ANSWER = {"kind": "question"}
    MARKER = "New message:\n"
    OBSERVATIONS = "Observations:"

    def __init__(self, directory: Path) -> None:
        super().__init__(daemon=True)
        self.directory = directory
        self.answers: dict[str, dict[str, Any]] = dict(REPLIES)
        self.sequences: dict[str, list[dict[str, Any]]] = {
            text: list(replies) for text, replies in SEQUENCES.items()
        }
        self.contains: dict[str, dict[str, Any]] = {}
        self.state_replies: set[str] = set()
        self.state_prompts: list[str] = []
        self.state_answers: list[str] = []
        self.held_count = 0
        self.delays: dict[str, float] = {}
        self.progressive: dict[str, ProgressiveAnswer] = {}
        self.holds: set[str] = set()
        self.reply_times: dict[str, list[float]] = {}
        self.prompts: list[str] = []
        self.requests = 0
        self._taken: dict[str, int] = {}
        self._answered: set[str] = set()
        self._permits: dict[str, int] = {}
        self._hold_condition = threading.Condition()
        self._streams: dict[str, _ProgressiveState] = {}
        self._stop = threading.Event()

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
                self.requests += 1
                self._reply(name, request)
            time.sleep(0.01)

    def stop(self) -> None:
        self._stop.set()

    def reset(self) -> None:
        """Forget the requests and answers of an earlier scenario.

        Each scenario starts with the same external model service and no
        recorded request of its own, so no reply sequence of an earlier
        scenario can decide what a later one observes.
        """

        self.answers = dict(REPLIES)
        self.sequences = {
            text: list(replies) for text, replies in SEQUENCES.items()
        }
        self.contains = {}
        self.state_replies = set()
        self.state_prompts = []
        self.state_answers = []
        self.held_count = 0
        self.delays = {}
        for state in self._streams.values():
            with state.condition:
                state.cancel = True
                state.condition.notify_all()
        self.progressive = {}
        self._streams = {}
        with self._hold_condition:
            self.holds = set()
            self._permits = {}
            self._hold_condition.notify_all()
        self.reply_times = {}
        self.prompts = []
        self.requests = 0
        self._taken = {}

    def set_progressive(self, text: str, answer: ProgressiveAnswer) -> None:
        """Answer one message piece by piece as the gate advances it."""

        self.progressive[text] = answer
        self._streams[text] = _ProgressiveState()

    def advance_stream(self, text: str) -> None:
        """Reveal the next piece of a progressive answer at once."""

        state = self._streams.get(text)
        if state is None:
            return
        with state.condition:
            state.advances += 1
            state.condition.notify_all()

    def finish_stream(self, text: str) -> None:
        """Complete a progressive answer with its remaining text."""

        state = self._streams.get(text)
        if state is None:
            return
        with state.condition:
            state.finish = True
            state.condition.notify_all()

    def stream_written(self, text: str) -> int:
        """How much of a progressive answer's text has been written."""

        state = self._streams.get(text)
        return state.written if state is not None else 0

    def allow_reply(self, text: str, count: int = 1) -> None:
        """Let one held reply for this message through at the gate's moment."""

        with self._hold_condition:
            self._permits[text] = self._permits.get(text, 0) + max(0, count)
            self._hold_condition.notify_all()

    def release_holds(self, text: str) -> None:
        """Stop holding replies for this message from now on."""

        with self._hold_condition:
            self.holds.discard(text)
            self._hold_condition.notify_all()

    def _await_permit(self, text: str) -> bool:
        with self._hold_condition:
            while (
                text in self.holds
                and self._permits.get(text, 0) <= 0
                and not self._stop.is_set()
            ):
                self._hold_condition.wait(0.05)
            if self._stop.is_set():
                return False
            if text in self.holds:
                self._permits[text] = max(
                    0, self._permits.get(text, 0) - 1
                )
            return True

    @staticmethod
    def _state_text(messages: list[dict[str, Any]]) -> str:
        """The live work state the engine gave the model, as it rendered it."""

        whole = "\n\n".join(
            str(item.get("content", "")) for item in messages
        )
        index = whole.find("Live work state (")
        if index < 0:
            return ""
        lines: list[str] = []
        for line in whole[index:].splitlines():
            lines.append(line)
            if line.startswith("Next stage:"):
                break
        return "\n".join(lines).strip()

    @staticmethod
    def _plain_stage(value: str) -> tuple[str, str]:
        """The ordinary wording of one stage line and its task-count suffix."""

        head, bracket, suffix = value.partition(" (")
        concrete, _dash, rest = head.partition(" \u2014 ")
        words = rest.strip() or concrete.strip()
        counts = f"({suffix}" if bracket else ""
        return words, counts

    @staticmethod
    def _plain_state_answer(messages: list[dict[str, Any]]) -> str:
        """An answer about the live state in ordinary product words.

        The answer is built only from the live work state block the engine
        gave the model at that moment, and describes that state without the
        block's field labels, internal stage names or role identifiers.
        """

        block = Bridge._state_text(messages)
        release = ""
        release_stage = ""
        counts = ""
        task = ""
        task_stage = ""
        working = ""
        queued: list[str] = []
        later: list[str] = []
        section = ""
        for raw in block.splitlines():
            line = raw.strip()
            if not line or line.startswith("Live work state ("):
                continue
            if line.startswith("Current release: "):
                release = line.removeprefix("Current release: ")
            elif line.startswith("Release stage: "):
                release_stage, counts = Bridge._plain_stage(
                    line.removeprefix("Release stage: ")
                )
            elif line.startswith("Current task: "):
                task = line.removeprefix("Current task: ")
            elif line.startswith("Task stage: "):
                task_stage, _ignored = Bridge._plain_stage(
                    line.removeprefix("Task stage: ")
                )
            elif line.startswith("Working now: "):
                working = line.removeprefix("Working now: ")
            elif line.startswith("Queued tasks"):
                section = "queued"
            elif line.startswith("Later releases"):
                section = "later"
            elif line.startswith("Control flow"):
                section = ""
            elif line.startswith("- "):
                item = line[2:].strip()
                if section == "queued":
                    queued.append(item)
                elif section == "later":
                    later.append(item)
        sentences: list[str] = []
        if release:
            sentences.append(f"The current release is {release}.")
        if release_stage:
            suffix = f" {counts}" if counts else ""
            sentences.append(f"The release is {release_stage}{suffix}.")
        if task:
            sentences.append(f"The current task is {task}.")
        if task_stage:
            sentences.append(f"The task is {task_stage}.")
        if working:
            actor, _dash, action = working.partition(" \u2014 ")
            if action:
                sentences.append(
                    f"Right now {actor.strip()} is working on: "
                    f"{action.strip()}."
                )
            else:
                sentences.append(f"Right now {actor.strip()}.")
        if queued:
            sentences.append(
                "Waiting in the queue: "
                + "; ".join(item.rstrip(".") for item in queued)
                + "."
            )
        if later:
            sentences.append(
                "Planned for later: "
                + "; ".join(item.rstrip(".") for item in later)
                + "."
            )
        return "\n".join(sentences)

    def _remember_reply(self, carried: str) -> None:
        self.reply_times.setdefault(carried, []).append(time.monotonic())

    def matches(self, prompt: str) -> str:
        """The message this prompt carries, if it carries one of ours."""

        found = ""
        for text in self.answers:
            if self.MARKER + text in prompt or prompt.rstrip().endswith(text):
                if len(text) > len(found):
                    found = text
        return found

    def said(self, text: str) -> list[str]:
        """The prompts the model service received for one message."""

        return [prompt for prompt in self.prompts if self.matches(prompt) == text]

    def carried(self, text: str) -> bool:
        """Whether this exact message, line breaks included, was given to the model service."""

        return any(self.MARKER + text in prompt for prompt in self.prompts)

    def _round_message(self, messages: list[dict[str, Any]]) -> str:
        """The request a follow-up round belongs to, from its own messages.

        A round that carries the result of an action does not repeat the
        owner's message in its last message; the message the request was
        opened with is still in the conversation the model was given.
        """

        whole = "\n\n".join(str(item.get("content", "")) for item in messages)
        found = ""
        at = -1
        for text in self.answers:
            position = whole.rfind(self.MARKER + text)
            if position > at:
                found = text
                at = position
        return found

    def _reply(self, name: str, request: dict[str, Any]) -> None:
        messages = request.get("messages") or []
        system = str(messages[0].get("content", "")) if messages else ""
        if self.CLASSIFY in system:
            self._write(name, json.dumps(self.CLASSIFY_ANSWER))
            return
        prompt = str(messages[-1].get("content", "")) if messages else ""
        self.prompts.append(prompt)
        carried = self.matches(prompt)
        if not carried:
            carried = self._round_message(messages)
        if not carried:
            for marker, reply in self.contains.items():
                if any(
                    marker in str(item.get("content", ""))
                    for item in messages
                ):
                    self._write(name, json.dumps(reply))
                    return
            self._write(name, json.dumps({"kind": "answer", "reply": ""}))
            return
        sequence = self.sequences.get(carried)
        if sequence:
            index = self._taken.get(carried, 0)
            self._taken[carried] = index + 1
            reply = sequence[min(index, len(sequence) - 1)]
        elif carried in self.state_replies:
            whole = "\n\n".join(
                str(item.get("content", "")) for item in messages
            )
            self.state_prompts.append(whole)
            text = self._plain_state_answer(messages)
            self.state_answers.append(text)
            reply = {
                "kind": "answer",
                "reply": text,
            }
        else:
            reply = self.answers[carried]
        if carried in self.holds:
            with self._hold_condition:
                self.held_count += 1
            try:
                allowed = self._await_permit(carried)
            finally:
                with self._hold_condition:
                    self.held_count -= 1
            if not allowed:
                return
        plan = self.progressive.get(carried)
        state = self._streams.get(carried)
        if plan is not None and state is not None:
            self._write_progressive(name, reply, plan, state)
            self._remember_reply(carried)
            return
        delay = self.delays.get(carried, 0.0)
        if delay:
            self._stop.wait(delay)
        self._write(name, json.dumps(reply))
        self._remember_reply(carried)

    def _write(self, name: str, text: str) -> None:
        path = self.directory / f"{name}.response.txt"
        temporary = self.directory / f"{name}.tmp"
        temporary.write_text(text, encoding="utf-8")
        os.replace(temporary, path)

    def _write_progressive(
        self,
        name: str,
        reply: dict[str, Any],
        plan: ProgressiveAnswer,
        state: _ProgressiveState,
    ) -> None:
        """Write a reply as growing JSON text, one revealed piece at a time."""

        raw = json.dumps(reply)
        payload = json.dumps(reply.get("reply", ""))
        at = raw.rfind(payload)
        if at < 0:
            self._write(name, raw)
            return
        prefix = raw[:at] + payload[0]
        encoded = payload[1:-1]
        suffix = payload[-1] + raw[at + len(payload) :]
        first = max(0, min(len(encoded), plan.first_piece))
        self._write(name, prefix + encoded[:first])
        state.written = first
        path = self.directory / f"{name}.response.txt"
        offset = first
        while offset < len(encoded):
            with state.condition:
                if state.cancel or self._stop.is_set():
                    return
                if state.finish:
                    break
                if state.advances > 0:
                    state.advances -= 1
                else:
                    state.condition.wait(plan.interval)
                    if state.cancel or self._stop.is_set():
                        return
                    if state.finish:
                        break
                    if state.advances > 0:
                        state.advances -= 1
            piece = encoded[offset : offset + max(1, plan.step)]
            offset += len(piece)
            with path.open("a", encoding="utf-8") as handle:
                handle.write(piece)
            state.written = offset
        if state.cancel or self._stop.is_set():
            return
        with path.open("a", encoding="utf-8") as handle:
            handle.write(encoded[offset:] + suffix)
        state.written = len(encoded)


class Terminal:
    """A real terminal on a private display, driven by real terminal events."""

    def __init__(
        self,
        command: Sequence[str],
        cwd: Path,
        env: dict[str, str],
        display: str,
        columns: int = 100,
        rows: int = 30,
    ) -> None:
        # The display, the terminal window and its events are driven through
        # the machine's own X11 client library; a machine without it cannot be
        # driven, and the run says so before it starts a display of its own.
        x_libraries()
        for program in ("Xvfb", "xterm"):
            if shutil.which(program) is None:
                raise GateError(
                    f"{program} is not installed, so no real terminal can be "
                    "driven"
                )
        self.display_name = display
        self.columns = columns
        self.rows = rows
        self.xvfb: subprocess.Popen[str] | None = None
        self.terminal: subprocess.Popen[str] | None = None
        self._x: _X11 | None = None
        self.window: _Window | None = None
        self.last = ""
        self._closed = False
        try:
            self.xvfb = _start_logged(
                ["Xvfb", display, "-screen", "0", "1280x960x24"],
                text=True,
                start_new_session=True,
            )
            if not self._wait_for_display():
                raise GateError(
                    f"the display {display} did not start within its "
                    f"starting time: {self._errors(self.xvfb)}"
                )
            self.env = dict(env, DISPLAY=display, TERM="xterm")
            self.terminal = _start_logged(
                [
                    "xterm",
                    "-display",
                    display,
                    "-geometry",
                    f"{columns}x{rows}",
                    "-xrm",
                    "XTerm*VT100.Translations: #override \\n"
                    " Shift Ctrl <Key>c: copy-selection(CLIPBOARD) \\n"
                    " Shift Ctrl <Key>v: insert-selection(CLIPBOARD) \\n"
                    " Shift Ctrl <Key>F5: select-start() \\n"
                    " Shift Ctrl <Key>F6: select-extend() "
                    "select-end(PRIMARY)",
                    "-e",
                    *command,
                ],
                cwd=str(cwd),
                env=self.env,
                text=True,
                start_new_session=True,
            )
            self._x = _X11(display)
            self.window = self._terminal_window()
            self.focus()
        except Exception as exc:
            try:
                self.close()
            except Exception as inner:  # noqa: BLE001 - the start failure leads
                raise GateError(f"{exc}; {inner}") from exc
            raise

    # -- lifecycle ------------------------------------------------------
    def _wait_for_display(self, timeout: float = 20.0) -> bool:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if self.xvfb is not None and self.xvfb.poll() is not None:
                return False
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                break
            if _x11_answers(self.display_name, timeout=min(1.0, remaining)):
                return True
            time.sleep(0.1)
        return False

    @staticmethod
    def _errors(process: subprocess.Popen[str] | None) -> str:
        if process is None:
            return "it was never started"
        running = process.poll() is None
        log = getattr(process, "output_log", None)
        if log is not None:
            try:
                reported = tail(Path(log).read_text(encoding="utf-8", errors="replace"))
            except OSError:
                reported = ""
            if running:
                return (
                    "it is still running and reported: "
                    + (reported or "nothing")
                )
            return reported or "it exited without reporting anything"
        if running:
            return "it is still running"
        stream = process.stderr
        return tail(stream.read() if stream is not None else "")

    def _terminal_window(self, timeout: float = 30.0) -> _Window:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            windows = [
                self._x.window(child)
                for child in self._x.children(self._x.root)
                if self._x.geometry(child).depth > 0
            ]
            if windows:
                return max(
                    windows,
                    key=lambda item: (
                        item.get_geometry().width * item.get_geometry().height
                    ),
                )
            if self.terminal is None or self.terminal.poll() is not None:
                break
            time.sleep(0.2)
        raise GateError(
            "the terminal emulator did not open a window: "
            + self._errors(self.terminal)
        )

    def ended(self, timeout: float = 30.0) -> bool:
        """Whether the program the terminal ran has ended and it closed."""

        process = self.terminal
        if process is None:
            return True
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if process.poll() is not None:
                return True
            time.sleep(0.1)
        return False

    def _check_display(self) -> None:
        """Fail clearly when the display or the terminal is already gone."""

        if self._closed:
            raise GateError("the real terminal session has already ended")
        if self.xvfb is None or self.xvfb.poll() is not None:
            raise GateError(
                "the real display of the terminal is no longer running: "
                + self._errors(self.xvfb)
            )
        if self.terminal is None or self.terminal.poll() is not None:
            raise GateError(
                "the real terminal emulator is no longer running: "
                + self._errors(self.terminal)
            )

    def close(self) -> None:
        """End the connection, the terminal, its children and its display.

        Each process is waited for until it is gone; a process that does not
        stop is reported as a failure instead of being left for the next
        terminal session of the run to meet.
        """

        if self._closed:
            return
        self._closed = True
        # The connection goes first: a client whose display is torn down
        # under it has no way to close cleanly. A display that is already
        # gone is never touched again, so its lost connection cannot end the
        # run instead of the scenario.
        x = self._x
        self._x = None
        display_alive = self.xvfb is not None and self.xvfb.poll() is None
        if x is not None and display_alive:
            try:
                x.close()
            except Exception:  # noqa: BLE001 - the display may already be gone
                pass
        failures: list[str] = []
        for label, process in (
            ("terminal emulator", self.terminal),
            ("display", self.xvfb),
        ):
            if process is None:
                continue
            try:
                self._stop_process(process)
            except GateError as exc:
                failures.append(f"{label}: {exc}")
            for pipe in (process.stdin, process.stdout, process.stderr):
                if pipe is not None:
                    try:
                        pipe.close()
                    except OSError:
                        pass
            _remove_output_log(process)
        self.terminal = None
        self.xvfb = None
        if failures:
            raise GateError(
                f"the terminal on display {self.display_name} did not stop: "
                + "; ".join(failures)
            )

    @staticmethod
    def _stop_process(
        process: subprocess.Popen[str], timeout: float = 10.0
    ) -> None:
        """Stop one process of the terminal and wait until it is gone."""

        if process.poll() is not None:
            return
        terminate_process_tree(process.pid, grace=0.0)
        try:
            process.terminate()
        except OSError:
            pass
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if process.poll() is not None:
                return
            time.sleep(0.05)
        try:
            process.kill()
        except OSError:
            pass
        terminate_process_tree(process.pid, grace=2.0)
        deadline = time.monotonic() + 5.0
        while time.monotonic() < deadline:
            if process.poll() is not None:
                return
            time.sleep(0.05)
        if process.poll() is None:
            raise GateError(f"process {process.pid} is still running")

    # -- real terminal events -------------------------------------------
    def focus(self) -> None:
        self._check_display()
        self._x.focus(self.window)

    def press(self, name: str, ctrl: bool = False, shift: bool = False) -> None:
        self._check_display()
        self._x.press(name, ctrl=ctrl, shift=shift)

    def type_character(self, character: str) -> float:
        """Type one character as a real key event and return when it was sent."""

        self._check_display()
        self._x.character(character)
        return time.monotonic()

    def observe_row(self, row: int) -> tuple[str, float, float]:
        """Read one rendered row from the terminal's own selection, with timing.

        The terminal itself selects the row through its own selection actions
        and publishes the text it shows; the returned timestamps bound how
        long that observation cost the gate.
        """

        self._check_display()
        started = time.monotonic()
        geometry = self.window.get_geometry()
        y = self.row_y(row)
        text = self._x.select_row(self.window, y, geometry.width)
        finished = time.monotonic()
        return text, started, finished

    def observe_screen(self) -> str:
        """The whole visible screen, read as one selection of its rows.

        The terminal selects from its first rendered row to its last through
        the same selection actions it gives the owner, so the whole screen is
        read in one trip to the terminal rather than one trip per row.
        """

        self._check_display()
        geometry = self.window.get_geometry()
        self.last = self._x.select_rows(
            self.window,
            self.row_y(0),
            self.row_y(self.rows - 1),
            geometry.width,
        )
        return self.last

    def type(self, text: str, delay: float = 0.02) -> None:
        for character in text:
            self._check_display()
            self._x.character(character)
            if delay:
                time.sleep(delay)

    def newline(self) -> None:
        """A line break inside the message being written, as a key gives it."""

        self.press("j", ctrl=True)

    def kill_line(self) -> None:
        """Clear the input line with the session's own key."""

        self.press("u", ctrl=True)

    def interrupt(self) -> None:
        self.press("c", ctrl=True)

    def scrolling(self, up: bool = True, turns: int = 3) -> None:
        button = 4 if up else 5
        for _ in range(turns):
            self._check_display()
            self._x.wheel(button)
            time.sleep(0.02)
        time.sleep(0.15)

    def resize(self, columns: int, rows: int) -> None:
        """Resize the window; the terminal reflows and signals the session."""

        self._check_display()
        self.columns = columns
        self.rows = rows
        self._x.resize(self.window, columns * 7 + 8, rows * 15 + 15)
        time.sleep(0.8)

    # -- what the terminal shows -----------------------------------------
    def owns(self, name: str = "PRIMARY") -> bool:
        self._check_display()
        return self._x.owns(name)

    def selection(self, name: str = "PRIMARY") -> str:
        self._check_display()
        return self._x.selection(name)

    def select(self, start: tuple[int, int], end: tuple[int, int]) -> str:
        self._check_display()
        self._x.drag(self.window, start, end)
        return self._x.selection("PRIMARY")

    def point(self, where: tuple[int, int]) -> None:
        """Move the pointer over the window without pressing a button."""

        self._check_display()
        self._x.point(self.window, where)
        time.sleep(0.2)

    def row_y(self, row: int) -> int:
        """The vertical middle of one rendered row of the window."""

        self._check_display()
        geometry = self.window.get_geometry()
        cell = max(1.0, geometry.height / float(max(1, self.rows)))
        return max(2, min(geometry.height - 3, int((row + 0.5) * cell)))

    def screen(self) -> str:
        """The whole visible screen, from the terminal's own selection."""

        self._check_display()
        geometry = self.window.get_geometry()
        self.last = self.select(
            (1, 1), (geometry.width - 1, geometry.height - 1)
        )
        return self.last

    def band(self, first: int, last: int) -> str:
        """A band of rendered rows, from the terminal's own selection."""

        self._check_display()
        geometry = self.window.get_geometry()
        top = self.row_y(max(0, min(first, last)))
        bottom = self.row_y(min(self.rows - 1, max(first, last)))
        return self.select((2, top), (geometry.width - 3, bottom))

    def colour(self, rows: Sequence[int]) -> tuple[int, int, int] | None:
        """The colour the terminal draws the text of these rows in.

        The window is read back as the pixels the terminal itself painted, so
        the judgement is made on what the terminal shows rather than on any
        setting held by the program running inside it. The background is the
        colour most of the window holds; for the given rows, the text colour is
        the most common colour that is not the background.
        """

        if not rows:
            return None
        self._check_display()
        geometry = self.window.get_geometry()
        data, stride, step, order = self._x.image(self.window)
        byteorder = "little" if order == 0 else "big"

        def pixel(offset: int) -> tuple[int, int, int]:
            value = int.from_bytes(data[offset : offset + step], byteorder)
            return (value & 0xFF, (value >> 8) & 0xFF, (value >> 16) & 0xFF)

        whole: Counter[tuple[int, int, int]] = Counter()
        for y in range(geometry.height):
            start = y * stride
            for x in range(geometry.width):
                whole[pixel(start + x * step)] += 1
        if not whole:
            return None
        background = whole.most_common(1)[0][0]

        cell = geometry.height / float(max(1, self.rows))
        found: Counter[tuple[int, int, int]] = Counter()
        for row in rows:
            top = int(row * cell + cell * 0.2)
            bottom = int((row + 1) * cell - cell * 0.2)
            for y in range(max(0, top), min(geometry.height, bottom)):
                start = y * stride
                for x in range(geometry.width):
                    colour = pixel(start + x * step)
                    if colour != background:
                        found[colour] += 1
        return found.most_common(1)[0][0] if found else None

    def copy(self) -> str:
        """Copy the selection with the terminal's own key, then read it back."""

        self._check_display()
        self.press("c", ctrl=True, shift=True)
        time.sleep(0.4)
        return self.selection("CLIPBOARD")

    def paste(self, text: str) -> None:
        """Paste ``text`` with the terminal's own paste path.

        The text is put on the display's clipboard and the terminal's paste key
        is pressed; the terminal itself asks the clipboard for the text and
        writes it into the session, so the session receives a genuine paste and
        no keystroke of the block is synthesised.
        """

        if not self._x.hold_selection("CLIPBOARD", text):
            raise GateError(
                "the run could not put the pasted text on the clipboard, so no "
                "real paste could be delivered"
            )
        try:
            self.press("v", ctrl=True, shift=True)
            delivered = self._x.serve_selection(text)
        finally:
            self._x.release_selection("CLIPBOARD")
        time.sleep(0.4)
        if not delivered:
            raise GateError(
                "the terminal never asked the clipboard for the text, so the "
                "paste was not delivered to the session"
            )

    def wait_for(
        self,
        match: Callable[[str], bool],
        timeout: float = 60.0,
        interval: float = 0.1,
    ) -> str:
        deadline = time.monotonic() + max(0.0, timeout)
        screen = ""
        while True:
            screen = self.screen()
            if match(screen):
                return screen
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                return screen
            time.sleep(min(interval, remaining))


# The characters a message uses, by the name of their key on a keyboard.
_KEY_NAMES = {
    " ": "space",
    "!": "exclam",
    '"': "quotedbl",
    "#": "numbersign",
    "$": "dollar",
    "%": "percent",
    "&": "ampersand",
    "'": "apostrophe",
    "(": "parenleft",
    ")": "parenright",
    "*": "asterisk",
    "+": "plus",
    ",": "comma",
    "-": "minus",
    ".": "period",
    "/": "slash",
    ":": "colon",
    ";": "semicolon",
    "<": "less",
    "=": "equal",
    ">": "greater",
    "?": "question",
    "@": "at",
    "[": "bracketleft",
    "\\": "backslash",
    "]": "bracketright",
    "^": "asciicircum",
    "_": "underscore",
    "`": "grave",
    "{": "braceleft",
    "|": "bar",
    "}": "braceright",
    "~": "asciitilde",
    "\n": "Return",
}


# The X11 client library the driver speaks to. The driver loads the machine's
# own library instead of a Python binding of it, so the run needs nothing
# installed beside the display server and the terminal emulator it drives.
_X11_LIBRARIES = ("X11", "Xtst")
_X11_LIBRARY_DIRS = (
    "/opt/X11/lib",
    "/usr/lib/x86_64-linux-gnu",
    "/usr/lib64",
    "/usr/lib",
)
_X11_LIBRARY_NAMES = ("lib{}.dylib", "lib{}.so.6", "lib{}.so")

# The X11 constants and event shapes the driver reads the display with.
_SELECTION_REQUEST = 30
_SELECTION_NOTIFY = 31
_REVERT_TO_PARENT = 2
_CURRENT_TIME = 0
_ZPIXMAP = 2
_ANY_PROPERTY_TYPE = 0
_PROP_MODE_REPLACE = 0
_EVENT_SIZE = 32  # the event union, in longs, is smaller than this


@dataclass(frozen=True)
class _Geometry:
    """A window's place and size on the display."""

    x: int
    y: int
    width: int
    height: int
    depth: int


class _Window:
    """One X11 window, read through the client library that owns it."""

    def __init__(self, x11: "_X11", value: int) -> None:
        self._x11 = x11
        self.id = value

    def get_geometry(self) -> _Geometry:
        return self._x11.geometry(self.id)


class _Image(ctypes.Structure):
    """The fields of an X11 image the driver reads a window back with."""

    _fields_ = [
        ("width", ctypes.c_int),
        ("height", ctypes.c_int),
        ("xoffset", ctypes.c_int),
        ("format", ctypes.c_int),
        ("data", ctypes.c_void_p),
        ("byte_order", ctypes.c_int),
        ("bitmap_unit", ctypes.c_int),
        ("bitmap_bit_order", ctypes.c_int),
        ("bitmap_pad", ctypes.c_int),
        ("depth", ctypes.c_int),
        ("bytes_per_line", ctypes.c_int),
        ("bits_per_pixel", ctypes.c_int),
        ("red_mask", ctypes.c_ulong),
        ("green_mask", ctypes.c_ulong),
        ("blue_mask", ctypes.c_ulong),
        ("obdata", ctypes.c_void_p),
        ("create_image", ctypes.c_void_p),
        ("destroy_image", ctypes.c_void_p),
        ("get_pixel", ctypes.c_void_p),
        ("put_pixel", ctypes.c_void_p),
        ("sub_image", ctypes.c_void_p),
        ("add_pixel", ctypes.c_void_p),
    ]


class _SelectionEvent(ctypes.Structure):
    """The fields an answer for the terminal's selection is delivered with."""

    _fields_ = [
        ("type", ctypes.c_int),
        ("serial", ctypes.c_ulong),
        ("send_event", ctypes.c_int),
        ("display", ctypes.c_void_p),
        ("requestor", ctypes.c_ulong),
        ("selection", ctypes.c_ulong),
        ("target", ctypes.c_ulong),
        ("property", ctypes.c_ulong),
        ("time", ctypes.c_ulong),
    ]


class _SelectionRequestEvent(ctypes.Structure):
    """The fields the terminal asks the clipboard's owner for its text with."""

    _fields_ = [
        ("type", ctypes.c_int),
        ("serial", ctypes.c_ulong),
        ("send_event", ctypes.c_int),
        ("display", ctypes.c_void_p),
        ("owner", ctypes.c_ulong),
        ("requestor", ctypes.c_ulong),
        ("selection", ctypes.c_ulong),
        ("target", ctypes.c_ulong),
        ("property", ctypes.c_ulong),
        ("time", ctypes.c_ulong),
    ]


_X_ERROR_HANDLER = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p)
_X_ERROR_HANDLER_REF: Any = None


def _ignore_x_error(_display: Any, _event: Any) -> int:
    """Keep a transient display error from ending the whole run."""

    return 0


def _install_x_error_handler(lib: Any) -> None:
    """Keep a transient display error from ending the whole run.

    The handler is installed only when the loaded library really offers the
    call, so a library object that does not drive a display is left untouched.
    """

    set_handler = getattr(lib, "XSetErrorHandler", None)
    if not callable(set_handler):
        return
    global _X_ERROR_HANDLER_REF
    _X_ERROR_HANDLER_REF = _X_ERROR_HANDLER(_ignore_x_error)
    set_handler(_X_ERROR_HANDLER_REF)


def _declare(lib: Any, xtst: Any) -> None:
    """Tell ctypes the shape of every call the driver makes on the library."""

    handle = ctypes.c_void_p
    window = ctypes.c_ulong
    atom = ctypes.c_ulong
    lib.XSetErrorHandler.restype = ctypes.c_void_p
    lib.XSetErrorHandler.argtypes = [_X_ERROR_HANDLER]
    lib.XOpenDisplay.restype = handle
    lib.XOpenDisplay.argtypes = [ctypes.c_char_p]
    lib.XCloseDisplay.argtypes = [handle]
    lib.XDefaultScreen.restype = ctypes.c_int
    lib.XDefaultScreen.argtypes = [handle]
    lib.XRootWindow.restype = window
    lib.XRootWindow.argtypes = [handle, ctypes.c_int]
    lib.XSync.argtypes = [handle, ctypes.c_int]
    lib.XPending.restype = ctypes.c_int
    lib.XPending.argtypes = [handle]
    lib.XNextEvent.argtypes = [handle, handle]
    lib.XQueryTree.restype = ctypes.c_int
    lib.XQueryTree.argtypes = [
        handle,
        window,
        ctypes.POINTER(window),
        ctypes.POINTER(window),
        ctypes.POINTER(ctypes.POINTER(window)),
        ctypes.POINTER(ctypes.c_uint),
    ]
    lib.XGetGeometry.restype = ctypes.c_int
    lib.XGetGeometry.argtypes = [
        handle,
        window,
        ctypes.POINTER(window),
        ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_uint),
        ctypes.POINTER(ctypes.c_uint),
        ctypes.POINTER(ctypes.c_uint),
        ctypes.POINTER(ctypes.c_uint),
    ]
    lib.XSetInputFocus.argtypes = [
        handle,
        window,
        ctypes.c_int,
        ctypes.c_ulong,
    ]
    lib.XGetInputFocus.argtypes = [
        handle,
        ctypes.POINTER(window),
        ctypes.POINTER(ctypes.c_int),
    ]
    lib.XGetInputFocus.restype = None
    lib.XKeysymToKeycode.restype = ctypes.c_ubyte
    lib.XKeysymToKeycode.argtypes = [handle, ctypes.c_ulong]
    lib.XStringToKeysym.restype = ctypes.c_ulong
    lib.XStringToKeysym.argtypes = [ctypes.c_char_p]
    lib.XkbKeycodeToKeysym.restype = ctypes.c_ulong
    lib.XkbKeycodeToKeysym.argtypes = [
        handle,
        ctypes.c_ubyte,
        ctypes.c_int,
        ctypes.c_int,
    ]
    lib.XInternAtom.restype = atom
    lib.XInternAtom.argtypes = [handle, ctypes.c_char_p, ctypes.c_int]
    lib.XGetSelectionOwner.restype = window
    lib.XGetSelectionOwner.argtypes = [handle, atom]
    lib.XSetSelectionOwner.argtypes = [handle, atom, window, ctypes.c_ulong]
    lib.XConvertSelection.argtypes = [handle, atom, atom, atom, window, ctypes.c_ulong]
    lib.XCreateSimpleWindow.restype = window
    lib.XCreateSimpleWindow.argtypes = [
        handle,
        window,
        ctypes.c_int,
        ctypes.c_int,
        ctypes.c_uint,
        ctypes.c_uint,
        ctypes.c_uint,
        ctypes.c_ulong,
        ctypes.c_ulong,
    ]
    lib.XDestroyWindow.argtypes = [handle, window]
    lib.XResizeWindow.argtypes = [handle, window, ctypes.c_uint, ctypes.c_uint]
    lib.XChangeProperty.argtypes = [
        handle,
        window,
        atom,
        atom,
        ctypes.c_int,
        ctypes.c_int,
        ctypes.c_void_p,
        ctypes.c_int,
    ]
    lib.XSendEvent.restype = ctypes.c_int
    lib.XSendEvent.argtypes = [
        handle,
        window,
        ctypes.c_int,
        ctypes.c_long,
        ctypes.c_void_p,
    ]
    lib.XGetWindowProperty.restype = ctypes.c_int
    lib.XGetWindowProperty.argtypes = [
        handle,
        window,
        atom,
        ctypes.c_long,
        ctypes.c_long,
        ctypes.c_int,
        atom,
        ctypes.POINTER(atom),
        ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_ulong),
        ctypes.POINTER(ctypes.c_ulong),
        ctypes.POINTER(ctypes.POINTER(ctypes.c_ubyte)),
    ]
    lib.XFree.argtypes = [handle]
    lib.XGetImage.restype = ctypes.POINTER(_Image)
    lib.XGetImage.argtypes = [
        handle,
        window,
        ctypes.c_int,
        ctypes.c_int,
        ctypes.c_uint,
        ctypes.c_uint,
        ctypes.c_ulong,
        ctypes.c_int,
    ]
    for name in ("XTestFakeKeyEvent", "XTestFakeButtonEvent"):
        function = getattr(xtst, name)
        function.restype = ctypes.c_int
        function.argtypes = [
            handle,
            ctypes.c_uint,
            ctypes.c_int,
            ctypes.c_ulong,
        ]
    xtst.XTestFakeMotionEvent.restype = ctypes.c_int
    xtst.XTestFakeMotionEvent.argtypes = [
        handle,
        ctypes.c_int,
        ctypes.c_int,
        ctypes.c_int,
        ctypes.c_ulong,
    ]


def x_libraries(
    loader: Callable[[str], Any] | None = None,
) -> tuple[Any, Any]:
    """Load the X11 client library and its input extension.

    The terminal is driven through the machine's own graphics client library,
    so a machine that does not have it cannot be driven at all. That is a
    failure of the run, named with the library it lacks, never a step that is
    quietly passed over.

    Both libraries are taken from one installation: a process that carried two
    copies of the client library would drive the display through neither of
    them reliably.
    """

    load = loader or ctypes.CDLL
    for directory in _x_library_directories():
        paths = [_library_file(directory, label) for label in _X11_LIBRARIES]
        if not all(paths):
            continue
        loaded: list[Any] = []
        for path in paths:
            try:
                loaded.append(load(path))
            except OSError:
                break
        if len(loaded) == len(paths):
            lib, xtst = loaded
            _declare(lib, xtst)
            _install_x_error_handler(lib)
            return lib, xtst
    raise GateError(
        "the X11 client library (X11 and Xtst) is not installed, so no real "
        "terminal can be driven"
    )


def _x_library_directories() -> list[str]:
    """The places one installation of the client library may keep its files."""

    directories: list[str] = []
    shared = ctypes.util.find_library("X11")
    if shared:
        directories.append(os.path.dirname(shared))
    directories.extend(_X11_LIBRARY_DIRS)
    found: list[str] = []
    for directory in directories:
        if directory and directory not in found:
            found.append(directory)
    return found


def _library_file(directory: str, label: str) -> str:
    """The file of one library of an installation, or an empty string."""

    for pattern in _X11_LIBRARY_NAMES:
        candidate = os.path.join(directory, pattern.format(label))
        if os.path.isfile(candidate):
            return candidate
    return ""


class _X11:
    """The X11 operations the scenario uses, on real windows and events."""

    def __init__(self, name: str) -> None:
        self.lib, self.xtst = x_libraries()
        self.name = name
        self.probe = "FORGEL_PROBE"
        if not _x11_answers(name, timeout=5.0):
            raise GateError(
                f"the display {name} cannot be opened: it did not answer "
                "within its starting time"
            )
        self.display = self.lib.XOpenDisplay(name.encode())
        if not self.display:
            raise GateError(f"the display {name} cannot be opened")
        self.screen_number = self.lib.XDefaultScreen(self.display)
        self.root = self.lib.XRootWindow(self.display, self.screen_number)
        self.selection_window: int | None = None
        self.requestor: int | None = None

    def close(self) -> None:
        if not self.display:
            return
        if self.requestor is not None:
            try:
                self.lib.XDestroyWindow(self.display, self.requestor)
                self.sync()
            except Exception:  # noqa: BLE001 - the display may already be gone
                pass
            self.requestor = None
        if self.selection_window is not None:
            try:
                self.lib.XDestroyWindow(self.display, self.selection_window)
                self.sync()
            except Exception:  # noqa: BLE001 - the display may already be gone
                pass
            self.selection_window = None
        try:
            self.lib.XCloseDisplay(self.display)
        except Exception:  # noqa: BLE001 - closing twice is harmless
            pass
        self.display = None

    def window(self, value: int) -> _Window:
        """One window of the display, driven and read through the library."""

        return _Window(self, value)

    def children(self, window: Any) -> list[int]:
        root_return = ctypes.c_ulong()
        parent_return = ctypes.c_ulong()
        children = ctypes.POINTER(ctypes.c_ulong)()
        count = ctypes.c_uint()
        status = self.lib.XQueryTree(
            self.display,
            self._ident(window),
            ctypes.byref(root_return),
            ctypes.byref(parent_return),
            ctypes.byref(children),
            ctypes.byref(count),
        )
        if not status:
            return []
        try:
            return [children[index] for index in range(count.value)]
        finally:
            self.lib.XFree(ctypes.cast(children, ctypes.c_void_p))

    def geometry(self, window: Any) -> _Geometry:
        root_return = ctypes.c_ulong()
        x = ctypes.c_int()
        y = ctypes.c_int()
        width = ctypes.c_uint()
        height = ctypes.c_uint()
        border = ctypes.c_uint()
        depth = ctypes.c_uint()
        status = self.lib.XGetGeometry(
            self.display,
            self._ident(window),
            ctypes.byref(root_return),
            ctypes.byref(x),
            ctypes.byref(y),
            ctypes.byref(width),
            ctypes.byref(height),
            ctypes.byref(border),
            ctypes.byref(depth),
        )
        if not status:
            raise GateError("the terminal window is no longer on the display")
        return _Geometry(x.value, y.value, width.value, height.value, depth.value)

    def focus(self, window: Any) -> None:
        wanted = self._ident(window)
        for _attempt in range(60):
            self.lib.XSetInputFocus(
                self.display,
                wanted,
                _REVERT_TO_PARENT,
                _CURRENT_TIME,
            )
            self.sync()
            focused = ctypes.c_ulong()
            revert = ctypes.c_int()
            self.lib.XGetInputFocus(
                self.display, ctypes.byref(focused), ctypes.byref(revert)
            )
            if int(focused.value) == int(wanted):
                return
            time.sleep(0.05)

    def character(self, character: str) -> None:
        """One character, as the key combination a keyboard needs for it."""

        name = _KEY_NAMES.get(character, character)
        keysym = int(self.lib.XStringToKeysym(name.encode()))
        if not keysym:
            raise GateError(f"the terminal cannot type {character!r}")
        keycode = int(self.lib.XKeysymToKeycode(self.display, keysym))
        if not keycode:
            raise GateError(f"the terminal has no key for {character!r}")
        shift = (
            int(self.lib.XkbKeycodeToKeysym(self.display, keycode, 0, 0))
            != keysym
        )
        self.press_keys(keycode, shift=shift)

    def press(self, name: str, ctrl: bool = False, shift: bool = False) -> None:
        keysym = int(self.lib.XStringToKeysym(name.encode()))
        keycode = int(self.lib.XKeysymToKeycode(self.display, keysym))
        self.press_keys(keycode, ctrl=ctrl, shift=shift)

    def press_keys(
        self, keycode: int, ctrl: bool = False, shift: bool = False
    ) -> None:
        modifiers = []
        if ctrl:
            modifiers.append(self._modifier("Control_L"))
        if shift:
            modifiers.append(self._modifier("Shift_L"))
        for modifier in modifiers:
            self.xtst.XTestFakeKeyEvent(self.display, modifier, 1, 0)
        self.xtst.XTestFakeKeyEvent(self.display, keycode, 1, 0)
        self.xtst.XTestFakeKeyEvent(self.display, keycode, 0, 0)
        for modifier in reversed(modifiers):
            self.xtst.XTestFakeKeyEvent(self.display, modifier, 0, 0)
        self.sync()

    def wheel(self, button: int) -> None:
        self.xtst.XTestFakeButtonEvent(self.display, button, 1, 0)
        self.xtst.XTestFakeButtonEvent(self.display, button, 0, 0)
        self.sync()

    def resize(self, window: Any, width: int, height: int) -> None:
        self.lib.XResizeWindow(
            self.display, self._ident(window), width, height
        )
        self.sync()

    def drag(
        self,
        window: Any,
        start: tuple[int, int],
        end: tuple[int, int],
        steps: int = 4,
    ) -> None:
        """One pointer drag: press where it starts, move, release where it ends.

        The pointer rests where it starts before the button goes down and comes
        to rest between two movements, so the terminal anchors the selection at
        the cell that was pressed instead of extending it from wherever the
        pointer happened to leave.
        """

        first = self._absolute(window, start)
        last = self._absolute(window, end)
        # The terminal reads the cell it presses in from the pointer's own
        # motion, so the pointer moves into the pressed cell before the button
        # goes down instead of being placed there.
        self._motion(first)
        self._motion((first[0] + 2, first[1]))
        time.sleep(DRAG_SETTLE)
        self._button(True)
        time.sleep(DRAG_SETTLE)
        for index in range(1, steps + 1):
            self._motion(
                (
                    first[0] + (last[0] - first[0]) * index // steps,
                    first[1] + (last[1] - first[1]) * index // steps,
                )
            )
            time.sleep(DRAG_STEP)
        self._motion(last)
        time.sleep(DRAG_SETTLE)
        self._button(False)
        time.sleep(0.03)

    def point(self, window: Any, where: tuple[int, int]) -> None:
        """Move the pointer onto the window without pressing a button."""

        self._motion(self._absolute(window, where))

    def owns(self, name: str) -> bool:
        return bool(
            self.lib.XGetSelectionOwner(self.display, self._atom(name))
        )

    def hold_selection(self, name: str, text: str) -> bool:
        """Make this connection the owner of a selection holding ``text``.

        The terminal asks the owner for the text when the owner pastes, so the
        text reaches the session through the terminal's own paste path and not
        through a keystroke the run synthesises.
        """

        if self.selection_window is None:
            self.selection_window = self.lib.XCreateSimpleWindow(
                self.display, self.root, 0, 0, 1, 1, 0, 0, 0
            )
        atom = self._atom(name)
        self.lib.XSetSelectionOwner(
            self.display, atom, self.selection_window, _CURRENT_TIME
        )
        self.sync()
        return (
            int(self.lib.XGetSelectionOwner(self.display, atom))
            == self.selection_window
        )

    def release_selection(self, name: str) -> None:
        if self.selection_window is None:
            return
        self.lib.XSetSelectionOwner(
            self.display, self._atom(name), 0, _CURRENT_TIME
        )
        self.sync()

    def serve_selection(self, text: str, timeout: float = 10.0) -> int:
        """Answer the terminal's requests for the held selection's text.

        The terminal first asks which targets the owner offers and then asks
        for the text itself; every request is answered on this connection while
        the terminal waits for it. The number of answers that carried the text
        is returned, so a paste the terminal never asked for is visible.
        """

        deadline = time.monotonic() + timeout
        delivered = 0
        quiet = 0.0
        while time.monotonic() < deadline:
            if not self.lib.XPending(self.display):
                if delivered and quiet > 0.4:
                    break
                time.sleep(0.02)
                quiet += 0.02
                continue
            quiet = 0.0
            event = (ctypes.c_long * _EVENT_SIZE)()
            self.lib.XNextEvent(self.display, ctypes.byref(event))
            request = ctypes.cast(
                ctypes.byref(event), ctypes.POINTER(_SelectionRequestEvent)
            ).contents
            if request.type != _SELECTION_REQUEST:
                continue
            if self._answer_selection(request, text):
                delivered += 1
        return delivered

    def _answer_selection(
        self, request: _SelectionRequestEvent, text: str
    ) -> bool:
        """Answer one selection request; whether it carried the text itself."""

        target = int(request.target)
        prop = int(request.property) or target
        utf8 = self._atom("UTF8_STRING")
        targets = self._atom("TARGETS")
        if target == targets:
            values = (ctypes.c_ulong * 3)(
                utf8, self._atom("STRING"), self._atom("TEXT")
            )
            self.lib.XChangeProperty(
                self.display,
                request.requestor,
                prop,
                self._atom("ATOM"),
                32,
                _PROP_MODE_REPLACE,
                ctypes.cast(values, ctypes.c_void_p),
                3,
            )
            self._notify_selection(request, prop)
            return False
        kind = self._atom("STRING") if target == self._atom("STRING") else utf8
        encoding = "latin-1" if kind == self._atom("STRING") else "utf-8"
        raw = text.encode(encoding, "replace")
        buffer = ctypes.create_string_buffer(raw, max(1, len(raw)))
        self.lib.XChangeProperty(
            self.display,
            request.requestor,
            prop,
            kind,
            8,
            _PROP_MODE_REPLACE,
            ctypes.cast(buffer, ctypes.c_void_p),
            len(raw),
        )
        self._notify_selection(request, prop)
        return True

    def _notify_selection(
        self, request: _SelectionRequestEvent, prop: int
    ) -> None:
        answer = _SelectionEvent(
            _SELECTION_NOTIFY,
            int(request.serial),
            1,
            self.display,
            int(request.requestor),
            int(request.selection),
            int(request.target),
            int(prop),
            int(request.time),
        )
        self.lib.XSendEvent(
            self.display,
            request.requestor,
            0,
            0,
            ctypes.byref(answer),
        )
        self.sync()

    def image(self, window: Any) -> tuple[bytes, int, int, int]:
        """The window's pixels: the rows, the row stride, the pixel and order."""

        geometry = self.geometry(window)
        pixmap = self.lib.XGetImage(
            self.display,
            self._ident(window),
            0,
            0,
            geometry.width,
            geometry.height,
            0xFFFFFFFF,
            _ZPIXMAP,
        )
        if not pixmap:
            raise GateError("the terminal window could not be read back")
        picture = pixmap.contents
        try:
            stride = picture.bytes_per_line
            data = ctypes.string_at(picture.data, stride * picture.height)
            return (
                data,
                stride,
                max(1, picture.bits_per_pixel // 8),
                picture.byte_order,
            )
        finally:
            destroy = ctypes.CFUNCTYPE(
                ctypes.c_int, ctypes.POINTER(_Image)
            )(picture.destroy_image)
            destroy(pixmap)

    def select_row(self, window: Any, y: int, width: int) -> str:
        """Select one rendered row through the terminal's own selection.

        The terminal starts the selection at the pointer on the row's first
        cell and extends it to the row's last cell through its own selection
        actions, so only the row the terminal draws is read back.
        """

        return self.select_rows(window, y, y, width)

    def select_rows(
        self, window: Any, first_y: int, last_y: int, width: int
    ) -> str:
        """Select a band of rendered rows through the terminal's own selection."""

        self._motion(self._absolute(window, (2, first_y)))
        self.press("F5", ctrl=True, shift=True)
        self._motion(self._absolute(window, (width - 3, last_y)))
        self.press("F6", ctrl=True, shift=True)
        return self._fast_selection("PRIMARY")

    def _fast_selection(self, name: str) -> str:
        atom = self._atom(name)
        target = self._atom("UTF8_STRING")
        property_atom = self._atom(self.probe)
        requestor = self._requestor()
        self.lib.XConvertSelection(
            self.display,
            atom,
            target,
            property_atom,
            requestor,
            _CURRENT_TIME,
        )
        self.sync()
        deadline = time.monotonic() + 2.0
        while time.monotonic() < deadline:
            if self.lib.XPending(self.display):
                event = (ctypes.c_long * _EVENT_SIZE)()
                self.lib.XNextEvent(self.display, ctypes.byref(event))
                answer = ctypes.cast(
                    ctypes.byref(event), ctypes.POINTER(_SelectionEvent)
                ).contents
                if answer.type != _SELECTION_NOTIFY:
                    continue
                if not answer.property:
                    return ""
                return self._property(requestor, property_atom)
            time.sleep(0.0005)
        return ""

    def _requestor(self) -> int:
        if self.requestor is None:
            self.requestor = self.lib.XCreateSimpleWindow(
                self.display, self.root, 0, 0, 1, 1, 0, 0, 0
            )
        return self.requestor

    def selection(self, name: str) -> str:
        atom = self._atom(name)
        target = self._atom("UTF8_STRING")
        property_atom = self._atom(self.probe)
        requestor = self.lib.XCreateSimpleWindow(
            self.display, self.root, 0, 0, 1, 1, 0, 0, 0
        )
        try:
            self.lib.XConvertSelection(
                self.display,
                atom,
                target,
                property_atom,
                requestor,
                _CURRENT_TIME,
            )
            self.sync()
            deadline = time.monotonic() + 5.0
            while time.monotonic() < deadline:
                # The owner's answer is awaited on this connection only, so a
                # request that is never answered ends the read instead of
                # blocking the run on a terminal that will not speak again.
                if not self.lib.XPending(self.display):
                    time.sleep(0.02)
                    continue
                event = (ctypes.c_long * _EVENT_SIZE)()
                self.lib.XNextEvent(self.display, ctypes.byref(event))
                answer = ctypes.cast(
                    ctypes.byref(event), ctypes.POINTER(_SelectionEvent)
                ).contents
                if answer.type != _SELECTION_NOTIFY:
                    continue
                if not answer.property:
                    return ""
                return self._property(requestor, property_atom)
            return ""
        finally:
            self.lib.XDestroyWindow(self.display, requestor)
            self.sync()

    def sync(self) -> None:
        """Wait until the display has carried out everything asked of it."""

        self.lib.XSync(self.display, 0)

    def _modifier(self, name: str) -> int:
        keysym = int(self.lib.XStringToKeysym(name.encode()))
        return int(self.lib.XKeysymToKeycode(self.display, keysym))

    def _atom(self, name: str) -> int:
        return int(self.lib.XInternAtom(self.display, name.encode(), 0))

    @staticmethod
    def _ident(window: Any) -> int:
        return window.id if isinstance(window, _Window) else int(window)

    def _property(self, window: int, atom: int) -> str:
        """The text the window holds under one property, removed as it is read."""

        actual_type = ctypes.c_ulong()
        actual_format = ctypes.c_int()
        count = ctypes.c_ulong()
        after = ctypes.c_ulong()
        data = ctypes.POINTER(ctypes.c_ubyte)()
        status = self.lib.XGetWindowProperty(
            self.display,
            window,
            atom,
            0,
            1 << 20,
            1,
            _ANY_PROPERTY_TYPE,
            ctypes.byref(actual_type),
            ctypes.byref(actual_format),
            ctypes.byref(count),
            ctypes.byref(after),
            ctypes.byref(data),
        )
        if status != 0 or not data:
            return ""
        try:
            if actual_format.value != 8:
                return ""
            raw = ctypes.string_at(data, count.value)
        finally:
            self.lib.XFree(ctypes.cast(data, ctypes.c_void_p))
        return raw.decode("utf-8", "replace")

    def _absolute(self, window: Any, point: tuple[int, int]) -> tuple[int, int]:
        """One point of the window, in the coordinates the pointer moves in."""

        geometry = self.geometry(window)
        return geometry.x + point[0], geometry.y + point[1]

    def _motion(self, point: tuple[int, int]) -> None:
        """Move the pointer to one point of the display."""

        self.xtst.XTestFakeMotionEvent(
            self.display, self.screen_number, point[0], point[1], 0
        )
        self.sync()

    def _button(self, press: bool) -> None:
        self.xtst.XTestFakeButtonEvent(self.display, 1, 1 if press else 0, 0)
        self.sync()
