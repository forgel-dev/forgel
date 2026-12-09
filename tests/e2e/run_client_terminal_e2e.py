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

The scenario drives, as separately reported steps: the startup identity block
(the text-art logo and both labelled product versions), the four screen regions
told apart by the colour the terminal draws for each and the border around the
input window, the compact working-state area of the selected project on the
first screen, the same area following the work while that session stays open,
the area of a second project the session is started on, a session started inside
a project's repository while the engine's session holds another project, a
session started where no attached repository exists, a session with no project
selected at all, a sent message whose work and release are followed while the
engine works, a message longer than one row navigated with Up and Down, typing a
message, entering a command, selecting text and copying it (over the identity
block and across a section border), opening the detailed view of the agent's own
activity and returning from it, reading a change as a diff before it is decided,
an answer written as markdown and code, a multi-line message, a message
corrected in place inside one line and inside a message of several lines, an
answer longer than the window, scrolling through earlier output, idling, resizing
the window, interrupting a running answer and continuing the conversation. Every
step states its expected observable outcome and records the screen and clipboard
evidence it was judged on. A step that cannot be exercised is a failure: nothing
is skipped here, and one red step makes the gate red.
"""

from __future__ import annotations

import json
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
from forgel.release_train import (  # noqa: E402
    TERMINAL_RELEASE_STATUSES,
    list_releases,
    plan_release,
    save_release,
)
from forgel.session import (  # noqa: E402
    clear_session_project,
    set_session_project,
)
from forgel.tasks import create_task, list_tasks, update_task  # noqa: E402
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
    LIVE_ANSWER,
    LIVE_MESSAGE,
    LONG_LINE,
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
# How long the model service holds the answer of the request the running work
# is judged during, so the work can move while that request runs.
LIVE_HOLD = 16.0
# The release the selected project runs, recorded through the release train and
# moved through its stages while the session shows it.
LIVE_RELEASE_ID = "20260101000000000000_live-progress"
LIVE_RELEASE_TITLE = "the live work of the selected project"
LIVE_RELEASE_REQUEST = (
    "Show the work of the selected project while it runs."
)
# The release whose work the engine is doing while a session started outside
# every attached repository inherits the project. No task of a fixture project
# runs then, so only the release names what the engine is working on.
ENGINE_RELEASE_ID = "20260101000000000000_engine-work"
ENGINE_RELEASE_TITLE = "the work the engine is doing"
ENGINE_RELEASE_REQUEST = "Advance the work the engine is doing."
# The character the long wrapped message is edited with. It appears nowhere in
# the message, so where it lands is where the caret was.
LONG_MARK = "7"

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
    "queued": ("kite", "lark", "moth"),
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


# The words a rendered row uses for each way the active project can be
# determined. How the client words them is its own choice; the run only reads
# that the four sources are told apart, never that one particular sentence is
# drawn.
ENGINE_ORIGIN_MARKS = ("inherited", "from the engine", "engine's")
FOLDER_ORIGIN_MARKS = (
    "startup folder",
    "this folder",
    "the folder",
    "directory",
    "cwd",
)
SELECTION_ORIGIN_MARKS = (
    "your selection",
    "your choice",
    "you selected",
    "selected by",
    "explicit",
)


def project_origin(row: str) -> str:
    """Which source a rendered project row states, or an empty string."""

    if says_no_project(row):
        # A row that states that no project is active names no source.
        return ""
    text = row.casefold()
    if any(mark in text for mark in ENGINE_ORIGIN_MARKS):
        return "engine"
    if any(mark in text for mark in FOLDER_ORIGIN_MARKS):
        return "folder"
    if any(mark in text for mark in SELECTION_ORIGIN_MARKS):
        return "selection"
    return ""


RELEASE_ROW = re.compile(r"^\s*release\s*:\s*(?P<value>.*)$", re.IGNORECASE)
VERSION_TOKEN = re.compile(r"^v?\d+(?:\.\d+)+(?:-[A-Za-z0-9.]+)?$")


def release_stage(row: str) -> str:
    """The stage a rendered release row names, without a version before it."""

    match = RELEASE_ROW.match(row)
    if not match:
        return ""
    tokens = match.group("value").strip().split()
    if tokens and VERSION_TOKEN.match(tokens[0]):
        tokens = tokens[1:]
    return " ".join(tokens).strip(" .")


def composed_text(rows: Sequence[str]) -> str:
    """The message the input window holds, without the prompt and its spaces.

    The session wraps one long line over several rows and indents the rows
    after the first, so the message is the drawn rows joined and stripped of
    every space and border. Nothing the owner typed is added or removed.
    """

    text = "".join(rows)
    at = text.find(PROMPT)
    if at >= 0:
        text = text[at + len(PROMPT) :]
    return "".join(
        character
        for character in text
        if not character.isspace() and character != INPUT_SIDE
    )


def window_lines(rows: Sequence[str]) -> list[str]:
    """The text each row of the input window holds, with its spacing kept.

    The prompt and the indentation the session puts before the rows after the
    first are dropped, and the padding up to the input window's border is
    trimmed. Every character the owner typed, its spaces included, stays in
    the comparison, so a keystroke that never reached the window and a space
    the window lost are both visible to the step that reads the rows back.
    """

    drawn: list[str] = []
    content_at = 0
    for row in rows:
        text = row.rstrip()
        if text.endswith(INPUT_SIDE):
            text = text[:-1]
        if not drawn:
            marker = text.find(PROMPT)
            if marker < 0:
                # The prompt is not drawn on the input line, so the rows do
                # not hold a message the session is composing.
                return []
            content_at = marker + len(PROMPT)
        drawn.append(text[content_at:].rstrip())
    return drawn


# The labels the client draws over the identity block and the screen regions.
# The run reads them from the screen itself: it knows which value is the
# client's and which is the engine's by the word the terminal displays beside
# each one, not by a setting inside the client.
CLIENT_VERSION_LABEL = re.compile(
    r"(?i)\bforgel[\s-]*code\s+(v?\d\S*)"
)
ENGINE_VERSION_LABEL = re.compile(
    r"(?im)^\s*engine\s+(v?\d\S*)"
)
PROJECT_ROW = re.compile(r"^\s*project\s*:", re.IGNORECASE)
TASK_ROW = re.compile(
    r"^\s*(?:in progress\s*:|completed\b|queued\b|no task in progress|"
    r"no project selected)",
    re.IGNORECASE,
)
WORK_ROW = re.compile(r"^\s*(?:release\s*:|state\s*:)", re.IGNORECASE)
# The characters a text-art logo is drawn from. A row of ordinary words has
# fewer of them than letters and is not accepted as the logo.
ART_CHARS = frozenset("./\\_|()[]{}<>-=+*#~^:,'`\"")

INPUT_TOP_LEFT = "\u250c"
INPUT_TOP_RIGHT = "\u2510"
INPUT_BOTTOM_LEFT = "\u2514"
INPUT_BOTTOM_RIGHT = "\u2518"
INPUT_SIDE = "\u2502"
BORDER_CHARS = frozenset(
    "\u2500\u2502\u250c\u2510\u2514\u2518"
)


@dataclass(frozen=True)
class Identity:
    """The identity block read from the first screen."""

    logo: tuple[str, ...]
    client_version: str
    engine_version: str
    at_top: bool
    first_row: int
    last_row: int


def client_version_of(report: str) -> str:
    """The client version the installed client reports for itself."""

    match = CLIENT_VERSION_LABEL.search(report)
    return match.group(1) if match else ""


def engine_version_of(engine: Path, values: dict[str, str]) -> str:
    """The version the running engine reports for itself, or an empty string."""

    try:
        completed = subprocess.run(
            [str(engine), "version", "--json"],
            env=values,
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
        if completed.returncode != 0:
            return ""
        payload = json.loads(completed.stdout)
    except (OSError, subprocess.SubprocessError, json.JSONDecodeError):
        return ""
    if not isinstance(payload, dict):
        return ""
    version = payload.get("version")
    return version.strip() if isinstance(version, str) else ""


def session_project_of(engine: Path, values: dict[str, str]) -> str:
    """The project the engine's own session holds, or an empty string."""

    return _project_of(engine, values, "session")


def active_project_of(engine: Path, values: dict[str, str]) -> str:
    """The project the engine reports itself working on, or an empty string."""

    return _project_of(engine, values, "active")


def _project_of(engine: Path, values: dict[str, str], command: str) -> str:
    """The project one engine question names, or an empty string."""

    try:
        completed = subprocess.run(
            [str(engine), command, "--json"],
            env=values,
            capture_output=True,
            text=True,
            timeout=180,
            check=False,
        )
        if completed.returncode != 0:
            return ""
        payload = json.loads(completed.stdout)
    except (OSError, subprocess.SubprocessError, json.JSONDecodeError):
        return ""
    if not isinstance(payload, dict):
        return ""
    project = payload.get("project")
    if isinstance(project, dict):
        return str(project.get("id") or "")
    return ""


# What an engine answer that refuses the request as unusable says. The resume
# path must never be answered this way, so the client gate reads the terminal
# for these words as well as for the answer a continued session produces.
INVALID_REQUEST_MARKS = (
    "invalid arguments",
    "invalid request",
    "unrecognized arguments",
    "unknown command",
    "usage error",
)


def answered_as_invalid_request(screen: str) -> bool:
    """Whether the terminal shows the request refused as unusable."""

    value = screen.casefold()
    return any(mark in value for mark in INVALID_REQUEST_MARKS)


def row_with(screen: str, needle: str) -> str:
    """The rendered row that carries one piece of the screen's text."""

    for row in screen_lines(screen):
        if needle in row:
            return row
    return ""


def identity_parts(rows: Sequence[str]) -> Identity | None:
    """The logo and both labelled versions of the screen's identity block.

    The block is read as it is drawn: the client version is the value beside
    the client's label, the engine version is the value beside the engine's
    label, and the logo is the block of drawn rows directly above them.
    """

    client_at: int | None = None
    engine_at: int | None = None
    client_version = ""
    engine_version = ""
    for index, row in enumerate(rows):
        match = CLIENT_VERSION_LABEL.search(row)
        if match and client_at is None:
            client_at = index
            client_version = match.group(1)
        match = ENGINE_VERSION_LABEL.search(row)
        if match and engine_at is None:
            engine_at = index
            engine_version = match.group(1)
    if client_at is None or engine_at is None:
        return None
    first = min(client_at, engine_at)
    top = first - 1
    while top >= 0 and not rows[top].strip():
        top -= 1
    end = top
    while top >= 0 and rows[top].strip():
        top -= 1
    logo = tuple(rows[top + 1 : end + 1])
    filled = next(
        (index for index, row in enumerate(rows) if row.strip()), None
    )
    return Identity(
        logo=logo,
        client_version=client_version,
        engine_version=engine_version,
        at_top=filled == top + 1,
        first_row=top + 1,
        last_row=max(client_at, engine_at),
    )


def is_text_art(rows: Sequence[str]) -> bool:
    """Whether the given rows are a text-art logo rather than plain prose."""

    if len(rows) < 2:
        return False
    art = sum(
        1
        for row in rows
        for character in row
        if not character.isspace() and character in ART_CHARS
    )
    letters = sum(1 for row in rows for character in row if character.isalnum())
    return art > 0 and art >= letters


def input_frame(rows: Sequence[str], prompt_row: int) -> tuple[int, ...]:
    """The rows of the input window's border, from its top edge to its bottom.

    An empty tuple means the input window is not enclosed by a border visible
    on the screen.
    """

    if prompt_row < 0 or prompt_row >= len(rows):
        return ()
    top: int | None = None
    for index in range(prompt_row - 1, max(-1, prompt_row - 8), -1):
        row = rows[index].strip()
        if row.startswith(INPUT_TOP_LEFT) and row.endswith(INPUT_TOP_RIGHT):
            top = index
            break
    if top is None:
        return ()
    bottom: int | None = None
    for index in range(prompt_row + 1, min(len(rows), prompt_row + 9)):
        row = rows[index].strip()
        if row.startswith(INPUT_BOTTOM_LEFT) and row.endswith(INPUT_BOTTOM_RIGHT):
            bottom = index
            break
    if bottom is None:
        return ()
    for index in range(top + 1, bottom):
        row = rows[index].strip()
        if not (row.startswith(INPUT_SIDE) and row.endswith(INPUT_SIDE)):
            return ()
    return tuple(range(top, bottom + 1))


def region_rows(
    rows: Sequence[str], prompt_row: int
) -> dict[str, list[int]]:
    """The rows of the four screen regions, identified by their own labels."""

    groups: dict[str, list[int]] = {
        "current project": [],
        "task list": [],
        "current work": [],
        "input window": list(input_frame(rows, prompt_row)),
    }
    for index, row in enumerate(rows):
        if PROJECT_ROW.match(row):
            groups["current project"].append(index)
        elif TASK_ROW.match(row):
            groups["task list"].append(index)
        elif WORK_ROW.match(row):
            groups["current work"].append(index)
    return groups


def region_colours_ok(
    colours: dict[str, tuple[int, int, int] | None],
) -> bool:
    """Whether each identified region showed its own, different colour."""

    values = list(colours.values())
    return (
        len(values) == 4
        and None not in values
        and len(set(values)) == len(values)
    )


def colour_name(colour: tuple[int, int, int]) -> str:
    """One observed colour, stated as the terminal drew it."""

    return "#%02x%02x%02x" % colour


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
    other_repo: Path
    neutral: Path
    selected: str
    other: str
    selected_layout: ProjectLayout
    other_layout: ProjectLayout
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
    other, other_layout, other_repo, _other_tasks = prepare_project(
        settings, ledger, OTHER_PROJECT, "202601010002", OTHER_WORK
    )
    ledger.set_session(0, selected)
    neutral = home / "elsewhere"
    neutral.mkdir(parents=True, exist_ok=True)
    return Fixture(
        ledger=ledger,
        repo=repo,
        other_repo=other_repo,
        neutral=neutral,
        selected=selected,
        other=other,
        selected_layout=selected_layout,
        other_layout=other_layout,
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
        client_version: str,
        engine_version: str,
    ) -> None:
        self.checks = checks
        self.terminal = terminal
        self.fixture = fixture
        self.repo = fixture.repo
        self.bridge = bridge
        self.launcher = launcher
        self.values = values
        self.display = display
        self.client_version = client_version
        self.engine_version = engine_version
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

    def _session(
        self, values: dict[str, str], cwd: Path | None = None
    ) -> Terminal:
        """Start the delivered client on its own real terminal and display.

        The session is started in the given folder, exactly as the owner starts
        it, so the folder the client sees is the one the run means.
        """

        self._sessions += 1
        display = ":%d" % (int(self.display.lstrip(":")) + self._sessions)
        terminal = Terminal(
            [str(self.launcher)], cwd or self.repo, values, display, 100, 30
        )
        terminal.wait_for(lambda value: PROMPT in value, timeout=120)
        return terminal

    def _second_session(
        self, values: dict[str, str], cwd: Path | None = None
    ) -> str:
        """Another real session, read on its first screen and closed again."""

        terminal = self._session(values, cwd)
        try:
            return self._still(terminal)
        finally:
            terminal.close()

    def _client_home(self, name: str) -> dict[str, str]:
        """The run's own values with a client home nothing was selected in.

        A fresh home is how a session starts with no earlier selection of its
        own, so what the screen shows can only come from the folder or from
        the engine.
        """

        home = Path(self.values["FORGEL_CODE_HOME"]).parent / name
        home.mkdir(parents=True, exist_ok=True)
        return dict(self.values, FORGEL_CODE_HOME=str(home))

    @staticmethod
    def _names(row: str, identifiers: Sequence[str]) -> bool:
        """Whether a rendered row names one of the given project identifiers."""

        text = row.casefold()
        return any(
            item.casefold() in text for item in identifiers if item
        )

    def _project_rows(self, screen: str) -> list[str]:
        """The rows of a screen that state the active project."""

        return [row for row in screen_lines(screen) if PROJECT_ROW.match(row)]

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

    # -- the startup identity block on the first screen -------------------
    def startup_identity(self) -> None:
        """The first screen shows a text-art logo and both labelled versions.

        The block is read before any keystroke from what the terminal displays.
        The versions are compared with the ones the installed client and the
        running engine report for themselves in this same run.
        """

        screen = self._still(self.terminal)
        self.screen = screen
        self._locate_prompt()
        rows = screen_lines(screen)
        identity = identity_parts(rows)
        logo = identity.logo if identity is not None else ()
        drawn = (
            identity is not None
            and identity.at_top
            and is_text_art(logo)
        )
        self._add(
            "startup identity: the first screen shows a text-art logo of at "
            "least two rows above both versions",
            drawn,
            "expected a text-art logo drawn over at least two consecutive "
            "non-blank rows at the top of the first screen; the whole first "
            "screen: %s; the logo rows it shows are %s"
            % (
                _text(screen),
                " | ".join(repr(row) for row in logo) or "no logo row",
            ),
        )
        shown_client = identity.client_version if identity is not None else ""
        self._add(
            "startup identity: the version beside the client's label is the "
            "installed client's version",
            bool(shown_client) and shown_client == self.client_version,
            "the screen labels the client version %r; the installed client of "
            "this run reports %r as its own version"
            % (shown_client or "no version", self.client_version or "no version"),
        )
        shown_engine = identity.engine_version if identity is not None else ""
        self._add(
            "startup identity: the version beside the engine's label is the "
            "running engine's version",
            bool(shown_engine) and shown_engine == self.engine_version,
            "the screen labels the engine version %r; the engine running in "
            "this stack reports %r as its own version"
            % (shown_engine or "no version", self.engine_version or "no version"),
        )
        if identity is None:
            self._add(
                "startup identity: a selection over the startup identity block "
                "stays put and copies it",
                False,
                "the screen did not carry a labelled identity block to select: "
                + _text(screen),
            )
            return
        before = _text(screen)
        width = self.terminal.window.get_geometry().width - 3
        selected = self.terminal.select(
            (2, self.terminal.row_y(identity.first_row)),
            (width, self.terminal.row_y(identity.last_row)),
        )
        held = _text(selected)
        owned = self.terminal.owns("PRIMARY")
        self.terminal.point((width // 2, self.terminal.row_y(0)))
        kept = _text(self.terminal.selection("PRIMARY"))
        still = self.terminal.owns("PRIMARY")
        copied = self.terminal.copy()
        after = _text(self.terminal.screen())
        labelled = bool(
            CLIENT_VERSION_LABEL.search(held)
            and ENGINE_VERSION_LABEL.search(held)
        )
        self._add(
            "startup identity: a selection over the startup identity block "
            "stays put and copies it",
            labelled
            and owned
            and still
            and kept == held
            and _text(copied) == held
            and after == before,
            "a real pointer drag from row %d to row %d selected %r; after the "
            "release the terminal owned the selection: %s; after the pointer "
            "moved it still held it unchanged: %s; the copy holds %r; the "
            "screen was unchanged afterwards: %s"
            % (
                identity.first_row,
                identity.last_row,
                tail(held, 300),
                owned,
                still and kept == held,
                tail(copied, 300),
                after == before,
            ),
        )

    # -- the four screen regions on the live screen -----------------------
    def screen_regions(self) -> None:
        """The four regions are told apart by the colour the terminal draws.

        The colours are read from the terminal's own pixels, so the judgement
        is made on what the terminal displays for each region and not on a
        setting held inside the client. The border around the input window is
        read from the rows the terminal draws around the prompt.
        """

        screen = self._still(self.terminal)
        self.screen = screen
        self._locate_prompt()
        rows = screen_lines(screen)
        groups = region_rows(rows, self.prompt_row)
        identified = all(bool(indices) for indices in groups.values())
        self._add(
            "screen regions: the current project, the task list, the current "
            "work and the input window are identified on the live screen",
            identified,
            "the whole live screen: %s; the rows the screen itself labels as "
            "the four regions: %s"
            % (_text(screen), self._region_evidence(rows, groups)),
        )
        colours = {
            name: self.terminal.colour(indices) if indices else None
            for name, indices in groups.items()
        }
        self._add(
            "screen regions: the four regions are drawn in colours that differ "
            "from one another",
            region_colours_ok(colours),
            "the whole live screen: %s; the colour observed for each region: %s"
            % (_text(screen), self._colour_evidence(groups, colours)),
        )
        frame = groups["input window"]
        if frame:
            top = rows[frame[0]].strip()
            bottom = rows[frame[-1]].strip()
            sides = [rows[index].strip() for index in frame[1:-1]]
            enclosed = (
                top.startswith(INPUT_TOP_LEFT)
                and top.endswith(INPUT_TOP_RIGHT)
                and bottom.startswith(INPUT_BOTTOM_LEFT)
                and bottom.endswith(INPUT_BOTTOM_RIGHT)
                and bool(sides)
                and all(
                    row.startswith(INPUT_SIDE) and row.endswith(INPUT_SIDE)
                    for row in sides
                )
            )
        else:
            top = bottom = ""
            sides = []
            enclosed = False
        self._add(
            "screen regions: the input window is enclosed by a visible border",
            enclosed,
            "the whole live screen: %s; the input window is drawn as the top "
            "edge %r, the side rows %s and the bottom edge %r around the text "
            "at row %d"
            % (
                _text(screen),
                top or "no top edge",
                " | ".join(repr(row) for row in sides) or "no side row",
                bottom or "no bottom edge",
                self.prompt_row,
            ),
        )
        task_rows = groups["task list"]
        if task_rows and frame:
            width = self.terminal.window.get_geometry().width - 3
            start = task_rows[-1]
            selected = self.terminal.select(
                (2, self.terminal.row_y(start)),
                (width, self.terminal.row_y(self.prompt_row)),
            )
            held = _text(selected)
            owned = self.terminal.owns("PRIMARY")
            self.terminal.point((width // 2, self.terminal.row_y(0)))
            kept = _text(self.terminal.selection("PRIMARY"))
            still = self.terminal.owns("PRIMARY")
            copied = self.terminal.copy()
            crossed = (
                rows[start].strip() in held
                and rows[frame[0]].strip() in held
            )
            self._add(
                "screen regions: a selection crossing a section border stays "
                "put and copies it",
                crossed
                and owned
                and still
                and kept == held
                and _text(copied) == held,
                "a real pointer drag from the task row %d across the input "
                "window's top border at row %d to the prompt selected %r; after "
                "the release the terminal owned the selection: %s and still "
                "held it after the pointer moved: %s; the copy holds %r"
                % (
                    start,
                    frame[0],
                    tail(held, 300),
                    owned,
                    still and kept == held,
                    tail(copied, 300),
                ),
            )
        else:
            self._add(
                "screen regions: a selection crossing a section border stays "
                "put and copies it",
                False,
                "the task row or the bordered input window was not on the "
                "screen, so a selection crossing that border could not be "
                "made: " + _text(screen),
            )

    @staticmethod
    def _region_evidence(
        rows: Sequence[str], groups: dict[str, list[int]]
    ) -> str:
        """The rows identified as each region, as the screen draws them."""

        parts = []
        for name, indices in groups.items():
            shown = " | ".join(
                "%d: %s" % (index, rows[index].strip()) for index in indices
            )
            parts.append("%s -> %s" % (name, shown or "no row"))
        return "; ".join(parts)

    @staticmethod
    def _colour_evidence(
        groups: dict[str, list[int]],
        colours: dict[str, tuple[int, int, int] | None],
    ) -> str:
        """The colour observed for each identified region."""

        parts = []
        for name, indices in groups.items():
            colour = colours.get(name)
            parts.append(
                "%s at row(s) %s -> %s"
                % (
                    name,
                    ", ".join(str(index) for index in indices) or "no row",
                    colour_name(colour) if colour is not None else "not observed",
                )
            )
        return "; ".join(parts)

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
        """A session started in the other project's repository names its work.

        The session is started in that project's own repository, the way the
        owner opens it, so the folder and the engine's session name the same
        project and the screen can only show that project's work.
        """

        self._select(self.fixture.other, self.work_values)
        try:
            screen = self._second_session(
                self.work_values, self.fixture.other_repo
            )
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
    def _park_work(self) -> list[tuple[ProjectLayout, str, str]]:
        """Finish the fixtures' live work so no project holds any of it.

        The engine names the project whose work it would advance, so a session
        can only open with no project while no fixture holds live work. Every
        parked task is put back with the status it had, through the task store.
        """

        parked: list[tuple[ProjectLayout, str, str]] = []
        layouts = (self.fixture.selected_layout, self.fixture.other_layout)
        for layout in layouts:
            for task in list_tasks(layout):
                status = str(task.get("status") or "")
                if status not in ("running", "review", "pending"):
                    continue
                parked.append((layout, str(task["id"]), status))
                update_task(
                    layout,
                    str(task["id"]),
                    status="cancelled" if status == "pending" else "done",
                )
        return parked

    @staticmethod
    def _restore_work(
        parked: Sequence[tuple[ProjectLayout, str, str]],
    ) -> None:
        """Put the parked tasks back with the status each one held."""

        for layout, task_id, status in parked:
            update_task(layout, task_id, status=status)

    def _park_releases(
        self,
    ) -> list[tuple[ProjectLayout, dict[str, Any], str]]:
        """Stop the fixtures' unfinished releases so none is being worked on."""

        parked: list[tuple[ProjectLayout, dict[str, Any], str]] = []
        for layout in (
            self.fixture.selected_layout,
            self.fixture.other_layout,
        ):
            for release in list_releases(layout):
                status = str(release.get("status") or "")
                if status in TERMINAL_RELEASE_STATUSES:
                    continue
                parked.append((layout, release, status))
                release["status"] = "cancelled"
                save_release(layout, release)
        return parked

    @staticmethod
    def _restore_releases(
        parked: Sequence[tuple[ProjectLayout, dict[str, Any], str]],
    ) -> None:
        """Put the parked releases back with the status each one held."""

        for layout, release, status in parked:
            release["status"] = status
            save_release(layout, release)

    def _start_engine_release(self) -> dict[str, Any]:
        """Record the release whose work the engine does in the next step."""

        project = self.fixture.ledger.get_project(self.fixture.selected)
        if project is None:
            raise GateError(
                "the selected project is missing from the ledger"
            )
        release = plan_release(
            self.fixture.selected_layout,
            project,
            ENGINE_RELEASE_ID,
            ENGINE_RELEASE_TITLE,
            ENGINE_RELEASE_REQUEST,
            "minor",
            [],
        )
        release["status"] = "running"
        save_release(self.fixture.selected_layout, release)
        return release

    def _end_release(self, release: dict[str, Any]) -> None:
        """Stop the release the inherited-project step established."""

        release["status"] = "released"
        save_release(self.fixture.selected_layout, release)

    def no_project(self) -> None:
        """With no project selected the session says so and names no task."""

        # Neither the engine's own session nor a client home of its own has a
        # project selected and the session is started outside every attached
        # repository, so neither rule can yield a project. The fixtures' live
        # work and their unfinished releases are parked, so the engine names
        # no project either.
        parked = self._park_work()
        releases = self._park_releases()
        clear_session_project(self.fixture.ledger)
        try:
            engine_active = active_project_of(
                Path(self.values["FORGEL_ENGINE"]), self.values
            )
            screen = self._second_session(
                self._client_home("unselected"), self.fixture.neutral
            )
        finally:
            set_session_project(
                self.fixture.ledger, None, self.fixture.selected
            )
            self._restore_releases(releases)
            self._restore_work(parked)
        self._add(
            "active project: while no fixture holds work the engine reports "
            "no project of its own",
            engine_active == "",
            "expected the engine to name no project while every fixture task "
            "and release was parked; it named %r"
            % (engine_active or "no project"),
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

    # -- the active project taken from the startup folder ------------------
    def folder_project(self) -> None:
        """Started inside the selected project's repository, with no manual step.

        The engine's own session is held on the other project while the client
        is started in a folder of the selected project, so only the folder can
        name the selected project. The screen must name it as the active one
        and say where it came from.
        """

        wanted = (self.fixture.selected, SELECTED_PROJECT)
        unwanted = (self.fixture.other, OTHER_PROJECT)
        self._select(self.fixture.other, self.work_values)
        try:
            screen = self._second_session(
                self._client_home("by-folder"), self.repo
            )
        finally:
            self._select(self.fixture.selected, self.work_values)
        rows = self._project_rows(screen)
        named = [row for row in rows if self._names(row, wanted)]
        leaked = [row for row in rows if self._names(row, unwanted)]
        origins = [project_origin(row) for row in named]
        self._add(
            "active project: a session started inside a repository attached to "
            "a project shows that project as active with no manual step",
            bool(named) and not leaked,
            "expected %r to be the active project in a session started in its "
            "own repository, while the engine's session held %r; the rows that "
            "state a project are: %s"
            % (
                SELECTED_PROJECT,
                OTHER_PROJECT,
                " | ".join(row.strip() for row in rows) or "no such row",
            ),
        )
        self._add(
            "active project: the screen says the active project was taken from "
            "the startup folder",
            "folder" in origins,
            "expected the row naming %r to state that the startup folder "
            "determined it; the rows that state a project, with the source "
            "each states, are: %s"
            % (
                SELECTED_PROJECT,
                " | ".join(
                    "%s [%s]" % (row.strip(), project_origin(row))
                    for row in named
                )
                or "no such row",
            ),
        )

    # -- the active project inherited from the engine ----------------------
    def engine_project(self) -> None:
        """Started where no attached repository exists while release work runs.

        The engine's own session is on the selected project, every fixture task
        is parked and the selected project's release is in progress, so the
        engine is working on that project without a running task. The client is
        started in a folder that belongs to none, so only the engine can name a
        project. The screen must name it and say it was inherited.
        """

        wanted = (self.fixture.selected, SELECTED_PROJECT)
        unwanted = (self.fixture.other, OTHER_PROJECT)
        parked = self._park_work()
        releases = self._park_releases()
        release: dict[str, Any] | None = None
        try:
            release = self._start_engine_release()
            set_session_project(
                self.fixture.ledger, None, self.fixture.selected
            )
            engine_active = active_project_of(
                Path(self.values["FORGEL_ENGINE"]), self.values
            )
            screen = self._second_session(
                self._client_home("by-engine"), self.fixture.neutral
            )
        finally:
            if release is not None:
                self._end_release(release)
            self._restore_releases(releases)
            self._restore_work(parked)
        self._add(
            "active project: the engine reports the project whose release it "
            "is working on while no task runs",
            engine_active == self.fixture.selected,
            "every fixture task was parked and %r's release was in progress; "
            "expected the engine to name %r, it named %r"
            % (
                SELECTED_PROJECT,
                self.fixture.selected,
                engine_active or "no project",
            ),
        )
        rows = self._project_rows(screen)
        named = [row for row in rows if self._names(row, wanted)]
        leaked = [row for row in rows if self._names(row, unwanted)]
        origins = [project_origin(row) for row in named]
        self._add(
            "active project: a session started where no attached repository "
            "exists shows the project the engine is working on",
            bool(named) and not leaked,
            "expected %r, the project whose release the engine was working on "
            "with every task parked, in a session started in a folder that "
            "belongs to none; the rows that state a project are: %s"
            % (
                SELECTED_PROJECT,
                " | ".join(row.strip() for row in rows) or "no such row",
            ),
        )
        self._add(
            "active project: the screen says the active project was inherited "
            "from the engine",
            "engine" in origins,
            "expected the row naming %r to state that the engine's current "
            "project determined it; the rows that state a project, with the "
            "source each states, are: %s"
            % (
                SELECTED_PROJECT,
                " | ".join(
                    "%s [%s]" % (row.strip(), project_origin(row))
                    for row in named
                )
                or "no such row",
            ),
        )

    # -- 6. the work and the release moving while the engine works ---------
    def _plan_release(self) -> dict[str, Any]:
        """Record the release the project runs, through the release train."""

        project = self.fixture.ledger.get_project(self.fixture.selected)
        if project is None:
            raise GateError(
                "the selected project is missing from the ledger"
            )
        return plan_release(
            self.fixture.selected_layout,
            project,
            LIVE_RELEASE_ID,
            LIVE_RELEASE_TITLE,
            LIVE_RELEASE_REQUEST,
            "minor",
            [],
        )

    def _stage_release(self, release: dict[str, Any], stage: str) -> None:
        """Move the recorded release to one of its stages."""

        release["status"] = stage
        save_release(self.fixture.selected_layout, release)

    @staticmethod
    def _last_release_stage(screen: str) -> str:
        """The stage the newest release row of a screen names."""

        stages = [
            release_stage(row) for row in screen_lines(screen)
        ]
        stages = [stage for stage in stages if stage]
        return stages[-1] if stages else ""

    @staticmethod
    def _state_row(screen: str) -> str:
        """The newest state row the session drew."""

        rows = [row for row in screen_lines(screen) if WORK_ROW.match(row)]
        return rows[-1] if rows else ""

    def _work_now(self) -> tuple[dict[str, Any], dict[str, str]]:
        """The selected project's work as the engine records it right now."""

        tasks_list = list_tasks(self.fixture.selected_layout)
        ids = {
            str(task.get("title") or ""): str(task.get("id") or "")
            for task in tasks_list
        }
        finished = tuple(
            str(task.get("title") or "")
            for task in tasks_list
            if str(task.get("status") or "") in ("done", "accepted")
        )
        running = next(
            (
                str(task.get("title") or "")
                for task in tasks_list
                if str(task.get("status") or "") == "running"
            ),
            "",
        )
        queued = tuple(
            str(task.get("title") or "")
            for task in tasks_list
            if str(task.get("status") or "") == "pending"
        )
        return (
            {"finished": finished, "running": running, "queued": queued},
            ids,
        )

    def _frame_rows(self) -> list[str]:
        """The text rows the input window currently holds.

        The rows are the one the prompt stands in and the wrapped rows below
        it, read from the screen down to the window's bottom edge.
        """

        rows = screen_lines(self.screen)
        collected: list[str] = []
        for row in rows[self.prompt_row :]:
            text = row.strip()
            if not text or INPUT_SIDE not in text:
                break
            if all(character in BORDER_CHARS for character in text):
                break
            collected.append(row)
        return collected

    def live_progress(self) -> None:
        """A sent message shows the work in progress, moving and settling.

        The answer of the message is held while the project's recorded work
        moves, so the session is working for as long as the movement takes.
        The section is read while the request runs, after it ends and again
        when the release moves on, so the work is judged as it is drawn.
        """

        terminal = self.terminal
        self._settled()
        release = self._plan_release()
        before = self._area(self.screen)
        before_place = self._place(before, self.prompt_row)
        work, ids = self._work_now()
        if not work["running"] or not work["queued"]:
            raise GateError(
                "the selected project holds no work to show while the "
                "session works: %r" % (work,)
            )
        moved = moved_work(work)
        wanted, wanted_counts = expected_state(moved)
        moment = "2026-01-01T00:30:00+00:00"
        self._ask(LIVE_MESSAGE)
        working = terminal.wait_for(
            lambda value: WORKING in value, timeout=SEND_TIMEOUT
        )
        self.screen = working
        self._locate_prompt()
        running = work["running"]
        self._add(
            "live progress: sending a task shows the work in progress while "
            "the engine works",
            WORKING in working
            and bool(self._rows_naming(working, (running,))),
            "expected the session to show that it is working and to name the "
            "task in progress %r; the screen shows: %s"
            % (running, tail(working, 700)),
        )
        self._stage_release(release, "running")
        update_task(
            self.fixture.selected_layout,
            ids[running],
            status="done",
            finished_at=moment,
        )
        update_task(
            self.fixture.selected_layout,
            ids[moved["running"]],
            status="running",
            started_at=moment,
        )
        followed = terminal.wait_for(
            lambda value: wanted
            <= self._named(self._area(value), self.selected_tokens),
            timeout=MOVEMENT_TIMEOUT,
        )
        self.screen = followed
        self._locate_prompt()
        rows = self._area(followed)
        named = self._named(rows, self.selected_tokens)
        counts = self._counts(rows)
        self._add(
            "live progress: the work shown keeps moving while the engine works",
            bool(rows)
            and len(rows) <= 2
            and named == wanted
            and wanted_counts <= counts,
            "the task in progress finished and the next queued task started "
            "while the request was still running; expected %s with the numbers "
            "%s; the area names %s and states %s: %s"
            % (
                ", ".join(sorted(wanted)),
                ", ".join(sorted(wanted_counts)),
                ", ".join(sorted(named)) or "no task",
                ", ".join(sorted(counts)) or "no number",
                self._shown(rows) or "no such row",
            ),
        )
        answered = self._wait(LIVE_ANSWER, timeout=SEND_TIMEOUT + LIVE_HOLD)
        state = self._state_row(answered)
        self._add(
            "live progress: the session settles on the answer once the work "
            "ends",
            PROMPT in answered
            and LIVE_ANSWER in answered
            and "working" not in state.casefold(),
            "after the work ended the session drew its prompt again, showed "
            "the answer and its newest state row no longer says it is working; "
            "that row is %r and the screen shows: %s"
            % (state.strip(), tail(answered, 500)),
        )
        settled = self._settled()
        stage = self._last_release_stage(settled)
        rows = self._area(settled)
        self._add(
            "live progress: the visible progress names the release the engine "
            "is running with its current stage",
            stage == "running",
            "expected the release row to name the stage the release record "
            "holds (%r); the newest release row states %r; the screen shows: %s"
            % ("running", stage or "nothing", tail(settled, 600)),
        )
        self._add(
            "live progress: the running work stays in one compact area that "
            "moved in place",
            bool(rows)
            and len(rows) <= 2
            and self._contiguous(rows)
            and self._place(rows, self.prompt_row) == before_place,
            "expected the work in no more than two rows, drawn as one block, "
            "in the place it held before the work moved; the rows naming a "
            "task sit at %s, they sat at %s, and the area holds: %s"
            % (
                self._place(rows, self.prompt_row),
                before_place,
                self._shown(rows) or "no such row",
            ),
        )
        self._stage_release(release, "finalizing")
        self._ask(MESSAGE)
        self._wait(ANSWER, timeout=SEND_TIMEOUT)
        settled = self._settled()
        moved_stage = self._last_release_stage(settled)
        self._add(
            "live progress: the release stage named follows the release while "
            "it runs",
            moved_stage == "finalizing",
            "the release moved from %r to %r while the session stayed open; "
            "the newest release row states %r; the screen shows: %s"
            % (
                "running",
                "finalizing",
                moved_stage or "nothing",
                tail(settled, 600),
            ),
        )
        self._stage_release(release, "released")

    # -- 7. a long message wrapped over several rows -----------------------
    def long_line(self) -> None:
        """A message that wraps over several rows is navigated with Up and Down.

        The caret starts at the end of the typed message. Up then walks it to
        the beginning of the first row and Down back to the end of the last,
        and a row between them is reached and edited; every marker is read from
        what the input window draws, so the judgement is made on the caret the
        terminal shows rather than on a setting of the session.
        """

        terminal = self.terminal
        self._settled()
        terminal.kill_line()
        self._send(LONG_LINE)
        time.sleep(0.4)
        screen = self._read()
        drawn = self._frame_rows()
        wrapped = [row for row in drawn if row.strip()]
        plain = "".join(LONG_LINE.split())
        self._add(
            "long line: a message longer than one row wraps over several rows "
            "of the input window",
            len(wrapped) >= 3 and composed_text(drawn) == plain,
            "expected the %d-character message over at least three rows and "
            "nothing added or lost; the input window holds: %s; the prompt row "
            "is %d of %d rows; the screen shows: %s"
            % (
                len(LONG_LINE),
                self._shown(list(enumerate(drawn))) or "no row",
                self.prompt_row,
                len(screen_lines(screen)),
                tail(screen, 500),
            ),
        )
        for _ in range(12):
            terminal.press("Up")
        time.sleep(0.2)
        terminal.press(LONG_MARK)
        time.sleep(0.4)
        self._read()
        text = composed_text(self._frame_rows())
        at_start = text.startswith(LONG_MARK) and text[1:] == plain
        self._add(
            "long line: Up moves the caret to the beginning of the wrapped "
            "message",
            at_start,
            "after Up the first character typed belongs at the beginning of "
            "the message and the rest is unchanged: %s; the input window "
            "holds: %s"
            % (
                at_start,
                self._shown(list(enumerate(self._frame_rows()))) or "no row",
            ),
        )
        for _ in range(12):
            terminal.press("Down")
        time.sleep(0.2)
        terminal.press(LONG_MARK)
        time.sleep(0.4)
        self._read()
        text = composed_text(self._frame_rows())
        at_end = (
            text.startswith(LONG_MARK)
            and text.endswith(LONG_MARK)
            and text[1:-1] == plain
        )
        self._add(
            "long line: Down moves the caret to the end of the wrapped message",
            at_end,
            "after Down the next character typed belongs at the end of the "
            "message and the text before it is unchanged: %s; the input window "
            "holds: %s"
            % (at_end, self._shown(list(enumerate(self._frame_rows())))),
        )
        for _ in range(12):
            terminal.press("Up")
        terminal.press("Down")
        terminal.press("Down")
        time.sleep(0.2)
        terminal.press(LONG_MARK)
        time.sleep(0.4)
        self._read()
        text = composed_text(self._frame_rows())
        marks = [index for index, char in enumerate(text) if char == LONG_MARK]
        inside = (
            len(marks) == 3
            and marks[0] == 0
            and marks[-1] == len(text) - 1
            and 0 < marks[1] < len(text) - 1
            and text.replace(LONG_MARK, "") == plain
        )
        self._add(
            "long line: a row between the first and the last is reached and "
            "edited",
            inside,
            "expected a third marker inside the message with the text whole and "
            "the other two markers at its ends; the markers sit at %s and the "
            "window holds: %s"
            % (
                marks,
                self._shown(list(enumerate(self._frame_rows()))),
            ),
        )
        for _ in range(12):
            terminal.press("Down")
        time.sleep(0.2)
        terminal.kill_line()
        time.sleep(0.3)
        self._read()
        self._add(
            "long line: the message is cleared again for the next message",
            not composed_text(self._frame_rows()),
            "after clearing the line the input window holds: %s"
            % (self._shown(list(enumerate(self._frame_rows()))) or "no row"),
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
        """The project was picked through the client; resume continues it.

        The session was started on the project the owner picked with the
        client's own interface, and an earlier exchange of that session is
        already on the record. Typing ``resume`` must continue that project's
        session rather than answer the request as unusable, start a fresh one
        or use another project's; the answer names the picked project and the
        engine's session still holds it. What the resumed session then does
        with the earlier conversation is judged in the continuing step.
        """

        self.terminal.kill_line()
        self._send(COMMAND)
        self.terminal.press("Return")
        screen = self._wait(COMMAND_ANSWER)
        invalid = answered_as_invalid_request(screen)
        self._add(
            "command: a command typed at the prompt is carried out",
            COMMAND_ANSWER in screen and not invalid,
            "the terminal shows the engine's answer: " + tail(screen, 500),
        )
        answer_row = row_with(screen, COMMAND_ANSWER)
        self._add(
            "command: resume after picking a project through the client "
            "continues that project's session",
            bool(answer_row)
            and not invalid
            and SELECTED_PROJECT in answer_row,
            "expected the resume answer to name the picked project %r and "
            "never be refused as unusable; the resume row is %r: %s"
            % (SELECTED_PROJECT, answer_row.strip(), tail(screen, 500)),
        )
        continued = session_project_of(
            Path(self.values["FORGEL_ENGINE"]), self.values
        )
        self._add(
            "command: the picked project stays the engine's session after "
            "resuming",
            continued == self.fixture.selected,
            "expected the engine's session to continue %r; it holds %r"
            % (self.fixture.selected, continued or "no project"),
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
        if not found:
            # The text the pointer selects is an answer the session has
            # already given, so a run whose steps start here asks the session
            # for one through its own interface first.
            self._scroll_home()
            self._ask(MESSAGE)
            self._wait(ANSWER)
            self._ready()
            found, screen, turns = self._scroll_until(ANSWER)
        if found and turns == 0:
            # The answer is on the live view, where the session is still
            # finishing its own drawing. The rows a selection has to leave
            # untouched are the rows once it rests.
            screen = self._still(self.terminal)
            self.screen = screen
            self._locate_prompt()
            found = ANSWER in screen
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
    def _compose_lines(self, text: str) -> list[str]:
        """Write a message over its lines and return the rows it is drawn in.

        The message is written once, exactly as it is meant, and the rows the
        input window draws are returned unchanged for the caller to judge. A
        keystroke the session loses is never typed again for it, so the caller
        sees the loss instead of a second attempt hiding it.
        """

        self._settled()
        for _line in range(len(text.split("\n")) + 1):
            self.terminal.kill_line()
        time.sleep(0.2)
        self._read()
        for index, part in enumerate(text.split("\n")):
            if index:
                self.terminal.newline()
            self._send(part)
        time.sleep(0.3)
        self._read()
        return self._frame_rows()

    def multi_line(self) -> None:
        """Write a message over three lines, read it back, then send it."""

        expected = MULTI_LINE.split("\n")
        held = window_lines(self._compose_lines(MULTI_LINE))
        self._add(
            "multi-line input: the message is written over the rows of the "
            "input window before it is sent",
            held == expected,
            "expected the %d-character message over %d rows of the input "
            "window exactly as typed, with nothing added or lost: %s; the "
            "window held: %s"
            % (
                len(MULTI_LINE),
                len(expected),
                self._shown(list(enumerate(expected))),
                self._shown(list(enumerate(held))) or "no row",
            ),
        )
        self.terminal.press("Return")
        # The step before this one answers a decision, so the session may be
        # busy for longer than the standard wait before it draws the answer of
        # the next message. The answer is awaited with room for that; what the
        # wait observed is the evidence, and a message that never arrives still
        # fails this step.
        screen = self._wait(MULTI_LINE_ANSWER, timeout=SEND_TIMEOUT + 150)
        whole = self.bridge.said(MULTI_LINE)
        self._add(
            "multi-line input: a message of several lines reaches the engine whole",
            bool(whole) and MULTI_LINE_ANSWER in screen,
            "the input window held the lines %r; the model service received "
            "the %d-character message with its line breaks intact (%d "
            "time(s)); the terminal shows: %s"
            % (
                held,
                len(MULTI_LINE),
                len(whole),
                tail(screen, 400),
            ),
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

        self._compose_lines(MULTI_COMPOSED)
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
        if not reached:
            # The earlier output it scrolls back through is a long answer the
            # session has already written, so a run whose steps start here
            # asks the session for one through its own interface first.
            self._scroll_home()
            self._ask(LONG_MESSAGE)
            self._wait("Report end.", timeout=180)
            self._ready()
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
        continued = session_project_of(
            Path(self.values["FORGEL_ENGINE"]), self.values
        )
        self._add(
            "continued conversation: the resumed session is still the picked "
            "project's and still carries its earlier conversation",
            continued == self.fixture.selected and earlier,
            "expected the session of %r with its earlier conversation; the "
            "engine's session holds %r and the request carried earlier turns: "
            "%s; the terminal shows: %s"
            % (
                self.fixture.selected,
                continued or "no project",
                earlier,
                tail(screen, 500),
            ),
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
        client_version = client_version_of(version)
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
            LIVE_MESSAGE: LIVE_HOLD,
        }
        bridge.start()
        engine = engine_wrapper(home)
        values = environment(home, engine, launcher)
        engine_version = engine_version_of(engine, values)
        add(
            checks,
            "identity source: the installed client and the running engine report "
            "their own versions",
            bool(client_version and engine_version),
            "the installed client reports %r and the engine running in this "
            "stack reports %r"
            % (
                client_version or "no version",
                engine_version or "no version",
            ),
        )
        # The owner picks the project through the client's own interface, and
        # the terminal session that follows starts on that pick.
        selected = subprocess.run(
            [str(launcher), "use", fixture.selected, "--json"],
            env=values,
            capture_output=True,
            text=True,
            timeout=180,
            check=False,
        )
        if selected.returncode != 0:
            raise GateError(
                "the installed client did not select the prepared project: "
                + tail(selected.stdout + selected.stderr)
            )
        picked = session_project_of(engine, values)
        add(
            checks,
            "project pick: the project is picked through the client's own "
            "interface and is the engine's session",
            picked == fixture.selected,
            "the client reported %r; the engine's session holds %r, expected %r"
            % (
                tail(selected.stdout + selected.stderr, 300),
                picked or "no project",
                fixture.selected,
            ),
        )
        display = display_number()
        terminal = Terminal(
            [str(launcher)], fixture.repo, values, display, 100, 30
        )
        steps = Steps(
            checks,
            terminal,
            fixture,
            bridge,
            launcher,
            values,
            display,
            client_version,
            engine_version,
        )
        steps.start()
        sequence = [
            ("startup_identity", steps.startup_identity),
            ("screen_regions", steps.screen_regions),
            ("work_state", steps.work_state),
            ("work_movement", steps.work_movement),
            ("other_project", steps.other_project),
            ("folder_project", steps.folder_project),
            ("engine_project", steps.engine_project),
            ("no_project", steps.no_project),
            ("live_progress", steps.live_progress),
            ("long_line", steps.long_line),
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
