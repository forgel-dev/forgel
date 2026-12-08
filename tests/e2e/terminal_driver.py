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

import json
import os
import select
import shutil
import subprocess
import threading
import time
from collections import Counter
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
COMMAND = "resume"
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
}

# How long a typed character may take to reach the terminal. The reported
# defect was a visible delay of about half a second, so the bound is well below.
TYPING_BOUND = 0.30
# How long the pointer rests before it presses and after it moves: the terminal
# anchors a selection where the button went down, and reads its own pointer
# position between two events.
DRAG_SETTLE = 0.02
DRAG_STEP = 0.003
# How long the model service takes for the answer that gets interrupted.
SLOW_SECONDS = 25


class GateError(RuntimeError):
    """The client could not be driven on a real terminal."""


def tail(text: str, limit: int = 400) -> str:
    return " ".join(str(text).split())[-limit:]


def lines(screen: str) -> list[str]:
    return [line.rstrip() for line in screen.splitlines()]


def state_count(screen: str) -> int:
    return screen.count(STATE_MARK)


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
        self.delays: dict[str, float] = {}
        self.prompts: list[str] = []
        self.requests = 0
        self._taken: dict[str, int] = {}
        self._answered: set[str] = set()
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
            self._write(name, json.dumps({"kind": "answer", "reply": ""}))
            return
        sequence = self.sequences.get(carried)
        if sequence:
            index = self._taken.get(carried, 0)
            self._taken[carried] = index + 1
            reply = sequence[min(index, len(sequence) - 1)]
        else:
            reply = self.answers[carried]
        delay = self.delays.get(carried, 0.0)
        if delay:
            self._stop.wait(delay)
        self._write(name, json.dumps(reply))

    def _write(self, name: str, text: str) -> None:
        path = self.directory / f"{name}.response.txt"
        temporary = self.directory / f"{name}.tmp"
        temporary.write_text(text, encoding="utf-8")
        os.replace(temporary, path)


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
        try:
            from Xlib import display as xdisplay  # noqa: F401
            from Xlib.ext import xtest  # noqa: F401
        except ImportError as exc:
            raise GateError(
                "the X11 client library is not installed, so no real terminal "
                f"can be driven: {exc}"
            ) from exc
        for program in ("Xvfb", "xterm"):
            if shutil.which(program) is None:
                raise GateError(
                    f"{program} is not installed, so no real terminal can be "
                    "driven"
                )
        self.display_name = display
        self.columns = columns
        self.rows = rows
        self.xvfb = subprocess.Popen(
            ["Xvfb", display, "-screen", "0", "1280x960x24"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        if not self._wait_for_display():
            raise GateError(
                f"the display {display} did not start: {self._errors(self.xvfb)}"
            )
        self.env = dict(env, DISPLAY=display, TERM="xterm")
        self.terminal = subprocess.Popen(
            [
                "xterm",
                "-display",
                display,
                "-geometry",
                f"{columns}x{rows}",
                "-xrm",
                "XTerm*VT100.Translations: #override \\n"
                " Shift Ctrl <Key>c: copy-selection(CLIPBOARD) \\n"
                " Shift Ctrl <Key>v: insert-selection(CLIPBOARD)",
                "-e",
                *command,
            ],
            cwd=str(cwd),
            env=self.env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        self.last = ""
        self._x = _X11(display)
        self.window = self._terminal_window()
        self.focus()

    # -- lifecycle ------------------------------------------------------
    def _wait_for_display(self, timeout: float = 20.0) -> bool:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if self.xvfb.poll() is not None:
                return False
            if _X11.connectable(self.display_name):
                return True
            time.sleep(0.1)
        return False

    @staticmethod
    def _errors(process: subprocess.Popen) -> str:
        if process.poll() is None:
            return "it is still running"
        stream = process.stderr
        return tail(stream.read() if stream is not None else "")

    def _terminal_window(self, timeout: float = 30.0) -> Any:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            windows = [
                child
                for child in self._x.display.screen().root.query_tree().children
                if child.get_geometry().depth > 0
            ]
            if windows:
                return max(
                    windows,
                    key=lambda item: (
                        item.get_geometry().width * item.get_geometry().height
                    ),
                )
            if self.terminal.poll() is not None:
                break
            time.sleep(0.2)
        raise GateError(
            "the terminal emulator did not open a window: "
            + self._errors(self.terminal)
        )

    def close(self) -> None:
        for process in (self.terminal, self.xvfb):
            if process.poll() is None:
                process.terminate()
        for process in (self.terminal, self.xvfb):
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=5)
        self._x.close()

    # -- real terminal events -------------------------------------------
    def focus(self) -> None:
        self._x.focus(self.window)

    def press(self, name: str, ctrl: bool = False, shift: bool = False) -> None:
        self._x.press(name, ctrl=ctrl, shift=shift)

    def type(self, text: str, delay: float = 0.02) -> None:
        for character in text:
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
            self._x.wheel(button)
            time.sleep(0.02)
        time.sleep(0.15)

    def resize(self, columns: int, rows: int) -> None:
        """Resize the window; the terminal reflows and signals the session."""

        self.columns = columns
        self.rows = rows
        self._x.resize(self.window, columns * 7 + 8, rows * 15 + 15)
        time.sleep(0.8)

    # -- what the terminal shows -----------------------------------------
    def owns(self, name: str = "PRIMARY") -> bool:
        return self._x.owns(name)

    def selection(self, name: str = "PRIMARY") -> str:
        return self._x.selection(name)

    def select(self, start: tuple[int, int], end: tuple[int, int]) -> str:
        self._x.drag(self.window, start, end)
        return self._x.selection("PRIMARY")

    def point(self, where: tuple[int, int]) -> None:
        """Move the pointer over the window without pressing a button."""

        self._x.point(self.window, where)
        time.sleep(0.2)

    def row_y(self, row: int) -> int:
        """The vertical middle of one rendered row of the window."""

        geometry = self.window.get_geometry()
        cell = max(1.0, geometry.height / float(max(1, self.rows)))
        return max(2, min(geometry.height - 3, int((row + 0.5) * cell)))

    def screen(self) -> str:
        """The whole visible screen, from the terminal's own selection."""

        geometry = self.window.get_geometry()
        self.last = self.select((2, 2), (geometry.width - 3, geometry.height - 3))
        return self.last

    def band(self, first: int, last: int) -> str:
        """A band of rendered rows, from the terminal's own selection."""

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
        from Xlib import X

        geometry = self.window.get_geometry()
        image = self.window.get_image(
            0, 0, geometry.width, geometry.height, X.ZPixmap, 0xFFFFFFFF
        )
        data = image.data
        stride = max(1, len(data) // max(1, geometry.height))
        step = max(1, stride // max(1, geometry.width))

        def pixel(offset: int) -> tuple[int, int, int]:
            value = int.from_bytes(data[offset : offset + step], "little")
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

        self.press("c", ctrl=True, shift=True)
        time.sleep(0.4)
        return self.selection("CLIPBOARD")

    def wait_for(
        self,
        match: Callable[[str], bool],
        timeout: float = 60.0,
        interval: float = 0.1,
    ) -> str:
        deadline = time.monotonic() + timeout
        screen = ""
        while time.monotonic() < deadline:
            screen = self.screen()
            if match(screen):
                return screen
            time.sleep(interval)
        return screen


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


class _X11:
    """The X11 operations the scenario uses, on real windows and events."""

    def __init__(self, name: str) -> None:
        from Xlib import display as xdisplay

        self.name = name
        self.display = xdisplay.Display(name)
        self.probe = "FORGEL_PROBE"

    @staticmethod
    def connectable(name: str) -> bool:
        from Xlib import display as xdisplay

        try:
            connection = xdisplay.Display(name)
        except Exception:  # noqa: BLE001 - a display that is not up yet
            return False
        connection.close()
        return True

    def close(self) -> None:
        try:
            self.display.close()
        except Exception:  # noqa: BLE001 - closing twice is harmless
            pass

    def focus(self, window: Any) -> None:
        from Xlib import X

        window.set_input_focus(X.RevertToParent, X.CurrentTime)
        self.display.sync()

    def character(self, character: str) -> None:
        """One character, as the key combination a keyboard needs for it."""

        from Xlib import XK

        name = _KEY_NAMES.get(character, character)
        keysym = XK.string_to_keysym(name)
        if not keysym:
            raise GateError(f"the terminal cannot type {character!r}")
        keycode = self.display.keysym_to_keycode(keysym)
        if not keycode:
            raise GateError(f"the terminal has no key for {character!r}")
        shift = self.display.keycode_to_keysym(keycode, 0) != keysym
        self.press_keys(keycode, shift=shift)

    def press(self, name: str, ctrl: bool = False, shift: bool = False) -> None:
        from Xlib import XK

        keycode = self.display.keysym_to_keycode(XK.string_to_keysym(name))
        self.press_keys(keycode, ctrl=ctrl, shift=shift)

    def press_keys(
        self, keycode: int, ctrl: bool = False, shift: bool = False
    ) -> None:
        from Xlib import X, XK
        from Xlib.ext import xtest

        modifiers = []
        if ctrl:
            modifiers.append(
                self.display.keysym_to_keycode(XK.string_to_keysym("Control_L"))
            )
        if shift:
            modifiers.append(
                self.display.keysym_to_keycode(XK.string_to_keysym("Shift_L"))
            )
        for modifier in modifiers:
            xtest.fake_input(self.display, X.KeyPress, modifier)
        xtest.fake_input(self.display, X.KeyPress, keycode)
        xtest.fake_input(self.display, X.KeyRelease, keycode)
        for modifier in reversed(modifiers):
            xtest.fake_input(self.display, X.KeyRelease, modifier)
        self.display.sync()

    def wheel(self, button: int) -> None:
        from Xlib import X
        from Xlib.ext import xtest

        xtest.fake_input(self.display, X.ButtonPress, button)
        xtest.fake_input(self.display, X.ButtonRelease, button)
        self.display.sync()

    def resize(self, window: Any, width: int, height: int) -> None:
        window.configure(width=width, height=height)
        self.display.sync()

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

        from Xlib import X

        first = self._absolute(window, start)
        last = self._absolute(window, end)
        # The terminal reads the cell it presses in from the pointer's own
        # motion, so the pointer moves into the pressed cell before the button
        # goes down instead of being placed there.
        self._motion(first)
        self._motion((first[0] + 2, first[1]))
        time.sleep(DRAG_SETTLE)
        self._button(X.ButtonPress)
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
        self._button(X.ButtonRelease)
        time.sleep(0.03)

    def _absolute(self, window: Any, point: tuple[int, int]) -> tuple[int, int]:
        """One point of the window, in the coordinates the pointer moves in."""

        geometry = window.get_geometry()
        return geometry.x + point[0], geometry.y + point[1]

    def _motion(self, point: tuple[int, int]) -> None:
        """Move the pointer to one point of the display."""

        from Xlib import X
        from Xlib.ext import xtest

        root = self.display.screen().root
        xtest.fake_input(
            self.display, X.MotionNotify, root=root.id, x=point[0], y=point[1]
        )
        self.display.sync()

    def _button(self, kind: int) -> None:
        from Xlib.ext import xtest

        xtest.fake_input(self.display, kind, 1)
        self.display.sync()

    def point(self, window: Any, where: tuple[int, int]) -> None:
        """Move the pointer onto the window without pressing a button."""

        self._motion(self._absolute(window, where))

    def owns(self, name: str) -> bool:
        return bool(self.display.get_selection_owner(self.display.intern_atom(name)))

    def selection(self, name: str) -> str:
        from Xlib import X

        atom = self.display.intern_atom(name)
        target = self.display.intern_atom("UTF8_STRING")
        property_atom = self.display.intern_atom(self.probe)
        probe = self.display.screen().root.create_window(
            0, 0, 1, 1, 0, self.display.screen().root_depth
        )
        try:
            probe.convert_selection(atom, target, property_atom, X.CurrentTime)
            self.display.flush()
            deadline = time.monotonic() + 5.0
            while time.monotonic() < deadline:
                # The owner's answer is waited for on the connection itself, so
                # a request that is never answered ends this read instead of
                # blocking the run on a terminal that will not speak again.
                if not self.display.pending_events():
                    ready, _writable, _broken = select.select(
                        [self.display.fileno()], [], [], 0.05
                    )
                    if not ready:
                        continue
                event = self.display.next_event()
                if event.type != X.SelectionNotify:
                    continue
                if not event.property:
                    return ""
                value = event.requestor.get_full_property(property_atom, 0)
                if value is None:
                    return ""
                raw = value.value
                if isinstance(raw, bytes):
                    return raw.decode("utf-8", "replace")
                return str(raw)
            return ""
        finally:
            probe.destroy()
            self.display.sync()
