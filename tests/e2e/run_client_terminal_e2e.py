#!/usr/bin/env python3
"""The installed Forgel Code client on a real terminal, as an end-to-end gate.

``environment.yaml`` runs this after the client gate. The run happens in an
isolated, disposable environment: a private home, a temporary project, a private
X display with a real terminal emulator (``Xvfb`` + ``xterm``) and a private
client installation built from the sibling ``code`` repository.

Nothing on the terminal is simulated. The client is launched as the installed,
versioned program of the run's own environment; every keystroke, pointer drag
and release, wheel turn, window resize and interrupt is delivered to the session
by the terminal itself, as a real X event or a real terminal signal; and every
judgement is made on what the terminal and its selections actually hold. Only
the answer of the external model service the engine depends on is supplied from
outside the stack, through the engine's documented file bridge.

The scenario drives, as separately reported steps: the compact working-state
area of the selected project on the first screen, the same area following the
work while that session stays open, the area of a second project the session is
started on, a session with no project selected, typing a message, entering a
command, selecting text and copying it, opening the detailed view of the
agent's own activity and returning from it, reading a change as a diff before
it is decided, an answer written as markdown and code, a multi-line message, a
message corrected in place inside one line and inside a message of several
lines, an answer longer than the window, scrolling through earlier output,
idling, resizing the window, interrupting a running answer and continuing the
conversation. Every step states its expected observable outcome and records the
screen and clipboard evidence it was judged on. A step that cannot be exercised
is a failure: nothing is skipped here, and one red step makes the gate red.
"""

from __future__ import annotations

import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Sequence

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
from forgel.session import (  # noqa: E402
    clear_session_project,
    set_session_project,
)
from forgel.tasks import create_task, update_task  # noqa: E402
from gate_report import add, tail  # noqa: E402
from terminal_driver import (  # noqa: E402
    ACTION_TARGET_LABEL,
    ACTIVITY_AGAIN,
    ACTIVITY_AGAIN_ANSWER,
    ACTIVITY_ANSWER,
    ACTIVITY_CONTENT,
    ACTIVITY_MESSAGE,
    ACTIVITY_NAME,
    ACTIVITY_PATH,
    AFTER_INTERRUPT,
    AFTER_INTERRUPT_ANSWER,
    ANSWER,
    CODE_MESSAGE,
    COMMAND,
    COMMAND_ANSWER,
    CONTINUE_ANSWER,
    CONTINUE_MESSAGE,
    DIFF_MESSAGE,
    DIFF_PATH,
    DIFF_REPLY,
    EDIT_ANSWER,
    EDIT_MESSAGE,
    GREETING_AFTER,
    GREETING_BEFORE,
    LONG_MESSAGE,
    MARKED_MESSAGE,
    MESSAGE,
    MULTI_COMPOSED,
    MULTI_EDITED,
    MULTI_EDITED_ANSWER,
    MULTI_LINE,
    MULTI_LINE_ANSWER,
    PROMPT,
    SLOW_MESSAGE,
    SLOW_SECONDS,
    TYPING_BOUND,
    Bridge,
    GateError,
    Terminal,
    WORKING,
    lines as screen_lines,
    state_count,
)

BRIEF = "A tiny fixture used to drive the installed client on a real terminal."
MAIN_ENTRY = {
    "id": "main",
    "role": "application",
    "provider": "local",
    "url": "",
    "depends_on": [],
}
# How long one observable outcome may take. Everything here is driven by a
# scripted model service, so a longer wait means the behaviour is missing.
SEND_TIMEOUT = 90.0
# How long the model service holds its answer to the activity request, so the
# entry it reports stays the live one while the view is read and toggled.
DETAILS_HOLD = 6.0
# The longest answer the scenario scrolls back through, in wheel turns.
SCROLL_LIMIT = 400
# How long the working-state area may take to show work that has moved. The
# section follows the work while the session stays open, so a longer wait means
# it does not.
MOVEMENT_TIMEOUT = 90.0

# The two disposable projects the session is started on, and the work each of
# them holds: the tasks it finished in the order it finished them, the task it
# is working on and the queue behind it. Every task carries its own word, so
# the screen can be read for exactly the tasks the working-state area of the
# selected project is expected to name and for none of the others.
SELECTED_PROJECT = "terminal e2e"
OTHER_PROJECT = "terminal e2e second"
SELECTED_WORK: dict[str, Any] = {
    "finished": ("quill", "vireo", "wren"),
    "running": "tern",
    "queued": ("kite", "lark"),
}
OTHER_WORK: dict[str, Any] = {
    "finished": ("plover",),
    "running": "finch",
    "queued": ("snipe",),
}


def work_tokens(work: dict[str, Any]) -> list[str]:
    """Every word a project's task titles carry."""

    return [*work["finished"], work["running"], *work["queued"]]


def expected_state(work: dict[str, Any]) -> tuple[set[str], set[str]]:
    """The tasks and the counts a project's working-state area states."""

    return (
        {work["finished"][-1], work["running"], work["queued"][0]},
        {str(len(work["finished"])), str(len(work["queued"]))},
    )


def moved_work(work: dict[str, Any]) -> dict[str, Any]:
    """The same project once its in-progress task finished and the next started."""

    return {
        "finished": (*work["finished"], work["running"]),
        "running": work["queued"][0],
        "queued": tuple(work["queued"][1:]),
    }


def _text(screen: str) -> str:
    """A screen without its trailing blank rows, for an exact comparison."""

    return "\n".join(screen_lines(screen)).rstrip("\n")


def says_no_project(row: str) -> bool:
    """Whether one rendered row plainly states that no project is selected."""

    text = row.casefold()
    if "project" not in text:
        return False
    return any(
        marker in text
        for marker in (
            "no project",
            "project: none",
            "project: -",
            "project: \u2014",
            "project none",
            "none selected",
        )
    )


# --------------------------------------------------------------------------
# The isolated environment: the installation, the project and the engine
# --------------------------------------------------------------------------


def client_root() -> Path:
    raw = os.environ.get("FORGEL_REPO_CODE", "").strip()
    root = Path(raw).expanduser() if raw else ROOT.parent / "code"
    root = root.resolve()
    if not (root / "forgel_code").is_dir():
        raise GateError(
            "the Forgel Code repository is not available; set "
            f"FORGEL_REPO_CODE or place it at {ROOT.parent / 'code'}"
        )
    return root


def install_client(home: Path, root: Path) -> tuple[Path, str]:
    """Install the client into the run's own environment, as a release is."""

    venv = home / "client"
    subprocess.run(
        [sys.executable, "-m", "venv", str(venv)],
        check=True,
        capture_output=True,
        text=True,
    )
    installed = subprocess.run(
        [
            str(venv / "bin" / "pip"),
            "install",
            "--no-index",
            "--no-build-isolation",
            str(root),
        ],
        capture_output=True,
        text=True,
        timeout=900,
        check=False,
    )
    launcher = venv / "bin" / "forgel-code"
    if installed.returncode != 0 or not launcher.exists():
        raise GateError(
            "the client could not be installed: "
            + tail(installed.stdout + installed.stderr, 1200)
        )
    version = subprocess.run(
        [str(launcher), "--version"],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    if version.returncode != 0:
        raise GateError(
            "the installed client did not report its version: "
            + tail(version.stdout + version.stderr)
        )
    return launcher, " ".join(version.stdout.split())


@dataclass(frozen=True)
class Fixture:
    """The disposable projects the session is started on, and their work."""

    ledger: Ledger
    repo: Path
    selected: str
    other: str
    selected_layout: ProjectLayout
    selected_tasks: dict[str, str]


def seed_work(
    layout: ProjectLayout,
    prefix: str,
    work: dict[str, Any],
) -> dict[str, str]:
    """Record one project's finished work, its task in progress and its queue.

    The tasks are written through the engine's own task store, in the order the
    project finished and queued them, so the session reads them the way it
    reads the work of any project.
    """

    ids: dict[str, str] = {}
    finished = tuple(work["finished"])
    for offset, token in enumerate(work_tokens(work)):
        moment = "2026-01-01T00:%02d:00+00:00" % offset
        created = create_task(
            layout,
            title=token,
            requirements=[f"The fixture states the {token} requirement."],
            acceptance=[f"The fixture states the {token} acceptance."],
            task_id=f"{prefix}{offset + 1:02d}_{token}-task",
            repo_id="main",
        )
        if token in finished:
            update_task(
                layout,
                created["id"],
                status="done",
                started_at=moment,
                finished_at=moment,
            )
        elif token == work["running"]:
            update_task(
                layout, created["id"], status="running", started_at=moment
            )
        ids[token] = created["id"]
    return ids


def prepare_project(
    settings: Settings,
    ledger: Ledger,
    name: str,
    prefix: str,
    work: dict[str, Any],
) -> tuple[str, ProjectLayout, Path, dict[str, str]]:
    """One disposable project with a repository the client works in."""

    project_id = create_project(settings, ledger, name, BRIEF, mode="brownfield")
    project = ledger.get_project(project_id)
    if project is None:
        raise GateError(f"the prepared project {name!r} is missing from the ledger")
    layout = ProjectLayout.detect(project["workspace"])
    set_entries(layout, [MAIN_ENTRY])
    repo = layout.repo_path("main")
    (repo / "app").mkdir(parents=True, exist_ok=True)
    (repo / "README.md").write_text("# fixture\n", encoding="utf-8")
    (repo / "app" / "greeting.py").write_text(GREETING_BEFORE, encoding="utf-8")
    notes = repo / ACTIVITY_PATH
    notes.parent.mkdir(parents=True, exist_ok=True)
    notes.write_text(ACTIVITY_CONTENT, encoding="utf-8")
    for command in (
        ["git", "init", "-q"],
        ["git", "add", "-A"],
        [
            "git",
            "-c",
            "user.email=e2e@example.com",
            "-c",
            "user.name=e2e",
            "commit",
            "-q",
            "-m",
            "fixture",
        ],
    ):
        subprocess.run(command, cwd=str(repo), check=False, capture_output=True)
    write_text(
        layout.control / "forgel.toml",
        render_project_config(name, model_peak_policy="always"),
    )
    return project_id, layout, repo, seed_work(layout, prefix, work)


def prepare(home: Path) -> Fixture:
    """Two disposable projects: the selected one and one holding its own work."""

    settings = Settings(
        home=home,
        registry_path=ROOT / "registry" / "recipes.json",
        templates_path=ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=ROOT / "jurisdiction",
        qa_runtime="local",
        sandbox="local",
        peak_policy="always",
    )
    ledger = Ledger(settings.db_path)
    selected, selected_layout, repo, selected_tasks = prepare_project(
        settings, ledger, SELECTED_PROJECT, "202601010001", SELECTED_WORK
    )
    other, _other_layout, _other_repo, _other_tasks = prepare_project(
        settings, ledger, OTHER_PROJECT, "202601010002", OTHER_WORK
    )
    ledger.set_session(0, selected)
    return Fixture(
        ledger=ledger,
        repo=repo,
        selected=selected,
        other=other,
        selected_layout=selected_layout,
        selected_tasks=selected_tasks,
    )


def environment(home: Path, engine: Path, launcher: Path) -> dict[str, str]:
    values = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith(("FORGEL_", "GITHUB_", "DISPLAY", "TERM"))
    }
    values.update(
        {
            "PATH": os.pathsep.join(
                [str(launcher.parent), values.get("PATH", "/usr/bin:/bin")]
            ),
            "HOME": str(home / "user"),
            "FORGEL_ENGINE": str(engine),
            "FORGEL_MODEL_MODE": "bridge",
            "FORGEL_MODEL_BRIDGE_DIR": str(home / "bridge"),
            "FORGEL_CODE_HOME": str(home / "client-home"),
            "FORGEL_CODE_NO_DAEMON": "1",
            "FORGEL_PEAK_POLICY": "always",
            "PYTHONPATH": str(ROOT / "src"),
            "PYTHONIOENCODING": "utf-8",
        }
    )
    Path(values["HOME"]).mkdir(parents=True, exist_ok=True)
    return values


def engine_wrapper(home: Path) -> Path:
    """The engine as the client starts it: this repository's own program."""

    path = home / "forgel"
    path.write_text(
        "#!/bin/sh\nexec %s -m forgel \"$@\" --home %s\n"
        % (shlex.quote(sys.executable), shlex.quote(str(home))),
        encoding="utf-8",
    )
    path.chmod(0o755)
    return path


def display_number() -> str:
    # A display of its own, so two runs never share a server or a selection.
    return ":%d" % (90 + (os.getpid() % 400))


# --------------------------------------------------------------------------
# The scenario
# --------------------------------------------------------------------------


class Steps:
    """The scenario's steps, each with its own reported evidence."""

    def __init__(
        self,
        checks: list[tuple[str, bool, str]],
        terminal: Terminal,
        fixture: Fixture,
        bridge: Bridge,
        launcher: Path,
        values: dict[str, str],
        display: str,
    ) -> None:
        self.checks = checks
        self.terminal = terminal
        self.fixture = fixture
        self.repo = fixture.repo
        self.bridge = bridge
        self.launcher = launcher
        self.values = values
        self.display = display
        self.work: Terminal | None = None
        self.screen = ""
        self.prompt_row = 0
        self.selected_tokens = work_tokens(SELECTED_WORK)
        self.other_tokens = work_tokens(OTHER_WORK)
        self.every_token = self.selected_tokens + self.other_tokens
        self._sessions = 0
        work_home = Path(values["FORGEL_CODE_HOME"]).parent / "work"
        work_home.mkdir(parents=True, exist_ok=True)
        self.work_values = dict(values, FORGEL_CODE_HOME=str(work_home))

    # -- helpers --------------------------------------------------------
    def _add(self, name: str, ok: bool, detail: str = "") -> None:
        add(self.checks, name, ok, detail)

    def _locate_prompt(self) -> None:
        rows = screen_lines(self.screen)
        found = [index for index, row in enumerate(rows) if PROMPT in row]
        if found:
            self.prompt_row = found[-1]
            return
        filled = [index for index, row in enumerate(rows) if row.strip()]
        self.prompt_row = filled[-1] if filled else 0

    def _read(self, settle: float = 3.0) -> str:
        """Read the screen, waiting until the session has drawn its prompt.

        The client rewrites the input line in place, so a read that lands in
        the middle of that rewrite sees no prompt at all. The read is repeated
        until the prompt is on the terminal, which is the state the session
        rests in between two drawings.
        """

        self.screen = self._prompted(self.terminal, settle)
        self._locate_prompt()
        return self.screen

    def _prompted(self, terminal: Terminal, settle: float = 3.0) -> str:
        """A session's screen, read until its prompt is drawn."""

        deadline = time.monotonic() + settle
        screen = terminal.screen()
        while PROMPT not in screen and time.monotonic() < deadline:
            time.sleep(0.05)
            screen = terminal.screen()
        return screen

    def _still(self, terminal: Terminal, timeout: float = 30.0) -> str:
        """A session's screen once it stops changing it without being asked."""

        deadline = time.monotonic() + timeout
        last = self._prompted(terminal)
        while time.monotonic() < deadline:
            time.sleep(0.8)
            now = self._prompted(terminal)
            if _text(now) == _text(last):
                return now
            last = now
        return last

    def _settled(self, timeout: float = 30.0) -> str:
        """The screen once the session stops changing it without being asked."""

        self.screen = self._still(self.terminal, timeout)
        self._locate_prompt()
        return self.screen

    # -- what the working state of a screen says --------------------------
    def _area(self, screen: str) -> list[tuple[int, str]]:
        """The rendered rows of a screen that name a task of a fixture project."""

        return self._rows_naming(screen, self.every_token)

    def _rows_naming(
        self, screen: str, tokens: Sequence[str]
    ) -> list[tuple[int, str]]:
        """The rendered rows that name one of the given tasks."""

        wanted = [token.casefold() for token in tokens]
        return [
            (index, row)
            for index, row in enumerate(screen_lines(screen))
            if any(token in row.casefold() for token in wanted)
        ]

    def _named(
        self, rows: Sequence[tuple[int, str]], tokens: Sequence[str]
    ) -> set[str]:
        """Which of the given tasks a group of rows names."""

        text = " ".join(row for _index, row in rows).casefold()
        return {token for token in tokens if token in text}

    def _counts(self, rows: Sequence[tuple[int, str]]) -> set[str]:
        """The numbers a group of rendered rows states."""

        return set(re.findall(r"\d+", " ".join(row for _index, row in rows)))

    @staticmethod
    def _shown(rows: Sequence[tuple[int, str]]) -> str:
        """Rendered rows, in one line, as the evidence of a judgement."""

        return " | ".join(f"{index}: {row.strip()}" for index, row in rows)

    @staticmethod
    def _place(rows: Sequence[tuple[int, str]], prompt_row: int) -> list[int]:
        """Where a group of rows sits on the screen, relative to the input line."""

        return [index - prompt_row for index, _row in rows]

    @staticmethod
    def _contiguous(rows: Sequence[tuple[int, str]]) -> bool:
        """Whether a group of rows is drawn as one block."""

        indices = [index for index, _row in rows]
        return indices == list(range(indices[0], indices[0] + len(indices)))

    # -- more real sessions on the same engine ----------------------------
    def _select(self, project: str, values: dict[str, str]) -> None:
        """Select a project the way the owner does, with the client itself."""

        chosen = subprocess.run(
            [str(self.launcher), "use", project],
            env=values,
            capture_output=True,
            text=True,
            timeout=180,
            check=False,
        )
        if chosen.returncode != 0:
            raise GateError(
                "the installed client did not select a prepared project: "
                + tail(chosen.stdout + chosen.stderr)
            )

    def _session(self, values: dict[str, str]) -> Terminal:
        """Start the delivered client on its own real terminal and display."""

        self._sessions += 1
        display = ":%d" % (int(self.display.lstrip(":")) + self._sessions)
        terminal = Terminal(
            [str(self.launcher)], self.repo, values, display, 100, 30
        )
        terminal.wait_for(lambda value: PROMPT in value, timeout=120)
        return terminal

    def _second_session(self, values: dict[str, str]) -> str:
        """Another real session, read on its first screen and closed again."""

        terminal = self._session(values)
        try:
            return self._still(terminal)
        finally:
            terminal.close()

    def _work_session(self) -> Terminal:
        """The one open session the project's work state is judged on.

        It is a session of the delivered client that the owner started on the
        selected project, and it stays open from the first screen through the
        work moving.
        """

        if self.work is None:
            self._select(self.fixture.selected, self.work_values)
            self.work = self._session(self.work_values)
        return self.work

    def close(self) -> None:
        """Close the session that was kept open for the project's work state."""

        if self.work is not None:
            self.work.close()
            self.work = None

    def _input(self) -> str:
        """The rows the prompt and the message being written occupy."""

        return self.terminal.band(self.prompt_row - 1, self.prompt_row + 1)

    def _journal(self) -> str:
        """The rows already written above the input line."""

        return "\n".join(screen_lines(self.screen)[: self.prompt_row]).rstrip()

    def _compact_entry(self, screen: str) -> bool:
        """Whether the newest action entry is drawn in its ordinary compact form."""

        rows = screen_lines(screen)
        last_detail = max(
            (
                index
                for index, row in enumerate(rows)
                if ACTION_TARGET_LABEL in row
            ),
            default=-1,
        )
        return any(
            ACTIVITY_NAME in row
            and "done" in row
            and ACTION_TARGET_LABEL not in row
            for row in rows[last_detail + 1 :]
        )

    def _wait(self, needle: str, timeout: float = SEND_TIMEOUT) -> str:
        self.screen = self.terminal.wait_for(
            lambda screen: needle in screen, timeout=timeout
        )
        self._locate_prompt()
        return self.screen

    def _send(self, text: str, delay: float = 0.02) -> None:
        self.terminal.type(text, delay=delay)

    def _ask(self, message: str) -> None:
        self._send(message)
        self.terminal.press("Return")

    def _ready(self, timeout: float = SEND_TIMEOUT) -> bool:
        screen = self.terminal.wait_for(
            lambda value: PROMPT in value and WORKING not in value,
            timeout=timeout,
        )
        self.screen = screen
        self._locate_prompt()
        return PROMPT in screen

    def _greeting(self) -> str:
        return (self.repo / "app" / "greeting.py").read_text(encoding="utf-8")

    def _scroll_until(self, needle: str, turns: int = 4) -> tuple[bool, str, int]:
        """Scroll back until the row is on the terminal, or the history ends."""

        seen = 0
        screen = self._read()
        while needle not in screen and seen < SCROLL_LIMIT:
            self.terminal.scrolling(up=True, turns=turns)
            seen += turns
            screen = self.terminal.screen()
        return needle in screen, screen, seen

    def _scroll_home(self) -> str:
        """Scroll forward to the live view again, and read what it shows.

        The prompt is the last row the session wrote, so it stands on the
        terminal only once the live view is back.
        """

        seen = 0
        screen = self.terminal.screen()
        while PROMPT not in screen and seen < SCROLL_LIMIT:
            self.terminal.scrolling(up=False, turns=8)
            seen += 8
            screen = self.terminal.screen()
        self.screen = screen
        self._locate_prompt()
        return screen

    # -- 1. the session opens on the real terminal ----------------------
    def start(self) -> None:
        screen = self.terminal.wait_for(lambda value: PROMPT in value, timeout=120)
        self.screen = screen
        self._locate_prompt()
        self._add(
            "session: the installed client draws its prompt on the terminal",
            PROMPT in screen,
            "the terminal shows: " + tail(screen, 600),
        )

    # -- 2. the selected project's work on the first screen --------------
    def work_state(self) -> None:
        """The first screen carries the selected project's work in two rows.

        The area is judged as it is drawn — the rows that name the project's
        tasks and the numbers they state — against the work the engine holds,
        not against a fixed line of text.
        """

        terminal = self._work_session()
        screen = self._still(terminal)
        self.screen = screen
        self._locate_prompt()
        rows = self._area(screen)
        named = self._named(rows, self.selected_tokens)
        counts = self._counts(rows)
        wanted, wanted_counts = expected_state(SELECTED_WORK)
        above = all(index < self.prompt_row for index, _row in rows)
        self._add(
            "work state: the selected project's work is drawn in an area of at "
            "most two rows",
            bool(rows) and len(rows) <= 2 and above,
            "expected the work of %r in no more than two rows above the input "
            "line; the terminal drew %d row(s) naming a task of a fixture "
            "project, above the input line: %s: %s"
            % (
                SELECTED_PROJECT,
                len(rows),
                above,
                self._shown(rows) or "no such row",
            ),
        )
        self._add(
            "work state: the area names the task in progress, the last "
            "completed task and the next queued task with their counts",
            named == wanted and wanted_counts <= counts,
            "expected %s, with %s completed and %s still queued; the area names "
            "%s and states the numbers %s: %s"
            % (
                ", ".join(sorted(wanted)),
                len(SELECTED_WORK["finished"]),
                len(SELECTED_WORK["queued"]),
                ", ".join(sorted(named)) or "no task",
                ", ".join(sorted(counts)) or "no number",
                self._shown(rows) or "no such row",
            ),
        )
        everywhere = self._named(
            list(enumerate(screen_lines(screen))), self.selected_tokens
        )
        self._add(
            "work state: the project's completed tasks are not printed as one "
            "continuous list",
            len(rows) <= 2 and everywhere <= wanted,
            "expected no listing of the finished tasks on the first screen; the "
            "screen names the tasks %s in %d row(s) and names no task outside "
            "the area: %s"
            % (
                ", ".join(sorted(everywhere)) or "no task",
                len(rows),
                self._shown(rows) or "no such row",
            ),
        )
        if not rows:
            return
        width = terminal.window.get_geometry().width - 3
        selected = terminal.select(
            (2, terminal.row_y(rows[0][0])),
            (width, terminal.row_y(rows[-1][0])),
        )
        held = self._named(
            list(enumerate(_text(selected).splitlines())), self.selected_tokens
        )
        terminal.point((width // 2, terminal.row_y(0)))
        kept = terminal.selection("PRIMARY")
        owned = terminal.owns("PRIMARY")
        copied = terminal.copy()
        self._add(
            "work state: a selection over the area stays put and copies it",
            held == wanted
            and owned
            and _text(kept) == _text(selected)
            and _text(copied) == _text(selected),
            "a real pointer drag over the area selected the tasks %s; after the "
            "pointer moved over the screen the terminal still owned the "
            "selection: %s and it still held it unchanged; the copy holds %r"
            % (
                ", ".join(sorted(held)) or "no task",
                owned,
                tail(copied, 200),
            ),
        )

    # -- 3. the same area following the work of the open session ----------
    def work_movement(self) -> None:
        """The project's in-progress task finishes and the next queued starts.

        Both changes are recorded in the engine's own task store while the
        session keeps running; the owner then sends the session a message, and
        the area is read again on the screen of that same open session.
        """

        terminal = self._work_session()
        before = self._still(terminal)
        self.screen = before
        self._locate_prompt()
        before_place = self._place(self._area(before), self.prompt_row)
        moment = "2026-01-01T00:10:00+00:00"
        update_task(
            self.fixture.selected_layout,
            self.fixture.selected_tasks[SELECTED_WORK["running"]],
            status="done",
            finished_at=moment,
        )
        update_task(
            self.fixture.selected_layout,
            self.fixture.selected_tasks[SELECTED_WORK["queued"][0]],
            status="running",
            started_at=moment,
        )
        wanted, wanted_counts = expected_state(moved_work(SELECTED_WORK))
        terminal.type(MESSAGE, delay=0.02)
        terminal.press("Return")
        terminal.wait_for(lambda value: ANSWER in value, timeout=SEND_TIMEOUT)
        screen = terminal.wait_for(
            lambda value: wanted
            <= self._named(self._area(value), self.selected_tokens),
            timeout=MOVEMENT_TIMEOUT,
        )
        self.screen = screen
        self._locate_prompt()
        rows = self._area(screen)
        named = self._named(rows, self.selected_tokens)
        counts = self._counts(rows)
        place = self._place(rows, self.prompt_row)
        everywhere = self._named(
            list(enumerate(screen_lines(screen))), self.selected_tokens
        )
        self._add(
            "work movement: the same area now names the new task in progress, "
            "the task that has just finished and the next queued task with "
            "their counts",
            bool(rows)
            and len(rows) <= 2
            and named == wanted
            and wanted_counts <= counts,
            "the in-progress task finished and the next queued task started "
            "while the session stayed open; expected %s, with %s completed and "
            "%s still queued; the area names %s and states the numbers %s: %s"
            % (
                ", ".join(sorted(wanted)),
                len(moved_work(SELECTED_WORK)["finished"]),
                len(moved_work(SELECTED_WORK)["queued"]),
                ", ".join(sorted(named)) or "no task",
                ", ".join(sorted(counts)) or "no number",
                self._shown(rows) or "no such row",
            ),
        )
        self._add(
            "work movement: the area moved in place without a new line per "
            "change or a reprinted history block",
            bool(rows)
            and len(rows) <= 2
            and self._contiguous(rows)
            and place == before_place
            and everywhere <= wanted,
            "expected the area in the same place, its %d row(s) holding the "
            "moved work and nothing of the finished history; the rows naming a "
            "task sat at %s before the work moved and %s after it, and the "
            "screen names the tasks %s: %s"
            % (
                len(before_place),
                before_place,
                place,
                ", ".join(sorted(everywhere)) or "no task",
                self._shown(rows) or "no such row",
            ),
        )

    # -- 4. the work state of the other project ---------------------------
    def other_project(self) -> None:
        """A session started on the other project names only its own work."""

        self._select(self.fixture.other, self.work_values)
        try:
            screen = self._second_session(self.work_values)
        finally:
            self._select(self.fixture.selected, self.work_values)
        rows = self._area(screen)
        named = self._named(rows, self.other_tokens)
        counts = self._counts(rows)
        wanted, wanted_counts = expected_state(OTHER_WORK)
        self._add(
            "work state: a session on another project names that project's "
            "task in progress, last completed task and next queued task with "
            "their counts",
            bool(rows)
            and len(rows) <= 2
            and named == wanted
            and wanted_counts <= counts,
            "expected %s, with %s completed and %s still queued, for %r; the "
            "area names %s and states the numbers %s: %s"
            % (
                ", ".join(sorted(wanted)),
                len(OTHER_WORK["finished"]),
                len(OTHER_WORK["queued"]),
                OTHER_PROJECT,
                ", ".join(sorted(named)) or "no task",
                ", ".join(sorted(counts)) or "no number",
                self._shown(rows) or "no such row",
            ),
        )
        leaked = self._named(
            list(enumerate(screen_lines(screen))), self.selected_tokens
        )
        self._add(
            "work state: the session of the other project names no task or "
            "count of the first project",
            not leaked and not (expected_state(SELECTED_WORK)[1] & counts),
            "expected no task and none of the counts %s of %r; the screen of "
            "%r names %s of the other project and states the numbers %s: %s"
            % (
                ", ".join(sorted(expected_state(SELECTED_WORK)[1])),
                SELECTED_PROJECT,
                OTHER_PROJECT,
                ", ".join(sorted(leaked)) or "no task",
                ", ".join(sorted(counts)) or "no number",
                self._shown(rows) or "no such row",
            ),
        )

    # -- 5. a session with no project selected ----------------------------
    def no_project(self) -> None:
        """With no project selected the session says so and names no task."""

        # Neither the engine's own session nor a client home of its own has a
        # project selected, so no project's work can reach the area.
        clear_session_project(self.fixture.ledger)
        unselected = Path(self.values["FORGEL_CODE_HOME"]).parent / "unselected"
        unselected.mkdir(parents=True, exist_ok=True)
        try:
            screen = self._second_session(
                dict(self.values, FORGEL_CODE_HOME=str(unselected))
            )
        finally:
            set_session_project(
                self.fixture.ledger, None, self.fixture.selected
            )
        rows = self._area(screen)
        stated = [
            row for row in screen_lines(screen) if says_no_project(row)
        ]
        self._add(
            "work state: a session with no project selected states plainly "
            "that none is selected",
            bool(stated),
            "expected the session to state that no project is selected; the "
            "rows it drew: %s"
            % (
                " | ".join(
                    row.strip() for row in screen_lines(screen) if row.strip()
                )
                or "no row",
            ),
        )
        self._add(
            "work state: a session with no project selected names no task of "
            "any project",
            not rows,
            "expected no task on the screen of the session with no project; %d "
            "row(s) name a task of a fixture project: %s"
            % (len(rows), self._shown(rows) or "no such row"),
        )

    # -- 2. typing ------------------------------------------------------
    def typing(self) -> None:
        self._settled()
        journal = self._journal()
        first = MESSAGE[0].lower()
        started = time.monotonic()
        self.terminal.press(first)
        seen = None
        band = ""
        while time.monotonic() - started < 5.0:
            band = self._input()
            if first in band:
                seen = time.monotonic() - started
                break
            time.sleep(0.01)
        self._add(
            "typing: a typed character is on the screen at once",
            seen is not None and seen < TYPING_BOUND,
            "the first character reached the terminal after %s s (bound "
            "%.2fs); the prompt rows show %r"
            % (
                "%.3f" % seen if seen is not None else "no time at all",
                TYPING_BOUND,
                tail(band, 200),
            ),
        )
        self.terminal.kill_line()
        self._send(MESSAGE)
        time.sleep(0.2)
        self._read()
        echoed = self._input()
        unchanged = self._journal() == journal
        self._add(
            "typing: the whole message is echoed and nothing above it is rewritten",
            MESSAGE in echoed and unchanged,
            "the prompt rows show %r; the rows above the input line are %s the "
            "ones the terminal already had"
            % (tail(echoed, 300), "the same as" if unchanged else "different from"),
        )
        self._read()
        marked = time.monotonic()
        self.terminal.press("period")
        appeared = None
        while time.monotonic() - marked < 5.0:
            typed = self._input()
            if MESSAGE + "." in typed:
                appeared = time.monotonic() - marked
                break
            time.sleep(0.01)
        self.terminal.press("BackSpace")
        self._add(
            "typing: the character typed last is not delayed",
            appeared is not None and appeared < TYPING_BOUND,
            "it reached the terminal after %s s (bound %.2fs)"
            % (
                "%.3f" % appeared if appeared is not None else "no time at all",
                TYPING_BOUND,
            ),
        )

    # -- 3. a command ---------------------------------------------------
    def command(self) -> None:
        self.terminal.kill_line()
        self._send(COMMAND)
        self.terminal.press("Return")
        screen = self._wait(COMMAND_ANSWER)
        self._add(
            "command: a command typed at the prompt is carried out",
            COMMAND_ANSWER in screen,
            "the terminal shows the engine's answer: " + tail(screen, 500),
        )
        self._add(
            "command: the session is usable again after a command",
            self._ready(),
            "the prompt is back: " + tail(self.screen, 300),
        )

    # -- 4. a plain answer ----------------------------------------------
    def answer(self) -> None:
        before = state_count(self._read())
        self._ask(MESSAGE)
        screen = self._wait(ANSWER)
        asked = self.bridge.said(MESSAGE)
        self._add(
            "answer: a message reaches the engine and its answer is shown",
            ANSWER in screen and bool(asked),
            "the model service received the message %d time(s) and the "
            "terminal shows: %s" % (len(asked), tail(screen, 500)),
        )
        ready = self._ready()
        settled = self._settled()
        time.sleep(4.0)
        later = self._read()
        self._add(
            "answer: the state is not repeated for a state that has not changed",
            ready and _text(later) == _text(settled),
            "the prompt returned: %s; once the answer stood, the session wrote "
            "nothing for four unchanged seconds: %s (%d state line(s) before "
            "the message, %d now); it shows: %s"
            % (
                ready,
                _text(later) == _text(settled),
                before,
                state_count(later),
                tail(later, 400),
            ),
        )

    # -- 5. the detailed view of the agent's activity --------------------
    def details(self) -> None:
        """Open the detailed view of the turn, read it, and come back.

        The model opens the turn with a read of its own, so the session reports
        the action as it begins and as it ends, and the answer that closes the
        turn is held back for a few seconds. While the entry is the live one
        the ordinary view shortens its long target; Ctrl+O shows the whole of
        it under the client's own label, and the second toggle returns the
        session to the ordinary view, where the next turn's entry is compact
        again and the conversation and the prompt stay usable.
        """

        self._ask(ACTIVITY_MESSAGE)
        self.screen = self.terminal.wait_for(
            lambda value: self._compact_entry(value)
            and PROMPT in value
            and ACTIVITY_ANSWER not in value,
            timeout=SEND_TIMEOUT,
        )
        self._locate_prompt()
        compact = self.screen
        entry = self._compact_entry(compact)
        self._add(
            "detailed view: the session shows the actions the turn took",
            entry and ACTION_TARGET_LABEL not in _text(compact),
            "the live turn shows the %s action in its ordinary compact entry, "
            "with its long target shortened and the whole-target label absent "
            "(%s): %s"
            % (
                ACTIVITY_NAME,
                ACTION_TARGET_LABEL not in _text(compact),
                tail(compact, 600),
            ),
        )
        self.terminal.press("o", ctrl=True)
        expanded = self.terminal.wait_for(
            lambda value: ACTION_TARGET_LABEL in value
            and ACTIVITY_NAME in value,
            timeout=20,
        )
        self.screen = expanded
        self._locate_prompt()
        whole = "".join(row.strip() for row in screen_lines(expanded))
        shown = (
            ACTION_TARGET_LABEL in _text(expanded)
            and ACTIVITY_NAME in _text(expanded)
            and ACTIVITY_PATH in whole
        )
        self._add(
            "detailed view: the detailed view opens and carries the activity "
            "of the session",
            shown,
            "after Ctrl+O the terminal shows the whole target of the %s entry "
            "under the label %r, with the path %r present across its wrapped "
            "rows: %s; it shows: %s"
            % (
                ACTIVITY_NAME,
                ACTION_TARGET_LABEL,
                ACTIVITY_PATH,
                shown,
                tail(expanded, 700),
            ),
        )
        self.terminal.press("o", ctrl=True)
        self._ready()
        self._ask(ACTIVITY_AGAIN)
        again = self._wait(ACTIVITY_AGAIN_ANSWER)
        self._ready()
        ordinary = self.screen
        self._add(
            "detailed view: the session returns to the ordinary view and "
            "stays usable",
            self._compact_entry(ordinary)
            and ACTIVITY_NAME in ordinary
            and PROMPT in ordinary
            and ACTIVITY_AGAIN_ANSWER in again,
            "after the second Ctrl+O the session continued: the next turn ran "
            "and its action is drawn in the ordinary compact entry again "
            "(%s), the earlier activity is still on the terminal (%s) with the "
            "prompt (%s), and the turn was answered (%s); it shows: %s"
            % (
                self._compact_entry(ordinary),
                ACTIVITY_NAME in ordinary,
                PROMPT in ordinary,
                ACTIVITY_AGAIN_ANSWER in again,
                tail(ordinary, 400),
            ),
        )

    # -- 6. answers as the constructs they are written with --------------
    def markup(self) -> None:
        self._ask(MARKED_MESSAGE)
        screen = self._wait("Fixture summary")
        rows = screen_lines(screen)
        heading = any("Fixture summary" in row and "##" not in row for row in rows)
        emphasis = any(
            "fixture keeps" in row and "one" in row and "**" not in row
            for row in rows
        )
        bullet = any(
            row.strip().startswith(("-", "*", "\u2022")) and "readme" in row
            for row in rows
        )
        inline = any("Run it with" in row and "`" not in row for row in rows)
        self._add(
            "markdown: an answer is drawn as the constructs it is written with",
            heading and emphasis and bullet and inline,
            "heading without its markup: %s; emphasis without its markup: %s; "
            "a list entry: %s; inline code without backticks: %s; the terminal "
            "shows: %s" % (heading, emphasis, bullet, inline, tail(screen, 600)),
        )
        self._ready()
        self._ask(CODE_MESSAGE)
        code = self._wait("def greet() -> str:")
        fenced = "def greet() -> str:" in code and "```" not in code
        self._add(
            "code: a fenced block is drawn as a delimited region of code",
            fenced,
            "the code line is shown and the fence is not printed as text: "
            + tail(code, 500),
        )
        self._ready()

    def _row_of(self, needle: str, top: str) -> int | None:
        """The rendered row that ends the line holding ``needle``.

        The drag under test starts at the first row the terminal shows, so the
        rows up to the wanted one are read the same way: a drag from that first
        row to each row in turn. A drag whose selection does not begin with the
        row the terminal shows first did not start where it was pressed, and it
        is repeated before it is judged.
        """

        width = self.terminal.window.get_geometry().width - 3
        for row in range(self.terminal.rows):
            text = self.terminal.select((2, 2), (width, self.terminal.row_y(row)))
            if _text(text).splitlines()[:1] != [top]:
                text = self.terminal.select(
                    (2, 2), (width, self.terminal.row_y(row))
                )
                if _text(text).splitlines()[:1] != [top]:
                    continue
            lines = _text(text).splitlines()
            if lines and needle in lines[-1]:
                return row
        return None

    # -- 7. selecting text and copying it -------------------------------
    def select_and_copy(self) -> None:
        found, screen, turns = self._scroll_until(ANSWER)
        first = _text(screen).splitlines()[:1]
        row = self._row_of(ANSWER, first[0] if first else "") if found else None
        if row is None:
            self._add(
                "selection: a dragged selection stays after the pointer is released",
                False,
                "the earlier answer could not be reached by scrolling: "
                + tail(screen, 400),
            )
            self._add(
                "copy: the terminal copies exactly the selected text",
                False,
                "nothing was selected because no earlier answer was on the "
                "terminal",
            )
            return
        before = _text(screen)
        width = self.terminal.window.get_geometry().width - 3
        y = self.terminal.row_y(row)
        selected = self.terminal.select((2, 2), (width, y))
        owned = self.terminal.owns("PRIMARY")
        tail_of_selection = _text(selected).splitlines()[-1:] or [""]
        self._add(
            "selection: a dragged selection stays after the pointer is released",
            ANSWER in tail_of_selection[0] and owned,
            "after scrolling back %d wheel turns a drag down to row %d at y=%d "
            "selected %r and the terminal still owns that selection after the "
            "release: %s"
            % (turns, row, y, tail_of_selection[0], owned),
        )
        self.terminal.point((width // 2, self.terminal.row_y(0)))
        kept = _text(self.terminal.selection("PRIMARY"))
        still = self.terminal.owns("PRIMARY")
        self._add(
            "selection: the selection stays while the pointer moves over it",
            still and kept == _text(selected),
            "after the pointer moved over the screen the terminal still owns "
            "the selection and it still holds %d row(s) unchanged: %s"
            % (len(kept.splitlines()), still),
        )
        clipboard = self.terminal.copy()
        self._add(
            "copy: the terminal copies exactly the selected text",
            bool(clipboard.strip()) and _text(clipboard) == _text(selected),
            "the clipboard holds %r and the selection held %r"
            % (tail(clipboard, 200), tail(_text(selected), 200)),
        )
        after = _text(self.terminal.screen())
        self._add(
            "selection: selecting and copying leave the screen as it was",
            after == before,
            "the terminal shows the same rows after the selection and the copy "
            "as before them: %s; it shows: %s"
            % (after == before, tail(after, 400)),
        )

    # -- 8. a change read as a diff before it is decided ----------------
    def diff(self) -> None:
        self._ask(DIFF_MESSAGE)
        screen = self.terminal.wait_for(
            lambda value: "app/greeting.py" in value and "reject" in value,
            timeout=SEND_TIMEOUT,
        )
        self.screen = screen
        self._locate_prompt()
        rows = screen_lines(screen)
        named = [row for row in rows if DIFF_PATH in row]
        added = [row for row in rows if row.strip().startswith("+")]
        removed = [row for row in rows if row.strip().startswith("-")]
        on_disk = self._greeting()
        self._add(
            "diff: a change is drawn as a diff before anything is applied",
            bool(named) and bool(added) and bool(removed)
            and "```" not in screen
            and on_disk == GREETING_BEFORE,
            "the terminal names the file %s, marks the added line %s and the "
            "removed line %s, and describes the change as %r; the file on disk "
            "is still %r"
            % (named[:1], added[:1], removed[:1], DIFF_REPLY, on_disk),
        )
        asked = "accept" in screen.lower() and "reject" in screen.lower()
        waiting = self._settled()
        time.sleep(3.0)
        later = self._read()
        self._add(
            "diff: the session asks for the decision on the shown change",
            asked and _text(later) == _text(waiting),
            "the terminal asks for the decision with: %s; while it waited the "
            "session wrote nothing for three seconds: %s; it shows: %s"
            % (
                tail(
                    " ".join(
                        row
                        for row in rows
                        if "accept" in row.lower() or "reject" in row.lower()
                    ),
                    400,
                ),
                _text(later) == _text(waiting),
                tail(later, 300),
            ),
        )
        if not asked:
            self._add(
                "diff: deciding the change applies exactly the shown diff",
                False,
                "the session never asked for a decision, so the shown change "
                "could not be decided: " + tail(screen, 600),
            )
            return
        self.terminal.press("a")
        deadline = time.monotonic() + SEND_TIMEOUT
        applied = self._greeting()
        while applied != GREETING_AFTER and time.monotonic() < deadline:
            time.sleep(0.2)
            applied = self._greeting()
        decided = self._read()
        self._add(
            "diff: deciding the change applies exactly the shown diff",
            applied == GREETING_AFTER and "accepted" in decided.lower(),
            "after the decision the file is %r and the terminal shows: %s"
            % (applied, tail(decided, 500)),
        )
        self._ready()

    # -- 9. multi-line input --------------------------------------------
    def multi_line(self) -> None:
        parts = MULTI_LINE.split("\n")
        for index, part in enumerate(parts):
            if index:
                self.terminal.newline()
            self._send(part)
        typed = self._input()
        self.terminal.press("Return")
        screen = self._wait(MULTI_LINE_ANSWER)
        whole = self.bridge.said(MULTI_LINE)
        self._add(
            "multi-line input: a message of several lines reaches the engine whole",
            bool(whole) and MULTI_LINE_ANSWER in screen,
            "the prompt held the lines %r; the model service received the "
            "%d-character message with its line breaks intact (%d time(s)); "
            "the terminal shows: %s"
            % (tail(typed, 200), len(MULTI_LINE), len(whole), tail(screen, 400)),
        )
        self._ready()

    # -- 9. correcting the line being composed --------------------------
    def edit_line(self) -> None:
        """Move the caret inside a line, remove and insert there, then send.

        The composed sentence repeats a word; the caret is walked back inside
        the line, the repeat is removed at the caret and the missing word is
        inserted at the same place, and the corrected sentence is what the
        session sends.
        """

        self.terminal.kill_line()
        self._send("Describe the the fixture briefly.")
        time.sleep(0.2)
        self._read()
        for _ in range(17):
            self.terminal.press("Left")
        for _ in range(4):
            self.terminal.press("BackSpace")
        self._send(" whole")
        time.sleep(0.2)
        screen = self._read()
        shown = EDIT_MESSAGE in " ".join(screen_lines(screen))
        self.terminal.press("Return")
        answered = self._wait(EDIT_ANSWER)
        arrived = self.bridge.carried(EDIT_MESSAGE)
        self._add(
            "editing: text is corrected in place inside the line and arrives "
            "exactly as edited",
            shown and arrived and EDIT_ANSWER in answered,
            "the caret was moved inside the line, characters were removed and "
            "inserted there, and the terminal showed %r before sending: %s; "
            "the model service was given exactly that sentence, with nothing "
            "lost or duplicated: %s; the terminal answered: %s; it shows: %s"
            % (
                EDIT_MESSAGE,
                shown,
                arrived,
                EDIT_ANSWER in answered,
                tail(answered, 400),
            ),
        )
        self._ready()

    # -- 10. correcting a message written over several lines -------------
    def edit_multi_line(self) -> None:
        """Edit a multi-line message on more than one of its lines, then send.

        The caret is moved between the lines with the arrow keys, text is added
        at the end of two of them, and a character is removed and another
        inserted on the last one. The whole edited message, with its line
        breaks in order, is what the session sends.
        """

        self.terminal.kill_line()
        for index, part in enumerate(MULTI_COMPOSED.split("\n")):
            if index:
                self.terminal.newline()
            self._send(part)
        self.terminal.press("Up")
        self._send(" still")
        self.terminal.press("Up")
        self._send(" the fixture briefly")
        self.terminal.press("Down")
        self.terminal.press("Down")
        self.terminal.press("BackSpace")
        self._send("!")
        time.sleep(0.2)
        screen = self._read()
        rows = screen_lines(screen)
        front = 0
        ordered = True
        for line in MULTI_EDITED.split("\n"):
            found = next(
                (
                    index
                    for index in range(front, len(rows))
                    if line in rows[index]
                ),
                None,
            )
            if found is None:
                ordered = False
                break
            front = found + 1
        self.terminal.press("Return")
        answered = self._wait(MULTI_EDITED_ANSWER)
        arrived = self.bridge.carried(MULTI_EDITED)
        self._add(
            "editing: a message written over several lines is edited on more "
            "than one line and arrives whole",
            ordered and arrived and MULTI_EDITED_ANSWER in answered,
            "the edited lines were on the terminal in order: %s; the model "
            "service was given the whole edited message %r with its line "
            "breaks in order and nothing lost or duplicated: %s; the terminal "
            "answered: %s; it shows: %s"
            % (
                ordered,
                MULTI_EDITED,
                arrived,
                MULTI_EDITED_ANSWER in answered,
                tail(answered, 400),
            ),
        )
        self._ready()

    # -- 12. an answer longer than the window ---------------------------
    def long_answer(self) -> None:
        self._ask(LONG_MESSAGE)
        screen = self._wait("Report end.", timeout=180)
        self._add(
            "long answer: an answer longer than the window is written and its "
            "end is readable",
            "Report end." in screen,
            "the end of the answer is on the terminal: " + tail(screen, 400),
        )
        self._ready()

    # -- 13. scrolling through earlier output ---------------------------
    def scrolling(self) -> None:
        before = self._settled()
        reached, up, turns = self._scroll_until("Report start.")
        self.terminal.scrolling(up=True, turns=4)
        further = self._read()
        moved = further != up
        self._add(
            "scrolling: earlier output scrolls back intact",
            reached and moved,
            "scrolling back %d wheel turns reached the first line of the "
            "earlier answer: %s; scrolling further shows other rows: %s; the "
            "terminal shows: %s" % (turns, reached, moved, tail(further, 400)),
        )
        back = self._scroll_home()
        again = self._settled()
        self._add(
            "scrolling: scrolling neither reprints nor duplicates a row",
            PROMPT in back
            and PROMPT in again
            and state_count(again) == state_count(before)
            and _text(again) == _text(before),
            "after scrolling forward the live view was back with its prompt: "
            "%s; the session then showed the same %d state line(s) as before "
            "scrolling (%d before) and the same rows: %s; it shows: %s"
            % (
                PROMPT in back,
                state_count(again),
                state_count(before),
                _text(again) == _text(before),
                tail(again, 400),
            ),
        )

    # -- 14. idling -----------------------------------------------------
    def idle(self) -> None:
        before = self._settled()
        time.sleep(5.0)
        after = self._read()
        self._add(
            "idle: an idle session writes nothing",
            _text(before) == _text(after) and PROMPT in after,
            "the terminal read the same before and after five idle seconds: "
            "%s; it shows: %s"
            % (_text(before) == _text(after), tail(after, 300)),
        )

    # -- 15. resizing the window ---------------------------------------
    def resize(self) -> None:
        before = state_count(self._settled())
        self.terminal.resize(64, 20)
        screen = self.terminal.wait_for(lambda value: PROMPT in value, timeout=90)
        self.screen = screen
        self._locate_prompt()
        self._add(
            "resize: the session stays readable in the resized window",
            PROMPT in screen and state_count(screen) <= before,
            "after the window changed size the prompt is drawn, the longest "
            "row is %d characters and the state line appears %d time(s) "
            "(was %d): %s"
            % (
                max((len(row) for row in screen_lines(screen)), default=0),
                state_count(screen),
                before,
                tail(screen, 400),
            ),
        )
        self.terminal.resize(100, 30)
        self.terminal.wait_for(lambda value: PROMPT in value, timeout=90)
        self._ready()

    # -- 16. interrupting a running answer -----------------------------
    def interrupt(self) -> None:
        self._ask(SLOW_MESSAGE)
        self.terminal.wait_for(lambda value: WORKING in value, timeout=90)
        self.terminal.interrupt()
        screen = self._wait("nterrupt")
        self._add(
            "interrupt: an interrupted answer is reported and the session stays open",
            "nterrupt" in screen and PROMPT in screen,
            "the terminal shows: " + tail(screen, 600),
        )
        self._ready()
        self._ask(AFTER_INTERRUPT)
        answered = self._wait(AFTER_INTERRUPT_ANSWER)
        self._add(
            "interrupt: the session answers the next message after an interrupt",
            AFTER_INTERRUPT_ANSWER in answered,
            "the next message was answered: " + tail(answered, 400),
        )
        self._ready()

    # -- 17. continuing the conversation -------------------------------
    def continuing(self) -> None:
        self._ask(CONTINUE_MESSAGE)
        screen = self._wait(CONTINUE_ANSWER)
        carried = self.bridge.said(CONTINUE_MESSAGE)
        earlier = bool(carried) and any(
            MESSAGE in prompt or MARKED_MESSAGE in prompt for prompt in carried
        )
        self._add(
            "continued conversation: the next message is answered in context",
            earlier and CONTINUE_ANSWER in screen,
            "the request carried earlier turns: %s; the terminal shows: %s"
            % (earlier, tail(screen, 500)),
        )
        self._ready()
        reached, older, turns = self._scroll_until("Fixture summary")
        self._add(
            "continued conversation: earlier output stays in the scrollback",
            reached or ANSWER in older,
            "scrolling back %d wheel turns still shows an earlier answer: %s"
            % (turns, tail(older, 400)),
        )


def run_gate(checks: list[tuple[str, bool, str]]) -> None:
    home = Path(tempfile.mkdtemp(prefix="forgel-client-terminal-"))
    root = client_root()
    bridge: Bridge | None = None
    terminal: Terminal | None = None
    fixture: Fixture | None = None
    steps: Steps | None = None
    try:
        launcher, version = install_client(home, root)
        add(
            checks,
            "installed copy: the launched client is an installed, versioned copy",
            launcher.exists() and "forgel-code" in version,
            f"launched {launcher}, which reports {tail(version, 200)}",
        )
        fixture = prepare(home)
        bridge = Bridge(home / "bridge")
        bridge.delays = {
            SLOW_MESSAGE: SLOW_SECONDS,
            ACTIVITY_MESSAGE: DETAILS_HOLD,
        }
        bridge.start()
        engine = engine_wrapper(home)
        values = environment(home, engine, launcher)
        selected = subprocess.run(
            [str(engine), "use", fixture.selected, "--json"],
            env=values,
            capture_output=True,
            text=True,
            timeout=180,
            check=False,
        )
        if selected.returncode != 0:
            raise GateError(
                "the engine did not select the prepared project: "
                + tail(selected.stdout + selected.stderr)
            )
        display = display_number()
        terminal = Terminal(
            [str(launcher)], fixture.repo, values, display, 100, 30
        )
        steps = Steps(
            checks, terminal, fixture, bridge, launcher, values, display
        )
        steps.start()
        sequence = [
            ("work_state", steps.work_state),
            ("work_movement", steps.work_movement),
            ("other_project", steps.other_project),
            ("no_project", steps.no_project),
            ("typing", steps.typing),
            ("command", steps.command),
            ("answer", steps.answer),
            ("details", steps.details),
            ("markup", steps.markup),
            ("select_and_copy", steps.select_and_copy),
            ("diff", steps.diff),
            ("multi_line", steps.multi_line),
            ("edit_line", steps.edit_line),
            ("edit_multi_line", steps.edit_multi_line),
            ("long_answer", steps.long_answer),
            ("scrolling", steps.scrolling),
            ("idle", steps.idle),
            ("resize", steps.resize),
            ("interrupt", steps.interrupt),
            ("continuing", steps.continuing),
        ]
        requested = {
            item.strip()
            for item in os.environ.get(
                "FORGEL_E2E_SCENARIOS", ""
            ).split(",")
            if item.strip()
        }
        unknown = requested - {name for name, _step in sequence}
        if unknown:
            raise GateError(
                "unknown e2e scenario(s): "
                + ", ".join(sorted(unknown))
            )
        for name, step in sequence:
            if requested and name not in requested:
                continue
            reported = len(checks)
            step()
            if not [item for item in checks[reported:] if item[2].strip()]:
                add(
                    checks,
                    f"{name}: the step reports the outcome it judged",
                    False,
                    "the step finished without judging anything on the screen, "
                    "so its behaviour was neither observed nor passed",
                )
    finally:
        if steps is not None:
            steps.close()
        if terminal is not None:
            terminal.close()
        if bridge is not None:
            bridge.stop()
        if fixture is not None:
            fixture.ledger.close()
        shutil.rmtree(home, ignore_errors=True)


def main() -> int:
    checks: list[tuple[str, bool, str]] = []
    failure = ""
    print("=== CLIENT TERMINAL E2E ===", flush=True)
    try:
        run_gate(checks)
    except Exception as exc:  # noqa: BLE001 - report the failure, never crash
        failure = f"{type(exc).__name__}: {exc}"
    if failure:
        print(f"FAIL driver crashed: {failure}", flush=True)
        return 1
    failed = [name for name, ok, _detail in checks if not ok]
    if not checks:
        print("FAIL no gate was evaluated", flush=True)
        return 1
    if failed:
        print("FAIL client terminal e2e is red: " + ", ".join(failed), flush=True)
        return 1
    print("PASS client terminal e2e is green", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
