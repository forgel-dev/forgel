#!/usr/bin/env python3
"""One interactive session that proves the release behaviour end to end.

The driver is a plain program. It runs the real ``forgel live`` session as its
own child process on a real terminal device, with a real project behind it, and
the real runtime loop in a second child process. The external model's answers
are supplied through the engine's file bridge, so the run is offline; everything
the engine does with those answers is the engine's own.

The session exercises, in order and as separately judged steps: a large product
request answered with a sizing statement before any plan exists, the roadmap of
its later releases and a plan confined to the first one, with the plan and the
release audit of that release working from its own bounded scope and the
roadmap; the release worked by
the runtime while the session stays open; a message written while a task is
being worked, taken up by the daemon after the single step in progress while
the task is still running, answered there and followed by the task resuming
from the step it reached; a status question and a question about the
order in which control passes between agents, answered from the state the engine
held at the moment of the answer; each of the plan's three tasks worked to
completion through its own checks and its independent review, the release still
running after the second and taking up the third; the owner's requests to cancel
a task, to change a task's requirements, to move a roadmap item to a later
release, to replan the release and to stop it, each carried out and stated as
such; and two compact requests, one of them bundling several unrelated
features, each sized as one release.

Every judged step names what was expected and what was observed. A step that
cannot be exercised counts as a failure, never as a skip, and one failed step
leaves the session's result red.
"""

from __future__ import annotations

import codecs
import hashlib
import json
import os
import pty
import queue
import re
import shlex
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
import traceback
import tty
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from forgel import (  # noqa: E402
    forwarding,
    product as product_layer,
    release_train,
    specs,
    tasks,
)
from forgel import transcripts  # noqa: E402
from forgel.adopt import adopt_repository  # noqa: E402
from forgel.config import Settings  # noqa: E402
from forgel.control import set_paused  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from forgel.ledger import Ledger  # noqa: E402
from forgel.project_config import render_project_config  # noqa: E402
from forgel.runtime_model import PROCESS  # noqa: E402
from gate_report import tail  # noqa: E402
from run_resources import keep_run_marker  # noqa: E402
from tests.install_channel import DistributionChannel  # noqa: E402
import scenario_progress  # noqa: E402

TASKS_DIR = "docs/program/tasks"
RELEASES_DIR = "docs/program/releases"
PRODUCT_FILE = "docs/program/product.json"

# The fixture's own contract: how it is prepared and exercised end to end.
PREPARE = 'python -c "print(\'prepared\')"'
EXERCISE = 'python -c "print(\'e2e\')"'

LARGE_REQUEST = (
    "I want three large capabilities added to the tool, one after another.\n"
    "\n"
    "First, a command palette: every command the tool has must be listable and "
    "runnable from one palette, with a keybinding editor beside it.\n"
    "Second, a plugin marketplace: plugins are found, installed, updated and "
    "removed from inside the tool, each with a review page.\n"
    "Third, a sync service: settings and plugins stay in step across the "
    "owner's machines, with an offline queue.\n"
    "\n"
    "Each of these is a large piece of work on its own and may take many "
    "iterations."
)
COMPACT_REQUEST = "Add a --version flag that prints the tool's version."
MULTI_REQUEST = (
    "Three small, unrelated things: add a --version flag, add a --quiet flag, "
    "and print a usage example on --help."
)
STATUS_REQUEST = "Where does the work stand right now, and what comes next?"
CONTROL_REQUEST = "In which order does control pass between the agents today?"
CANCEL_REQUEST = "Drop the task that is running now; it should not be worked."
RESPEC_TASK_REQUEST = (
    "Change the keybinding task: the palette must also show the keybinding of "
    "every command."
)
MOVE_REQUEST = (
    "Move the review page for every plugin to the sync release; it belongs "
    "there."
)
REPLAN_REQUEST = (
    "Replan this release with one more feature: a recent-commands list at the "
    "top of the palette."
)
STOP_REQUEST = "Stop this release; I want to decide how to continue later."
CONFINED_REPLAN_REQUEST = (
    "Replan this release with one more requirement: show the ten most recent "
    "commands above the palette list."
)
CONFINED_REPLAN_ADDED = (
    "show the ten most recent commands above the palette list"
)
CONFINED_REPLAN_OLD_TITLE = "Add the command palette"
CONFINED_REPLAN_OLD_REQUEST = (
    "Add a command palette that lists and runs every command."
)
CONFINED_REPLAN_PLAN_ADDED_TITLE = "Show the recent commands in the palette"
CONFINED_REPLAN_SIZING = {
    "sizing": {
        "kind": "several_releases",
        "releases": [
            {
                "title": "Replanned palette first",
                "functionality": CONFINED_REPLAN_ADDED,
            },
            {
                "title": "Replanned palette later",
                "functionality": "A later release sized during the replan.",
            },
        ],
    },
    "reason": "The replan sized the owner's added requirement.",
}
CONFINED_REFRESHED_REQUEST = {
    "title": "The command palette with the recent commands",
    "summary": CONFINED_REPLAN_REQUEST,
    "product_intent": (
        "Keep the release's own scope and the owner's added requirement."
    ),
    "user_experience": (
        "The palette shows the ten most recent commands above its list."
    ),
    "goals": [
        "The palette lists and runs every command.",
        CONFINED_REPLAN_ADDED,
    ],
    "non_goals": [],
    "requirements": [
        "The palette lists and runs every command.",
        CONFINED_REPLAN_ADDED,
    ],
    "acceptance": [CONFINED_REPLAN_ADDED],
    "constraints": [],
    "assumptions": [],
    "user_decisions": [],
    "risks": [],
    "open_questions": [],
}


FIRST_RELEASE = {
    "title": "Add the command palette",
    "functionality": (
        "A palette that lists every command and runs the chosen one; a "
        "keybinding editor beside it"
    ),
}
SECOND_RELEASE = {
    "title": "Add the plugin marketplace",
    "functionality": (
        "A marketplace that finds, installs and updates plugins; a review "
        "page for every plugin"
    ),
}
THIRD_RELEASE = {
    "title": "Add the sync service",
    "functionality": (
        "A sync service that keeps settings and plugins in step across "
        "machines; an offline queue"
    ),
}
MOVE_PIECE = "a review page for every plugin"
ADDED_FEATURE = "a recent-commands list at the top of the palette"
RESPEC_CHANGE = (
    "The palette must also show the keybinding of every command."
)

SIZING_SPLIT = {
    "sizing": {
        "kind": "several_releases",
        "releases": [FIRST_RELEASE, SECOND_RELEASE, THIRD_RELEASE],
    },
    "reason": "Three large pieces of work, each needing several iterations.",
}
SIZING_COMPACT = {
    "sizing": {
        "kind": "one_release",
        "releases": [
            {
                "title": COMPACT_REQUEST,
                "functionality": "A --version flag that prints the version.",
            }
        ],
    },
    "reason": "One small change.",
}
SIZING_MULTI = {
    "sizing": {
        "kind": "one_release",
        "releases": [
            {
                "title": MULTI_REQUEST,
                "functionality": "Three small flags and a usage example.",
            }
        ],
    },
    "reason": "Three compact features that fit one release together.",
}
# The three tasks the first release is planned with, in the order the plan
# records them. The first two ask for work different from each other and from
# the third, which adds the help screen telling the owner what every command
# does. Each entry is what the model answers for that task's work: its own
# file, its own summary and the checks that task runs.
PLANNED = (
    {
        "title": "Add the command palette",
        "request": "List and run every command from one palette.",
        "file": "palette.py",
        "content": "COMMANDS = ['open', 'save']\n",
        "summary": "Added the command palette.",
    },
    {
        "title": "Add the keybinding editor",
        "request": "Edit the keybinding of every command.",
        "file": "keybindings.py",
        "content": "KEYBINDINGS = {'open': 'ctrl+o'}\n",
        "summary": "Added the keybinding editor.",
    },
    {
        "title": "Add the help screen",
        "request": "Show what every command does.",
        "file": "help.py",
        "content": "HELP = {'open': 'Open a file'}\n",
        "summary": "Added the help screen.",
    },
)
TASK_TEST_COMMAND = ["python", "-c", "print('ok')"]
# The release states in which a release is finished instead of going on.
ENDED_RELEASE_STATUSES = {"released", "tagged", "stopped", "cancelled"}
FIRST_PLAN = {
    "notes": "The first release of a split request.",
    "repositories": [],
    "tasks": [
        {
            "title": item["title"],
            "summary": item["request"],
            "repo_id": "main",
            "depends_on": [],
        }
        for item in PLANNED
    ],
}
REPLAN_PLAN = {
    "notes": "The same release with the owner's added feature.",
    "repositories": [],
    "tasks": [
        {
            "title": "Add the command palette",
            "summary": "List and run every command from one palette.",
            "repo_id": "main",
            "depends_on": [],
        },
        {
            "title": "Add the recent-commands list",
            "summary": "Keep the recently run commands at the top of the palette.",
            "repo_id": "main",
            "depends_on": [],
        },
    ],
}
COMPACT_PLAN = {
    "notes": "One small task.",
    "repositories": [],
    "tasks": [
        {
            "title": "Add the --version flag",
            "summary": "Print the tool's version.",
            "repo_id": "main",
            "depends_on": [],
        }
    ],
}
MULTI_PLAN = {
    "notes": "Three small flags in one task.",
    "repositories": [],
    "tasks": [
        {
            "title": "Add the small flags",
            "summary": "Add --version, --quiet and a usage example.",
            "repo_id": "main",
            "depends_on": [],
        }
    ],
}
RELEASE_REVIEW = {"sufficient": True, "findings": [], "coverage": []}
REFRESHED_REQUEST = {
    "title": "The tool's command palette and later releases",
    "summary": LARGE_REQUEST,
    "product_intent": "One release at a time, in the order the owner gave.",
    "user_experience": (
        "The owner sees one release planned and the rest kept on the roadmap."
    ),
    "goals": [FIRST_RELEASE["functionality"]],
    "non_goals": [],
    "requirements": [FIRST_RELEASE["functionality"], ADDED_FEATURE],
    "acceptance": [FIRST_RELEASE["functionality"]],
    "constraints": [],
    "assumptions": [],
    "user_decisions": [],
    "risks": [],
    "open_questions": [],
}

CLASSIFY_MARKER = "You classify the owner's message"
AGENT_MARKER = "You are Forgel's project agent for exactly one project."
NARRATE_MARKER = "The runtime executed these actions"
PRODUCT_MARKER = "You are the product agent. You maintain the project's"
SIZING_MARKER = "You are the product agent sizing one new product request"
PLANNER_MARKER = "You are Forgel's planner for exactly one project."
SPEC_MARKER = "You are Forgel's requirements writer for exactly one"
GATE_MARKER = "You are Forgel's release requirements gate"
CODING_MARKER = "You are Forgel's coding agent for exactly one repository."
REVIEW_MARKER = "You are an independent reviewer."
VERDICT_GATE_MARKER = "You review one returned task review verdict"
COMPLETION_MARKER = "You are the completion step, not the coding agent"
AUDIT_MARKER = "You audit a completed release before it is published."
AUDIT_GATE_MARKER = "You review one release audit result before"
REQUEST_MARKER = "You maintain the recorded product request for one milestone"
OWNER_AUDIT_PASS = {
    "verdict": "pass",
    "summary": "The change set is coherent and tested.",
    "findings": [],
    "coverage": [],
}
OWNER_AUDIT_GATE_AGREE = {
    "decision": "agree",
    "reason": "The audit result is correct.",
    "errors": [],
}

OWNER_MESSAGE = "Owner message:\n"
NEW_MESSAGE = "\n\nNew message:\n"
PLAN_GOAL = (
    "Product request (a summary; the real conversation below is the source "
    "of truth):\n"
)
ADDED_MARKER = "The owner added this requirement to the running release: "
STATE_MARKER = "Live work state (read from the project's records"
REPLACE_MARKER = "The owner replaces the task's functional requirements with:\n"
OBSERVATION = "Runtime observation:\n"
AFTER_ACTIONS = "\n\nThe work as it stands after the actions:"

# What each owner message is classified as, and what the agent does with it.
CLASSIFICATIONS = {
    LARGE_REQUEST: "product_request",
    COMPACT_REQUEST: "product_request",
    MULTI_REQUEST: "product_request",
    STATUS_REQUEST: "question",
    CONTROL_REQUEST: "question",
    CANCEL_REQUEST: "product_request",
    RESPEC_TASK_REQUEST: "product_request",
    MOVE_REQUEST: "product_request",
    REPLAN_REQUEST: "product_request",
    STOP_REQUEST: "product_request",
}


def _json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False)


# --------------------------------------------------------------- recorded state


def _read_json(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def recorded(
    layout: ProjectLayout,
) -> dict[str, Any]:
    """The project's own record: product, roadmap, releases and tasks."""

    product = _read_json(layout.artifact(PRODUCT_FILE))
    releases = [
        data
        for data in (
            _read_json(path)
            for path in sorted(
                layout.artifact(RELEASES_DIR).glob("*/release.json")
            )
        )
        if data.get("id")
    ]
    tasks = [
        data
        for data in (
            _read_json(path)
            for path in sorted(layout.artifact(TASKS_DIR).glob("*.json"))
        )
        if data.get("id")
    ]
    return {
        "product": product,
        "sizing": product.get("sizing") or {},
        "roadmap": [
            item
            for item in (product.get("roadmap") or {}).get("milestones") or []
            if str(item.get("title") or "").strip()
        ],
        "releases": releases,
        "tasks": tasks,
    }


def _owner(stage: str) -> str:
    for name, owner, _detail in PROCESS:
        if name == stage:
            return owner
    return ""


def _running(report: dict[str, Any]) -> dict[str, Any] | None:
    for task in report["tasks"]:
        if str(task.get("status") or "") == "running":
            return task
    return None


def _pending(report: dict[str, Any]) -> dict[str, Any] | None:
    for task in report["tasks"]:
        if str(task.get("status") or "") == "pending":
            return task
    return None


def _latest_release(report: dict[str, Any]) -> dict[str, Any] | None:
    releases = report["releases"]
    return releases[-1] if releases else None


def _release_tasks(
    report: dict[str, Any], release_id: str
) -> list[dict[str, Any]]:
    return [
        task
        for task in report["tasks"]
        if str(task.get("release_id") or "") == release_id
    ]


def scope_facts(
    plan_text: str,
    scope: dict[str, Any],
    release: dict[str, Any],
    roadmap: list[dict[str, Any]],
) -> dict[str, bool]:
    """Whether the plan and the audit of a split release work from its scope.

    ``scope`` is the bounded scope the release audit of that release reads,
    ``release`` the first release of the sizing and ``roadmap`` the later
    releases in their recorded order; ``plan_text`` is the plan document the
    engine recorded for the release.
    """

    current = scope.get("release") or {}
    later = [
        (str(item.get("title") or ""), str(item.get("functionality") or ""))
        for item in scope.get("later") or []
        if isinstance(item, dict)
    ]
    statement = product_layer.scope_statement(scope)
    section = _section(plan_text, "## Release scope\n\n", "\n\n## Request")
    return {
        "the release audit judges the release being planned": (
            str(current.get("title") or "") == str(release["title"])
            and str(current.get("functionality") or "")
            == str(release["functionality"])
            and current.get("position") == 1
            and current.get("count") == 1 + len(roadmap)
        ),
        "the release audit reads the later releases from the roadmap": later
        == [
            (str(item["title"]), str(item["functionality"]))
            for item in roadmap
        ],
        "the recorded plan states that scope": bool(statement)
        and statement in section,
        "the recorded plan is no whole request": bool(section)
        and "The whole recorded request." not in section,
    }


def pending_taken(layout: ProjectLayout) -> list[dict[str, Any]]:
    """The owner messages the runtime took up at a working-cycle boundary."""

    directory = layout.artifact("docs/program/requests/taken")
    if not directory.is_dir():
        return []
    return [
        data
        for data in (_read_json(path) for path in sorted(directory.glob("*.json")))
        if data.get("text")
    ]


def pending_waiting(layout: ProjectLayout) -> list[dict[str, Any]]:
    """The owner messages the runtime still holds for the next iteration."""

    directory = layout.artifact("docs/program/requests/pending")
    if not directory.is_dir():
        return []
    return [
        data
        for data in (_read_json(path) for path in sorted(directory.glob("*.json")))
        if data.get("text")
    ]


def _interrupt(process: subprocess.Popen[bytes]) -> None:
    """Stop the runtime the way an operator stops the engine."""

    try:
        process.send_signal(signal.SIGINT)
    except OSError:
        pass


# ------------------------------------------------------------------- the bridge


def _section(text: str, start: str, end: str = "") -> str:
    index = text.find(start)
    if index < 0:
        return ""
    body = text[index + len(start) :]
    if end:
        stop = body.find(end)
        if stop >= 0:
            body = body[:stop]
    return body.strip()


def _state_block(prompt: str) -> str:
    """The live work state the engine passed to the agent, as it rendered it."""

    index = prompt.find(STATE_MARKER)
    if index < 0:
        return ""
    lines: list[str] = []
    for line in prompt[index:].splitlines():
        lines.append(line)
        if line.startswith("Next stage:"):
            break
    return "\n".join(lines)


def _narration(prompt: str) -> str:
    """The answer to an executed action, built from the engine's own result."""

    question = _section(prompt, "User question:\n", "\n\nRuntime observation:")
    observation = _section(prompt, OBSERVATION, "\n\nAnswer the user naturally")
    head, _, rest = observation.partition("\n\n")
    result = rest.split(AFTER_ACTIONS, 1)[0].strip()
    carried = "carried out these actions itself" in head
    if not result or not question:
        return ""
    if carried:
        return (
            "The chat agent carried this out itself; nothing was handed to "
            "another agent.\n\n" + result
        )
    return "The chat agent handed this to the agent that owns the work.\n\n" + result


def _spec(title: str, changes: str) -> dict[str, Any]:
    statement = changes or f"The tool offers: {title}."
    return {
        "problem": f"The tool does not offer: {title}.",
        "outcome": f"The tool offers: {title}.",
        "scope": [f"Offer: {title}."],
        "non_goals": [],
        "requirements": [statement],
        "acceptance": [statement],
        "constraints": ["Python standard library only."],
        "assumptions": [],
        "risks": [],
        "open_questions": [],
        "checks": [
            {
                "criterion": "The tool reports its state",
                "verification": "command",
                "command": ["python", "-c", "print('ok')"],
            }
        ],
        "test_command": ["python", "--version"],
    }


def _known_title(prompt: str) -> str:
    for title in (
        "Add the command palette",
        "Add the keybinding editor",
        "Add the help screen",
        "Add the recent-commands list",
        "Add the --version flag",
        "Add the small flags",
    ):
        if title in prompt:
            return title
    return "the task"


def _acceptance_items(prompt: str) -> list[str]:
    """The acceptance criteria the review prompt states, one per criterion."""

    body = _section(prompt, "## Acceptance", "\n## ")
    if not body:
        body = _section(prompt, "Acceptance criteria:\n", "\n\n")
    items = [
        line.strip()[2:].strip()
        for line in body.splitlines()
        if line.strip().startswith("- ")
    ]
    return [item for item in items if "see the task specification" not in item]


def _required_criteria(prompt: str) -> int:
    """How many criteria a re-asked verdict must cover, when it was re-asked."""

    body = _section(
        prompt, "must cover every acceptance criterion: ", " criteria"
    )
    try:
        return int(body.strip())
    except ValueError:
        return 0


def _review_gate_decision() -> dict[str, Any]:
    """The review verdict gate's decision: the returned verdict holds."""

    return {
        "decision": "agree",
        "reason": "The returned review verdict matches the recorded evidence.",
        "findings": [],
        "errors": [],
    }


def _review_verdict(prompt: str) -> dict[str, Any]:
    """The reviewer's verdict: a pass covering every acceptance criterion."""

    items = _acceptance_items(prompt)
    required = _required_criteria(prompt)
    while len(items) < required:
        items.append(f"Acceptance criterion {len(items) + 1} of the task")
    if not items:
        items = ["the task's acceptance criteria"]
    return {
        "verdict": "pass",
        "summary": (
            "The task's own change meets its requirements and its checks "
            "passed."
        ),
        "requirements": [
            {
                "requirement": item,
                "verdict": "pass",
                "note": "met by the task's own change",
            }
            for item in items
        ],
        "blocking": [],
    }


class Bridge(threading.Thread):
    """Answer the engine's model requests through its file bridge."""

    def __init__(self, directory: Path, layout: Callable[[], ProjectLayout]):
        super().__init__(daemon=True)
        self.directory = directory
        self.layout = layout
        self.prompts: list[str] = []
        self.systems: list[str] = []
        self.coding_started = False
        # The three planned tasks, by task id, as the plan recorded them: only
        # their work is answered, so the release's own queue decides what runs.
        self.planned: dict[str, dict[str, Any]] = {}
        # Each planned task's first turn waits for the driver, so the run
        # observes the release taking every task up before it is worked.
        self.holds: dict[str, threading.Event] = {
            item["title"]: threading.Event() for item in PLANNED
        }
        self.unhandled: list[str] = []
        self.failures: list[str] = []
        self._stop = threading.Event()
        self._answered: set[str] = set()
        # The first plan is held until the driver saw the sizing statement
        # arrive while no plan of the request exists yet.
        self.planner_gate = threading.Event()
        self.planner_held = False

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
                # One thread per request: a request the driver holds back must
                # not stop the session's own requests behind it.
                threading.Thread(
                    target=self._guard, args=(name, request), daemon=True
                ).start()
            time.sleep(0.01)

    def stop(self) -> None:
        self._stop.set()
        self.planner_gate.set()
        for hold in self.holds.values():
            hold.set()

    def _guard(self, name: str, request: dict[str, Any]) -> None:
        try:
            self._reply(name, request)
        except Exception:  # noqa: BLE001 - reported with the result
            self.failures.append(traceback.format_exc(limit=3))

    def _reply(self, name: str, request: dict[str, Any]) -> None:
        messages = request.get("messages") or []
        system = str(messages[0].get("content", "")) if messages else ""
        prompt = str(messages[-1].get("content", "")) if messages else ""
        answer = self._answer(system, prompt)
        if answer is None:
            if CODING_MARKER not in system:
                self.unhandled.append(system[:120])
                print(
                    f"[bridge] no answer for: {system[:70]!r}",
                    flush=True,
                )
            return
        if request.get("stream"):
            self._write_parts(name, answer)
            return
        self._write(name, answer)

    def _answer(self, system: str, prompt: str) -> str | None:
        self.prompts.append(prompt)
        self.systems.append(system)
        if CLASSIFY_MARKER in system:
            text = _section(prompt, OWNER_MESSAGE)
            return _json(
                {
                    "kind": CLASSIFICATIONS.get(text, "question"),
                    "reason": "the owner's message",
                }
            )
        if AGENT_MARKER in system:
            return self._agent(prompt)
        if NARRATE_MARKER in system:
            return _narration(prompt)
        if SIZING_MARKER in system:
            return self._sizing(prompt)
        if PRODUCT_MARKER in system:
            current = _section(
                prompt,
                "Current product description:\n",
                "\n\nLatest owner request:",
            )
            try:
                data = json.loads(current)
            except (TypeError, json.JSONDecodeError):
                data = {}
            if not isinstance(data, dict):
                data = {}
            data["question"] = None
            data["reason"] = "The recorded description still holds."
            return _json(data)
        if SPEC_MARKER in system:
            changes = _section(prompt, REPLACE_MARKER, "\n\nRewrite the")
            return _json(_spec(_known_title(prompt), changes))
        if SELECTION_MARKER in system:
            return _selection_response(prompt)
        if GATE_MARKER in system:
            return _json(RELEASE_REVIEW)
        if PLANNER_MARKER in system:
            if not self.planner_held:
                self.planner_held = True
                self.planner_gate.wait(timeout=300)
            return _json(self._plan(prompt))
        if CODING_MARKER in system:
            return self._coding()
        if REVIEW_MARKER in system:
            return _json(_review_verdict(prompt))
        if VERDICT_GATE_MARKER in system:
            return _json(_review_gate_decision())
        if COMPLETION_MARKER in system:
            return _json(self._completion(prompt))
        if REQUEST_MARKER in system:
            return _json(REFRESHED_REQUEST)
        return None

    def _coding(self) -> str | None:
        """Do the planned tasks' work; leave every other task for the model."""

        running = _running(recorded(self.layout()))
        item = self.planned.get(str((running or {}).get("id") or ""))
        if item is None:
            return None
        # The task stays at its first turn until the driver lets it go on, so
        # the run sees the release take the task up before it is worked.
        hold = self.holds.get(item["title"])
        if hold is not None and not hold.is_set():
            self.coding_started = True
            hold.wait(timeout=600)
        target = self.layout().repo_path("main") / str(item["file"])
        if target.exists():
            # Its work is in place: a resumed task reports it as its own
            # result instead of writing it a second time.
            return _json(
                {
                    "action": "done",
                    "summary": item["summary"],
                    "files": [item["file"]],
                    "test_command": list(TASK_TEST_COMMAND),
                }
            )
        return _json(
            {
                "action": "write_file",
                "path": item["file"],
                "content": item["content"],
            }
        )

    def _completion(self, prompt: str) -> dict[str, Any]:
        """Decide every uncommitted candidate: all of them are committed."""

        block = _section(prompt, "Uncommitted product files:\n", "\n\n")
        paths: list[str] = []
        for line in block.splitlines():
            text = line.strip()
            if not text.startswith("- "):
                continue
            name = text[2:].split(" (", 1)[0].strip()
            if name and name != "none":
                paths.append(name)
        return {"commit": paths, "revert": [], "ignore": [], "escalate": []}

    def _sizing(self, prompt: str) -> str:
        request = _section(prompt, "New product request:\n", "\n\nReal conversation")
        if request == LARGE_REQUEST:
            return _json(SIZING_SPLIT)
        if request == MULTI_REQUEST:
            return _json(SIZING_MULTI)
        return _json(SIZING_COMPACT)

    def _plan(self, prompt: str) -> dict[str, Any]:
        added = _section(prompt, ADDED_MARKER, "\n\n")
        goal = _section(prompt, PLAN_GOAL, "\n\n")
        if ADDED_MARKER in prompt and ADDED_FEATURE in added:
            return REPLAN_PLAN
        if goal == FIRST_RELEASE["title"]:
            return FIRST_PLAN
        if goal == MULTI_REQUEST:
            return MULTI_PLAN
        return COMPACT_PLAN

    def _agent(self, prompt: str) -> str:
        text = _section(prompt, NEW_MESSAGE)
        if text == LARGE_REQUEST:
            return _json(
                {
                    "kind": "action",
                    "action": "plan",
                    "action_args": {
                        "goal": LARGE_REQUEST,
                        "release_class": "minor",
                        "product_intent": (
                            "One release at a time, in the order the owner "
                            "gave."
                        ),
                    },
                }
            )
        if text == COMPACT_REQUEST:
            return _json(
                {
                    "kind": "action",
                    "action": "plan",
                    "action_args": {"goal": COMPACT_REQUEST},
                }
            )
        if text == MULTI_REQUEST:
            return _json(
                {
                    "kind": "action",
                    "action": "plan",
                    "action_args": {"goal": MULTI_REQUEST},
                }
            )
        if text in {STATUS_REQUEST, CONTROL_REQUEST}:
            block = _state_block(prompt)
            if not block:
                return _json({"kind": "answer", "reply": ""})
            return _json({"kind": "answer", "reply": block})
        if text == CANCEL_REQUEST:
            running = _running(recorded(self.layout()))
            return _json(
                {
                    "kind": "action",
                    "action": "runtime",
                    "action_args": {
                        "operation": "task_cancel",
                        "task_id": str((running or {}).get("id") or ""),
                    },
                }
            )
        if text == RESPEC_TASK_REQUEST:
            pending = _pending(recorded(self.layout()))
            return _json(
                {
                    "kind": "action",
                    "action": "runtime",
                    "action_args": {
                        "operation": "task_respec",
                        "task_id": str((pending or {}).get("id") or ""),
                        "changes": RESPEC_CHANGE,
                    },
                }
            )
        if text == MOVE_REQUEST:
            return _json(
                {
                    "kind": "action",
                    "action": "roadmap",
                    "action_args": {
                        "operation": "move",
                        "functionality": MOVE_PIECE,
                        "source": SECOND_RELEASE["title"],
                        "destination": THIRD_RELEASE["title"],
                    },
                }
            )
        if text == REPLAN_REQUEST:
            return _json(
                {
                    "kind": "action",
                    "action": "release_replan",
                    "action_args": {"changes": ADDED_FEATURE},
                }
            )
        if text == STOP_REQUEST:
            return _json(
                {
                    "kind": "action",
                    "action": "release_stop",
                    "action_args": {},
                }
            )
        return _json({"kind": "answer", "reply": ""})

    def _write_parts(self, name: str, text: str) -> None:
        """Write an answer while it is produced, then finish it."""

        path = self.directory / f"{name}.response.txt"
        with path.open("w", encoding="utf-8") as handle:
            for start in range(0, len(text), 256):
                handle.write(text[start : start + 256])
                handle.flush()
                time.sleep(0.05)
        self._write(name, _json({"content": text}), suffix=".response.json")

    def _write(self, name: str, text: str, suffix: str = ".response.txt") -> None:
        path = self.directory / f"{name}{suffix}"
        temporary = self.directory / f"{name}.tmp"
        temporary.write_text(text, encoding="utf-8")
        os.replace(temporary, path)


# ------------------------------------------------------------------- the engine


def _child_environment(home: Path) -> dict[str, str]:
    environment = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith(("FORGEL_", "GITHUB_"))
    }
    path = os.pathsep.join(
        item
        for item in (str(ROOT / "src"), environment.get("PYTHONPATH", ""))
        if item
    )
    environment.update(
        {
            "FORGEL_MODEL_MODE": "bridge",
            "FORGEL_MODEL_BRIDGE_DIR": str(home / "bridge"),
            # The provider's pause is in effect for the whole run; every answer
            # comes through the bridge, outside the product, so no step may be
            # held.
            "FORGEL_PEAK_POLICY": "off_peak",
            "FORGEL_PEAK_HOURS": "0-24",
            "FORGEL_MODEL_API_KEY": "",
            # Every planned task is proven the way the runtime proves work: its
            # own checks run and its independent review gives its verdict.
            "FORGEL_TASK_REVIEW": "1",
            "PYTHONIOENCODING": "utf-8",
            "PYTHONPATH": path,
        }
    )
    return keep_run_marker(environment)


def _start_say(
    home: Path, project_id: str, text: str, cwd: Path
) -> subprocess.Popen[bytes]:
    """Start the real client command that forwards one owner message."""

    return subprocess.Popen(
        [
            sys.executable,
            "-m",
            "forgel",
            "say",
            "--json",
            "--text",
            text,
            "--actor",
            "owner",
            "--project",
            project_id,
            "--home",
            str(home),
        ],
        cwd=str(cwd),
        env=_child_environment(home),
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def _client_waiting(
    process: subprocess.Popen[bytes], seconds: float = 0.8
) -> bool:
    """Whether the forwarded client is still waiting for the daemon's answer."""

    started = time.monotonic()
    while time.monotonic() - started < seconds:
        if process.poll() is not None:
            return False
        time.sleep(0.05)
    return process.poll() is None


def _say_result(
    process: subprocess.Popen[bytes], timeout: float = 120
) -> dict[str, Any]:
    """The outcome the real client command printed for one owner message."""

    stdout, stderr = process.communicate(timeout=timeout)
    text = stdout.decode("utf-8", errors="replace")
    error_text = stderr.decode("utf-8", errors="replace")
    lines = [line for line in text.splitlines() if line.strip()]
    data: dict[str, Any] = {}
    for line in reversed(lines):
        try:
            parsed = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(parsed, dict):
            data = parsed
            break
    return {
        "exit": int(process.returncode if process.returncode is not None else -1),
        "json_ok": bool(data),
        "data": data,
        "stdout": text,
        "stderr": error_text,
    }


class Session:
    """The real ``forgel live`` process on a real terminal device.

    The session's input and output are one side of a pseudo-terminal in raw
    mode, so the owner speaks to a real interactive session of the engine and
    the events read back are the session's own bytes.
    """

    def __init__(self, home: Path, project_id: str) -> None:
        self.environment = _child_environment(home)
        master, slave = pty.openpty()
        tty.setraw(slave)
        self.terminal = os.ttyname(slave)
        self.attached = os.isatty(slave)
        self._master: int | None = master
        self.process = subprocess.Popen(
            [
                sys.executable,
                "-m",
                "forgel",
                "live",
                "--project",
                project_id,
                "--home",
                str(home),
            ],
            cwd=str(ROOT),
            env=self.environment,
            stdin=slave,
            stdout=slave,
            stderr=subprocess.PIPE,
            start_new_session=True,
        )
        os.close(slave)
        self.log: list[dict[str, Any]] = []
        self.errors = ""
        self.received = 0
        self._queue: queue.Queue[dict[str, Any] | None] = queue.Queue()
        self._cursor = 0
        self._buffer = ""
        threading.Thread(target=self._read, daemon=True).start()
        threading.Thread(target=self._read_errors, daemon=True).start()

    def _read(self) -> None:
        assert self._master is not None
        while True:
            try:
                chunk = os.read(self._master, 4096)
            except OSError:
                break
            if not chunk:
                break
            self._buffer += chunk.decode("utf-8", errors="replace")
            self.received += len(chunk)
            while "\n" in self._buffer:
                line, self._buffer = self._buffer.split("\n", 1)
                text = line.strip()
                if not text:
                    continue
                try:
                    self._queue.put(json.loads(text))
                except json.JSONDecodeError:
                    self._queue.put({"event": "unreadable", "text": text})
        self._queue.put(None)

    def _read_errors(self) -> None:
        assert self.process.stderr is not None
        self.errors = self.process.stderr.read().decode(
            "utf-8", errors="replace"
        )

    def write(self, item: dict[str, Any]) -> None:
        assert self._master is not None
        payload = (_json(item) + "\n").encode("utf-8")
        while payload:
            payload = payload[os.write(self._master, payload) :]

    def send(self, text: str) -> None:
        self.write({"action": "send", "text": text})

    def close(self) -> None:
        try:
            self.write({"action": "close"})
        except (OSError, ValueError):
            pass
        try:
            self.process.wait(timeout=120)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait(timeout=30)
        while True:
            try:
                event = self._queue.get_nowait()
            except queue.Empty:
                break
            if event is None:
                break
            self.log.append(event)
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
            raise AssertionError(
                f"the session produced no event in {timeout:g}s "
                f"({self.received} bytes read, {len(self.log)} events); "
                "stderr: "
                + (self.errors[-800:] or "(none)")
            ) from None
        if event is None:
            raise AssertionError(
                "the session ended unexpectedly: " + self.errors[-2000:]
            )
        self.log.append(event)
        return event

    def take(
        self, match: Callable[[dict[str, Any]], bool], timeout: float = 120
    ) -> dict[str, Any]:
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
        return str(self.take(_is("request", text=text))["request"])

    def outcome(self, request: str) -> dict[str, Any]:
        return self.take(
            lambda event: event["event"] == "outcome"
            and event.get("request") == request
        )

    def answer(self, text: str) -> tuple[str, str, dict[str, Any]]:
        """Send one message and read its complete answer."""

        self.send(text)
        request = self.request(text)
        outcome = self.outcome(request)
        said = "".join(
            event["text"]
            for event in self.log
            if event["event"] == "text" and event.get("request") == request
        )
        return request, said, outcome

    def log_text(self, request: str) -> str:
        return "".join(
            event["text"]
            for event in self.log
            if event["event"] == "text" and event.get("request") == request
        )


def _is(kind: str, **fields: Any) -> Callable[[dict[str, Any]], bool]:
    return lambda event: event.get("event") == kind and all(
        event.get(key) == value for key, value in fields.items()
    )


def _git(repo: Path, *args: str) -> None:
    subprocess.run(
        ["git", *args],
        cwd=str(repo),
        capture_output=True,
        text=True,
        check=False,
    )


def _fixture(root: Path) -> None:
    root.mkdir(parents=True)
    (root / "README.md").write_text(
        "# Tool\n\nA small local tool used as the session's project.\n",
        encoding="utf-8",
    )
    (root / "environment.yaml").write_text(
        "image: python:3.12-slim\n"
        "setup:\n"
        "  - '" + PREPARE + "'\n"
        "e2e:\n"
        "  - '" + EXERCISE + "'\n",
        encoding="utf-8",
    )
    # The answers of this run come from the local bridge, not from a provider,
    # so the project keeps the provider's own policy and the engine's own rule
    # must keep the run going: no step is held for a run that spends nothing at
    # the provider.
    (root / "forgel.toml").write_text(
        render_project_config("tool"),
        encoding="utf-8",
    )
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(
        root,
        "-c",
        "user.name=Fix",
        "-c",
        "user.email=f@example.com",
        "commit",
        "-q",
        "-m",
        "initial",
    )
    origin = root.parent / "fixture-origin.git"
    _git(root.parent, "init", "--bare", "-q", "-b", "main", str(origin))
    _git(root, "remote", "add", "origin", str(origin))
    _git(root, "push", "-q", "origin", "main")


# ------------------------------------------------------------------- the report


def report(
    checks: list[tuple[str, bool, str]],
    failure: str = "",
    transcript: list[str] | None = None,
) -> int:
    """Print every judged step and return the run's exit code.

    The run is green only when it judged at least one step and every one of
    them passed. A step that failed, a step that could not be exercised and a
    run that crashed all leave the result red.
    """

    print("=== RELEASE SESSION E2E ===")
    for name, ok, detail in checks:
        suffix = f" [{detail}]" if detail else ""
        print(f"{'PASS' if ok else 'FAIL'} {name}{suffix}")
    red = (
        bool(failure)
        or not checks
        or any(not ok for _name, ok, _detail in checks)
    )
    if failure:
        print(f"FAIL the session could not be carried out: {failure}")
    if red and transcript:
        print("--- what the session answered")
        for item in transcript:
            print(item)
    if failure:
        return 1
    if not checks:
        print("FAIL no behaviour was exercised")
        return 1
    failed = [name for name, ok, _detail in checks if not ok]
    if failed:
        print("FAIL release session is red; missing behaviour: " + ", ".join(failed))
        return 1
    print("PASS release session e2e is green")
    return 0


class Steps:
    """Judge each behaviour on its own; an unexercised one is a failure."""

    def __init__(self) -> None:
        self.checks: list[tuple[str, bool, str]] = []
        self.notes: Callable[[], str] | None = None
        self.transcript: list[str] = []

    def judge(self, name: str, ok: bool, detail: str = "") -> None:
        self.checks.append((name, bool(ok), detail))

    def run(self, name: str, step: Callable[[], tuple[bool, str]]) -> bool:
        print(f"... judging: {name}", flush=True)
        try:
            ok, detail = step()
        except Exception:  # noqa: BLE001 - an unexercised step is a failure
            detail = "could not be exercised: " + traceback.format_exc(
                limit=3
            ).strip().replace("\n", " | ")
            if self.notes is not None:
                detail += "; " + self.notes()
            self.checks.append((name, False, detail))
            return False
        self.judge(name, ok, detail)
        return ok


# ------------------------------------------------------------------ the session


def prove(steps: Steps) -> None:
    home = Path(tempfile.mkdtemp(prefix="forgel-release-session-e2e-"))
    fixture = home / "fixture"
    _fixture(fixture)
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
    bridge: Bridge | None = None
    session: Session | None = None
    runtimes: list[subprocess.Popen[bytes]] = []
    runtime_logs: list[Any] = []
    # The iteration still working the third planned task while it is followed.
    cycle: list[subprocess.Popen[bytes]] = []
    try:
        adopted = adopt_repository(
            settings, ledger, str(fixture), brief="A small local tool.", name="tool"
        )
        project = ledger.get_project(adopted.project_id)
        if project is None:
            raise AssertionError("the project is missing from the ledger")
        layout = ProjectLayout.detect(project["workspace"])
        bridge = Bridge(home / "bridge", lambda: layout)
        bridge.start()
        session = Session(home, adopted.project_id)
        steps.notes = lambda: (
            f"session events: {[item.get('event') for item in session.log]}"
            f"; alive: {session.process.poll() is None}"
            f"; stderr: {session.errors[-300:]!r}"
            f"; bridge prompts: {len(bridge.prompts)}"
            f"; roles: {[item[:30] for item in bridge.systems[-3:]]}"
            f"; unanswered: {bridge.unhandled[-3:]}"
        )

        def ask(text: str) -> tuple[str, str, dict[str, Any]]:
            """One message of the owner, with its answer kept as evidence."""

            request, said, outcome = session.answer(text)
            steps.transcript.append(
                "> "
                + text.splitlines()[0][:70]
                + f"\n  {request} {outcome.get('outcome')}"
                + (f" ({outcome.get('reason')})" if outcome.get("reason") else "")
                + "\n  "
                + said.strip().replace("\n", "\n  ")[:1200]
            )
            return request, said, outcome

        steps.judge(
            "the session runs as a real interactive session of the engine",
            session.attached
            and session.process.poll() is None
            and session.environment.get("FORGEL_MODEL_MODE") == "bridge"
            and not session.environment.get("FORGEL_MODEL_API_KEY"),
            f"the real session ran as another process's child with its input "
            f"and output on a real terminal device ({session.terminal}), with "
            "no provider credential",
        )

        # 0. A status question when no work is in progress.
        def idle_status_step() -> tuple[bool, str]:
            before = recorded(layout)
            _request, said, outcome = ask(STATUS_REQUEST)
            after = recorded(layout)
            wanted = [
                "Current release: no release is in progress.",
                "Current task: no task is in progress.",
                "Working now: nobody is working at this moment.",
                "Work in progress: none.",
            ]
            missing = [item for item in wanted if item not in said]
            named = [
                line.strip()
                for line in said.splitlines()
                if line.strip().startswith(
                    ("Current release:", "Current task:")
                )
            ]
            facts = {
                "the answer says plainly that nothing is in progress": (
                    outcome["outcome"] == "completed" and not missing
                ),
                "the answer named no release or task": named
                == [
                    "Current release: no release is in progress.",
                    "Current task: no task is in progress.",
                ],
                "answering changed no record of the work": before == after,
            }
            return (
                all(facts.values()),
                "with nothing in progress the session said so plainly "
                f"({said.strip()[:160]!r})"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
                + (f"; missing: {missing}" if missing else ""),
            )

        steps.run(
            "a status question with no work in progress says so plainly and "
            "changes nothing",
            idle_status_step,
        )

        # 1. The sizing statement of a large request, before any plan exists.
        session.send(LARGE_REQUEST)
        large_request = session.request(LARGE_REQUEST)
        # The owner reads the first piece of the answer while the planner is
        # still held, so no plan for the request exists at that moment.
        first_text = session.take(
            lambda event: event.get("event") == "text"
            and event.get("request") == large_request
        )
        sizing_before_plan = recorded(layout)
        bridge.planner_gate.set()
        large_outcome = session.outcome(large_request)
        # The answer may reach its reader in more than one piece; the sizing
        # statement is what the owner reads in it as a whole.
        statement = session.log_text(large_request) or str(
            first_text.get("text") or ""
        )
        named = [
            release["title"]
            for release in (FIRST_RELEASE, SECOND_RELEASE, THIRD_RELEASE)
            if release["title"] in statement
            and release["functionality"] in statement
        ]
        steps.judge(
            "a large request is answered with a sizing statement that names "
            "every release and what it covers, before any plan exists",
            not sizing_before_plan["releases"]
            and not sizing_before_plan["tasks"]
            and large_outcome["outcome"] == "completed"
            and len(named) == 3,
            f"{len(sizing_before_plan['releases'])} release(s) and "
            f"{len(sizing_before_plan['tasks'])} task(s) existed when the "
            f"statement arrived, {large_outcome['outcome']}; it named "
            f"{len(named)} of 3 releases with their functionality "
            f"({len(statement)} characters): {named}",
        )

        # 2. The roadmap and the plan confined to the first release.
        after_plan = recorded(layout)
        release = _latest_release(after_plan)
        release_id = str((release or {}).get("id") or "")
        scope = (release or {}).get("scope") or {}
        scoped = scope.get("release") or {}
        roadmap_titles = [item["title"] for item in after_plan["roadmap"]]
        planned_in_order = sorted(
            _release_tasks(after_plan, release_id),
            key=lambda task: (
                int(task.get("order") or 0),
                str(task.get("id") or ""),
            ),
        )
        planned_ids = [str(task.get("id") or "") for task in planned_in_order]
        tasks_recorded = [str(task.get("title") or "") for task in planned_in_order]
        requests_recorded = [
            str(task.get("summary") or "") for task in planned_in_order
        ]
        facts = {
            "roadmap titles": roadmap_titles
            == [SECOND_RELEASE["title"], THIRD_RELEASE["title"]],
            "roadmap functionality": [
                item["functionality"] for item in after_plan["roadmap"]
            ]
            == [SECOND_RELEASE["functionality"], THIRD_RELEASE["functionality"]],
            "release title": release is not None
            and release["title"] == FIRST_RELEASE["title"],
            "bounded scope": (
                scoped.get("title") == FIRST_RELEASE["title"]
                and scoped.get("position") == 1
                and scoped.get("count") == 3
            ),
            "release tasks": release is not None
            and bool(planned_in_order),
            "three planned tasks in the plan's order": tasks_recorded
            == [item["title"] for item in PLANNED],
            "the third planned task is the help screen showing what every "
            "command does": len(requests_recorded) == 3
            and tasks_recorded[2] == PLANNED[2]["title"]
            and "every command does" in requests_recorded[2],
            "the three requests differ from one another": len(
                set(requests_recorded)
            )
            == len(requests_recorded)
            == 3,
            "no later release in the plan": not any(
                title in " ".join(tasks_recorded)
                for title in (SECOND_RELEASE["title"], THIRD_RELEASE["title"])
            ),
        }
        # Only the three tasks this plan recorded are worked by the run's own
        # answers; the release's queue still decides which of them runs when.
        bridge.planned = {}
        for item in PLANNED:
            recorded_task = next(
                (
                    task
                    for task in planned_in_order
                    if str(task.get("title") or "") == item["title"]
                ),
                None,
            )
            if recorded_task is not None:
                bridge.planned[str(recorded_task["id"])] = item
        steps.judge(
            "the roadmap lists the later releases in order with what each "
            "covers, and the plan covers only the first release with three "
            "tasks of which the third is the help screen",
            all(facts.values()),
            f"roadmap in order: {roadmap_titles}; release "
            f"{release['title'] if release else '—'} scoped to "
            f"{scoped.get('title') or '—'} ({scoped.get('position')} of "
            f"{scoped.get('count')}); "
            + (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            )
            + f"; tasks: {tasks_recorded} asked as {requests_recorded}",
        )

        # 2b. The plan and the release audit of that split request judge the
        # first release by its own bounded scope and the roadmap, never by the
        # owner's whole request.
        def bounded_scope_step() -> tuple[bool, str]:
            assert release is not None
            # The bounded scope the release audit of that release reads, from
            # the record as it stands in this session.
            audit_scope = product_layer.release_scope(
                layout,
                str(release.get("request") or ""),
                str(release.get("title") or ""),
            )
            plan_path = layout.artifact(f"{RELEASES_DIR}/{release_id}/plan.md")
            plan_text = (
                plan_path.read_text(encoding="utf-8")
                if plan_path.exists()
                else ""
            )
            held = scope_facts(
                plan_text, audit_scope, FIRST_RELEASE, after_plan["roadmap"]
            )
            return (
                all(held.values()),
                f"the recorded plan of {release['title']} and the scope its "
                "release audit reads are that release together with the "
                "roadmap's later releases "
                f"{[item['title'] for item in after_plan['roadmap']]}"
                + (
                    ""
                    if all(held.values())
                    else "; not holding: "
                    + ", ".join(key for key, ok in held.items() if not ok)
                ),
            )

        steps.run(
            "the plan and the audit of the split release judge it by its own "
            "scope and the roadmap, not by the owner's whole request",
            bounded_scope_step,
        )

        # 3. The runtime works the release in a process of its own.
        def start_runtime() -> subprocess.Popen[bytes]:
            log = (home / f"runtime-{len(runtimes) + 1}.log").open("wb")
            runtime_logs.append(log)
            process = subprocess.Popen(
                [
                    sys.executable,
                    "-m",
                    "forgel",
                    "daemon",
                    "--once",
                    "--home",
                    str(home),
                ],
                cwd=str(ROOT),
                env=_child_environment(home),
                stdin=subprocess.DEVNULL,
                stdout=log,
                stderr=subprocess.STDOUT,
            )
            runtimes.append(process)
            return process

        runtime = start_runtime()
        running = _wait_for(lambda: _running(recorded(layout)), 300)
        steps.judge(
            "the running release makes real progress while the session stays "
            "open",
            running is not None
            and runtime.poll() is None
            and str(running.get("status")) == "running",
            f"task {running.get('id') if running else '—'} was started by the "
            "runtime in a process of its own and the session stayed open",
        )
        if running is None:
            return

        def task_record(task_id: str) -> dict[str, Any]:
            """The project's own record of one task, as it stands now."""

            return next(
                (
                    task
                    for task in recorded(layout)["tasks"]
                    if str(task.get("id") or "") == task_id
                ),
                {},
            )

        def completion_facts(task_id: str) -> tuple[dict[str, bool], str]:
            """What the record says about one task's own checks and review."""

            task = task_record(task_id)
            result = dict(task.get("result") or {})
            qa = dict(result.get("qa") or {})
            review = dict(result.get("review") or {})
            checks = [
                item
                for item in (qa.get("checks") or [])
                if str(item.get("verdict") or "") in {"pass", "fail"}
            ]
            facts = {
                "the task reached completion": str(task.get("status")) == "done",
                "its own checks ran and passed": str(qa.get("status")) == "pass"
                and bool(checks)
                and all(str(item.get("verdict")) == "pass" for item in checks),
                "its independent review passed": str(review.get("status"))
                == "pass",
            }
            detail = (
                f"task {task_id} ({task.get('title') or '—'}) is "
                f"{task.get('status') or 'missing'}; its own checks are "
                f"{qa.get('status') or 'not run'} "
                f"({[item.get('verdict') for item in checks] or 'none'}); "
                f"its independent review is {review.get('status') or 'not run'}"
            )
            return facts, detail

        def settle(process: subprocess.Popen[bytes]) -> None:
            """Let an iteration end by itself, then stop it if it does not."""

            try:
                process.wait(timeout=60)
                return
            except subprocess.TimeoutExpired:
                pass
            _interrupt(process)
            try:
                process.wait(timeout=120)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=60)

        # 4. A message written while that task is worked, taken up by the
        #    daemon after the single step in progress, and the task resuming.
        def step_boundary_step() -> tuple[bool, str]:
            held_turn = _wait_for(lambda: bridge.coding_started, 120)
            client = _start_say(
                home,
                adopted.project_id,
                STATUS_REQUEST,
                layout.repo_path("main"),
            )
            forwarded = _client_waiting(client)
            bridge.holds[PLANNED[0]["title"]].set()
            said_result = _say_result(client, timeout=180)
            data = dict(said_result.get("data") or {})
            answer = str(data.get("text") or "")
            finished = _wait_for(
                lambda: next(
                    (
                        task
                        for task in recorded(layout)["tasks"]
                        if task["id"] == running["id"]
                        and str(task.get("status")) == "done"
                    ),
                    None,
                ),
                240,
            )
            cycle = runtime.wait(timeout=300)
            done = (finished or {}).get("result") or {}
            log_path = home / "runtime-1.log"
            daemon_log = (
                log_path.read_text(encoding="utf-8", errors="replace")
                if log_path.is_file()
                else ""
            )
            start = daemon_log.find(
                "an owner message was taken up at a step boundary"
            )
            resume = daemon_log.find(
                "background work resumes from the step it reached"
            )
            transcript_path = transcripts.transcript_path(
                layout, running['id']
            )
            entries: list[dict[str, Any]] = []
            if transcript_path.is_file():
                for line in transcript_path.read_text(
                    encoding="utf-8"
                ).splitlines():
                    if not line.strip():
                        continue
                    try:
                        item = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    if isinstance(item, dict):
                        entries.append(item)
            actions = [str(item.get("action") or "") for item in entries]
            coding_calls = sum(
                1 for item in bridge.systems if CODING_MARKER in item
            )
            written = layout.repo_path("main") / PLANNED[0]["file"]
            waiting = pending_waiting(layout)
            taken = pending_taken(layout)
            # The release goes on to its next task while the session stays
            # open, which the next judged step observes.
            following = start_runtime()
            next_running = _wait_for(
                lambda: _running(recorded(layout)), 300
            )
            _interrupt(following)
            following.wait(timeout=120)
            facts = {
                "the owner message reached the running daemon": (
                    held_turn
                    and forwarded
                    and said_result["exit"] == 0
                    and said_result["json_ok"]
                    and data.get("ok") is True
                ),
                "the message was taken up after one step while the task was "
                "still running": (
                    str(data.get("kind")) == "answer"
                    and "Task status: running" in answer
                    and f"Current task: {running['id']} —" in answer
                    and "Current release: " in answer
                    and "Release stage: execution — working on the release "
                    "tasks" in answer
                    and "Task stage: execution — implementing the change"
                    in answer
                    and "Working now: the coder — decide the next "
                    "implementation step" in answer
                ),
                "the daemon reported the step boundary and then the resume": (
                    start >= 0 and resume > start
                ),
                "the message was not left for a later iteration": (
                    not waiting and not taken
                ),
                "the task resumed from the step it reached and completed its "
                "own result": (
                    str((finished or {}).get("status")) == "done"
                    and bool(done.get("summary") or done.get("committed"))
                    and cycle == 0
                ),
                "no step was lost or repeated": (
                    actions.count("write_file") == 1
                    and coding_calls == 2
                    and written.is_file()
                ),
                "the release went on to its next task": next_running is not None,
            }
            return (
                all(facts.values()),
                f"the message was forwarded while the first coding step was "
                f"held ({forwarded}) and answered with "
                f"{answer.strip()[:120]!r}; the task ended "
                f"{str((finished or {}).get('status'))} with code {cycle}, "
                f"actions {actions}, coding calls {coding_calls}; the daemon "
                f"log reported the step boundary at {start} and the resume at "
                f"{resume}; pending waiting {len(waiting)}, taken {len(taken)}"
                + (
                    ""
                    if all(facts.values())
                    else "; not holding: "
                    + ", ".join(key for key, ok in facts.items() if not ok)
                ),
            )

        steps.run(
            "a message written while a task is worked is taken up after the "
            "single step in progress, answered while the task is still "
            "running, and the task then resumes from the step it reached",
            step_boundary_step,
        )

        # 5. The plan's first task, followed to the end of its life.
        def completed_step(index: int) -> tuple[bool, str]:
            facts, detail = completion_facts(planned_ids[index])
            return (
                all(facts.values()),
                detail
                + (
                    ""
                    if all(facts.values())
                    else "; not holding: "
                    + ", ".join(key for key, ok in facts.items() if not ok)
                ),
            )

        steps.run(
            "the first planned task completes through its own checks and its "
            "independent review",
            lambda: completed_step(0),
        )

        # 6. A status question answered from the state of the moment.
        def status_step() -> tuple[bool, str]:
            _request, said, outcome = ask(STATUS_REQUEST)
            now = recorded(layout)
            current = _latest_release(now)
            task = _running(now)
            assert current is not None and task is not None
            # The process stage the record puts the release at: a release that
            # is only planned is still at planning, a running one with a task
            # being implemented is at execution.
            stage = (
                "planning"
                if str(current.get("status")) == "planned"
                else "execution"
            )
            task_stage = "Task stage: execution — implementing the change"
            tasks_in_release = _release_tasks(now, current["id"])
            finished = sum(
                1
                for item in tasks_in_release
                if str(item.get("status") or "") == "done"
            )
            wanted = [
                f"Current release: {current['id']} — {current['title']}",
                "Release stage: " + stage,
                f"({finished} of {len(tasks_in_release)} tasks done)",
                f"Current task: {task['id']} — {task['title']}",
                "Task status: running",
                task_stage,
                "Working now: nobody is working at this moment.",
                f"Current stage: {stage} — owner: {_owner(stage)}",
            ]
            wanted += [
                f"- {item['title']} — {item['functionality']}"
                for item in now["roadmap"]
            ]
            missing = [item for item in wanted if item not in said]
            return (
                outcome["outcome"] == "completed" and not missing,
                f"the answer named release {current['id']} at stage {stage}, "
                f"task {task['id']} at {task_stage.removeprefix('Task stage: ')} "
                "and the whole roadmap; "
                + (
                    "nothing it needed was missing"
                    if not missing
                    else "missing: " + ", ".join(missing)
                )
                + "; the record held that state when the question was "
                "answered, the runtime having been stopped while the task was "
                "at its developer stage",
            )

        steps.run(
            "a status question is answered with the release, the task and the "
            "roadmap the engine held at that moment",
            status_step,
        )

        # 7. The order in which control passes between the agents.
        def control_step() -> tuple[bool, str]:
            _request, said, outcome = ask(CONTROL_REQUEST)
            flow = ["Control flow, in order:"]
            flow += [f"- {stage}: {owner}" for stage, owner, _detail in PROCESS]
            missing = [line for line in flow if line not in said]
            positions = [said.find(line) for line in flow]
            ordered = positions == sorted(positions) and -1 not in positions
            return (
                outcome["outcome"] == "completed" and not missing and ordered,
                f"the answer listed the {len(PROCESS)} process stages with "
                "their owners in the order the project's process description "
                "records",
            )

        steps.run(
            "a question about the order in which control passes between agents "
            "is answered from the project's process description",
            control_step,
        )

        # 8. The plan's second task, followed to the end of its life.
        def second_task_step() -> tuple[bool, str]:
            bridge.holds[PLANNED[1]["title"]].set()
            process = start_runtime()
            settled = _wait_for(
                lambda: str(task_record(planned_ids[1]).get("status"))
                in {"done", "failed"},
                420,
            )
            if not settled:
                _interrupt(process)
            settle(process)
            return completed_step(1)

        steps.run(
            "the second planned task completes through its own checks and its "
            "independent review",
            second_task_step,
        )

        # 9. The release going on past the second task and taking up the third.
        def release_continues_step() -> tuple[bool, str]:
            third_id = planned_ids[2]
            before = recorded(layout)
            before_release = next(
                (
                    item
                    for item in before["releases"]
                    if str(item.get("id") or "") == release_id
                ),
                {},
            )
            before_third = task_record(third_id)
            process = start_runtime()
            cycle.append(process)
            taken = _wait_for(
                lambda: str(task_record(third_id).get("status")) == "running",
                420,
            )
            third = task_record(third_id)
            second = task_record(planned_ids[1])
            during_release = next(
                (
                    item
                    for item in recorded(layout)["releases"]
                    if str(item.get("id") or "") == release_id
                ),
                {},
            )
            facts = {
                "the release had not ended with the second task": str(
                    before_release.get("status") or ""
                )
                not in ENDED_RELEASE_STATUSES,
                "the release still held the third task as work to do": str(
                    before_third.get("status") or ""
                )
                == "pending",
                "the release took the third task up": bool(taken)
                and str(third.get("status")) == "running",
                "the release had not ended while it took the third task up": str(
                    during_release.get("status") or ""
                )
                not in ENDED_RELEASE_STATUSES,
                "the third task started only after the second finished": bool(
                    third.get("started_at")
                )
                and bool(second.get("finished_at"))
                and str(third.get("started_at")) >= str(second.get("finished_at")),
                "the first two tasks stayed complete": all(
                    str(task_record(task_id).get("status")) == "done"
                    for task_id in planned_ids[:2]
                ),
            }
            return (
                all(facts.values()),
                f"after the second task, the third was "
                f"{before_third.get('status') or 'missing'} as the release's next "
                f"work; the release was "
                f"{before_release.get('status') or 'missing'} rather than ended, "
                f"and the runtime took the third task up "
                f"({third.get('status') or 'not started'}"
                f" at {third.get('started_at') or '—'}, after the second "
                f"finished at {second.get('finished_at') or '—'}), with the "
                f"release then {during_release.get('status') or 'missing'}"
                + (
                    ""
                    if all(facts.values())
                    else "; not holding: "
                    + ", ".join(key for key, ok in facts.items() if not ok)
                ),
            )

        steps.run(
            "the release keeps running after the second planned task and takes "
            "up the third instead of ending with the second",
            release_continues_step,
        )

        # 10. The plan's third task, the help screen, to the end of its life.
        def third_task_step() -> tuple[bool, str]:
            bridge.holds[PLANNED[2]["title"]].set()
            settled = _wait_for(
                lambda: str(task_record(planned_ids[2]).get("status"))
                in {"done", "failed"},
                420,
            )
            if cycle:
                if not settled:
                    _interrupt(cycle[0])
                settle(cycle[0])
            return completed_step(2)

        steps.run(
            "the third planned task, the help screen showing what every command "
            "does, completes through its own checks and its independent review "
            "after the second",
            third_task_step,
        )

        # 11. The owner's request to move a roadmap item to a later release.
        def move_step() -> tuple[bool, str]:
            before = recorded(layout)["roadmap"]
            source = next(
                (item for item in before if item["title"] == SECOND_RELEASE["title"]),
                {},
            )
            assert MOVE_PIECE in str(source.get("functionality"))
            _request, said, outcome = ask(MOVE_REQUEST)
            after = {
                item["title"]: item for item in recorded(layout)["roadmap"]
            }
            moved_to = str(after.get(THIRD_RELEASE["title"], {}).get("functionality"))
            left_from = str(after.get(SECOND_RELEASE["title"], {}).get("functionality"))
            return (
                outcome["outcome"] == "completed"
                and "carried this out itself" in said
                and MOVE_PIECE in moved_to
                and MOVE_PIECE not in left_from,
                f"'{MOVE_PIECE}' is in {THIRD_RELEASE['title']} and no longer in "
                f"{SECOND_RELEASE['title']}; the answer said the chat agent "
                "carried it out itself",
            )

        steps.run(
            "the owner's request to move an item to a later release is carried "
            "out and stated, and the roadmap holds it there",
            move_step,
        )

        # 12. The changed roadmap visible in a later status answer of the session.
        def roadmap_status_step() -> tuple[bool, str]:
            _request, said, outcome = ask(STATUS_REQUEST)
            now = recorded(layout)
            current = _latest_release(now)
            assert current is not None
            lines = [
                f"- {item['title']} — {item['functionality']}"
                for item in now["roadmap"]
            ]
            positions = [said.find(line) for line in lines]
            shown = said.splitlines()
            moved = next(
                (
                    line
                    for line in shown
                    if line.startswith(f"- {THIRD_RELEASE['title']} — ")
                ),
                "",
            )
            earlier = next(
                (
                    line
                    for line in shown
                    if line.startswith(f"- {SECOND_RELEASE['title']} — ")
                ),
                "",
            )
            facts = {
                "the answer holds the roadmap of the record": -1 not in positions,
                "in the order the record holds it": -1 not in positions
                and positions == sorted(positions),
                "the moved functionality is shown in its later release": MOVE_PIECE
                in moved,
                "and no longer shown in the release it came from": bool(earlier)
                and MOVE_PIECE not in earlier,
                "the answer names the current release": (
                    f"Current release: {current['id']} — {current['title']}"
                    in said
                ),
                "the answer names the task state of that moment": (
                    "Current task: no task is in progress." in said
                ),
            }
            return (
                outcome["outcome"] == "completed" and all(facts.values()),
                "a later status answer of the same session lists the whole "
                f"roadmap with '{MOVE_PIECE}' under {THIRD_RELEASE['title']} "
                f"and out of {SECOND_RELEASE['title']}, as the record holds it"
                + (
                    ""
                    if all(facts.values())
                    else "; not holding: "
                    + ", ".join(key for key, ok in facts.items() if not ok)
                ),
            )

        steps.run(
            "a roadmap change requested in the session appears on the roadmap "
            "of a later status answer",
            roadmap_status_step,
        )

        # 13. The owner's request to replan the release with an added feature.
        def replan_step() -> tuple[bool, str]:
            current = _latest_release(recorded(layout))
            assert current is not None
            _request, said, outcome = ask(REPLAN_REQUEST)
            after = recorded(layout)
            release_after = next(
                (item for item in after["releases"] if item["id"] == current["id"]),
                {},
            )
            plan_path = layout.artifact(
                f"{RELEASES_DIR}/{current['id']}/plan.md"
            )
            plan_text = (
                plan_path.read_text(encoding="utf-8")
                if plan_path.exists()
                else ""
            )
            titles = [
                str(task.get("title") or "")
                for task in _release_tasks(after, str(current["id"]))
            ]
            return (
                outcome["outcome"] == "completed"
                and "carried this out itself" in said
                and (
                    ADDED_FEATURE in plan_text
                    or any(ADDED_FEATURE in title for title in titles)
                    or any("recent-commands" in title for title in titles)
                )
                and str(release_after.get("id")) == str(current["id"]),
                f"the plan of release {current['id']} holds the added feature "
                f"'{ADDED_FEATURE}'; the answer said the chat agent carried it "
                "out itself",
            )

        steps.run(
            "the owner's request to replan the release with an added feature is "
            "carried out and stated, and the plan holds the feature",
            replan_step,
        )

        # 14. The owner's request to cancel the task the release runs.
        def cancel_step() -> tuple[bool, str]:
            # The replan left the release work to do again: its own queue takes
            # the first of it up, and the owner drops the task it runs.
            process = start_runtime()
            target = _wait_for(lambda: _running(recorded(layout)), 420)
            if target is None:
                settle(process)
                return (
                    False,
                    "the release started no task for the owner to cancel after "
                    "the replan",
                )
            _interrupt(process)
            settle(process)
            _request, said, outcome = ask(CANCEL_REQUEST)
            after = recorded(layout)
            stored = next(
                (task for task in after["tasks"] if task["id"] == target["id"]),
                {},
            )
            return (
                outcome["outcome"] == "completed"
                and "carried this out itself" in said
                and "nothing was handed to another agent" in said
                and str(stored.get("status")) == "cancelled"
                and _running(after) is None,
                f"the answer said the chat agent carried it out itself; task "
                f"{target['id']} is {stored.get('status')} and no task is "
                "running afterwards",
            )

        steps.run(
            "the owner's request to cancel a task is carried out and stated, "
            "and the task is no longer running",
            cancel_step,
        )

        # 15. The owner's request to change what a task must do.
        def respec_step() -> tuple[bool, str]:
            target = _pending(recorded(layout))
            assert target is not None
            _request, said, outcome = ask(RESPEC_TASK_REQUEST)
            after = recorded(layout)
            stored = next(
                (task for task in after["tasks"] if task["id"] == target["id"]),
                {},
            )
            requirements = [
                str(item) for item in stored.get("requirements") or []
            ]
            return (
                outcome["outcome"] == "completed"
                and "carried this out itself" in said
                and any(RESPEC_CHANGE in item for item in requirements),
                f"task {target['id']} records the requested requirement; the "
                f"answer said the chat agent carried it out itself",
            )

        steps.run(
            "the owner's request to change a task's requirements is carried out "
            "and stated, and the task holds the change",
            respec_step,
        )

        # 16. The owner's request to stop the work on the release.
        def stop_step() -> tuple[bool, str]:
            current = _latest_release(recorded(layout))
            assert current is not None
            _request, said, outcome = ask(STOP_REQUEST)
            after = next(
                (
                    item
                    for item in recorded(layout)["releases"]
                    if item["id"] == current["id"]
                ),
                {},
            )
            return (
                outcome["outcome"] == "completed"
                and "carried this out itself" in said
                and str(after.get("status")) == "stopped",
                f"release {current['id']} is {after.get('status')}; the answer "
                "said the chat agent carried it out itself",
            )

        steps.run(
            "the owner's request to stop the release is carried out and stated, "
            "and the release is no longer running",
            stop_step,
        )

        # 17. A compact request is one release, with no later release recorded.
        def compact_step() -> tuple[bool, str]:
            before = recorded(layout)
            _request, _said, outcome = ask(COMPACT_REQUEST)
            after = recorded(layout)
            plans = [
                item
                for item in after["releases"]
                if item["id"] not in {release["id"] for release in before["releases"]}
            ]
            return (
                outcome["outcome"] == "completed"
                and str(after["sizing"].get("kind")) == "one_release"
                and len(plans) == 1
                and bool(_release_tasks(after, str(plans[0]["id"])))
                and after["roadmap"] == before["roadmap"],
                "the compact request was sized as one release and planned, and "
                "the roadmap kept exactly its earlier items",
            )

        steps.run(
            "a compact request is accepted as one release and records no later "
            "release",
            compact_step,
        )

        # 18. Several unrelated compact features are one release too. The
        # compact release planned before is the current release, so the owner
        # stops it before starting the next piece of work.
        def multi_step() -> tuple[bool, str]:
            _request, _said, stopped_outcome = ask(STOP_REQUEST)
            stopped = _latest_release(recorded(layout)) or {}
            before = recorded(layout)
            _request, _said, outcome = ask(MULTI_REQUEST)
            after = recorded(layout)
            plans = [
                item
                for item in after["releases"]
                if item["id"] not in {release["id"] for release in before["releases"]}
            ]
            return (
                stopped_outcome["outcome"] == "completed"
                and str(stopped.get("status")) == "stopped"
                and outcome["outcome"] == "completed"
                and str(after["sizing"].get("kind")) == "one_release"
                and len(plans) == 1
                and bool(_release_tasks(after, str(plans[0]["id"])))
                and after["roadmap"] == before["roadmap"],
                "the owner stopped the compact release and the request "
                "bundling three unrelated compact features was sized as one "
                "release and planned, with no later release recorded",
            )

        steps.run(
            "a request combining several unrelated compact features is accepted "
            "as one release instead of split",
            multi_step,
        )
    except Exception as exc:  # noqa: BLE001 - reported with the run's result
        note = ""
        if bridge is not None:
            note = (
                f"; bridge roles: {[item[:40] for item in bridge.systems[-4:]]}"
                f"; bridge failures: {bridge.failures[-2:]}"
                f"; unanswered prompts: {bridge.unhandled[-3:]}"
            )
        for path in sorted(home.glob("runtime-*.log")):
            try:
                tail = path.read_text(
                    encoding="utf-8", errors="replace"
                ).strip()[-400:]
            except OSError:
                tail = ""
            if tail:
                note += f"; {path.name}: {tail!r}"
        raise AssertionError(f"{exc}{note}") from exc
    finally:
        if session is not None:
            session.close()
        for process in runtimes:
            if process.poll() is None:
                process.kill()
                process.wait(timeout=60)
        for handle in runtime_logs:
            handle.close()
        if bridge is not None:
            bridge.stop()
        ledger.close()
        shutil.rmtree(home, ignore_errors=True)


# ------------------------------------------------- selection scenarios


RELEASE_LIFECYCLE_SCENARIO = "release_lifecycle"
SELECTION_MARKER = "You are the selection agent."
PLANNER_GOAL_PREFIX = (
    "Product request (a summary; the real conversation below is the "
    "source of truth):\n"
)
CRITERIA_ORDER = (
    "dependency-free",
    "direct continuation",
    "importance",
    "queue order",
)
SCENARIO_DAEMON_TIMEOUT = 60.0


class ScenarioSelectionError(ValueError):
    """A scenario selection names a scenario the gate cannot run."""


def scenario_selection(raw: str) -> list[str]:
    """The scenarios one run exercises, in the order they are requested.

    Without a selection the whole declared set runs in its declared order; a
    selection names scenarios in the order the run executes them. An unknown
    scenario is refused instead of being skipped.
    """

    names = [item.strip() for item in raw.split(",") if item.strip()]
    if not names:
        return list(SCENARIOS)
    unknown = sorted(set(names) - set(SCENARIOS))
    if unknown:
        raise ScenarioSelectionError(
            "unknown e2e scenario(s): " + ", ".join(unknown)
        )
    selected: list[str] = []
    for name in names:
        if name not in selected:
            selected.append(name)
    return selected


def _depends_on(candidate: dict[str, Any]) -> bool:
    dependencies = candidate.get("depends_on")
    if isinstance(dependencies, str):
        return bool(dependencies.strip())
    return bool(dependencies)


def _continues(candidate: dict[str, Any]) -> bool:
    return bool(candidate.get("continues") or candidate.get("continuation"))


def _importance_rank(candidate: dict[str, Any]) -> float:
    value = candidate.get("importance")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    text = " ".join(str(value or "").split()).casefold()
    return {
        "critical": 4.0,
        "high": 3.0,
        "medium": 2.0,
        "normal": 2.0,
        "low": 1.0,
    }.get(text, 0.0)


def _queue_position(index: int, candidate: dict[str, Any]) -> int:
    try:
        return int(candidate.get("queue_position"))
    except (TypeError, ValueError):
        return index + 1


def choose_offered(
    offered: list[dict[str, Any]],
) -> tuple[dict[str, Any] | None, str]:
    """The candidate the owner's criteria order selects, and the criterion.

    A criterion decides only when the offered information distinguishes the
    candidates by it; otherwise the next criterion applies. Queue order is
    the order the candidates were offered in.
    """

    if not offered:
        return None, ""
    pool = list(enumerate(offered))
    criteria: tuple[tuple[str, Callable[[dict[str, Any]], Any]], ...] = (
        ("dependency-free", lambda c: 1 if _depends_on(c) else 0),
        ("direct continuation", lambda c: 0 if _continues(c) else 1),
        ("importance", lambda c: -_importance_rank(c)),
    )
    for name, score in criteria:
        best_score = min(score(candidate) for _index, candidate in pool)
        pool = [
            (index, candidate)
            for index, candidate in pool
            if score(candidate) == best_score
        ]
        if len(pool) == 1:
            return pool[0][1], name
    _index, best = min(
        pool,
        key=lambda pair: (_queue_position(pair[0], pair[1]), pair[0]),
    )
    return best, "queue order"


def offered_candidates(prompt: str) -> list[dict[str, Any]]:
    body = _section(
        prompt,
        "The offered candidates, in queue order:\n",
        "\n\nChoose one offered candidate",
    )
    if not body:
        return []
    try:
        value, _end = json.JSONDecoder().raw_decode(body)
    except json.JSONDecodeError:
        return []
    if not isinstance(value, list):
        return []
    return [dict(item) for item in value if isinstance(item, dict)]


def _selection_response(prompt: str) -> str:
    offered = offered_candidates(prompt)
    chosen, criterion = choose_offered(offered)
    if chosen is None:
        return _json(
            {
                "candidate": "",
                "criterion": "",
                "reason": "No candidate was offered.",
            }
        )
    return _json(
        {
            "candidate": str(chosen.get("id") or chosen.get("title") or ""),
            "criterion": criterion,
            "reason": f"Chosen by {criterion}.",
        }
    )


def _planner_response(prompt: str) -> str:
    goal = _section(
        prompt, PLANNER_GOAL_PREFIX, "\n\nReal conversation history:"
    )
    goal = goal or "The recorded roadmap entry."
    return _json(
        {
            "notes": "The recorded description is the product request.",
            "repositories": [],
            "tasks": [
                {
                    "title": "Deliver the recorded work",
                    "summary": goal,
                    "repo_id": "main",
                    "depends_on": [],
                }
            ],
        }
    )


def _spec_response(prompt: str) -> str:
    goal = _section(prompt, "Product request:\n", "\n\nPlan notes:")
    body = _section(prompt, "Task intent:\n", "\n\nUser decision log:")
    try:
        intent = json.loads(body) if body else {}
    except json.JSONDecodeError:
        intent = {}
    title = str(intent.get("title") or "the task")
    statement = goal or str(intent.get("summary") or "") or title
    return _json(_spec(title, statement))


def criteria_in_order(system: str) -> bool:
    positions = [system.find(name) for name in CRITERIA_ORDER]
    return all(position >= 0 for position in positions) and positions == sorted(
        positions
    )


class SelectionBridge(threading.Thread):
    """Answer the model roles of a selection scenario through the bridge."""

    def __init__(self, directory: Path) -> None:
        super().__init__(daemon=True)
        self.directory = directory
        self.selection_systems: list[str] = []
        self.selection_prompts: list[str] = []
        self.planner_prompts: list[str] = []
        self.spec_prompts: list[str] = []
        self.gate_prompts: list[str] = []
        self.unhandled: list[str] = []
        self._stop = threading.Event()
        self._answered: set[str] = set()

    def stop(self) -> None:
        self._stop.set()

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
                threading.Thread(
                    target=self._guard, args=(name, request), daemon=True
                ).start()
            time.sleep(0.01)

    def _guard(self, name: str, request: dict[str, Any]) -> None:
        try:
            self._reply(name, request)
        except Exception:  # noqa: BLE001 - reported with the result
            self.unhandled.append(traceback.format_exc(limit=2))

    def _reply(self, name: str, request: dict[str, Any]) -> None:
        messages = request.get("messages") or []
        system = str(messages[0].get("content", "")) if messages else ""
        prompt = str(messages[-1].get("content", "")) if messages else ""
        answer = self._answer(system, prompt)
        if answer is None:
            if CODING_MARKER in system:
                # The scenario stops the runtime once the selection is
                # recorded, so no coding work is answered or started.
                return
            self.unhandled.append(system[:120])
            self._write(
                name,
                _json({"error": "no answer for this model role"}),
                suffix=".error.json",
            )
            return
        self._write(name, _json({"content": answer}))

    def _answer(self, system: str, prompt: str) -> str | None:
        if SELECTION_MARKER in system:
            self.selection_systems.append(system)
            self.selection_prompts.append(prompt)
            return _selection_response(prompt)
        if PLANNER_MARKER in system:
            self.planner_prompts.append(prompt)
            return _planner_response(prompt)
        if SPEC_MARKER in system:
            self.spec_prompts.append(prompt)
            return _spec_response(prompt)
        if GATE_MARKER in system:
            self.gate_prompts.append(prompt)
            return _json(RELEASE_REVIEW)
        return None

    def _write(
        self, name: str, text: str, suffix: str = ".response.json"
    ) -> None:
        path = self.directory / f"{name}{suffix}"
        temporary = self.directory / f"{name}.tmp"
        temporary.write_text(text, encoding="utf-8")
        os.replace(temporary, path)


def _selection_settings(home: Path) -> Settings:
    return Settings(
        home=home,
        registry_path=ROOT / "registry" / "recipes.json",
        templates_path=ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=ROOT / "jurisdiction",
        qa_runtime="local",
        sandbox="local",
        peak_policy="off_peak",
    )


def _add_version_history(root: Path, version: str) -> None:
    (root / "CHANGELOG.md").write_text(
        f"# Changelog\n\n## [{version}] - 2026-11-01\n\n### Fixed\n\n- one\n",
        encoding="utf-8",
    )
    _git(root, "add", "-A")
    _git(
        root,
        "-c",
        "user.name=Fix",
        "-c",
        "user.email=f@example.com",
        "commit",
        "-q",
        "-m",
        "changelog",
    )
    _publish_version(root, version)


def _publish_version(root: Path, version: str) -> None:
    _git(
        root,
        "-c",
        "user.name=Fix",
        "-c",
        "user.email=f@example.com",
        "tag",
        "-a",
        f"v{version}",
        "-m",
        f"v{version}",
    )
    _git(root, "push", "-q", "origin", "--tags")


def _roadmap(layout: ProjectLayout, items: list[tuple[str, str]]) -> None:
    data = product_layer.load(layout)
    data["roadmap"] = {
        "milestones": [
            {
                "title": title,
                "status": product_layer.RECORDED_RELEASE,
                "release": "",
                "functionality": functionality,
                "request_digest": "",
            }
            for title, functionality in items
        ]
    }
    product_layer.save(layout, data)


def _planned_release(
    layout: ProjectLayout,
    project: dict[str, Any],
    settings: Settings,
    ledger: Ledger,
    release_id: str,
    title: str,
    request: str = "",
    extra: dict[str, Any] | None = None,
) -> dict[str, Any]:
    request = request or f"Deliver {title}."
    task = tasks.create_task(
        layout,
        f"{title} task",
        [f"Deliver: {title}"],
        [f"{title} is delivered"],
        repo_id="main",
        release_id=release_id,
        release_class="minor",
        task_id=f"{release_id}_task",
        summary=request,
    )
    # The task stays pending and not runnable in this cycle, so the scenario
    # observes the selection stage without work beginning on the task.
    tasks.update_task(
        layout,
        str(task["id"]),
        result={"retry_after": "2999-01-01T00:00:00+00:00"},
    )
    stored = tasks.get_task(layout, str(task["id"])) or task
    release = release_train.plan_release(
        layout,
        project,
        release_id,
        title=title,
        request=request,
        release_class="minor",
        task_items=[stored],
        ledger=ledger,
        settings=settings,
    )
    if extra:
        # A candidate carries the recorded information the owner's criteria
        # are judged from: dependencies, continuation of earlier work and
        # importance of the affected functionality.
        release = release_train.load_release(layout, release_id) or release
        release.update(dict(extra))
        release_train.save_release(layout, release)
    return release


def _released_release(
    layout: ProjectLayout,
    project: dict[str, Any],
    settings: Settings,
    ledger: Ledger,
    release_id: str,
    title: str,
) -> dict[str, Any]:
    release = release_train.plan_release(
        layout,
        project,
        release_id,
        title=title,
        request=f"Deliver {title}.",
        release_class="minor",
        task_items=[],
        ledger=ledger,
        settings=settings,
    )
    release["status"] = "released"
    release_train.save_release(layout, release)
    return release


def _selection_records(layout: ProjectLayout) -> list[dict[str, Any]]:
    directory = layout.artifact("docs/program/selections")
    if not directory.is_dir():
        return []
    return [
        data
        for data in (
            _read_json(path) for path in sorted(directory.glob("*.json"))
        )
        if data.get("id")
    ]


def _planning_reflects(
    layout: ProjectLayout, description: str, release_id: str
) -> bool:
    if not description:
        return False
    report = recorded(layout)
    tasks_of_release = _release_tasks(report, release_id)
    texts: list[str] = []
    for task in tasks_of_release:
        texts.append(str(task.get("summary") or ""))
        spec_ref = str(task.get("spec") or "")
        if spec_ref:
            path = layout.artifact(spec_ref)
            if path.is_file():
                texts.append(path.read_text(encoding="utf-8"))
    plan_dir = layout.artifact("docs/program/plans")
    if plan_dir.is_dir():
        for path in sorted(plan_dir.glob("*.md")):
            texts.append(path.read_text(encoding="utf-8"))
    release_plan = layout.artifact(
        f"{RELEASES_DIR}/{release_id}/plan.md"
    )
    if release_plan.is_file():
        texts.append(release_plan.read_text(encoding="utf-8"))
    return description in "\n".join(texts)


def _result(
    checks: list[tuple[str, bool, str]],
    signature: dict[str, Any],
    reset_seconds: float = 0.0,
) -> dict[str, Any]:
    return {
        "checks": checks,
        "signature": signature,
        "reset_seconds": reset_seconds,
    }


def _fact(
    checks: list[tuple[str, bool, str]],
    name: str,
    ok: bool,
    detail: str = "",
) -> None:
    checks.append((name, bool(ok), detail))


class SelectionRun:
    """One scenario's fresh, short-lived project state."""

    def __init__(self, name: str, version: str = "") -> None:
        started = time.monotonic()
        self.name = name
        self.home = Path(
            tempfile.mkdtemp(prefix=f"forgel-selection-{name}-")
        )
        self.fixture_root = self.home / "fixture"
        _fixture(self.fixture_root)
        if version:
            _add_version_history(self.fixture_root, version)
        self.settings = _selection_settings(self.home)
        self.ledger = Ledger(self.settings.db_path)
        adopted = adopt_repository(
            self.settings,
            self.ledger,
            str(self.fixture_root),
            brief="A small local tool for the selection scenario.",
            name="tool",
        )
        project = self.ledger.get_project(adopted.project_id)
        if project is None:
            raise AssertionError("the project is missing from the ledger")
        self.project = project
        self.layout = ProjectLayout.detect(project["workspace"])
        self.bridge = SelectionBridge(self.home / "bridge")
        self.bridge.start()
        self.reset_seconds = time.monotonic() - started

    def close(self) -> None:
        started = time.monotonic()
        self.bridge.stop()
        self.bridge.join(timeout=1.0)
        self.ledger.close()
        shutil.rmtree(self.home, ignore_errors=True)
        self.reset_seconds += time.monotonic() - started

    def run_daemon(
        self,
        *,
        stop_after_selection: bool = False,
        timeout: float = SCENARIO_DAEMON_TIMEOUT,
    ) -> tuple[int, str]:
        log_path = self.home / "runtime.log"
        with log_path.open("wb") as handle:
            process = subprocess.Popen(
                [
                    sys.executable,
                    "-m",
                    "forgel",
                    "daemon",
                    "--once",
                    "--home",
                    str(self.home),
                ],
                cwd=str(ROOT),
                env=_child_environment(self.home),
                stdin=subprocess.DEVNULL,
                stdout=handle,
                stderr=subprocess.STDOUT,
            )
            deadline = time.monotonic() + timeout
            interrupted = False
            while process.poll() is None and time.monotonic() < deadline:
                if stop_after_selection and _selection_records(self.layout):
                    _interrupt(process)
                    interrupted = True
                    break
                time.sleep(0.02)
            if process.poll() is None:
                if not interrupted:
                    _interrupt(process)
                try:
                    process.wait(timeout=30)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=30)
            code = process.returncode
        text = (
            log_path.read_text(encoding="utf-8", errors="replace")
            if log_path.is_file()
            else ""
        )
        return (code if code is not None else -1), text


def scenario_selection_none() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = SelectionRun("selection_none")
    try:
        code, _log = run.run_daemon()
        report = recorded(run.layout)
        selections = _selection_records(run.layout)
        agent_prompts = len(run.bridge.selection_prompts)
        ok = (
            code == 0
            and not selections
            and not report["releases"]
            and not report["tasks"]
            and agent_prompts == 0
        )
        _fact(
            checks,
            "with no release active and no candidate, no release is selected "
            "and no work starts",
            ok,
            f"the runtime exited {code} with {len(selections)} selection(s), "
            f"{len(report['releases'])} release(s) and "
            f"{len(report['tasks'])} task(s); selection-agent requests: "
            f"{agent_prompts}",
        )
        signature = {
            "exit": code,
            "selections": len(selections),
            "releases": len(report["releases"]),
            "tasks": len(report["tasks"]),
            "roadmap": [item["title"] for item in report["roadmap"]],
            "selection_agent_prompts": agent_prompts,
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_selection_single_planned() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = SelectionRun("selection_single_planned")
    release_id = "20260101000000_only_planned"
    try:
        before = _planned_release(
            run.layout,
            run.project,
            run.settings,
            run.ledger,
            release_id,
            "Only planned release",
        )
        code, _log = run.run_daemon()
        selections = _selection_records(run.layout)
        selection = selections[-1] if selections else {}
        stored = release_train.load_release(run.layout, release_id) or {}
        agent_prompts = len(run.bridge.selection_prompts)
        chosen = selection.get("chosen") or {}
        ok = (
            code == 0
            and str(before.get("status") or "") == "planned"
            and len(selections) == 1
            and str(selection.get("source") or "") == "automatic"
            and str(selection.get("criterion") or "") == "only candidate"
            and str(chosen.get("kind") or "") == "planned_release"
            and str(chosen.get("release_id") or "") == release_id
            and agent_prompts == 0
            and str(stored.get("status") or "") == "running"
            and stored.get("plan_id") == before.get("plan_id")
            and stored.get("tasks") == before.get("tasks")
        )
        _fact(
            checks,
            "with no release active and one pending planned release, it "
            "becomes the active release without a selection-agent consultation",
            ok,
            f"the release was {before.get('status')} before and "
            f"{stored.get('status')} after; selection source "
            f"{selection.get('source') or '—'} criterion "
            f"{selection.get('criterion') or '—'}; selection-agent requests: "
            f"{agent_prompts}",
        )
        signature = {
            "exit": code,
            "selection_source": str(selection.get("source") or ""),
            "selection_criterion": str(selection.get("criterion") or ""),
            "chosen_kind": str(chosen.get("kind") or ""),
            "chosen_title": str(chosen.get("title") or ""),
            "release_status": str(stored.get("status") or ""),
            "selection_agent_prompts": agent_prompts,
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_selection_single_roadmap() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = SelectionRun("selection_single_roadmap")
    title = "Single roadmap entry"
    description = (
        "The single roadmap entry's recorded description reaches the planner."
    )
    try:
        _roadmap(run.layout, [(title, description)])
        code, _log = run.run_daemon(stop_after_selection=True)
        selections = _selection_records(run.layout)
        selection = selections[-1] if selections else {}
        chosen = selection.get("chosen") or {}
        report = recorded(run.layout)
        roadmap_titles = [item["title"] for item in report["roadmap"]]
        releases = report["releases"]
        release = releases[0] if releases else {}
        release_id = str(release.get("id") or "")
        agent_prompts = len(run.bridge.selection_prompts)
        planner_got = any(
            description in prompt for prompt in run.bridge.planner_prompts
        )
        reflects = _planning_reflects(run.layout, description, release_id)
        facts = {
            "the single candidate was selected automatically": (
                len(selections) == 1
                and str(selection.get("source") or "") == "automatic"
                and str(selection.get("criterion") or "") == "only candidate"
                and str(chosen.get("kind") or "") == "roadmap_entry"
                and str(chosen.get("title") or "") == title
            ),
            "no selection agent was consulted": agent_prompts == 0,
            "the entry is no longer on the roadmap": roadmap_titles == [],
            "exactly one active release carries the entry": (
                len(releases) == 1
                and str(release.get("status") or "") == "running"
                and str(release.get("title") or "") == title
                and str(release.get("request") or "") == description
                and sum(
                    1
                    for item in releases
                    if str(item.get("title") or "") == title
                )
                == 1
            ),
            "the entry's description reached the planner": planner_got,
            "the planning reflects the entry's description": reflects,
        }
        _fact(
            checks,
            "with no release active and one unplanned roadmap entry, it becomes "
            "the active release automatically, leaves the roadmap, and its "
            "description reaches and shapes the plan",
            code == 0 and all(facts.values()),
            (f"the runtime exited {code}; " if code == 0 else "")
            + (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            ),
        )
        signature = {
            "exit": code,
            "selection_source": str(selection.get("source") or ""),
            "selection_criterion": str(selection.get("criterion") or ""),
            "chosen_kind": str(chosen.get("kind") or ""),
            "chosen_title": str(chosen.get("title") or ""),
            "release_status": str(release.get("status") or ""),
            "release_title": str(release.get("title") or ""),
            "release_request": str(release.get("request") or ""),
            "roadmap_after": roadmap_titles,
            "release_count": len(releases),
            "selection_agent_prompts": agent_prompts,
            "planner_got_description": planner_got,
            "planning_reflects_description": reflects,
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_selection_multi_releases() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = SelectionRun("selection_multi_releases")
    first_id = "20260101000000_first_planned"
    second_id = "20260101000001_second_planned"
    try:
        _planned_release(
            run.layout,
            run.project,
            run.settings,
            run.ledger,
            first_id,
            "First pending release",
        )
        _planned_release(
            run.layout,
            run.project,
            run.settings,
            run.ledger,
            second_id,
            "Second pending release",
        )
        code, _log = run.run_daemon()
        selections = _selection_records(run.layout)
        selection = selections[-1] if selections else {}
        chosen = selection.get("chosen") or {}
        first = release_train.load_release(run.layout, first_id) or {}
        second = release_train.load_release(run.layout, second_id) or {}
        agent_prompts = len(run.bridge.selection_prompts)
        systems = run.bridge.selection_systems
        ordered = bool(systems) and all(
            criteria_in_order(system) for system in systems
        )
        facts = {
            "the selection agent was consulted": agent_prompts >= 1,
            "it stated the owner's criteria in order": ordered,
            "it chose exactly one candidate": (
                len(selections) == 1
                and str(selection.get("source") or "") == "model"
                and str(selection.get("criterion") or "") == "queue order"
                and str(chosen.get("release_id") or "") == first_id
            ),
            "only the chosen release became active": (
                str(first.get("status") or "") == "running"
                and str(second.get("status") or "") == "planned"
            ),
        }
        _fact(
            checks,
            "with several pending planned releases, the selection agent "
            "chooses and the earliest in queue order becomes the active release",
            code == 0 and all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            )
            + f"; chosen {chosen.get('title') or '—'} by "
            + f"{selection.get('criterion') or '—'}",
        )
        signature = {
            "exit": code,
            "selection_source": str(selection.get("source") or ""),
            "selection_criterion": str(selection.get("criterion") or ""),
            "chosen_title": str(chosen.get("title") or ""),
            "statuses": {
                "First pending release": str(first.get("status") or ""),
                "Second pending release": str(second.get("status") or ""),
            },
            "selection_agent_prompts": agent_prompts,
            "criteria_in_order": ordered,
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_selection_multi_roadmap() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = SelectionRun("selection_multi_roadmap")
    entries = [
        ("First roadmap entry", "First roadmap entry functionality."),
        ("Second roadmap entry", "Second roadmap entry functionality."),
    ]
    try:
        _roadmap(run.layout, entries)
        code, _log = run.run_daemon(stop_after_selection=True)
        selections = _selection_records(run.layout)
        selection = selections[-1] if selections else {}
        chosen = selection.get("chosen") or {}
        report = recorded(run.layout)
        roadmap_titles = [item["title"] for item in report["roadmap"]]
        active = next(
            (
                item
                for item in report["releases"]
                if str(item.get("status") or "") == "running"
            ),
            {},
        )
        agent_prompts = len(run.bridge.selection_prompts)
        facts = {
            "the selection agent was consulted": agent_prompts >= 1,
            "it chose one of the roadmap entries": (
                len(selections) == 1
                and str(selection.get("source") or "") == "model"
                and str(chosen.get("kind") or "") == "roadmap_entry"
                and str(chosen.get("title") or "") == entries[0][0]
            ),
            "the chosen entry became the active release": (
                str(active.get("title") or "") == entries[0][0]
                and str(active.get("request") or "") == entries[0][1]
            ),
            "the chosen entry left the roadmap and the other stayed": (
                roadmap_titles == [entries[1][0]]
            ),
        }
        _fact(
            checks,
            "with several unplanned roadmap entries, the selection agent "
            "chooses one and only that entry becomes the active release",
            code == 0 and all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            ),
        )
        signature = {
            "exit": code,
            "selection_source": str(selection.get("source") or ""),
            "selection_criterion": str(selection.get("criterion") or ""),
            "chosen_title": str(chosen.get("title") or ""),
            "active_title": str(active.get("title") or ""),
            "active_request": str(active.get("request") or ""),
            "roadmap_after": roadmap_titles,
            "selection_agent_prompts": agent_prompts,
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_selection_release_and_roadmap() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = SelectionRun("selection_release_and_roadmap")
    release_id = "20260101000000_dependent"
    entry_title = "Roadmap piece"
    description = "The roadmap piece reaches the planner and shapes its plan."
    try:
        _planned_release(
            run.layout,
            run.project,
            run.settings,
            run.ledger,
            release_id,
            "Dependent planned release",
            extra={"depends_on": ["Another piece"]},
        )
        _roadmap(run.layout, [(entry_title, description)])
        code, _log = run.run_daemon(stop_after_selection=True)
        selections = _selection_records(run.layout)
        selection = selections[-1] if selections else {}
        chosen = selection.get("chosen") or {}
        report = recorded(run.layout)
        dependent = next(
            (
                item
                for item in report["releases"]
                if str(item.get("id") or "") == release_id
            ),
            {},
        )
        active = next(
            (
                item
                for item in report["releases"]
                if str(item.get("title") or "") == entry_title
            ),
            {},
        )
        roadmap_titles = [item["title"] for item in report["roadmap"]]
        agent_prompts = len(run.bridge.selection_prompts)
        planner_got = any(
            description in prompt for prompt in run.bridge.planner_prompts
        )
        reflects = _planning_reflects(
            run.layout, description, str(active.get("id") or "")
        )
        facts = {
            "the selection agent was consulted and chose the roadmap entry": (
                agent_prompts >= 1
                and len(selections) == 1
                and str(selection.get("source") or "") == "model"
                and str(selection.get("criterion") or "") == "dependency-free"
                and str(chosen.get("kind") or "") == "roadmap_entry"
                and str(chosen.get("title") or "") == entry_title
            ),
            "the roadmap entry became the active release and left the roadmap": (
                str(active.get("status") or "") == "running"
                and str(active.get("request") or "") == description
                and roadmap_titles == []
            ),
            "the pending release stayed planned": (
                str(dependent.get("status") or "") == "planned"
            ),
            "the entry's description reached the planner": planner_got,
            "the planning reflects the entry's description": reflects,
        }
        _fact(
            checks,
            "with a pending release and a roadmap entry both offered, the "
            "selection agent chooses the dependency-free roadmap entry and it "
            "becomes the active release with its description planned",
            code == 0 and all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            ),
        )
        signature = {
            "exit": code,
            "selection_source": str(selection.get("source") or ""),
            "selection_criterion": str(selection.get("criterion") or ""),
            "chosen_kind": str(chosen.get("kind") or ""),
            "chosen_title": str(chosen.get("title") or ""),
            "active_title": str(active.get("title") or ""),
            "active_request": str(active.get("request") or ""),
            "dependent_status": str(dependent.get("status") or ""),
            "roadmap_after": roadmap_titles,
            "planner_got_description": planner_got,
            "planning_reflects_description": reflects,
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def _criterion_scenario(
    name: str,
    first_title: str,
    second_title: str,
    first_extra: dict[str, Any] | None,
    second_extra: dict[str, Any] | None,
    expected_criterion: str,
    *,
    previous_title: str = "",
) -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = SelectionRun(name)
    first_id = "20260101000000_first"
    second_id = "20260101000001_second"
    try:
        if previous_title:
            _released_release(
                run.layout,
                run.project,
                run.settings,
                run.ledger,
                "20251201000000_previous",
                previous_title,
            )
        _planned_release(
            run.layout,
            run.project,
            run.settings,
            run.ledger,
            first_id,
            first_title,
            extra=first_extra,
        )
        _planned_release(
            run.layout,
            run.project,
            run.settings,
            run.ledger,
            second_id,
            second_title,
            extra=second_extra,
        )
        code, _log = run.run_daemon()
        selections = _selection_records(run.layout)
        selection = selections[-1] if selections else {}
        chosen = selection.get("chosen") or {}
        first = release_train.load_release(run.layout, first_id) or {}
        second = release_train.load_release(run.layout, second_id) or {}
        agent_prompts = len(run.bridge.selection_prompts)
        ok = (
            code == 0
            and agent_prompts >= 1
            and len(selections) == 1
            and str(selection.get("source") or "") == "model"
            and str(selection.get("criterion") or "") == expected_criterion
            and str(chosen.get("title") or "") == second_title
            and str(first.get("status") or "") == "planned"
            and str(second.get("status") or "") == "running"
        )
        _fact(
            checks,
            f"among candidates the criterion '{expected_criterion}' selects "
            f"'{second_title}' as the active release",
            ok,
            f"the selection record shows "
            f"{selection.get('criterion') or '—'} choosing "
            f"{chosen.get('title') or '—'}; '{first_title}' is "
            f"{first.get('status') or 'missing'} and '{second_title}' is "
            f"{second.get('status') or 'missing'}; selection-agent requests: "
            f"{agent_prompts}",
        )
        signature = {
            "exit": code,
            "selection_source": str(selection.get("source") or ""),
            "selection_criterion": str(selection.get("criterion") or ""),
            "chosen_title": str(chosen.get("title") or ""),
            "statuses": {
                first_title: str(first.get("status") or ""),
                second_title: str(second.get("status") or ""),
            },
            "selection_agent_prompts": agent_prompts,
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_selection_criterion_dependency() -> dict[str, Any]:
    return _criterion_scenario(
        "selection_criterion_dependency",
        "Dependent candidate",
        "Independent candidate",
        {"depends_on": ["Foundation"]},
        None,
        "dependency-free",
    )


def scenario_selection_criterion_continuation() -> dict[str, Any]:
    return _criterion_scenario(
        "selection_criterion_continuation",
        "Unrelated candidate",
        "Continuation candidate",
        None,
        {"continues": "Earlier work"},
        "direct continuation",
        previous_title="Earlier work",
    )


def scenario_selection_criterion_importance() -> dict[str, Any]:
    return _criterion_scenario(
        "selection_criterion_importance",
        "Low importance candidate",
        "High importance candidate",
        {"importance": "low"},
        {"importance": "high"},
        "importance",
    )


def scenario_roadmap_activation() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = SelectionRun("roadmap_activation")
    entries = [
        ("First roadmap entry", "First roadmap entry functionality."),
        (
            "Second roadmap entry",
            "Second roadmap entry functionality reaches the planner.",
        ),
    ]
    chosen_title, chosen_description = entries[0]
    kept_title, kept_description = entries[1]
    try:
        _roadmap(run.layout, entries)
        code, _log = run.run_daemon(stop_after_selection=True)
        selections = _selection_records(run.layout)
        selection = selections[-1] if selections else {}
        chosen = selection.get("chosen") or {}
        report = recorded(run.layout)
        releases = report["releases"]
        active = next(
            (
                item
                for item in releases
                if str(item.get("title") or "") == chosen_title
            ),
            {},
        )
        roadmap = [
            (item["title"], item["functionality"])
            for item in report["roadmap"]
        ]
        agent_prompts = len(run.bridge.selection_prompts)
        planner_got = any(
            chosen_description in prompt
            for prompt in run.bridge.planner_prompts
        )
        reflects = _planning_reflects(
            run.layout, chosen_description, str(active.get("id") or "")
        )
        copies = sum(
            1
            for item in releases
            if str(item.get("title") or "") == chosen_title
            or str(item.get("request") or "") == chosen_description
        )
        facts = {
            "the selection agent chose the roadmap entry": (
                agent_prompts >= 1
                and len(selections) == 1
                and str(selection.get("source") or "") == "model"
                and str(chosen.get("kind") or "") == "roadmap_entry"
                and str(chosen.get("title") or "") == chosen_title
            ),
            "the entry is no longer on the roadmap": all(
                title != chosen_title for title, _functionality in roadmap
            ),
            "the other roadmap entry is kept whole and in order": roadmap
            == [(kept_title, kept_description)],
            "the active release carries the entry exactly once": (
                len(releases) == 1
                and copies == 1
                and str(active.get("status") or "") == "running"
                and str(active.get("title") or "") == chosen_title
                and str(active.get("request") or "") == chosen_description
            ),
            "the entry's description reached the planner": planner_got,
            "the planning reflects the entry's description": reflects,
        }
        _fact(
            checks,
            "a selected roadmap entry leaves the roadmap, becomes the active "
            "release with its content exactly once and reaches the planner",
            code == 0 and all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            ),
        )
        signature = {
            "exit": code,
            "selection_source": str(selection.get("source") or ""),
            "selection_criterion": str(selection.get("criterion") or ""),
            "chosen_title": str(chosen.get("title") or ""),
            "active_status": str(active.get("status") or ""),
            "active_title": str(active.get("title") or ""),
            "active_request": str(active.get("request") or ""),
            "roadmap_after": roadmap,
            "release_count": len(releases),
            "copies": copies,
            "planner_got_description": planner_got,
            "planning_reflects_description": reflects,
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_version_timing_at_start() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = SelectionRun("version_timing_at_start", version="1.2.3")
    release_id = "20260101000000_version_timing"
    try:
        _planned_release(
            run.layout,
            run.project,
            run.settings,
            run.ledger,
            release_id,
            "Version timing work",
            request="Deliver the version timing work.",
        )
        planned = release_train.load_release(run.layout, release_id) or {}
        repos = planned.setdefault("repos", {}).setdefault("main", {})
        planning_base = str(repos.get("base_version") or "")
        # The planning record holds an older value; the actual latest version
        # changes after planning and before active work begins.
        repos["planned_version"] = "1.3.0"
        release_train.save_release(run.layout, planned)
        planning_planned = str(repos.get("planned_version") or "")
        planning_version = str(repos.get("version") or "")
        _publish_version(run.fixture_root, "1.5.0")
        code, _log = run.run_daemon()
        stored = release_train.load_release(run.layout, release_id) or {}
        stored_repos = dict((stored.get("repos") or {}).get("main") or {})
        plan_path = run.layout.artifact(
            f"{RELEASES_DIR}/{release_id}/plan.md"
        )
        plan_text = (
            plan_path.read_text(encoding="utf-8")
            if plan_path.is_file()
            else ""
        )
        facts = {
            "planning worked from the earlier latest version": (
                planning_base == "1.2.3"
                and planning_planned == "1.3.0"
                and planning_version == ""
            ),
            "active work began at the actual latest version": (
                str(stored.get("status") or "") == "running"
                and str(stored_repos.get("base_version") or "") == "1.5.0"
                and str(stored_repos.get("version") or "") == "1.6.0"
                and str(stored_repos.get("planned_version") or "") == "1.6.0"
            ),
            "the planning-time value did not determine the version": (
                "releases 1.6.0" in plan_text
                and "base 1.5.0" in plan_text
                and "1.3.0" not in plan_text
            ),
        }
        _fact(
            checks,
            "the planned version is derived from the actual latest version at "
            "the start of active work, not from the planning-time record",
            code == 0 and all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            )
            + f"; planning base {planning_base}, planning value "
            f"{planning_planned}; after activation base "
            f"{stored_repos.get('base_version')}, version "
            f"{stored_repos.get('version')}, planned "
            f"{stored_repos.get('planned_version')}",
        )
        signature = {
            "exit": code,
            "planning_base": planning_base,
            "planning_planned": planning_planned,
            "planning_version": planning_version,
            "release_status": str(stored.get("status") or ""),
            "base_version": str(stored_repos.get("base_version") or ""),
            "planned_version": str(stored_repos.get("planned_version") or ""),
            "version": str(stored_repos.get("version") or ""),
            "plan_has_released_version": "releases 1.6.0" in plan_text,
            "plan_has_stale_value": "1.3.0" in plan_text,
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def _confined_plan_response(prompt: str) -> str:
    tasks = [
        {
            "title": CONFINED_REPLAN_OLD_TITLE,
            "summary": "List and run every command from one palette.",
            "repo_id": "main",
            "depends_on": [],
        }
    ]
    if CONFINED_REPLAN_ADDED in prompt:
        tasks.append(
            {
                "title": CONFINED_REPLAN_PLAN_ADDED_TITLE,
                "summary": (
                    "Deliver the added requirement to "
                    + CONFINED_REPLAN_ADDED
                    + "."
                ),
                "repo_id": "main",
                "depends_on": [],
            }
        )
    return _json(
        {
            "notes": (
                "The active release keeps its scope and the owner's added "
                "requirement is covered when the replan carries it."
            ),
            "repositories": [],
            "tasks": tasks,
        }
    )


def _confined_spec_response(prompt: str) -> str:
    body = _section(prompt, "Task intent:\n", "\n\nUser decision log:")
    try:
        intent = json.loads(body) if body else {}
    except json.JSONDecodeError:
        intent = {}
    if not isinstance(intent, dict):
        intent = {}
    title = str(intent.get("title") or "the task")
    statement = str(intent.get("summary") or "") or title
    return _json(_spec(title, statement))


def _confined_product_change(prompt: str) -> str:
    current = _section(
        prompt,
        "Current product description:\n",
        "\n\nLatest owner request:",
    )
    try:
        data = json.loads(current)
    except (TypeError, json.JSONDecodeError):
        data = {}
    if not isinstance(data, dict):
        data = {}
    data["goal"] = (
        str(data.get("goal") or "The local tool.").strip()
        + " Refreshed during the replan."
    )
    data["question"] = None
    data["reason"] = "The replan refreshed the product description."
    return _json(data)


class ConfinedReplanBridge(threading.Thread):
    """Answer the model roles of the confined replan scenario through the bridge."""

    def __init__(
        self, directory: Path, layout: Callable[[], ProjectLayout]
    ) -> None:
        super().__init__(daemon=True)
        self.directory = directory
        self.layout = layout
        self.sizing_prompts: list[str] = []
        self.product_prompts: list[str] = []
        self.planner_prompts: list[str] = []
        self.spec_prompts: list[str] = []
        self.gate_prompts: list[str] = []
        self.unhandled: list[str] = []
        self.failures: list[str] = []
        self._stop = threading.Event()
        self._answered: set[str] = set()

    def stop(self) -> None:
        self._stop.set()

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
                threading.Thread(
                    target=self._guard, args=(name, request), daemon=True
                ).start()
            time.sleep(0.01)

    def _guard(self, name: str, request: dict[str, Any]) -> None:
        try:
            self._reply(name, request)
        except Exception:  # noqa: BLE001 - reported with the result
            self.failures.append(traceback.format_exc(limit=3))

    def _reply(self, name: str, request: dict[str, Any]) -> None:
        messages = request.get("messages") or []
        system = str(messages[0].get("content", "")) if messages else ""
        prompt = str(messages[-1].get("content", "")) if messages else ""
        answer = self._answer(system, prompt)
        if answer is None:
            self.unhandled.append(system[:120])
            self._write(
                name,
                _json({"error": "no answer for this model role"}),
                suffix=".error.json",
            )
            return
        self._write(name, _json({"content": answer}))

    def _answer(self, system: str, prompt: str) -> str | None:
        if CLASSIFY_MARKER in system:
            text = _section(prompt, OWNER_MESSAGE)
            kind = (
                "product_request"
                if text == CONFINED_REPLAN_REQUEST
                else "question"
            )
            return _json({"kind": kind, "reason": "the owner's message"})
        if AGENT_MARKER in system:
            text = _section(prompt, NEW_MESSAGE)
            if text == CONFINED_REPLAN_REQUEST:
                return _json(
                    {
                        "kind": "action",
                        "action": "release_replan",
                        "action_args": {"changes": CONFINED_REPLAN_ADDED},
                    }
                )
            return _json({"kind": "answer", "reply": ""})
        if NARRATE_MARKER in system:
            return _narration(prompt)
        if REQUEST_MARKER in system:
            return _json(CONFINED_REFRESHED_REQUEST)
        if PRODUCT_MARKER in system:
            self.product_prompts.append(prompt)
            return _confined_product_change(prompt)
        if SIZING_MARKER in system:
            self.sizing_prompts.append(prompt)
            return _json(CONFINED_REPLAN_SIZING)
        if SPEC_MARKER in system:
            self.spec_prompts.append(prompt)
            return _confined_spec_response(prompt)
        if GATE_MARKER in system:
            self.gate_prompts.append(prompt)
            return _json(RELEASE_REVIEW)
        if PLANNER_MARKER in system:
            self.planner_prompts.append(prompt)
            return _confined_plan_response(prompt)
        return None

    def _write(
        self, name: str, text: str, suffix: str = ".response.json"
    ) -> None:
        path = self.directory / f"{name}{suffix}"
        temporary = self.directory / f"{name}.tmp"
        temporary.write_text(text, encoding="utf-8")
        os.replace(temporary, path)


def _confined_snapshot(
    layout: ProjectLayout, target_id: str
) -> dict[str, Any]:
    """Everything outside the replanned release that a replan must leave."""
    product_state = product_layer.load(layout)

    def text(path: Path) -> str:
        return path.read_text(encoding="utf-8") if path.is_file() else ""

    releases: dict[str, dict[str, str]] = {}
    root = layout.artifact(RELEASES_DIR)
    if root.is_dir():
        for directory in sorted(root.iterdir()):
            if not directory.is_dir() or directory.name == target_id:
                continue
            files: dict[str, str] = {}
            for path in sorted(directory.rglob("*")):
                if path.is_file():
                    files[path.relative_to(directory).as_posix()] = text(path)
            releases[directory.name] = files
    request_dir = layout.artifact("docs/program/requests")
    requests: dict[str, str] = {}
    if request_dir.is_dir():
        for path in sorted(request_dir.glob("*.md")):
            requests[path.name] = text(path)
    tasks_outside = {
        str(task.get("id") or ""): task
        for task in recorded(layout)["tasks"]
        if str(task.get("release_id") or "") != target_id
    }
    return {
        "description": {
            "goal": product_state.get("goal") or "",
            "stacks": product_state.get("stacks") or [],
            "repositories": product_state.get("repositories") or [],
            "decisions": product_state.get("decisions") or [],
            "decisions_doc": text(
                layout.artifact(product_layer.DECISIONS_FILE)
            ),
        },
        "roadmap": product_state.get("roadmap") or {"milestones": []},
        "sizing": product_state.get("sizing") or {},
        "releases": releases,
        "tasks": tasks_outside,
        "requests": requests,
    }


def confined_replan_facts(
    before: dict[str, Any],
    after: dict[str, Any],
    *,
    added: str,
    release: dict[str, Any],
    plan_text: str,
    task_texts: list[str],
    sizing_prompts: int,
    outcome_completed: bool,
    answer: str,
) -> dict[str, bool]:
    """The facts the confined replan real-run scenario fails on."""
    before_requests = dict(before.get("requests") or {})
    after_requests = dict(after.get("requests") or {})
    requests_unchanged = all(
        after_requests.get(name) == text
        for name, text in before_requests.items()
    )
    added_in_tasks = bool(added) and any(
        added in text for text in task_texts
    )
    return {
        "the owner's replan was carried out and stated": bool(
            outcome_completed and "replanned" in answer.lower()
        ),
        "the added requirement is in the new plan": bool(
            added
            and str(release.get("plan_id") or "")
            and added in plan_text
            and added_in_tasks
        ),
        "no volume sizing step ran": sizing_prompts == 0,
        "the product description is unchanged": (
            before.get("description") == after.get("description")
        ),
        "the roadmap is unchanged": (
            before.get("roadmap") == after.get("roadmap")
        ),
        "the sizing of other requests is unchanged": (
            before.get("sizing") == after.get("sizing")
            and requests_unchanged
        ),
        "every other release and its tasks are unchanged": (
            before.get("releases") == after.get("releases")
            and before.get("tasks") == after.get("tasks")
        ),
    }


def _confined_new_plan_texts(
    layout: ProjectLayout, release: dict[str, Any]
) -> tuple[str, list[str]]:
    release_id = str(release.get("id") or "")
    plan_id = str(release.get("plan_id") or "")
    plan_text = ""
    if plan_id:
        path = layout.artifact(f"docs/program/plans/{plan_id}.md")
        if path.is_file():
            plan_text = path.read_text(encoding="utf-8")
    task_texts: list[str] = []
    for task in recorded(layout)["tasks"]:
        if str(task.get("release_id") or "") != release_id:
            continue
        if str(task.get("status") or "") == "cancelled":
            continue
        pieces = [
            str(task.get("title") or ""),
            str(task.get("summary") or ""),
        ]
        spec_ref = str(task.get("spec") or "")
        if spec_ref:
            path = layout.artifact(spec_ref)
            if path.is_file():
                pieces.append(path.read_text(encoding="utf-8"))
        task_texts.append("\n".join(pieces))
    return plan_text, task_texts


class ConfinedReplanRun:
    """One confined replan scenario's fresh, short-lived project state."""

    def __init__(self, name: str) -> None:
        started = time.monotonic()
        self.name = name
        self.home = Path(
            tempfile.mkdtemp(prefix=f"forgel-confined-replan-{name}-")
        )
        self.fixture_root = self.home / "fixture"
        _fixture(self.fixture_root)
        self.settings = _selection_settings(self.home)
        self.ledger = Ledger(self.settings.db_path)
        adopted = adopt_repository(
            self.settings,
            self.ledger,
            str(self.fixture_root),
            brief="A small local tool for the confined replan scenario.",
            name="tool",
        )
        project = self.ledger.get_project(adopted.project_id)
        if project is None:
            raise AssertionError("the project is missing from the ledger")
        self.project = project
        self.project_id = str(adopted.project_id)
        self.layout = ProjectLayout.detect(project["workspace"])
        self.bridge = ConfinedReplanBridge(self.home / "bridge", lambda: self.layout)
        self.bridge.start()
        self.session: Session | None = None
        self.reset_seconds = time.monotonic() - started

    def open_session(self) -> Session:
        self.session = Session(self.home, self.project_id)
        return self.session

    def close(self) -> None:
        started = time.monotonic()
        if self.session is not None:
            self.session.close()
            self.session = None
        self.bridge.stop()
        self.bridge.join(timeout=1.0)
        self.ledger.close()
        shutil.rmtree(self.home, ignore_errors=True)
        self.reset_seconds += time.monotonic() - started


def _confined_product_state(layout: ProjectLayout) -> None:
    product_layer.save(
        layout,
        {
            "goal": "A small local tool with a command palette.",
            "stacks": [{"name": "Python", "parts": ["tool"]}],
            "repositories": [
                {
                    "id": "main",
                    "role": "application",
                    "function": "The local tool.",
                }
            ],
            "decisions": [
                {
                    "id": "D-001",
                    "decision": "Keep the work local to one release.",
                    "source": "owner message",
                    "supersedes": "",
                }
            ],
            "roadmap": {
                "milestones": [
                    {
                        "title": "Add the plugin marketplace",
                        "status": product_layer.RECORDED_RELEASE,
                        "release": "",
                        "functionality": (
                            "A marketplace that finds and installs plugins."
                        ),
                        "request_digest": "other-request-digest",
                    },
                    {
                        "title": "Add the sync service",
                        "status": product_layer.RECORDED_RELEASE,
                        "release": "",
                        "functionality": (
                            "A sync service that keeps settings in step."
                        ),
                        "request_digest": "other-request-digest",
                    },
                ]
            },
            "sizing": {
                "kind": "several_releases",
                "request_digest": "other-request-digest",
                "releases": [
                    {
                        "title": CONFINED_REPLAN_OLD_TITLE,
                        "functionality": (
                            "A palette that lists and runs every command."
                        ),
                    },
                    {
                        "title": "Add the plugin marketplace",
                        "functionality": (
                            "A marketplace that finds and installs plugins."
                        ),
                    },
                    {
                        "title": "Add the sync service",
                        "functionality": (
                            "A sync service that keeps settings in step."
                        ),
                    },
                ],
            },
            "request_digest": "other-request-digest",
        },
    )
    other = layout.artifact(
        "docs/program/requests/20260101000000_other_request.md"
    )
    other.parent.mkdir(parents=True, exist_ok=True)
    other.write_text(
        "# Other request\n\n- Keep this stored requirement unchanged.\n",
        encoding="utf-8",
    )


def _confined_other_release(
    run: ConfinedReplanRun,
    release_id: str,
    title: str,
    status: str,
) -> None:
    task = tasks.create_task(
        run.layout,
        f"{title} work",
        [f"Deliver: {title}."],
        [f"{title} is delivered."],
        repo_id="main",
        release_id=release_id,
        release_class="minor",
        task_id=f"{release_id}_task",
        summary=f"Deliver: {title}.",
    )
    release = release_train.plan_release(
        run.layout,
        run.project,
        release_id,
        title=title,
        request=f"Deliver: {title}.",
        release_class="minor",
        task_items=[task],
        ledger=run.ledger,
        settings=run.settings,
    )
    release["status"] = status
    release_train.save_release(run.layout, release)


def _confined_active_release(
    run: ConfinedReplanRun, release_id: str
) -> None:
    old = tasks.create_task(
        run.layout,
        CONFINED_REPLAN_OLD_TITLE,
        ["List and run every command from one palette."],
        ["The palette lists and runs every command."],
        repo_id="main",
        release_id=release_id,
        release_class="minor",
        task_id=f"{release_id}_old",
        summary="The original palette work.",
    )
    tasks.update_task(run.layout, str(old["id"]), status="running")
    stored = tasks.get_task(run.layout, str(old["id"])) or old
    release = release_train.plan_release(
        run.layout,
        run.project,
        release_id,
        title=CONFINED_REPLAN_OLD_TITLE,
        request=CONFINED_REPLAN_OLD_REQUEST,
        release_class="minor",
        task_items=[stored],
        ledger=run.ledger,
        settings=run.settings,
        scope={
            "release": {
                "title": CONFINED_REPLAN_OLD_TITLE,
                "functionality": (
                    "A palette that lists and runs every command."
                ),
                "position": 1,
                "count": 3,
            },
            "later": [
                {
                    "title": "Add the plugin marketplace",
                    "functionality": (
                        "A marketplace that finds and installs plugins."
                    ),
                },
                {
                    "title": "Add the sync service",
                    "functionality": "A sync service that keeps settings in step.",
                },
            ],
        },
    )
    release = release_train.load_release(run.layout, release_id) or release
    release["status"] = "running"
    release_train.save_release(run.layout, release)


def scenario_confined_replan() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = ConfinedReplanRun("confined_replan")
    target_id = "20260103000000_active_release"
    try:
        _confined_product_state(run.layout)
        _confined_other_release(
            run,
            "20260101000000_other_release",
            "Other release",
            "released",
        )
        _confined_other_release(
            run,
            "20260102000000_later_release",
            "Later release",
            "planned",
        )
        _confined_active_release(run, target_id)
        before = _confined_snapshot(run.layout, target_id)
        session = run.open_session()
        _request, said, outcome = session.answer(CONFINED_REPLAN_REQUEST)
        after = _confined_snapshot(run.layout, target_id)
        release = release_train.load_release(run.layout, target_id) or {}
        plan_text, task_texts = _confined_new_plan_texts(
            run.layout, release
        )
        facts = confined_replan_facts(
            before,
            after,
            added=CONFINED_REPLAN_ADDED,
            release=release,
            plan_text=plan_text,
            task_texts=task_texts,
            sizing_prompts=len(run.bridge.sizing_prompts),
            outcome_completed=str(outcome.get("outcome") or "")
            == "completed",
            answer=said,
        )
        _fact(
            checks,
            "the owner's replan of an active release through the real studio "
            "session puts the added requirement in the new plan while no "
            "sizing runs and the product, roadmap, other requests' sizing "
            "and other releases stay unchanged",
            all(facts.values()),
            f"the session answered with {outcome.get('outcome') or 'none'} "
            f"and release {target_id} is "
            f"{release.get('status') or 'missing'}; "
            + (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            )
            + (
                f"; unhandled model roles: {run.bridge.unhandled[-2:]}"
                if run.bridge.unhandled
                else ""
            )
            + (
                f"; bridge failures: {run.bridge.failures[-1]}"
                if run.bridge.failures
                else ""
            ),
        )
        signature = {
            "outcome": str(outcome.get("outcome") or ""),
            "answer_replanned": "replanned" in said.lower(),
            "release_id": str(release.get("id") or ""),
            "release_status": str(release.get("status") or ""),
            "plan_recorded": bool(str(release.get("plan_id") or "")),
            "sizing_prompts": len(run.bridge.sizing_prompts),
            "facts": {key: bool(value) for key, value in facts.items()},
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


# ------------------------------------------- owner message scenarios

OWNER_SECOND_QUESTION = "What comes after the current task?"
OWNER_SECOND_ANSWER = "The next stage follows the recorded release order."
OWNER_CURRENT_RESPEC_REQUEST = (
    "Change this task's requirements: the tool must also show a status line."
)
OWNER_CURRENT_RESPEC_CHANGE = "the tool must also show a status line"
OWNER_QUEUED_RESPEC_REQUEST = (
    "Change the queued task's requirements: the report must also name the "
    "release."
)
OWNER_QUEUED_RESPEC_CHANGE = "the report must also name the release"
OWNER_REPLAN_ADDED = CONFINED_REPLAN_ADDED
OWNER_ROADMAP_REQUEST = "Also add billing exports to a later release."
OWNER_ROADMAP_TITLE = "Add billing exports"
OWNER_ROADMAP_GOAL = "Add billing exports to a later release."
OWNER_NEW_REQUEST = "Add a --quiet flag that suppresses normal output."
OWNER_CANCEL_REQUEST = (
    "Drop the task that is running now; it should not be worked."
)
OWNER_RELEASE_ID = "20260104000000_owner_step_release"
OWNER_TASK_ID = "20260104000100_owner_step_task"
OWNER_QUEUED_ID = "20260104000200_owner_queued_task"


def _owner_product_state(
    layout: ProjectLayout, roadmap: list[tuple[str, str]] | None = None
) -> None:
    product_layer.save(
        layout,
        {
            "goal": "A small local tool that answers questions about its work.",
            "stacks": [{"name": "Python", "parts": ["tool"]}],
            "repositories": [
                {
                    "id": "main",
                    "role": "application",
                    "function": "The local tool.",
                }
            ],
            "decisions": [
                {
                    "id": "D-001",
                    "decision": "Keep the work local to one release.",
                    "source": "owner message",
                    "supersedes": "",
                }
            ],
            "roadmap": {
                "milestones": [
                    {
                        "title": title,
                        "status": product_layer.RECORDED_RELEASE,
                        "release": "",
                        "functionality": functionality,
                        "request_digest": "",
                    }
                    for title, functionality in (roadmap or [])
                ]
            },
            "sizing": {},
            "request_digest": "",
        },
    )


def _owner_task(
    run: "OwnerMessageRun",
    task_id: str,
    title: str,
    release_id: str,
    *,
    order: int = 1,
    written: bool = True,
    requirement: str = "",
) -> dict[str, Any]:
    statement = requirement or f"Deliver {title}."
    spec_ref = ""
    if written:
        spec_ref = f"docs/program/specs/{task_id}.md"
        path = run.layout.artifact(spec_ref)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            specs.render_spec(_spec(title, statement), task_id, "", "main"),
            encoding="utf-8",
        )
    return tasks.create_task(
        run.layout,
        title,
        [statement],
        [statement],
        repo_id="main",
        test_command=list(TASK_TEST_COMMAND),
        plan_goal=title,
        order=order,
        spec=spec_ref,
        task_id=task_id,
        release_id=release_id,
        release_class="minor",
        summary=statement,
    )


def _owner_release(
    run: "OwnerMessageRun",
    release_id: str,
    title: str,
    task_items: list[dict[str, Any]],
    *,
    status: str = "running",
    plan_id: str = "",
) -> dict[str, Any]:
    release = release_train.plan_release(
        run.layout,
        run.project,
        release_id,
        title=title,
        request=f"Deliver {title}.",
        release_class="minor",
        task_items=task_items,
        plan_id=plan_id,
        ledger=run.ledger,
        settings=run.settings,
    )
    release = release_train.load_release(run.layout, release_id) or release
    release["status"] = status
    release_train.save_release(run.layout, release)
    return release


def _owner_roles(roles: list[str]) -> tuple[list[int], list[int]]:
    coding = [index for index, role in enumerate(roles) if role == "coding"]
    agents = [index for index, role in enumerate(roles) if role == "agent"]
    return coding, agents


def _owner_transcript(layout: ProjectLayout, task_id: str) -> list[dict[str, Any]]:
    path = transcripts.transcript_path(layout, task_id)
    if not path.is_file():
        return []
    entries: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(item, dict):
            entries.append(item)
    return entries


def _owner_task_after(layout: ProjectLayout, task_id: str) -> dict[str, Any]:
    return next(
        (
            task
            for task in recorded(layout)["tasks"]
            if str(task.get("id") or "") == task_id
        ),
        {},
    )


def _owner_release_after(layout: ProjectLayout, release_id: str) -> dict[str, Any]:
    return release_train.load_release(layout, release_id) or {}


class OwnerMessageBridge(threading.Thread):
    """Answer the model roles of one owner-message scenario through the bridge."""

    def __init__(
        self,
        directory: Path,
        layout: Callable[[], ProjectLayout],
        hold_role: str = "coding",
        test_command: list[str] | None = None,
    ) -> None:
        super().__init__(daemon=True)
        self.directory = directory
        self.layout = layout
        self.hold_role = hold_role
        self.test_command = list(test_command or TASK_TEST_COMMAND)
        self.started = threading.Event()
        self.release = threading.Event()
        self.targets: dict[str, str] = {}
        self.roles: list[str] = []
        self.coding_prompts: list[str] = []
        self.sizing_prompts: list[str] = []
        self.planner_prompts: list[str] = []
        self.product_prompts: list[str] = []
        self.unhandled: list[str] = []
        self.failures: list[str] = []
        self.agent_release_status: list[str] = []
        self._stop = threading.Event()
        self._answered: set[str] = set()
        self._held = False
        self._answer_hold = False
        self._answer_pending = False
        self._answer_held = False
        self.answer_release = threading.Event()
        self._lock = threading.Lock()

    def stop(self) -> None:
        self._stop.set()
        self.release.set()
        self.answer_release.set()

    def hold_after_answer(self) -> None:
        """Hold the next model call after the chat agent's answer until read."""

        with self._lock:
            self._answer_hold = True
            self._answer_pending = False
            self._answer_held = False
        self.answer_release.clear()

    def release_answer(self) -> None:
        """Let the work continue once the owner's answer has been read."""

        self.answer_release.set()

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
                threading.Thread(
                    target=self._guard, args=(name, request), daemon=True
                ).start()
            time.sleep(0.01)

    def _guard(self, name: str, request: dict[str, Any]) -> None:
        try:
            self._reply(name, request)
        except Exception:  # noqa: BLE001 - reported with the result
            self.failures.append(traceback.format_exc(limit=3))

    def _reply(self, name: str, request: dict[str, Any]) -> None:
        messages = request.get("messages") or []
        system = str(messages[0].get("content", "")) if messages else ""
        prompt = str(messages[-1].get("content", "")) if messages else ""
        if self._role(system) == "coding":
            with self._lock:
                self.coding_prompts.append(
                    "\n\n".join(
                        str(item.get("content", ""))
                        for item in messages
                        if item.get("role") == "user"
                    )
                )
        answer = self._answer(system, prompt)
        if answer is None:
            self.unhandled.append(system[:120])
            self._write(
                name,
                _json({"error": "no answer for this model role"}),
                suffix=".error.json",
            )
            return
        self._write(name, _json({"content": answer}))

    @staticmethod
    def _role(system: str) -> str:
        for marker, role in (
            (CLASSIFY_MARKER, "classify"),
            (SIZING_MARKER, "sizing"),
            (PRODUCT_MARKER, "product"),
            (SPEC_MARKER, "spec"),
            (GATE_MARKER, "gate"),
            (PLANNER_MARKER, "planner"),
            (SELECTION_MARKER, "selection"),
            (CODING_MARKER, "coding"),
            (REVIEW_MARKER, "review"),
            (VERDICT_GATE_MARKER, "verdict_gate"),
            (AUDIT_MARKER, "audit"),
            (AUDIT_GATE_MARKER, "audit_gate"),
            (COMPLETION_MARKER, "completion"),
            (REQUEST_MARKER, "request"),
            (AGENT_MARKER, "agent"),
            (NARRATE_MARKER, "narrate"),
        ):
            if marker in system:
                return role
        return ""

    def _answer(self, system: str, prompt: str) -> str | None:
        role = self._role(system)
        hold_answer = False
        with self._lock:
            self.roles.append(role)
            if self._answer_hold and role == "agent":
                self._answer_pending = True
                self._answer_held = False
            elif (
                self._answer_hold
                and self._answer_pending
                and not self._answer_held
            ):
                self._answer_held = True
                hold_answer = True
        if hold_answer:
            self.answer_release.wait(timeout=180)
        if self.hold_role and role == self.hold_role:
            hold = False
            with self._lock:
                if not self._held:
                    self._held = True
                    hold = True
            if hold:
                self.started.set()
                self.release.wait(timeout=180)
        if CLASSIFY_MARKER in system:
            text = _section(prompt, OWNER_MESSAGE)
            kind = (
                "question"
                if text in {STATUS_REQUEST, OWNER_SECOND_QUESTION}
                else "product_request"
            )
            return _json({"kind": kind, "reason": "the owner's message"})
        if AGENT_MARKER in system:
            current = release_train.load_release(self.layout(), OWNER_RELEASE_ID)
            with self._lock:
                self.agent_release_status.append(
                    str((current or {}).get("status") or "")
                )
            return self._agent(_section(prompt, NEW_MESSAGE), prompt)
        if NARRATE_MARKER in system:
            return _narration(prompt)
        if SIZING_MARKER in system:
            self.sizing_prompts.append(prompt)
            return _json(self._sizing(prompt))
        if PRODUCT_MARKER in system:
            self.product_prompts.append(prompt)
            return self._product_answer(prompt)
        if SPEC_MARKER in system:
            return self._spec_answer(prompt)
        if GATE_MARKER in system:
            return _json(RELEASE_REVIEW)
        if PLANNER_MARKER in system:
            self.planner_prompts.append(prompt)
            return self._plan_answer(prompt)
        if CODING_MARKER in system:
            return self._coding_answer()
        if REVIEW_MARKER in system:
            return _json(_review_verdict(prompt))
        if VERDICT_GATE_MARKER in system:
            return _json(_review_gate_decision())
        if AUDIT_MARKER in system:
            if "Chunk scope:" in prompt:
                return _json({"findings": []})
            return _json(OWNER_AUDIT_PASS)
        if AUDIT_GATE_MARKER in system:
            return _json(OWNER_AUDIT_GATE_AGREE)
        if COMPLETION_MARKER in system:
            return _json(self._completion_answer(prompt))
        if REQUEST_MARKER in system:
            return _json(self._request_answer(prompt))
        if SELECTION_MARKER in system:
            return _selection_response(prompt)
        return None

    def _agent(self, text: str, prompt: str) -> str:
        if text == STATUS_REQUEST:
            return _json({"kind": "answer", "reply": _state_block(prompt)})
        if text == OWNER_SECOND_QUESTION:
            return _json({"kind": "answer", "reply": OWNER_SECOND_ANSWER})
        if text == OWNER_CURRENT_RESPEC_REQUEST:
            return _json(
                {
                    "kind": "action",
                    "action": "runtime",
                    "action_args": {
                        "operation": "task_respec",
                        "task_id": self.targets.get("current", ""),
                        "changes": OWNER_CURRENT_RESPEC_CHANGE,
                    },
                }
            )
        if text == OWNER_QUEUED_RESPEC_REQUEST:
            return _json(
                {
                    "kind": "action",
                    "action": "runtime",
                    "action_args": {
                        "operation": "task_respec",
                        "task_id": self.targets.get("queued", ""),
                        "changes": OWNER_QUEUED_RESPEC_CHANGE,
                    },
                }
            )
        if text == CONFINED_REPLAN_REQUEST:
            return _json(
                {
                    "kind": "action",
                    "action": "release_replan",
                    "action_args": {"changes": OWNER_REPLAN_ADDED},
                }
            )
        if text == OWNER_ROADMAP_REQUEST:
            return _json(
                {
                    "kind": "action",
                    "action": "plan",
                    "action_args": {
                        "goal": OWNER_ROADMAP_GOAL,
                        "title": OWNER_ROADMAP_TITLE,
                    },
                }
            )
        if text == OWNER_NEW_REQUEST:
            return _json(
                {
                    "kind": "action",
                    "action": "plan",
                    "action_args": {"goal": OWNER_NEW_REQUEST},
                }
            )
        if text == OWNER_CANCEL_REQUEST:
            running = _running(recorded(self.layout())) or {}
            return _json(
                {
                    "kind": "action",
                    "action": "runtime",
                    "action_args": {
                        "operation": "task_cancel",
                        "task_id": str(running.get("id") or ""),
                    },
                }
            )
        if text == STOP_REQUEST:
            return _json(
                {
                    "kind": "action",
                    "action": "release_stop",
                    "action_args": {
                        "release_id": self.targets.get("release", "")
                    },
                }
            )
        return _json({"kind": "answer", "reply": ""})

    def _sizing(self, prompt: str) -> dict[str, Any]:
        request = _section(
            prompt, "New product request:\n", "\n\nReal conversation"
        )
        if request == OWNER_NEW_REQUEST:
            return {
                "sizing": {
                    "kind": "one_release",
                    "releases": [
                        {
                            "title": "Add the quiet flag",
                            "functionality": OWNER_NEW_REQUEST,
                        }
                    ],
                },
                "reason": "One small change.",
            }
        return SIZING_COMPACT

    def _product_answer(self, prompt: str) -> str:
        current = _section(
            prompt,
            "Current product description:\n",
            "\n\nLatest owner request:",
        )
        try:
            data = json.loads(current)
        except (TypeError, json.JSONDecodeError):
            data = {}
        if not isinstance(data, dict):
            data = {}
        data["question"] = None
        data["reason"] = "The recorded description still holds."
        return _json(data)

    def _spec_answer(self, prompt: str) -> str:
        changes = _section(prompt, REPLACE_MARKER, "\n\nRewrite the")
        if changes:
            body = _section(prompt, "Task intent:\n", "\n\n")
            try:
                intent = json.loads(body) if body else {}
            except json.JSONDecodeError:
                intent = {}
            title = (
                str(intent.get("title") or "the task")
                if isinstance(intent, dict)
                else "the task"
            )
            return _json(_spec(title, changes))
        return _confined_spec_response(prompt)

    def _plan_answer(self, prompt: str) -> str:
        if OWNER_NEW_REQUEST in prompt:
            return _json(
                {
                    "notes": "One small task.",
                    "repositories": [],
                    "tasks": [
                        {
                            "title": "Add the quiet flag",
                            "summary": OWNER_NEW_REQUEST,
                            "repo_id": "main",
                            "depends_on": [],
                        }
                    ],
                }
            )
        return _confined_plan_response(prompt)

    def _request_answer(self, prompt: str) -> dict[str, Any]:
        if OWNER_REPLAN_ADDED in prompt or "palette" in prompt.lower():
            return CONFINED_REFRESHED_REQUEST
        return {
            "title": "The requested tool change",
            "summary": OWNER_NEW_REQUEST,
            "product_intent": "Deliver the owner's request.",
            "user_experience": OWNER_NEW_REQUEST,
            "goals": [OWNER_NEW_REQUEST],
            "non_goals": [],
            "requirements": [OWNER_NEW_REQUEST],
            "acceptance": [OWNER_NEW_REQUEST],
            "constraints": [],
            "assumptions": [],
            "user_decisions": [],
            "risks": [],
            "open_questions": [],
        }

    def _coding_answer(self) -> str:
        target = self.layout().repo_path("main") / "owner_feature.py"
        if target.exists():
            return _json(
                {
                    "action": "done",
                    "summary": "Implemented the requested change.",
                    "files": ["owner_feature.py"],
                    "test_command": list(self.test_command),
                }
            )
        return _json(
            {
                "action": "write_file",
                "path": "owner_feature.py",
                "content": "OWNER_FEATURE = True\n",
            }
        )

    def _completion_answer(self, prompt: str) -> dict[str, Any]:
        block = _section(prompt, "Uncommitted product files:\n", "\n\n")
        paths: list[str] = []
        for line in block.splitlines():
            text = line.strip()
            if not text.startswith("- "):
                continue
            name = text[2:].split(" (", 1)[0].strip()
            if name and name != "none":
                paths.append(name)
        return {"commit": paths, "revert": [], "ignore": [], "escalate": []}

    def _write(
        self, name: str, text: str, suffix: str = ".response.json"
    ) -> None:
        path = self.directory / f"{name}{suffix}"
        temporary = self.directory / f"{name}.tmp"
        temporary.write_text(text, encoding="utf-8")
        os.replace(temporary, path)


class OwnerMessageRun:
    """One owner-message scenario's fresh, short-lived project state."""

    def __init__(self, name: str, hold_role: str = "coding") -> None:
        started = time.monotonic()
        self.name = name
        self.home = Path(
            tempfile.mkdtemp(prefix=f"forgel-owner-message-{name}-")
        )
        self.fixture_root = self.home / "fixture"
        _fixture(self.fixture_root)
        self.settings = _selection_settings(self.home)
        self.ledger = Ledger(self.settings.db_path)
        adopted = adopt_repository(
            self.settings,
            self.ledger,
            str(self.fixture_root),
            brief="A small local tool for the owner message scenario.",
            name="tool",
        )
        project = self.ledger.get_project(adopted.project_id)
        if project is None:
            raise AssertionError("the project is missing from the ledger")
        self.project = project
        self.project_id = str(adopted.project_id)
        self.layout = ProjectLayout.detect(project["workspace"])
        self.repo = self.layout.repo_path("main")
        self.bridge = OwnerMessageBridge(
            self.home / "bridge", lambda: self.layout, hold_role=hold_role
        )
        self.bridge.start()
        self.daemons: list[subprocess.Popen[bytes]] = []
        self.log_handles: list[Any] = []
        self.log_paths: dict[subprocess.Popen[bytes], Path] = {}
        self.reset_seconds = time.monotonic() - started

    def start_daemon(self, once: bool = True) -> subprocess.Popen[bytes]:
        log_path = self.home / f"daemon-{len(self.daemons) + 1}.log"
        handle = log_path.open("wb")
        self.log_handles.append(handle)
        argv = [sys.executable, "-m", "forgel", "daemon"]
        if once:
            argv.append("--once")
        argv += ["--home", str(self.home)]
        process = subprocess.Popen(
            argv,
            cwd=str(ROOT),
            env=_child_environment(self.home),
            stdin=subprocess.DEVNULL,
            stdout=handle,
            stderr=subprocess.STDOUT,
        )
        self.daemons.append(process)
        self.log_paths[process] = log_path
        _wait_for(
            lambda: forwarding.endpoint_record_path(self.home).exists()
            or process.poll() is not None,
            30.0,
            interval=0.02,
        )
        return process

    def say(self, text: str, timeout: float = 120.0) -> dict[str, Any]:
        process = _start_say(
            self.home, self.project_id, text, self.repo
        )
        return _say_result(process, timeout=timeout)

    def stop_daemon(
        self, process: subprocess.Popen[bytes], timeout: float = 90.0
    ) -> tuple[int, str]:
        if process.poll() is None:
            process.send_signal(signal.SIGTERM)
            try:
                process.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=30.0)
        return self._daemon_outcome(process)

    def wait_daemon(
        self, process: subprocess.Popen[bytes], timeout: float = 180.0
    ) -> tuple[int, str]:
        """Let a one-cycle daemon finish its task on its own, then report."""

        try:
            process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            return self.stop_daemon(process)
        return self._daemon_outcome(process)

    def _daemon_outcome(
        self, process: subprocess.Popen[bytes]
    ) -> tuple[int, str]:
        code = process.returncode if process.returncode is not None else -1
        path = self.log_paths.get(process)
        text = (
            path.read_text(encoding="utf-8", errors="replace")
            if path is not None and path.is_file()
            else ""
        )
        return code, text

    def close(self) -> None:
        started = time.monotonic()
        for process in self.daemons:
            if process.poll() is None:
                try:
                    process.send_signal(signal.SIGTERM)
                except OSError:
                    pass
                try:
                    process.wait(timeout=10.0)
                except subprocess.TimeoutExpired:
                    process.kill()
                    try:
                        process.wait(timeout=10.0)
                    except subprocess.TimeoutExpired:
                        pass
        self.daemons = []
        for handle in self.log_handles:
            try:
                handle.close()
            except OSError:
                pass
        self.log_handles = []
        self.bridge.release.set()
        self.bridge.stop()
        self.bridge.join(timeout=1.0)
        self.ledger.close()
        shutil.rmtree(self.home, ignore_errors=True)
        self.reset_seconds += time.monotonic() - started


def scenario_owner_message_step_boundary() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_step_boundary")
    try:
        _owner_product_state(
            run.layout,
            [("Later release", "Later release functionality.")],
        )
        task = _owner_task(
            run,
            OWNER_TASK_ID,
            "Owner step task",
            OWNER_RELEASE_ID,
            requirement="Deliver the owner step task.",
        )
        _owner_release(
            run, OWNER_RELEASE_ID, "Owner step release", [task]
        )
        run.bridge.targets["current"] = OWNER_TASK_ID
        run.bridge.targets["release"] = OWNER_RELEASE_ID
        process = run.start_daemon(once=True)
        started = _wait_for(lambda: run.bridge.started.is_set(), 60.0)
        first = _start_say(
            run.home, run.project_id, STATUS_REQUEST, run.repo
        )
        first_waiting = _client_waiting(first)
        second = _start_say(
            run.home, run.project_id, OWNER_SECOND_QUESTION, run.repo
        )
        second_waiting = _client_waiting(second)
        run.bridge.release.set()
        first_result = _say_result(first, timeout=120.0)
        second_result = _say_result(second, timeout=120.0)
        code, daemon_log = run.wait_daemon(process)
        report = recorded(run.layout)
        task_after = _owner_task_after(run.layout, OWNER_TASK_ID)
        first_data = dict(first_result.get("data") or {})
        second_data = dict(second_result.get("data") or {})
        first_answer = str(first_data.get("text") or "")
        second_answer = str(second_data.get("text") or "")
        roles = list(run.bridge.roles)
        coding, agents = _owner_roles(roles)
        actions = [
            str(item.get("action") or "")
            for item in _owner_transcript(run.layout, OWNER_TASK_ID)
        ]
        wanted = [
            f"Current release: {OWNER_RELEASE_ID} — Owner step release",
            "Release stage: execution — working on the release tasks "
            "(0 of 1 tasks done)",
            f"Current task: {OWNER_TASK_ID} — Owner step task",
            "Task status: running",
            "Task stage: execution — implementing the change",
            "Working now: the coder — decide the next implementation step",
            "Later release — Later release functionality.",
            "Control flow, in order:",
        ] + [f"- {stage}: {owner}" for stage, owner, _detail in PROCESS]
        missing = [item for item in wanted if item not in first_answer]
        step_index = daemon_log.find(
            "an owner message was taken up at a step boundary"
        )
        resume_index = daemon_log.find(
            "background work resumes from the step it reached"
        )
        written = run.repo / "owner_feature.py"
        facts = {
            "both messages reached the running daemon": (
                started
                and first_waiting
                and second_waiting
                and first_result["exit"] == 0
                and second_result["exit"] == 0
                and first_result["json_ok"]
                and second_result["json_ok"]
                and first_data.get("ok") is True
                and second_data.get("ok") is True
            ),
            "the daemon took them up in order after one step and before the "
            "next": (
                len(coding) >= 2
                and len(agents) >= 2
                and coding[0] < agents[0] < agents[1] < coding[1]
            ),
            "both answers are distinct, in order and neither was merged": (
                OWNER_SECOND_ANSWER in second_answer
                and OWNER_SECOND_ANSWER not in first_answer
                and "Task status: running" not in second_answer
            ),
            "the question is answered from the roadmap, release, task and "
            "control flow": not missing,
            "the daemon reported the step boundary and the resumption": (
                step_index >= 0 and resume_index > step_index
            ),
            "the task resumed from the step it reached and completed": (
                str(task_after.get("status") or "") == "done"
                and actions.count("write_file") == 1
                and roles.count("coding") == 2
                and written.is_file()
                and code == 0
            ),
            "no message waited for a later iteration": (
                not pending_waiting(run.layout)
                and not pending_taken(run.layout)
            ),
        }
        _fact(
            checks,
            "with the real daemon working on a task, two owner messages are "
            "taken up in order after the single step in progress, answered "
            "while the task still runs and the task then resumes from the "
            "step it reached",
            all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            )
            + f"; roles {roles}; actions {actions}; missing {missing}; "
            f"daemon exit {code}"
            + (
                f"; unhandled {run.bridge.unhandled[-3:]}"
                if run.bridge.unhandled
                else ""
            ),
        )
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "coding_calls": roles.count("coding"),
            "agent_calls": roles.count("agent"),
            "actions": actions,
            "first_answer_has_state": "Task status: running" in first_answer,
            "second_answer": second_answer,
            "step_boundary_logged": step_index >= 0,
            "resume_logged": resume_index >= 0,
            "task_status": str(task_after.get("status") or ""),
            "release_count": len(report["releases"]),
        }
    finally:
        run.close()
    # The same real interactive session surface asked while a release has
    # been chosen and its planning is under way: the planner of the running
    # daemon is held, so no plan, release or task is recorded yet.
    planning = OwnerMessageRun(
        "owner_message_step_boundary_planning", hold_role="planner"
    )
    planning_signature: dict[str, Any] = {}
    try:
        _owner_product_state(
            planning.layout,
            [("Show the recent commands", CONFINED_REPLAN_ADDED)],
        )
        process = planning.start_daemon(once=True)
        started = _wait_for(
            lambda: planning.bridge.started.is_set(), 90.0
        )
        session = Session(planning.home, planning.project_id)
        try:
            _request, answer, outcome = session.answer(STATUS_REQUEST)
            attached = session.attached
            recorded_while_planning = recorded(planning.layout)
        finally:
            session.close()
        planning.bridge.release.set()
        code, daemon_log = planning.wait_daemon(process)
        report = recorded(planning.layout)
        chosen = report["releases"][-1] if report["releases"] else {}
        planned_tasks = _release_tasks(report, str(chosen.get("id") or ""))
        matters = {
            "the question was answered in a real interactive session": (
                attached and outcome.get("outcome") == "completed"
            ),
            "the answer named the release being planned": (
                "Current release: " in answer
                and "Show the recent commands" in answer
                and str(chosen.get("id") or "") in answer
                and not recorded_while_planning["releases"]
            ),
            "the answer said planning is under way": (
                "Release stage: planning — planning the release "
                "(the plan and its tasks are not recorded yet)" in answer
                and "Current task: no task is in progress." in answer
            ),
            "the answer named the agent planning it": (
                "Working now: the planner — plan the release tasks" in answer
            ),
            "the answer never said no release is in progress": (
                "no release is in progress" not in answer
            ),
            "planning carried on to its recorded plan": (
                bool(chosen)
                and str(chosen.get("title") or "")
                == "Show the recent commands"
                and bool(planned_tasks)
                and code == 0
            ),
        }
        _fact(
            checks,
            "with a release chosen and its planning under way, the real "
            "interactive session answers with that release named and planning "
            "under way, never that no release is in progress",
            all(matters.values()),
            (
                "every checked fact holds"
                if all(matters.values())
                else "not holding: "
                + ", ".join(key for key, ok in matters.items() if not ok)
            )
            + f"; answer {answer.strip()[:300]!r}",
        )
        planning_signature = {
            "facts": {key: bool(value) for key, value in matters.items()},
            "answer_named_release": "Show the recent commands" in answer,
            "answer_said_planning": (
                "Release stage: planning — planning the release" in answer
            ),
            "answer_named_planner": (
                "Working now: the planner — plan the release tasks" in answer
            ),
            "task_count": len(planned_tasks),
            "release_recorded": bool(chosen),
        }
    finally:
        planning.close()
    return _result(
        checks,
        {**signature, "planning": planning_signature},
        run.reset_seconds + planning.reset_seconds,
    )


def scenario_owner_message_other_agent() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_other_agent", hold_role="spec")
    try:
        _owner_product_state(run.layout)
        task = _owner_task(
            run,
            OWNER_TASK_ID,
            "Owner written task",
            OWNER_RELEASE_ID,
            written=False,
            requirement="Deliver the owner written task.",
        )
        _owner_release(
            run, OWNER_RELEASE_ID, "Owner written release", [task]
        )
        process = run.start_daemon(once=True)
        started = _wait_for(lambda: run.bridge.started.is_set(), 60.0)
        client = _start_say(
            run.home, run.project_id, STATUS_REQUEST, run.repo
        )
        waiting = _client_waiting(client)
        run.bridge.release.set()
        result = _say_result(client, timeout=120.0)
        code, daemon_log = run.wait_daemon(process)
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        task_after = _owner_task_after(run.layout, OWNER_TASK_ID)
        roles = list(run.bridge.roles)
        coding = [index for index, role in enumerate(roles) if role == "coding"]
        agents = [index for index, role in enumerate(roles) if role == "agent"]
        spec_positions = [
            index for index, role in enumerate(roles) if role == "spec"
        ]
        actions = [
            str(item.get("action") or "")
            for item in _owner_transcript(run.layout, OWNER_TASK_ID)
        ]
        step_index = daemon_log.find(
            "an owner message was taken up at a step boundary"
        )
        resume_index = daemon_log.find(
            "background work resumes from the step it reached"
        )
        spec_ref = str(task_after.get("spec") or "")
        spec_path = run.layout.artifact(spec_ref) if spec_ref else None
        facts = {
            "the owner message reached the running daemon": (
                started
                and waiting
                and result["exit"] == 0
                and result["json_ok"]
                and data.get("ok") is True
            ),
            "the non-coding agent's step was the one in progress": (
                bool(spec_positions)
                and roles[0] == "spec"
                and len(coding) == 2
                and bool(agents)
                and spec_positions[0] < agents[0] < coding[0]
            ),
            "the answer was given while the task was still running": (
                "Task status: running" in answer
                and f"Current task: {OWNER_TASK_ID} — Owner written task"
                in answer
            ),
            "the daemon reported the step boundary and the resumption": (
                step_index >= 0 and resume_index > step_index
            ),
            "the interrupted agent's work was kept and the task completed": (
                str(task_after.get("status") or "") == "done"
                and bool(spec_ref)
                and spec_path is not None
                and spec_path.is_file()
                and bool(task_after.get("requirements"))
                and actions.count("write_file") == 1
                and roles.count("coding") == 2
                and code == 0
            ),
        }
        _fact(
            checks,
            "the step-level interruption holds for an agent other than the "
            "coding agent: the requirements writer yields after its single "
            "step, the message is answered and its work continues",
            all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            )
            + f"; roles {roles}; actions {actions}; daemon exit {code}",
        )
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "roles": roles,
            "spec_written": bool(spec_ref),
            "actions": actions,
            "task_status": str(task_after.get("status") or ""),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_owner_message_task_respec() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_task_respec")
    try:
        _owner_product_state(run.layout)
        current = _owner_task(
            run,
            OWNER_TASK_ID,
            "Owner current task",
            OWNER_RELEASE_ID,
            order=1,
        )
        queued = _owner_task(
            run,
            OWNER_QUEUED_ID,
            "Owner queued task",
            OWNER_RELEASE_ID,
            order=2,
        )
        _owner_release(
            run, OWNER_RELEASE_ID, "Owner respec release", [current, queued]
        )
        before_tasks = {
            str(item["id"]): item
            for item in tasks.listed_tasks(run.layout)
        }
        before_release = _owner_release_after(run.layout, OWNER_RELEASE_ID)
        product_path = run.layout.artifact(PRODUCT_FILE)
        before_product = (
            product_path.read_bytes() if product_path.is_file() else b""
        )
        run.bridge.targets["current"] = OWNER_TASK_ID
        run.bridge.targets["queued"] = OWNER_QUEUED_ID
        run.bridge.targets["release"] = OWNER_RELEASE_ID
        process = run.start_daemon(once=True)
        started = _wait_for(lambda: run.bridge.started.is_set(), 60.0)
        first = _start_say(
            run.home, run.project_id, OWNER_CURRENT_RESPEC_REQUEST, run.repo
        )
        first_waiting = _client_waiting(first)
        second = _start_say(
            run.home, run.project_id, OWNER_QUEUED_RESPEC_REQUEST, run.repo
        )
        second_waiting = _client_waiting(second)
        run.bridge.release.set()
        first_result = _say_result(first, timeout=120.0)
        second_result = _say_result(second, timeout=120.0)
        code, daemon_log = run.wait_daemon(process)
        first_data = dict(first_result.get("data") or {})
        second_data = dict(second_result.get("data") or {})
        first_answer = str(first_data.get("text") or "")
        second_answer = str(second_data.get("text") or "")
        current_after = _owner_task_after(run.layout, OWNER_TASK_ID)
        queued_after = _owner_task_after(run.layout, OWNER_QUEUED_ID)
        current_requirements = [
            str(item) for item in current_after.get("requirements") or []
        ]
        queued_requirements = [
            str(item) for item in queued_after.get("requirements") or []
        ]
        current_spec = run.layout.artifact(
            f"docs/program/specs/{OWNER_TASK_ID}.md"
        )
        queued_spec = run.layout.artifact(
            f"docs/program/specs/{OWNER_QUEUED_ID}.md"
        )
        actions = [
            str(item.get("action") or "")
            for item in _owner_transcript(run.layout, OWNER_TASK_ID)
        ]
        roles = list(run.bridge.roles)
        coding_prompts = list(run.bridge.coding_prompts)
        after_tasks = {
            str(item["id"]): item
            for item in tasks.listed_tasks(run.layout)
        }
        release_after = _owner_release_after(run.layout, OWNER_RELEASE_ID)
        product_after = (
            product_path.read_bytes() if product_path.is_file() else b""
        )
        step_index = daemon_log.find(
            "an owner message was taken up at a step boundary"
        )
        resume_index = daemon_log.find(
            "background work resumes from the step it reached"
        )
        facts = {
            "both messages reached the running daemon": (
                started
                and first_waiting
                and second_waiting
                and first_result["exit"] == 0
                and second_result["exit"] == 0
                and first_result["json_ok"]
                and second_result["json_ok"]
                and first_data.get("ok") is True
                and second_data.get("ok") is True
            ),
            "the current task's requirements were rewritten": (
                any(
                    OWNER_CURRENT_RESPEC_CHANGE in item
                    for item in current_requirements
                )
                and current_spec.is_file()
                and OWNER_CURRENT_RESPEC_CHANGE
                in current_spec.read_text(encoding="utf-8")
                and "requirements replaced" in first_answer
                and "continues from the step it reached" in first_answer
                and OWNER_CURRENT_RESPEC_CHANGE in first_answer
            ),
            "the queued task's requirements were rewritten and it stays "
            "queued": (
                str(queued_after.get("status") or "") == "pending"
                and int(queued_after.get("order") or 0) == 2
                and any(
                    OWNER_QUEUED_RESPEC_CHANGE in item
                    for item in queued_requirements
                )
                and queued_spec.is_file()
                and OWNER_QUEUED_RESPEC_CHANGE
                in queued_spec.read_text(encoding="utf-8")
                and OWNER_QUEUED_RESPEC_CHANGE not in first_answer
                and "requirements replaced" in second_answer
                and "stays queued" in second_answer
            ),
            "the current task continued under the new requirements without "
            "being restarted": (
                str(current_after.get("status") or "") == "done"
                and actions.count("write_file") == 1
                and roles.count("coding") == 2
                and len(coding_prompts) >= 2
                and OWNER_CURRENT_RESPEC_CHANGE in coding_prompts[-1]
                and "no longer govern" in coding_prompts[-1]
                and "Continue from the step you reached"
                in coding_prompts[-1]
                and (run.repo / "owner_feature.py").is_file()
                and code == 0
            ),
            "the change stayed confined to the named tasks": (
                set(after_tasks) == set(before_tasks)
                and sorted(
                    (str(item.get("order") or ""))
                    for item in after_tasks.values()
                )
                == sorted(
                    (str(item.get("order") or ""))
                    for item in before_tasks.values()
                )
                and product_after == before_product
                and str(release_after.get("status") or "")
                == str(before_release.get("status") or "")
                and str(release_after.get("title") or "")
                == str(before_release.get("title") or "")
                and release_after.get("plan_id")
                == before_release.get("plan_id")
                and list(release_after.get("tasks") or [])
                == list(before_release.get("tasks") or [])
            ),
            "the messages were handled in order at the step boundary": (
                step_index >= 0 and resume_index > step_index
            ),
        }
        _fact(
            checks,
            "requests to change the current and a queued task's requirements "
            "rewrite both requirements, keep the queued task queued and let "
            "the current task continue to completion",
            all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            )
            + f"; current {current_after.get('status')} requirements "
            f"{current_requirements}; queued {queued_after.get('status')} "
            f"requirements {queued_requirements}; roles {roles}",
        )
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "current_status": str(current_after.get("status") or ""),
            "queued_status": str(queued_after.get("status") or ""),
            "current_changed": any(
                OWNER_CURRENT_RESPEC_CHANGE in item
                for item in current_requirements
            ),
            "queued_changed": any(
                OWNER_QUEUED_RESPEC_CHANGE in item
                for item in queued_requirements
            ),
            "coding_calls": roles.count("coding"),
            "actions": actions,
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_owner_message_confined_replan() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_confined_replan")
    target_id = "20260103000000_active_release"
    try:
        _confined_product_state(run.layout)
        _confined_other_release(
            run,
            "20260101000000_other_release",
            "Other release",
            "released",
        )
        _confined_other_release(
            run,
            "20260104000000_later_release",
            "Later release",
            "planned",
        )
        _confined_active_release(run, target_id)
        # Work outside the replanned release stays out of this daemon cycle, so
        # the observed change is confined to the release the owner named.
        for item in tasks.list_tasks(run.layout):
            if str(item.get("release_id") or "") == target_id:
                continue
            tasks.update_task(
                run.layout,
                str(item["id"]),
                result={
                    **dict(item.get("result") or {}),
                    "retry_after": "2999-01-01T00:00:00+00:00",
                },
            )
        run.bridge.targets["release"] = target_id
        before = _confined_snapshot(run.layout, target_id)
        process = run.start_daemon(once=True)
        started = _wait_for(lambda: run.bridge.started.is_set(), 60.0)
        client = _start_say(
            run.home, run.project_id, CONFINED_REPLAN_REQUEST, run.repo
        )
        waiting = _client_waiting(client)
        run.bridge.release.set()
        result = _say_result(client, timeout=180.0)
        code, daemon_log = run.wait_daemon(process)
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        after = _confined_snapshot(run.layout, target_id)
        release = _owner_release_after(run.layout, target_id)
        plan_text, task_texts = _confined_new_plan_texts(
            run.layout, release
        )
        facts = confined_replan_facts(
            before,
            after,
            added=OWNER_REPLAN_ADDED,
            release=release,
            plan_text=plan_text,
            task_texts=task_texts,
            sizing_prompts=len(run.bridge.sizing_prompts),
            outcome_completed=bool(data.get("ok")),
            answer=answer,
        )
        step_index = daemon_log.find(
            "an owner message was taken up at a step boundary"
        )
        resume_index = daemon_log.find(
            "background work resumes from the step it reached"
        )
        facts["the daemon took the message at its step boundary"] = (
            started and waiting and result["exit"] == 0
            and step_index >= 0 and resume_index > step_index
        )
        old_task_id = f"{target_id}_old"
        old_task = _owner_task_after(run.layout, old_task_id)
        new_tasks = [
            task
            for task in recorded(run.layout)["tasks"]
            if str(task.get("release_id") or "") == target_id
            and str(task.get("plan_id") or "")
            == str(release.get("plan_id") or "")
            and str(task.get("status") or "") == "pending"
        ]
        facts["the unfinished running task is recorded as replaced"] = (
            str(old_task.get("status") or "") == "cancelled"
            and str((old_task.get("result") or {}).get("superseded_by") or "")
            == "release_replan"
            and old_task_id
            in [str(item) for item in release.get("superseded_tasks") or []]
        )
        facts["the release continues with the new plan's tasks"] = (
            str(release.get("status") or "") == "planned"
            and bool(new_tasks)
        )
        _fact(
            checks,
            "a request to change the running release during active work "
            "replans that release confined to it while work is suspended and "
            "the roadmap, product description, other releases and sizing "
            "stay untouched",
            code == 0 and all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            )
            + f"; daemon exit {code}; unhandled {run.bridge.unhandled[-2:]}",
        )
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "plan_recorded": bool(str(release.get("plan_id") or "")),
            "sizing_prompts": len(run.bridge.sizing_prompts),
            "release_status": str(release.get("status") or ""),
            "answer_replanned": "replanned" in answer.lower(),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_owner_message_roadmap_request() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_roadmap_request")
    try:
        existing = ("Existing later release", "Existing later functionality.")
        _owner_product_state(run.layout, [existing])
        task = _owner_task(
            run,
            OWNER_TASK_ID,
            "Owner roadmap task",
            OWNER_RELEASE_ID,
            requirement="Deliver the owner roadmap task.",
        )
        _owner_release(
            run, OWNER_RELEASE_ID, "Owner roadmap release", [task]
        )
        run.bridge.targets["release"] = OWNER_RELEASE_ID
        before_product = product_layer.load(run.layout)
        before_roadmap = list(
            (before_product.get("roadmap") or {}).get("milestones") or []
        )
        process = run.start_daemon(once=True)
        started = _wait_for(lambda: run.bridge.started.is_set(), 60.0)
        client = _start_say(
            run.home, run.project_id, OWNER_ROADMAP_REQUEST, run.repo
        )
        waiting = _client_waiting(client)
        run.bridge.release.set()
        result = _say_result(client, timeout=120.0)
        code, daemon_log = run.wait_daemon(process)
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        report = recorded(run.layout)
        after_product = product_layer.load(run.layout)
        after_roadmap = list(
            (after_product.get("roadmap") or {}).get("milestones") or []
        )
        added = [
            item
            for item in after_roadmap
            if str(item.get("functionality") or "") == OWNER_ROADMAP_GOAL
        ]
        kept = [
            item for item in after_roadmap if item not in added
        ]
        task_after = _owner_task_after(run.layout, OWNER_TASK_ID)
        actions = [
            str(item.get("action") or "")
            for item in _owner_transcript(run.layout, OWNER_TASK_ID)
        ]
        step_index = daemon_log.find(
            "an owner message was taken up at a step boundary"
        )
        resume_index = daemon_log.find(
            "background work resumes from the step it reached"
        )
        facts = {
            "the owner message reached the running daemon": (
                started
                and waiting
                and result["exit"] == 0
                and result["json_ok"]
                and data.get("ok") is True
            ),
            "the unrelated request is recorded on the roadmap": (
                len(added) == 1
                and str(added[0].get("title") or "") == OWNER_ROADMAP_TITLE
                and "roadmap" in answer.lower()
            ),
            "the existing roadmap entry stays whole": kept == before_roadmap,
            "no sizing or planning ran and no new release or task started": (
                not run.bridge.sizing_prompts
                and not run.bridge.planner_prompts
                and len(report["releases"]) == 1
                and _owner_release_after(run.layout, OWNER_RELEASE_ID).get(
                    "title"
                )
                == "Owner roadmap release"
                and len(report["tasks"]) == 1
            ),
            "the active release is unchanged apart from the resumed task": (
                str(after_product.get("goal") or "")
                == str(before_product.get("goal") or "")
                and after_product.get("decisions")
                == before_product.get("decisions")
                and after_product.get("stacks")
                == before_product.get("stacks")
            ),
            "the task resumed and completed": (
                str(task_after.get("status") or "") == "done"
                and actions.count("write_file") == 1
                and run.bridge.roles.count("coding") == 2
                and code == 0
                and step_index >= 0
                and resume_index > step_index
            ),
        }
        _fact(
            checks,
            "a new request unrelated to the active release is recorded on the "
            "roadmap while the task resumes and completes, without sizing, "
            "planning or starting it",
            all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            )
            + f"; roadmap {after_roadmap}; roles {run.bridge.roles}",
        )
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "roadmap_titles": [
                str(item.get("title") or "") for item in after_roadmap
            ],
            "roadmap_added": len(added),
            "sizing_prompts": len(run.bridge.sizing_prompts),
            "planner_prompts": len(run.bridge.planner_prompts),
            "task_status": str(task_after.get("status") or ""),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_owner_message_new_request() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_new_request", hold_role="")
    try:
        _owner_product_state(run.layout)
        set_paused(run.home, True)
        before = recorded(run.layout)
        process = run.start_daemon(once=False)
        _wait_for(
            lambda: forwarding.endpoint_record_path(run.home).exists()
            or process.poll() is not None,
            30.0,
            interval=0.02,
        )
        result = run.say(OWNER_NEW_REQUEST, timeout=120.0)
        code, _daemon_log = run.stop_daemon(process)
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        after = recorded(run.layout)
        product_after = product_layer.load(run.layout)
        roles = list(run.bridge.roles)
        facts = {
            "the new request reached the daemon with no release active": (
                result["exit"] == 0
                and result["json_ok"]
                and data.get("ok") is True
                and not before["releases"]
            ),
            "sizing ran immediately from the request": (
                bool(run.bridge.sizing_prompts)
                and any(
                    OWNER_NEW_REQUEST in prompt
                    for prompt in run.bridge.sizing_prompts
                )
                and str((product_after.get("sizing") or {}).get("kind") or "")
                == "one_release"
            ),
            "planning ran immediately and produced a release with a task": (
                bool(run.bridge.planner_prompts)
                and len(after["releases"]) == 1
                and len(after["tasks"]) == 1
                and bool(_release_tasks(after, str(after["releases"][0].get("id") or "")))
                and bool(answer.strip())
            ),
            "the request was not recorded on the roadmap instead": (
                not any(
                    str(item.get("functionality") or "") == OWNER_NEW_REQUEST
                    for item in after["roadmap"]
                )
                and not after["roadmap"]
            ),
            "no coding work ran before the observation": (
                roles.count("coding") == 0 and code == 0
            ),
        }
        _fact(
            checks,
            "with no release active, a new owner request is handed "
            "immediately to sizing and planning instead of being recorded on "
            "the roadmap",
            all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            )
            + f"; roles {roles}; releases {len(after['releases'])}; tasks "
            f"{len(after['tasks'])}; roadmap {after['roadmap']}",
        )
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "roles": roles,
            "sizing_kind": str(
                (product_after.get("sizing") or {}).get("kind") or ""
            ),
            "release_count": len(after["releases"]),
            "task_count": len(after["tasks"]),
            "roadmap_count": len(after["roadmap"]),
            "answer_present": bool(answer.strip()),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


OWNER_EXISTING_ROADMAP = (
    "Existing later release",
    "Existing later functionality.",
)


def _owner_boundary_release(
    run: "OwnerMessageRun",
    release_status: str,
    task_statuses: tuple[str, ...],
) -> None:
    """Record one release whose tasks hold the given states."""

    items: list[dict[str, Any]] = []
    for index, status in enumerate(task_statuses, 1):
        task = _owner_task(
            run,
            f"{OWNER_RELEASE_ID}_task_{index}",
            f"Owner boundary task {index}",
            OWNER_RELEASE_ID,
            order=index,
        )
        if status != "pending":
            tasks.update_task(run.layout, str(task["id"]), status=status)
        items.append(task)
    _owner_release(
        run,
        OWNER_RELEASE_ID,
        "Owner boundary release",
        items,
        status=release_status,
        plan_id=f"plan-{OWNER_RELEASE_ID}",
    )


def _owner_message_while_held(
    run: "OwnerMessageRun", text: str
) -> tuple[dict[str, Any], int]:
    """Forward one owner message to a daemon whose cycles are held paused.

    The daemon keeps serving the client path while no background cycle runs,
    so the release and task states the scenario prepared stay exactly as
    prepared until the message has been handled.
    """

    set_paused(run.home, True)
    process = run.start_daemon(once=False)
    _wait_for(
        lambda: forwarding.endpoint_record_path(run.home).exists()
        or process.poll() is not None,
        30.0,
        interval=0.02,
    )
    result = run.say(text, timeout=120.0)
    code, _daemon_log = run.stop_daemon(process)
    return result, code


def _owner_recorded_request_facts(
    run: "OwnerMessageRun",
    result: dict[str, Any],
    code: int,
    *,
    release_status: str,
    task_count: int,
    before_product: dict[str, Any],
    before_roadmap: list[dict[str, Any]],
    before_release: dict[str, Any],
    before_tasks: dict[str, dict[str, Any]],
) -> dict[str, bool]:
    """The facts of an unrelated request recorded on the roadmap."""

    data = dict(result.get("data") or {})
    answer = str(data.get("text") or "")
    report = recorded(run.layout)
    after_product = product_layer.load(run.layout)
    after_roadmap = list(
        (after_product.get("roadmap") or {}).get("milestones") or []
    )
    added = [
        item
        for item in after_roadmap
        if str(item.get("functionality") or "") == OWNER_ROADMAP_GOAL
    ]
    kept = [item for item in after_roadmap if item not in added]
    after_release = _owner_release_after(run.layout, OWNER_RELEASE_ID)
    after_tasks = {
        str(item["id"]): item
        for item in tasks.listed_tasks(run.layout)
    }
    return {
        "the owner message reached the running daemon": (
            result["exit"] == 0
            and result["json_ok"]
            and data.get("ok") is True
            and code == 0
        ),
        "the unrelated request is recorded on the roadmap": (
            len(added) == 1
            and str(added[0].get("title") or "") == OWNER_ROADMAP_TITLE
            and "roadmap" in answer.lower()
            and OWNER_RELEASE_ID in answer
        ),
        "the existing roadmap entry stays whole": (
            kept == before_roadmap
            and len(after_roadmap) == len(before_roadmap) + 1
        ),
        "no sizing or planning ran and no new release or task started": (
            not run.bridge.sizing_prompts
            and not run.bridge.planner_prompts
            and len(report["releases"]) == 1
            and len(report["tasks"]) == task_count
        ),
        "the current release keeps its plan, tasks and state": (
            str(after_release.get("status") or "") == release_status
            and after_release.get("plan_id")
            == before_release.get("plan_id")
            and list(after_release.get("tasks") or [])
            == list(before_release.get("tasks") or [])
            and after_tasks == before_tasks
            and str(after_product.get("goal") or "")
            == str(before_product.get("goal") or "")
            and after_product.get("decisions")
            == before_product.get("decisions")
            and after_product.get("stacks")
            == before_product.get("stacks")
        ),
    }


def _scenario_owner_current_release_request(
    name: str,
    *,
    release_status: str,
    task_statuses: tuple[str, ...],
) -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun(name, hold_role="")
    try:
        _owner_product_state(run.layout, [OWNER_EXISTING_ROADMAP])
        _owner_boundary_release(run, release_status, task_statuses)
        before_product = product_layer.load(run.layout)
        before_roadmap = list(
            (before_product.get("roadmap") or {}).get("milestones") or []
        )
        before_release = _owner_release_after(run.layout, OWNER_RELEASE_ID)
        before_tasks = {
            str(item["id"]): item
            for item in tasks.listed_tasks(run.layout)
        }
        result, code = _owner_message_while_held(
            run, OWNER_ROADMAP_REQUEST
        )
        facts = _owner_recorded_request_facts(
            run,
            result,
            code,
            release_status=release_status,
            task_count=len(task_statuses),
            before_product=before_product,
            before_roadmap=before_roadmap,
            before_release=before_release,
            before_tasks=before_tasks,
        )
        _fact(
            checks,
            f"with a current release that is {release_status} and its tasks "
            f"{list(task_statuses)}, a new request unrelated to it is recorded "
            "on the roadmap as one entry while the release, its tasks and the "
            "existing roadmap entry stay as they were",
            all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            )
            + f"; roles {run.bridge.roles}; release "
            f"{_owner_release_after(run.layout, OWNER_RELEASE_ID).get('status')}",
        )
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "release_status": release_status,
            "task_statuses": list(task_statuses),
            "roles": list(run.bridge.roles),
            "sizing_prompts": len(run.bridge.sizing_prompts),
            "planner_prompts": len(run.bridge.planner_prompts),
            "roadmap_count": len(
                (product_layer.load(run.layout).get("roadmap") or {}).get(
                    "milestones"
                )
                or []
            ),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_owner_message_planned_release_request() -> dict[str, Any]:
    return _scenario_owner_current_release_request(
        "owner_message_planned_release_request",
        release_status="planned",
        task_statuses=("pending",),
    )


def scenario_owner_message_paused_release_request() -> dict[str, Any]:
    return _scenario_owner_current_release_request(
        "owner_message_paused_release_request",
        release_status="running",
        task_statuses=("paused",),
    )


def scenario_owner_message_between_tasks_request() -> dict[str, Any]:
    return _scenario_owner_current_release_request(
        "owner_message_between_tasks_request",
        release_status="running",
        task_statuses=("done", "pending"),
    )


def _owner_immediate_request_facts(
    run: "OwnerMessageRun",
    result: dict[str, Any],
    code: int,
    *,
    release_status: str,
    before_product: dict[str, Any],
    before_roadmap: list[dict[str, Any]],
    before_release: dict[str, Any],
    before_tasks: dict[str, dict[str, Any]],
) -> dict[str, bool]:
    """The facts of an unrelated request started at once with no current release."""

    data = dict(result.get("data") or {})
    answer = str(data.get("text") or "")
    report = recorded(run.layout)
    after_product = product_layer.load(run.layout)
    after_roadmap = list(
        (after_product.get("roadmap") or {}).get("milestones") or []
    )
    roles = list(run.bridge.roles)
    new_releases = [
        release
        for release in report["releases"]
        if str(release.get("id") or "") != OWNER_RELEASE_ID
    ]
    old_release = _owner_release_after(run.layout, OWNER_RELEASE_ID)
    old_tasks = {
        str(item["id"]): item
        for item in tasks.listed_tasks(run.layout)
        if str(item.get("release_id") or "") == OWNER_RELEASE_ID
    }
    return {
        "the owner message reached the running daemon": (
            result["exit"] == 0
            and result["json_ok"]
            and data.get("ok") is True
            and code == 0
        ),
        "the request was sized and planned immediately": (
            bool(run.bridge.sizing_prompts)
            and any(
                OWNER_NEW_REQUEST in prompt
                for prompt in run.bridge.sizing_prompts
            )
            and str((after_product.get("sizing") or {}).get("kind") or "")
            == "one_release"
            and bool(run.bridge.planner_prompts)
            and len(new_releases) == 1
            and bool(
                _release_tasks(
                    report, str(new_releases[0].get("id") or "")
                )
            )
            and bool(answer.strip())
        ),
        "nothing was recorded on the roadmap in its place": (
            after_roadmap == before_roadmap
            and not any(
                str(item.get("functionality") or "") == OWNER_NEW_REQUEST
                for item in after_roadmap
            )
        ),
        "the earlier release keeps its own state": (
            str(old_release.get("status") or "") == release_status
            and old_release.get("plan_id")
            == before_release.get("plan_id")
            and list(old_release.get("tasks") or [])
            == list(before_release.get("tasks") or [])
            and old_tasks == before_tasks
        ),
        "no coding work ran before the observation": (
            roles.count("coding") == 0
        ),
    }


def _scenario_owner_no_release_request(
    name: str,
    *,
    release_status: str,
    task_statuses: tuple[str, ...],
) -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun(name, hold_role="")
    try:
        _owner_product_state(run.layout, [OWNER_EXISTING_ROADMAP])
        _owner_boundary_release(run, release_status, task_statuses)
        before_product = product_layer.load(run.layout)
        before_roadmap = list(
            (before_product.get("roadmap") or {}).get("milestones") or []
        )
        before_release = _owner_release_after(run.layout, OWNER_RELEASE_ID)
        before_tasks = {
            str(item["id"]): item
            for item in tasks.listed_tasks(run.layout)
        }
        result, code = _owner_message_while_held(run, OWNER_NEW_REQUEST)
        facts = _owner_immediate_request_facts(
            run,
            result,
            code,
            release_status=release_status,
            before_product=before_product,
            before_roadmap=before_roadmap,
            before_release=before_release,
            before_tasks=before_tasks,
        )
        report = recorded(run.layout)
        _fact(
            checks,
            f"with no current release left after a {release_status} release, "
            "a new owner request is handed straight to sizing and planning, "
            "producing a new release with its task and leaving the roadmap and "
            "the earlier release unchanged",
            all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            )
            + f"; roles {run.bridge.roles}; releases "
            f"{len(report['releases'])}; tasks {len(report['tasks'])}; "
            f"roadmap {report['roadmap']}",
        )
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "release_status": release_status,
            "task_statuses": list(task_statuses),
            "roles": list(run.bridge.roles),
            "sizing_prompts": len(run.bridge.sizing_prompts),
            "planner_prompts": len(run.bridge.planner_prompts),
            "release_count": len(report["releases"]),
            "task_count": len(report["tasks"]),
            "roadmap_count": len(report["roadmap"]),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_owner_message_after_finished_release() -> dict[str, Any]:
    return _scenario_owner_no_release_request(
        "owner_message_after_finished_release",
        release_status="released",
        task_statuses=("done",),
    )


def scenario_owner_message_after_stopped_release() -> dict[str, Any]:
    return _scenario_owner_no_release_request(
        "owner_message_after_stopped_release",
        release_status="stopped",
        task_statuses=("pending",),
    )


def scenario_owner_message_work_actions() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_work_actions")
    try:
        _owner_product_state(run.layout)
        current = _owner_task(
            run,
            OWNER_TASK_ID,
            "Owner cancelled task",
            OWNER_RELEASE_ID,
            order=1,
        )
        queued = _owner_task(
            run,
            OWNER_QUEUED_ID,
            "Owner waiting task",
            OWNER_RELEASE_ID,
            order=2,
        )
        _owner_release(
            run, OWNER_RELEASE_ID, "Owner action release", [current, queued]
        )
        run.bridge.targets["current"] = OWNER_TASK_ID
        run.bridge.targets["queued"] = OWNER_QUEUED_ID
        run.bridge.targets["release"] = OWNER_RELEASE_ID
        process = run.start_daemon(once=True)
        started = _wait_for(lambda: run.bridge.started.is_set(), 60.0)
        first = _start_say(
            run.home, run.project_id, OWNER_CANCEL_REQUEST, run.repo
        )
        first_waiting = _client_waiting(first)
        second = _start_say(
            run.home, run.project_id, STOP_REQUEST, run.repo
        )
        second_waiting = _client_waiting(second)
        run.bridge.release.set()
        first_result = _say_result(first, timeout=120.0)
        second_result = _say_result(second, timeout=120.0)
        code, daemon_log = run.wait_daemon(process)
        first_data = dict(first_result.get("data") or {})
        second_data = dict(second_result.get("data") or {})
        first_answer = str(first_data.get("text") or "")
        second_answer = str(second_data.get("text") or "")
        task_after = _owner_task_after(run.layout, OWNER_TASK_ID)
        queued_after = _owner_task_after(run.layout, OWNER_QUEUED_ID)
        release_after = _owner_release_after(run.layout, OWNER_RELEASE_ID)
        actions = _owner_transcript(run.layout, OWNER_TASK_ID)
        step_index = daemon_log.find(
            "an owner message was taken up at a step boundary"
        )
        resume_index = daemon_log.find(
            "background work resumes from the step it reached"
        )
        facts = {
            "both messages reached the running daemon": (
                started
                and first_waiting
                and second_waiting
                and first_result["exit"] == 0
                and second_result["exit"] == 0
                and first_result["json_ok"]
                and second_result["json_ok"]
                and first_data.get("ok") is True
                and second_data.get("ok") is True
            ),
            "the running task is cancelled and not worked further": (
                str(task_after.get("status") or "") == "cancelled"
                and "cancelled" in first_answer.lower()
                and not (run.repo / "owner_feature.py").exists()
                and not actions
            ),
            "the release is stopped and no further task starts": (
                str(release_after.get("status") or "") == "stopped"
                and "stopped" in second_answer.lower()
                and str(queued_after.get("status") or "") == "pending"
            ),
            "the daemon took both actions at the step boundary and resumed": (
                step_index >= 0
                and resume_index > step_index
                and daemon_log.count(
                    "an owner message was taken up at a step boundary"
                )
                >= 2
                and run.bridge.roles.count("coding") == 1
                and code == 0
            ),
        }
        _fact(
            checks,
            "while a task runs, the owner's requests to cancel the task and "
            "stop the release are each carried out through the chat agent at "
            "the step boundary and neither is dropped",
            all(facts.values()),
            (
                "every checked fact holds"
                if all(facts.values())
                else "not holding: "
                + ", ".join(key for key, ok in facts.items() if not ok)
            )
            + f"; task {task_after.get('status')}; release "
            f"{release_after.get('status')}; queued "
            f"{queued_after.get('status')}",
        )
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "task_status": str(task_after.get("status") or ""),
            "queued_status": str(queued_after.get("status") or ""),
            "release_status": str(release_after.get("status") or ""),
            "coding_calls": run.bridge.roles.count("coding"),
            "step_boundaries": daemon_log.count(
                "an owner message was taken up at a step boundary"
            ),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


# ----------------------------------------- daemon command surface scenario


DAEMON_COMMAND_SCENARIO = "daemon_command_surface"
DAEMON_SURFACE_SYSTEM_PATH = "/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
DAEMON_SURFACE_BLOCK_SECONDS = 2.0


def _daemon_surface_environment(
    user_home: Path, bin_dir: Path | None = None
) -> dict[str, str]:
    values = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith(("FORGEL_", "GITHUB_", "PIP_"))
        and key not in {"PYTHONPATH", "DISPLAY", "TERM", "VIRTUAL_ENV"}
    }
    parts: list[str] = []
    if bin_dir is not None:
        parts.append(str(bin_dir))
    parts.append(str(Path(sys.executable).parent))
    parts.append(DAEMON_SURFACE_SYSTEM_PATH)
    values.update(
        {
            "HOME": str(user_home),
            "PATH": os.pathsep.join(parts),
            "SHELL": "/bin/sh",
            "LC_ALL": "C",
            "LANG": "C",
            "PYTHONIOENCODING": "utf-8",
        }
    )
    return keep_run_marker(values)


def _daemon_surface_client_root() -> Path:
    raw = os.environ.get("FORGEL_REPO_CODE", "").strip()
    root = Path(raw).expanduser() if raw else ROOT.parent / "code"
    root = root.resolve()
    if not (root / "forgel_code").is_dir() or not (
        root / "install.sh"
    ).is_file():
        raise AssertionError(
            "the delivered Forgel Code installation is not available; set "
            f"FORGEL_REPO_CODE or place it at {ROOT.parent / 'code'}"
        )
    return root


def _daemon_surface_sdk_root() -> Path:
    raw = os.environ.get("FORGEL_REPO_SDK", "").strip()
    root = Path(raw).expanduser() if raw else ROOT.parent / "sdk"
    root = root.resolve()
    if not (root / "sdk" / "__init__.py").is_file():
        raise AssertionError(
            "the real client library repository is not available; set "
            f"FORGEL_REPO_SDK or place it at {ROOT.parent / 'sdk'}"
        )
    return root


def _surface_same_path(left: str, right: str) -> bool:
    if not left or not right:
        return False
    try:
        return (
            Path(left).expanduser().resolve()
            == Path(right).expanduser().resolve()
        )
    except (OSError, RuntimeError):
        return str(left) == str(right)


def _surface_ps_rows() -> list[tuple[int, str, str]]:
    completed = subprocess.run(
        ["ps", "-A", "-o", "pid=", "-o", "stat=", "-o", "args="],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    if completed.returncode != 0:
        raise AssertionError(
            "the running processes could not be inspected: "
            + (completed.stderr.strip() or "ps failed")
        )
    rows: list[tuple[int, str, str]] = []
    for line in completed.stdout.splitlines():
        parts = line.strip().split(None, 2)
        if len(parts) < 2 or not parts[0].isdigit():
            continue
        args = parts[2] if len(parts) > 2 else ""
        rows.append((int(parts[0]), parts[1], args))
    return rows


def _surface_process_alive(pid: int) -> bool:
    if pid <= 0:
        return False
    for row_pid, stat, _args in _surface_ps_rows():
        if row_pid == pid:
            return not stat.startswith("Z")
    return False


def _surface_daemon_pids(installed_root: Path, user_home: Path) -> list[int]:
    root = str(installed_root)
    home = str(user_home)
    pids: list[int] = []
    for pid, _stat, args in _surface_ps_rows():
        tokens = args.split()
        if "daemon" not in tokens:
            continue
        if any(
            token in {"--status", "--stop", "--ensure"} for token in tokens
        ):
            continue
        if root in args or home in args:
            pids.append(pid)
    return pids


class TerminalShell:
    """A real interactive shell session on a pseudo-terminal."""

    READY = "__FORGEL_E2E_SHELL_READY__"

    def __init__(
        self, environment: dict[str, str], cwd: Path, name: str
    ) -> None:
        self.name = name
        self.cwd = Path(cwd)
        self.master, slave = pty.openpty()
        self.terminal = os.ttyname(slave)
        self.attached = os.isatty(slave)
        shell_env = dict(environment)
        shell_env["PS1"] = ""
        self.process = subprocess.Popen(
            ["/bin/sh", "-i"],
            cwd=str(self.cwd),
            env=shell_env,
            stdin=slave,
            stdout=slave,
            stderr=slave,
            start_new_session=True,
        )
        os.close(slave)
        self._decoder = codecs.getincrementaldecoder("utf-8")("replace")
        self._text = ""
        self._eof = False
        self._condition = threading.Condition()
        self._seq = 0
        self._reader = threading.Thread(
            target=self._read, name=f"forgel-shell-{name}", daemon=True
        )
        self._reader.start()
        self._prepare()

    def _read(self) -> None:
        while True:
            try:
                chunk = os.read(self.master, 4096)
            except OSError:
                chunk = b""
            if not chunk:
                with self._condition:
                    self._eof = True
                    self._condition.notify_all()
                return
            text = self._decoder.decode(chunk)
            with self._condition:
                self._text += text
                self._condition.notify_all()

    def _send(self, text: str) -> None:
        payload = text.encode("utf-8")
        while payload:
            payload = payload[os.write(self.master, payload) :]

    def _wait_ready(self, timeout: float) -> None:
        deadline = time.monotonic() + timeout
        with self._condition:
            while self.READY not in self._text:
                if self._eof:
                    raise AssertionError(
                        f"the interactive shell {self.name!r} ended before "
                        "it became ready"
                    )
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise AssertionError(
                        f"the interactive shell {self.name!r} did not become "
                        f"ready within {timeout:g}s"
                    )
                self._condition.wait(min(remaining, 0.1))

    def _prepare(self) -> None:
        self._send(
            "stty -echo 2>/dev/null || true; "
            f"printf '{self.READY}\\n'\n"
        )
        self._wait_ready(30)

    def _start_line(self, command: str) -> dict[str, Any]:
        self._seq += 1
        stem = f"{self.name}-{self._seq}"
        out_path = self.cwd / f"{stem}.out"
        err_path = self.cwd / f"{stem}.err"
        code_path = self.cwd / f"{stem}.code"
        self._send(
            f"{command} > {shlex.quote(str(out_path))} "
            f"2> {shlex.quote(str(err_path))}; "
            f"printf '%s' \"$?\" > {shlex.quote(str(code_path))}\n"
        )
        return {
            "out": out_path,
            "err": err_path,
            "code": code_path,
            "started": time.monotonic(),
            "result": None,
        }

    def probe(self, script: str, timeout: float = 60) -> str:
        handle = self._start_line(f"{{ {script}; }}")
        return str(self.wait(handle, timeout)["stdout"])

    def start_argv(
        self, argv: list[str], timeout: float = 120
    ) -> dict[str, Any]:
        return self._start_line(
            shlex.join([str(item) for item in argv])
        )

    def _result_for(
        self, handle: dict[str, Any], code: int
    ) -> dict[str, Any]:
        out_path: Path = handle["out"]
        err_path: Path = handle["err"]
        stdout = (
            out_path.read_text(encoding="utf-8", errors="replace")
            if out_path.is_file()
            else ""
        )
        stderr = (
            err_path.read_text(encoding="utf-8", errors="replace")
            if err_path.is_file()
            else ""
        )
        result = {
            "exit": int(code),
            "stdout": stdout,
            "stderr": stderr,
            "elapsed": time.monotonic() - float(handle["started"]),
        }
        handle["result"] = result
        return result

    def _finished(
        self, handle: dict[str, Any]
    ) -> dict[str, Any] | None:
        if handle.get("result") is not None:
            return handle["result"]
        path: Path = handle["code"]
        if not path.is_file():
            return None
        try:
            code = int(path.read_text(encoding="utf-8").strip())
        except (OSError, ValueError):
            return None
        return self._result_for(handle, code)

    def _shell_ended(self, handle: dict[str, Any]) -> None:
        if self.process.poll() is not None:
            raise AssertionError(
                f"the interactive shell {self.name!r} ended while running "
                f"{handle['code'].name}"
            )

    def wait_finished(self, handle: dict[str, Any], seconds: float) -> bool:
        deadline = time.monotonic() + seconds
        while True:
            if self._finished(handle) is not None:
                return True
            self._shell_ended(handle)
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                return False
            time.sleep(min(remaining, 0.05))

    def wait(
        self, handle: dict[str, Any], timeout: float | None = None
    ) -> dict[str, Any]:
        if handle.get("result") is not None:
            return dict(handle["result"])
        budget = 120.0 if timeout is None else float(timeout)
        deadline = time.monotonic() + budget
        while True:
            done = self._finished(handle)
            if done is not None:
                return dict(done)
            self._shell_ended(handle)
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise AssertionError(
                    f"the interactive shell {self.name!r} did not finish "
                    f"{handle['code'].name} within {budget:g}s"
                )
            time.sleep(min(remaining, 0.05))

    def run_argv(
        self, argv: list[str], timeout: float = 120
    ) -> dict[str, Any]:
        return self.wait(self.start_argv(argv, timeout), timeout)

    def close(self) -> None:
        try:
            self._send("exit\n")
        except OSError:
            pass
        try:
            self.process.wait(timeout=30)
        except subprocess.TimeoutExpired:
            self.process.kill()
            try:
                self.process.wait(timeout=30)
            except subprocess.TimeoutExpired:
                pass
        try:
            os.close(self.master)
        except OSError:
            pass
        self._reader.join(timeout=2)


def _surface_outcome(result: dict[str, Any]) -> dict[str, Any]:
    stdout = str(result.get("stdout") or "")
    stderr = str(result.get("stderr") or "")
    lines = [line for line in stdout.splitlines() if line.strip()]
    data: dict[str, Any] = {}
    json_ok = False
    if len(lines) == 1:
        try:
            parsed = json.loads(lines[0])
        except json.JSONDecodeError:
            parsed = None
        if isinstance(parsed, dict):
            data = parsed
            json_ok = True
    return {
        "exit": int(result.get("exit", -1)),
        "json_ok": json_ok,
        "data": data,
        "stdout": stdout,
        "stderr": stderr,
    }


def _daemon_surface_package_channel() -> DistributionChannel:
    """A local package directory for the installer's runtime dependencies."""

    channel = DistributionChannel()
    channel.add_release(
        "cryptography",
        "42.0.0",
        package_files={
            "cryptography/__init__.py": '__version__ = "42.0.0"\n',
        },
    )
    channel.add_release(
        "tiktoken",
        "0.7.0",
        package_files={
            "tiktoken/__init__.py": (
                "class _Encoding:\n"
                "    def __init__(self, name):\n"
                "        self.name = name\n\n"
                "    def encode(self, text, disallowed_special=()):\n"
                "        return text.split()\n\n\n"
                "def encoding_for_model(model):\n"
                "    return _Encoding('cl100k_base')\n\n\n"
                "def get_encoding(name):\n"
                "    return _Encoding(name or 'cl100k_base')\n"
            ),
        },
    )
    return channel


class DaemonCommandSurfaceRun:
    """One fresh, isolated installed engine and client installation."""

    def __init__(self, name: str) -> None:
        self.client_root = _daemon_surface_client_root()
        started = time.monotonic()
        self.name = name
        self.root = Path(
            tempfile.mkdtemp(prefix=f"forgel-daemon-surface-{name}-")
        )
        self.user_home = self.root / "home"
        self.user_home.mkdir()
        self.work = self.root / "work"
        self.work.mkdir()
        self.installed_bin = self.user_home / ".local" / "bin" / "forgel"
        self.installed_root = (
            self.user_home / ".local" / "share" / "forgel" / "versions"
        )
        self.installed_version = ""
        self.installed_engine = ""
        self.shells: list[TerminalShell] = []
        self.decoy: subprocess.Popen | None = None
        self.package_channel = _daemon_surface_package_channel()
        self.reset_seconds = time.monotonic() - started

    def environment(self, with_installed: bool = True) -> dict[str, str]:
        values = _daemon_surface_environment(
            self.user_home,
            self.installed_bin.parent if with_installed else None,
        )
        values.update(
            {
                "PIP_NO_INDEX": "1",
                "PIP_FIND_LINKS": str(self.package_channel.packages),
                "PIP_CONFIG_FILE": os.devnull,
            }
        )
        return values

    def install_engine(self) -> None:
        environment = self.environment(with_installed=False)
        environment.update(
            {
                "FORGEL_SOURCE": str(ROOT),
                "FORGEL_REF": "latest",
                "FORGEL_PYTHON": sys.executable,
            }
        )
        completed = subprocess.run(
            ["/bin/sh", str(ROOT / "install.sh")],
            cwd=str(ROOT),
            env=environment,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=900,
            check=False,
        )
        if completed.returncode != 0:
            raise AssertionError(
                "the installed engine could not be installed: "
                + tail(completed.stdout + completed.stderr, 1200)
            )
        lines = [
            line.strip()
            for line in completed.stdout.splitlines()
            if line.strip()
        ]
        if len(lines) != 1:
            raise AssertionError(
                "the engine installer did not report exactly one installed "
                "version: " + tail(completed.stdout, 400)
            )
        self.installed_version = lines[0]
        if not self.installed_bin.is_file():
            raise AssertionError(
                "the installed engine entry point is missing at "
                f"{self.installed_bin}"
            )
        copies = (
            sorted(
                path
                for path in self.installed_root.iterdir()
                if path.is_dir()
            )
            if self.installed_root.is_dir()
            else []
        )
        if len(copies) != 1:
            raise AssertionError(
                "the installed engine copy is not unique under "
                f"{self.installed_root}: {copies}"
            )
        self.installed_engine = str(copies[0])

    def open_shell(self, name: str) -> TerminalShell:
        shell = TerminalShell(self.environment(), self.work, name)
        self.shells.append(shell)
        return shell

    def run_engine(
        self, shell: TerminalShell, arguments: list[str], timeout: float = 120
    ) -> dict[str, Any]:
        return shell.run_argv(["forgel", *arguments], timeout)

    def install_client(self) -> subprocess.CompletedProcess[str]:
        environment = self.environment()
        environment.update(
            {
                "FORGEL_CODE_SOURCE": str(self.client_root),
                "FORGEL_SDK_SOURCE": str(_daemon_surface_sdk_root()),
                "FORGEL_ENGINE_SOURCE": str(ROOT),
            }
        )
        return subprocess.run(
            ["/bin/sh", str(self.client_root / "install.sh")],
            cwd=str(self.work),
            env=environment,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=900,
            check=False,
        )

    def daemon_pids(self) -> list[int]:
        return _surface_daemon_pids(self.installed_root, self.user_home)

    def spawn_decoy(self) -> None:
        self.decoy = subprocess.Popen(
            [sys.executable, "-c", "import time; time.sleep(300)"],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )

    def close(self) -> None:
        started = time.monotonic()
        for shell in self.shells:
            try:
                shell.close()
            except Exception:  # noqa: BLE001 - cleanup never masks a result
                pass
        self.shells = []
        if self.decoy is not None:
            if _surface_process_alive(self.decoy.pid):
                try:
                    self.decoy.terminate()
                except OSError:
                    pass
                try:
                    self.decoy.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    self.decoy.kill()
                    try:
                        self.decoy.wait(timeout=10)
                    except subprocess.TimeoutExpired:
                        pass
            self.decoy = None
        if self.installed_root.is_dir():
            for pid in _surface_daemon_pids(
                self.installed_root, self.user_home
            ):
                try:
                    os.kill(pid, signal.SIGCONT)
                except OSError:
                    pass
                try:
                    os.kill(pid, signal.SIGTERM)
                except OSError:
                    pass
            deadline = time.monotonic() + 10
            while time.monotonic() < deadline:
                if not _surface_daemon_pids(
                    self.installed_root, self.user_home
                ):
                    break
                time.sleep(0.1)
            for pid in _surface_daemon_pids(
                self.installed_root, self.user_home
            ):
                try:
                    os.kill(pid, signal.SIGKILL)
                except OSError:
                    pass
        try:
            self.package_channel.close()
        except Exception:  # noqa: BLE001 - cleanup never masks a result
            pass
        shutil.rmtree(self.root, ignore_errors=True)
        self.reset_seconds += time.monotonic() - started


def daemon_command_facts(observed: dict[str, Any]) -> dict[str, bool]:
    """Each guarded behaviour the daemon command surface scenario judges."""

    version = str(observed.get("installed_version") or "")
    engine = str(observed.get("installed_engine") or "")
    hostname = str(observed.get("hostname") or "")
    first_pid = int(observed.get("first_pid") or 0)
    ensure_pid = int(observed.get("ensure_pid") or 0)
    client_old_pid = int(observed.get("client_old_pid") or 0)
    client_new_pid = int(observed.get("client_new_pid") or 0)

    def outcome_matches(
        name: str,
        expected: dict[str, Any],
        *,
        exit_code: int = 0,
        stderr: str = "",
    ) -> bool:
        item = observed.get(name) or {}
        if int(item.get("exit", -1)) != exit_code:
            return False
        if not bool(item.get("json_ok")):
            return False
        data = item.get("data") or {}
        if set(data.keys()) != set(expected.keys()):
            return False
        for key, value in expected.items():
            if key == "engine" and value == "__ENGINE__":
                if not _surface_same_path(str(data.get(key) or ""), engine):
                    return False
            elif data.get(key) != value:
                return False
        actual_stderr = str(item.get("stderr") or "")
        if stderr == "":
            return actual_stderr == ""
        return actual_stderr.strip() == stderr.strip()

    projects = {
        "ok": True,
        "kind": "projects",
        "text": "no projects",
        "error": "",
        "session": "local",
        "projects": [],
    }
    active = {
        "ok": True,
        "kind": "active",
        "text": "No project is active.",
        "error": "",
        "project": None,
    }
    session = {
        "ok": True,
        "kind": "session",
        "text": "Session local has no project selected.",
        "error": "",
        "session": "local",
        "project": None,
        "questions": [],
    }
    version_expected = {
        "ok": True,
        "kind": "version",
        "text": version,
        "error": "",
        "version": version,
    }
    stopped = {
        "ok": True,
        "kind": "daemon",
        "text": "No daemon is running. Network access is disabled.",
        "error": "",
        "operation": "status",
        "running": False,
        "pid": 0,
        "host": "",
        "version": "",
        "engine": "",
        "network_access": False,
    }
    nothing_stop = {
        "ok": True,
        "kind": "daemon",
        "text": "No daemon is running; nothing was stopped.",
        "error": "",
        "operation": "stop",
        "running": False,
        "stopped": False,
        "pid": 0,
        "host": "",
        "version": "",
    }
    failure_expected = {
        "ok": False,
        "kind": "status",
        "text": "",
        "error": "unknown project 'missing'",
    }

    def running_status_matches(name: str, pid: int) -> bool:
        expected = {
            "ok": True,
            "kind": "daemon",
            "text": (
                f"Daemon is running (pid {pid}, engine {version}). "
                "Network access is disabled."
            ),
            "error": "",
            "operation": "status",
            "running": True,
            "pid": pid,
            "host": hostname,
            "version": version,
            "engine": "__ENGINE__",
            "network_access": False,
        }
        return pid > 0 and outcome_matches(name, expected)

    def stop_matches(name: str, pid: int) -> bool:
        expected = {
            "ok": True,
            "kind": "daemon",
            "text": f"Daemon stopped (pid {pid}).",
            "error": "",
            "operation": "stop",
            "running": False,
            "stopped": True,
            "pid": pid,
            "host": hostname,
            "version": version,
        }
        return pid > 0 and outcome_matches(name, expected)

    def ensure_running_matches(name: str, pid: int) -> bool:
        expected = {
            "ok": True,
            "kind": "daemon",
            "text": f"Daemon is already running (pid {pid}).",
            "error": "",
            "running": True,
            "started": False,
            "pid": pid,
            "log": "",
        }
        return pid > 0 and outcome_matches(name, expected)

    def ensure_started_matches(name: str, pid: int) -> bool:
        item = observed.get(name) or {}
        if int(item.get("exit", -1)) != 0 or not bool(item.get("json_ok")):
            return False
        if str(item.get("stderr") or "") != "":
            return False
        data = item.get("data") or {}
        expected = {
            "ok",
            "kind",
            "text",
            "error",
            "running",
            "started",
            "pid",
            "log",
        }
        if set(data.keys()) != expected:
            return False
        return (
            pid > 0
            and data.get("ok") is True
            and data.get("kind") == "daemon"
            and data.get("text") == f"Daemon started (pid {pid})."
            and data.get("error") == ""
            and data.get("running") is True
            and data.get("started") is True
            and data.get("pid") == pid
            and str(data.get("log") or "").endswith("daemon.log")
        )

    install = observed.get("client_install") or {}
    install_stdout = str(install.get("stdout") or "")
    install_stderr = str(install.get("stderr") or "")
    install_ok = (
        int(install.get("returncode", -1)) == 0
        and f"Engine: forgel {version} kept" in install_stdout
        and f"Worker: running worker replaced on engine {version}."
        in install_stdout
        and "Forgel Code is installed." in install_stdout
        and "unknown" not in (install_stdout + install_stderr).lower()
    )
    client_bin = observed.get("client_bin_version") or {}
    client_bin_ok = int(client_bin.get("exit", -1)) == 0 and bool(
        str(client_bin.get("stdout") or "").strip()
    )

    facts: dict[str, bool] = {}
    facts[
        "the installed engine runs the commands from a real interactive "
        "terminal session"
    ] = (
        bool(observed.get("terminal_ok"))
        and _surface_same_path(
            str(observed.get("forgel_path") or ""),
            str(observed.get("installed_bin") or ""),
        )
        and bool(engine)
        and not _surface_same_path(
            engine, str(observed.get("source_root") or "")
        )
        and outcome_matches("version", version_expected)
    )
    facts[
        "reporting with no daemon runs directly and starts no daemon"
    ] = (
        outcome_matches("status_before", stopped)
        and int(observed.get("daemons_before", -1)) == 0
    )
    facts[
        "the first command with no daemon starts exactly one daemon and "
        "completes through it"
    ] = (
        first_pid > 0
        and outcome_matches("first", projects)
        and int(observed.get("daemons_after_first", -1)) == 1
        and running_status_matches("status_after_first", first_pid)
    )
    facts[
        "a later command is answered by the same daemon without starting "
        "another"
    ] = (
        outcome_matches("second", active)
        and running_status_matches("status_after_second", first_pid)
        and ensure_running_matches("ensure_while_running", first_pid)
        and int(observed.get("daemons_after_second", -1)) == 1
    )
    facts[
        "a failing command keeps its baseline outcome and leaves the daemon "
        "running and usable"
    ] = (
        outcome_matches(
            "failure",
            failure_expected,
            exit_code=1,
            stderr="error: unknown project 'missing'",
        )
        and outcome_matches("recovery", session)
        and running_status_matches("status_after_recovery", first_pid)
        and int(observed.get("daemons_after_recovery", -1)) == 1
    )
    facts[
        "the command surface waits for the running daemon instead of "
        "completing outside it"
    ] = (
        not bool(observed.get("frozen_finished_while_stopped"))
        and outcome_matches("frozen", projects)
        and running_status_matches("status_after_frozen", first_pid)
    )
    facts[
        "the delivered client installation reports the worker state, stops "
        "the engine's own worker and starts a worker"
    ] = (
        install_ok
        and client_bin_ok
        and client_old_pid > 0
        and client_new_pid > 0
        and client_old_pid != client_new_pid
        and not bool(observed.get("client_old_alive"))
        and bool(observed.get("client_new_alive"))
        and running_status_matches("status_after_client", client_new_pid)
        and int(observed.get("daemons_after_client", -1)) == 1
    )
    facts[
        "reporting and stopping stay direct lifecycle operations and stop "
        "only the engine's own daemon"
    ] = (
        bool(observed.get("decoy_alive_before_stop"))
        and stop_matches("stop", client_new_pid)
        and bool(observed.get("decoy_alive_after_stop"))
        and outcome_matches("status_after_stop", stopped)
        and outcome_matches("stop_again", nothing_stop)
        and int(observed.get("daemons_after_stop", -1)) == 0
    )
    facts[
        "starting yields one daemon and stopping it leaves no daemon running"
    ] = (
        ensure_started_matches("ensure", ensure_pid)
        and ensure_running_matches("ensure_again", ensure_pid)
        and running_status_matches("status_after_ensure", ensure_pid)
        and int(observed.get("daemons_after_ensure", -1)) == 1
        and bool(observed.get("decoy_alive_after_ensure"))
        and stop_matches("final_stop", ensure_pid)
        and bool(observed.get("decoy_alive_final"))
        and outcome_matches("status_after_final_stop", stopped)
        and int(observed.get("daemons_final", -1)) == 0
    )
    return facts


def _daemon_command_detail(observed: dict[str, Any]) -> str:
    facts = daemon_command_facts(observed)
    missing = [key for key, ok in facts.items() if not ok]
    install = observed.get("client_install") or {}
    worker_line = ""
    for line in str(install.get("stdout") or "").splitlines():
        if line.strip().startswith("Worker:"):
            worker_line = line.strip()
            break
    counts = "/".join(
        str(observed.get(name))
        for name in (
            "daemons_before",
            "daemons_after_first",
            "daemons_after_second",
            "daemons_after_recovery",
            "daemons_after_client",
            "daemons_after_stop",
            "daemons_after_ensure",
            "daemons_final",
        )
    )
    return (
        f"terminal: {bool(observed.get('terminal_ok'))}; installed engine "
        f"{observed.get('installed_version') or 'unknown'} at "
        f"{observed.get('installed_engine') or 'missing'}; daemon counts "
        f"{counts}; daemon pids {observed.get('first_pid')}/"
        f"{observed.get('ensure_pid')}; client installation exit "
        f"{install.get('returncode')!r} with "
        f"{worker_line or 'no worker report'}; "
        + (
            "every checked fact holds"
            if not missing
            else "not holding: " + "; ".join(missing)
        )
    )


def scenario_daemon_command_surface() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = DaemonCommandSurfaceRun(DAEMON_COMMAND_SCENARIO)
    observed: dict[str, Any] = {}
    signature: dict[str, Any] = {}
    try:
        run.install_engine()
        observed.update(
            {
                "installed_bin": str(run.installed_bin),
                "installed_version": run.installed_version,
                "installed_engine": run.installed_engine,
                "source_root": str(ROOT),
                "hostname": socket.gethostname(),
            }
        )
        owner = run.open_shell("owner")
        terminal_probe = owner.probe(
            "if [ -t 0 ]; then printf 'terminal=yes %s\\n' "
            "\"$(tty 2>/dev/null || true)\"; else echo terminal=no; fi"
        )
        observed["terminal_ok"] = (
            "terminal=yes" in terminal_probe
            and owner.terminal in terminal_probe
        )
        which = owner.run_argv(["sh", "-c", "command -v forgel"])
        observed["forgel_path"] = str(which.get("stdout") or "").strip()

        version_raw = run.run_engine(owner, ["version", "--json"])
        observed["version"] = _surface_outcome(version_raw)
        version_elapsed = float(version_raw.get("elapsed") or 0.0)

        observed["status_before"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--status", "--json"])
        )
        observed["daemons_before"] = len(run.daemon_pids())

        observed["first"] = _surface_outcome(
            run.run_engine(owner, ["projects", "--json"])
        )
        observed["status_after_first"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--status", "--json"])
        )
        first_pid = int(
            (observed["status_after_first"].get("data") or {}).get("pid")
            or 0
        )
        observed["first_pid"] = first_pid
        observed["daemons_after_first"] = len(run.daemon_pids())

        observed["second"] = _surface_outcome(
            run.run_engine(owner, ["active", "--json"])
        )
        observed["status_after_second"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--status", "--json"])
        )
        observed["daemons_after_second"] = len(run.daemon_pids())
        observed["ensure_while_running"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--ensure", "--json"])
        )

        observed["failure"] = _surface_outcome(
            run.run_engine(owner, ["status", "missing", "--json"])
        )
        observed["recovery"] = _surface_outcome(
            run.run_engine(owner, ["session", "--json"])
        )
        observed["status_after_recovery"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--status", "--json"])
        )
        observed["daemons_after_recovery"] = len(run.daemon_pids())

        waiter = run.open_shell("waiter")
        block_wait = max(
            DAEMON_SURFACE_BLOCK_SECONDS, 4.0 * version_elapsed
        )
        os.kill(first_pid, signal.SIGSTOP)
        try:
            handle = waiter.start_argv(
                ["forgel", "projects", "--json"], timeout=120
            )
            early = waiter.wait_finished(handle, block_wait)
        finally:
            os.kill(first_pid, signal.SIGCONT)
        observed["frozen_finished_while_stopped"] = early
        observed["frozen"] = _surface_outcome(waiter.wait(handle, timeout=120))
        observed["status_after_frozen"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--status", "--json"])
        )

        client_process = run.install_client()
        observed["client_install"] = {
            "returncode": client_process.returncode,
            "stdout": client_process.stdout,
            "stderr": client_process.stderr,
        }
        observed["status_after_client"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--status", "--json"])
        )
        client_new_pid = int(
            (observed["status_after_client"].get("data") or {}).get("pid")
            or 0
        )
        observed["client_old_pid"] = first_pid
        observed["client_new_pid"] = client_new_pid
        observed["client_old_alive"] = _surface_process_alive(first_pid)
        observed["client_new_alive"] = _surface_process_alive(client_new_pid)
        observed["daemons_after_client"] = len(run.daemon_pids())
        client_version = owner.run_argv(["forgel-code", "--version"])
        observed["client_bin_version"] = {
            "exit": client_version["exit"],
            "stdout": client_version["stdout"],
            "stderr": client_version["stderr"],
        }

        run.spawn_decoy()
        decoy_pid = run.decoy.pid if run.decoy is not None else 0
        observed["decoy_alive_before_stop"] = _surface_process_alive(decoy_pid)
        observed["stop"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--stop", "--json"])
        )
        observed["decoy_alive_after_stop"] = _surface_process_alive(decoy_pid)
        observed["status_after_stop"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--status", "--json"])
        )
        observed["stop_again"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--stop", "--json"])
        )
        observed["daemons_after_stop"] = len(run.daemon_pids())

        observed["ensure"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--ensure", "--json"])
        )
        observed["ensure_pid"] = int(
            (observed["ensure"].get("data") or {}).get("pid") or 0
        )
        observed["ensure_again"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--ensure", "--json"])
        )
        observed["status_after_ensure"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--status", "--json"])
        )
        observed["daemons_after_ensure"] = len(run.daemon_pids())
        observed["decoy_alive_after_ensure"] = _surface_process_alive(decoy_pid)

        observed["final_stop"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--stop", "--json"])
        )
        observed["decoy_alive_final"] = _surface_process_alive(decoy_pid)
        observed["status_after_final_stop"] = _surface_outcome(
            run.run_engine(owner, ["daemon", "--status", "--json"])
        )
        observed["daemons_final"] = len(run.daemon_pids())

        facts = daemon_command_facts(observed)
        _fact(
            checks,
            "the installed engine and the delivered client installation keep "
            "the daemon command surface behaviour in a real terminal run",
            all(facts.values()),
            _daemon_command_detail(observed),
        )
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "client_returncode": int(
                (observed.get("client_install") or {}).get("returncode", -1)
            ),
            "daemon_counts": [
                int(observed.get(name) or 0)
                for name in (
                    "daemons_before",
                    "daemons_after_first",
                    "daemons_after_second",
                    "daemons_after_recovery",
                    "daemons_after_client",
                    "daemons_after_stop",
                    "daemons_after_ensure",
                    "daemons_final",
                )
            ],
            "terminal_ok": bool(observed.get("terminal_ok")),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


# ------------------------------- a message taken at every stage's steps


def _owner_done_task(
    run: OwnerMessageRun,
    task_id: str,
    title: str,
    release_id: str,
    *,
    order: int = 1,
) -> dict[str, Any]:
    """Record one release task whose work and review already passed."""

    task = _owner_task(
        run,
        task_id,
        title,
        release_id,
        order=order,
        requirement=f"Deliver {title}.",
    )
    sha = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(run.repo),
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    tasks.update_task(
        run.layout,
        str(task["id"]),
        status="done",
        result={
            "acceptance": {
                "status": "accepted",
                "actor": "auto",
                "at": "2026-11-20T00:00:00+00:00",
                "notes": "",
            },
            "files_changed": [],
            "git": {"base": sha, "head": sha},
            "qa": {"status": "pass"},
            "review": {"status": "pass"},
        },
    )
    stored = tasks.get_task(run.layout, str(task["id"]))
    return stored or task


def _owner_audited_release(
    run: OwnerMessageRun, release_id: str
) -> dict[str, Any]:
    """Record the audit pass a release needs before it is finalized."""

    release = release_train.load_release(run.layout, release_id)
    if release is None:
        raise AssertionError(f"the release {release_id} is missing")
    items = release_train.release_tasks(run.layout, release_id)
    release["audit"] = {
        "verdict": "pass",
        "summary": "The change set is coherent and tested.",
        "findings": [],
        "task_ids": [str(item["id"]) for item in items],
        "revisions": {
            str(item["id"]): release_train._task_revision(item)
            for item in items
        },
        "verdict_gate": {
            "decision": "agree",
            "reason": "The audit result is correct.",
            "errors": [],
            "at": "2026-11-20T00:00:00+00:00",
        },
    }
    release_train.save_release(run.layout, release)
    return release


def _owner_stage_facts(
    run: OwnerMessageRun,
    roles: list[str],
    *,
    before_role: str,
    after_role: str,
    label: str = "",
    started: bool,
    waiting: bool,
    result: dict[str, Any],
    code: int,
    daemon_log: str,
    answer: str,
    any_agent: bool = False,
) -> dict[str, bool]:
    """The facts shared by every stage's step-level uptake scenario.

    With ``any_agent`` the message may be handled by any chat-agent step of
    the scenario: a stage that was started by an earlier owner message already
    has one, so only the step boundary itself is judged.
    """

    before = [index for index, role in enumerate(roles) if role == before_role]
    after = [index for index, role in enumerate(roles) if role == after_role]
    agents = [index for index, role in enumerate(roles) if role == "agent"]
    if any_agent:
        taken_in_between = bool(before) and bool(after) and any(
            before[0] < index < after[0] for index in agents
        )
    else:
        taken_in_between = (
            bool(before)
            and bool(agents)
            and bool(after)
            and before[0] < agents[0] < after[0]
        )
    data = dict(result.get("data") or {})
    return {
        "the message reached the running daemon": (
            started
            and waiting
            and result["exit"] == 0
            and result["json_ok"]
            and data.get("ok") is True
            and code == 0
        ),
        f"{label or before_role}: the message was taken up after one step "
        "and before the next step of the stage": taken_in_between,
        "the message was answered while the stage ran": bool(answer.strip()),
        "the daemon recorded the step boundary and the resumption": (
            "an owner message was taken up at a step boundary" in daemon_log
            and "background work resumes from the step it reached" in daemon_log
        ),
        "no message waited for a later iteration": (
            not pending_waiting(run.layout) and not pending_taken(run.layout)
        ),
    }


def _owner_stage_check(
    checks: list[tuple[str, bool, str]],
    stage: str,
    facts: dict[str, bool],
    roles: list[str],
) -> None:
    _fact(
        checks,
        f"{stage}: a message sent while the stage works is taken up after "
        "the single step in progress and the stage carries on",
        all(facts.values()),
        (
            "every checked fact holds"
            if all(facts.values())
            else "not holding: "
            + ", ".join(key for key, ok in facts.items() if not ok)
        )
        + f"; roles {roles}",
    )


def scenario_owner_message_planning() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_planning", hold_role="planner")
    try:
        _owner_product_state(
            run.layout,
            [("Show the recent commands", CONFINED_REPLAN_ADDED)],
        )
        process = run.start_daemon(once=True)
        started = _wait_for(lambda: run.bridge.started.is_set(), 90.0)
        client = _start_say(
            run.home, run.project_id, STATUS_REQUEST, run.repo
        )
        waiting = _client_waiting(client)
        run.bridge.release.set()
        result = _say_result(client, timeout=180.0)
        code, daemon_log = run.wait_daemon(process)
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        roles = list(run.bridge.roles)
        report = recorded(run.layout)
        facts = _owner_stage_facts(
            run,
            roles,
            before_role="planner",
            after_role="spec",
            started=bool(started),
            waiting=waiting,
            result=result,
            code=code,
            daemon_log=daemon_log,
            answer=answer,
        )
        facts["planning carried on to its own outcome"] = (
            bool(report["releases"]) and len(report["tasks"]) >= 1
        )
        facts["the answer named the release being planned as in planning"] = (
            "Current release: " in answer
            and "Show the recent commands" in answer
            and "Release stage: planning — planning the release" in answer
            and "Working now: the planner — plan the release tasks" in answer
            and "no release is in progress" not in answer
        )
        _owner_stage_check(checks, "planning", facts, roles)
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "roles": roles,
            "task_count": len(report["tasks"]),
            "release_count": len(report["releases"]),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def _owner_qa_test_command(
    run: OwnerMessageRun, started: Path, release: Path
) -> list[str]:
    """A task check that stays in flight until the scenario lets it end."""

    script = run.home / "qa_gate.py"
    counter = run.home / "qa-count"
    script.write_text(
        "import pathlib, sys, time\n"
        "started = pathlib.Path(sys.argv[1])\n"
        "release = pathlib.Path(sys.argv[2])\n"
        "counter = pathlib.Path(sys.argv[3])\n"
        "count = int(counter.read_text(encoding='utf-8')) + 1 "
        "if counter.exists() else 1\n"
        "counter.write_text(str(count), encoding='utf-8')\n"
        "if count < 2:\n"
        "    raise SystemExit(0)\n"
        "started.write_text('started', encoding='utf-8')\n"
        "deadline = time.time() + 180\n"
        "while time.time() < deadline and not release.exists():\n"
        "    time.sleep(0.02)\n"
        "raise SystemExit(0 if release.exists() else 3)\n",
        encoding="utf-8",
    )
    return [
        sys.executable,
        str(script),
        str(started),
        str(release),
        str(counter),
    ]


def scenario_owner_message_quality_verification() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun(
        "owner_message_quality_verification", hold_role=""
    )
    try:
        _owner_product_state(run.layout)
        task = _owner_task(
            run,
            OWNER_TASK_ID,
            "Owner checked task",
            OWNER_RELEASE_ID,
            requirement="Deliver the owner checked task.",
        )
        command_started = run.home / "qa-started"
        command_release = run.home / "qa-release"
        run.bridge.test_command = _owner_qa_test_command(
            run, command_started, command_release
        )
        tasks.update_task(
            run.layout,
            str(task["id"]),
            test_command=list(run.bridge.test_command),
        )
        _owner_release(
            run, OWNER_RELEASE_ID, "Owner checked release", [task]
        )
        process = run.start_daemon(once=True)
        command_running = _wait_for(
            lambda: command_started.exists(), 120.0, interval=0.02
        )
        client = _start_say(
            run.home, run.project_id, STATUS_REQUEST, run.repo
        )
        waiting = _client_waiting(client)
        taken_while_command_runs = "agent" in run.bridge.roles
        command_release.touch()
        result = _say_result(client, timeout=180.0)
        code, daemon_log = run.wait_daemon(process)
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        roles = list(run.bridge.roles)
        task_after = _owner_task_after(run.layout, OWNER_TASK_ID)
        facts = _owner_stage_facts(
            run,
            roles,
            before_role="completion",
            after_role="review",
            label="quality verification",
            started=bool(command_running),
            waiting=waiting,
            result=result,
            code=code,
            daemon_log=daemon_log,
            answer=answer,
        )
        facts["the running check finished before the message was taken up"] = (
            bool(daemon_log) and not taken_while_command_runs
        )
        facts["quality verification carried on to its own outcome"] = (
            str(task_after.get("status") or "") == "done"
        )
        _owner_stage_check(
            checks, "quality verification", facts, roles
        )
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "roles": roles,
            "task_status": str(task_after.get("status") or ""),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_owner_message_review() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_review", hold_role="review")
    try:
        _owner_product_state(run.layout)
        task = _owner_task(
            run,
            OWNER_TASK_ID,
            "Owner reviewed task",
            OWNER_RELEASE_ID,
            requirement="Deliver the owner reviewed task.",
        )
        _owner_release(
            run, OWNER_RELEASE_ID, "Owner reviewed release", [task]
        )
        process = run.start_daemon(once=True)
        started = _wait_for(lambda: run.bridge.started.is_set(), 90.0)
        client = _start_say(
            run.home, run.project_id, STATUS_REQUEST, run.repo
        )
        waiting = _client_waiting(client)
        run.bridge.release.set()
        result = _say_result(client, timeout=180.0)
        code, daemon_log = run.wait_daemon(process)
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        roles = list(run.bridge.roles)
        task_after = _owner_task_after(run.layout, OWNER_TASK_ID)
        facts = _owner_stage_facts(
            run,
            roles,
            before_role="review",
            after_role="verdict_gate",
            started=bool(started),
            waiting=waiting,
            result=result,
            code=code,
            daemon_log=daemon_log,
            answer=answer,
        )
        facts["review carried on to its own outcome"] = (
            str(task_after.get("status") or "") == "done"
        )
        _owner_stage_check(checks, "review", facts, roles)
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "roles": roles,
            "task_status": str(task_after.get("status") or ""),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_owner_message_release_audit() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_release_audit", hold_role="audit")
    try:
        _owner_product_state(run.layout)
        task = _owner_done_task(
            run,
            OWNER_TASK_ID,
            "Owner audited task",
            OWNER_RELEASE_ID,
        )
        _owner_release(
            run,
            OWNER_RELEASE_ID,
            "Owner audited release",
            [task],
            plan_id=f"plan-{OWNER_RELEASE_ID}",
        )
        process = run.start_daemon(once=True)
        started = _wait_for(lambda: run.bridge.started.is_set(), 120.0)
        client = _start_say(
            run.home, run.project_id, STATUS_REQUEST, run.repo
        )
        waiting = _client_waiting(client)
        run.bridge.release.set()
        result = _say_result(client, timeout=240.0)
        code, daemon_log = run.wait_daemon(process)
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        roles = list(run.bridge.roles)
        release_after = _owner_release_after(run.layout, OWNER_RELEASE_ID)
        facts = _owner_stage_facts(
            run,
            roles,
            before_role="audit",
            after_role="audit_gate",
            started=bool(started),
            waiting=waiting,
            result=result,
            code=code,
            daemon_log=daemon_log,
            answer=answer,
        )
        facts["release audit carried on to its own outcome"] = (
            str((release_after.get("audit") or {}).get("verdict") or "")
            == "pass"
            and str(release_after.get("status") or "")
            in {"tagged", "released", "ready"}
        )
        _owner_stage_check(checks, "release audit", facts, roles)
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "roles": roles,
            "release_status": str(release_after.get("status") or ""),
            "audit_verdict": str(
                (release_after.get("audit") or {}).get("verdict") or ""
            ),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_owner_message_release_finalization() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun(
        "owner_message_release_finalization", hold_role="completion"
    )
    try:
        _owner_product_state(run.layout)
        task = _owner_done_task(
            run,
            OWNER_TASK_ID,
            "Owner finalized task",
            OWNER_RELEASE_ID,
        )
        _owner_release(
            run,
            OWNER_RELEASE_ID,
            "Owner finalized release",
            [task],
            plan_id=f"plan-{OWNER_RELEASE_ID}",
        )
        _owner_audited_release(run, OWNER_RELEASE_ID)
        (run.repo / "release_change.py").write_text(
            "RELEASE_CHANGE = True\n", encoding="utf-8"
        )
        process = run.start_daemon(once=True)
        started = _wait_for(lambda: run.bridge.started.is_set(), 120.0)
        client = _start_say(
            run.home, run.project_id, STATUS_REQUEST, run.repo
        )
        waiting = _client_waiting(client)
        run.bridge.release.set()
        result = _say_result(client, timeout=240.0)
        code, daemon_log = run.wait_daemon(process)
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        roles = list(run.bridge.roles)
        release_after = _owner_release_after(run.layout, OWNER_RELEASE_ID)
        tracked = subprocess.run(
            ["git", "ls-files", "--error-unmatch", "release_change.py"],
            cwd=str(run.repo),
            capture_output=True,
            text=True,
            check=False,
        )
        completion = [
            index for index, role in enumerate(roles) if role == "completion"
        ]
        agents = [
            index for index, role in enumerate(roles) if role == "agent"
        ]
        data = dict(result.get("data") or {})
        facts = {
            "the message reached the running daemon": (
                bool(started)
                and waiting
                and result["exit"] == 0
                and result["json_ok"]
                and data.get("ok") is True
                and code == 0
            ),
            "completion: the message was taken up after one step of release "
            "finalization and before the release was published": (
                bool(completion)
                and bool(agents)
                and completion[0] < agents[0]
                and bool(run.bridge.agent_release_status)
                and run.bridge.agent_release_status[0]
                not in {"tagged", "released"}
            ),
            "the message was answered while release finalization ran": bool(
                answer.strip()
            ),
            "the daemon recorded the step boundary and the resumption": (
                "an owner message was taken up at a step boundary"
                in daemon_log
                and "background work resumes from the step it reached"
                in daemon_log
            ),
            "no message waited for a later iteration": (
                not pending_waiting(run.layout)
                and not pending_taken(run.layout)
            ),
            "release finalization carried on to its own outcome": (
                str(release_after.get("status") or "")
                in {"tagged", "released"}
                and tracked.returncode == 0
            ),
        }
        _owner_stage_check(checks, "release finalization", facts, roles)
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "roles": roles,
            "release_status": str(release_after.get("status") or ""),
            "version": str(
                ((release_after.get("repos") or {}).get("main") or {}).get(
                    "version"
                )
                or ""
            ),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def _owner_handed_to_work(
    run: OwnerMessageRun, request: str, after_role: str
) -> tuple[dict[str, Any], int, bool, bool, str]:
    """Hand one owner request to sizing and planning and hold the given role.

    The request is answered first and the background work it starts runs while
    the daemon keeps serving; a status question is then sent while the held
    role works, and the run stops once the next role has started.
    """

    process = run.start_daemon(once=False)
    _wait_for(
        lambda: forwarding.endpoint_record_path(run.home).exists()
        or process.poll() is not None,
        30.0,
        interval=0.02,
    )
    handed = _start_say(run.home, run.project_id, request, run.repo)
    started = _wait_for(lambda: run.bridge.started.is_set(), 180.0)
    client = _start_say(run.home, run.project_id, STATUS_REQUEST, run.repo)
    waiting = _client_waiting(client)
    run.bridge.release.set()
    result = _say_result(client, timeout=240.0)
    _say_result(handed, timeout=240.0)
    _wait_for(
        lambda: after_role in list(run.bridge.roles)
        or process.poll() is not None,
        180.0,
    )
    code, daemon_log = run.stop_daemon(process)
    return result, code, bool(started), waiting, daemon_log


def scenario_owner_message_sizing() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_sizing", hold_role="sizing")
    try:
        _owner_product_state(run.layout)
        result, code, started, waiting, daemon_log = _owner_handed_to_work(
            run, OWNER_NEW_REQUEST, "planner"
        )
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        roles = list(run.bridge.roles)
        sized = product_layer.load(run.layout).get("sizing") or {}
        facts = _owner_stage_facts(
            run,
            roles,
            before_role="sizing",
            after_role="planner",
            label="sizing",
            started=started,
            waiting=waiting,
            result=result,
            code=code,
            daemon_log=daemon_log,
            answer=answer,
            any_agent=True,
        )
        facts["sizing carried on to its own outcome"] = (
            str(sized.get("kind") or "") == "one_release"
        )
        _owner_stage_check(checks, "sizing", facts, roles)
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "roles": roles,
            "sizing_kind": str(sized.get("kind") or ""),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_owner_message_product() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_product", hold_role="product")
    try:
        _owner_product_state(run.layout)
        result, code, started, waiting, daemon_log = _owner_handed_to_work(
            run, OWNER_NEW_REQUEST, "sizing"
        )
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        roles = list(run.bridge.roles)
        facts = _owner_stage_facts(
            run,
            roles,
            before_role="product",
            after_role="sizing",
            label="product description upkeep",
            started=started,
            waiting=waiting,
            result=result,
            code=code,
            daemon_log=daemon_log,
            answer=answer,
            any_agent=True,
        )
        facts["product description upkeep carried on to its own outcome"] = bool(
            run.bridge.product_prompts
        )
        _owner_stage_check(checks, "product description upkeep", facts, roles)
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "roles": roles,
            "product_prompts": len(run.bridge.product_prompts),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_owner_message_requirements_gate() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun(
        "owner_message_requirements_gate", hold_role="gate"
    )
    try:
        _owner_product_state(
            run.layout,
            [("Show the recent commands", CONFINED_REPLAN_ADDED)],
        )
        process = run.start_daemon(once=False)
        _wait_for(
            lambda: forwarding.endpoint_record_path(run.home).exists()
            or process.poll() is not None,
            30.0,
            interval=0.02,
        )
        started = _wait_for(lambda: run.bridge.started.is_set(), 180.0)
        client = _start_say(
            run.home, run.project_id, STATUS_REQUEST, run.repo
        )
        waiting = _client_waiting(client)
        run.bridge.release.set()
        result = _say_result(client, timeout=240.0)
        _wait_for(
            lambda: "coding" in list(run.bridge.roles)
            or process.poll() is not None,
            180.0,
        )
        code, daemon_log = run.stop_daemon(process)
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        roles = list(run.bridge.roles)
        report = recorded(run.layout)
        facts = _owner_stage_facts(
            run,
            roles,
            before_role="gate",
            after_role="coding",
            label="the release requirements gate",
            started=bool(started),
            waiting=waiting,
            result=result,
            code=code,
            daemon_log=daemon_log,
            answer=answer,
        )
        facts["the planner gate carried on to its own outcome"] = (
            bool(report["releases"]) and len(report["tasks"]) >= 1
        )
        _owner_stage_check(checks, "the release requirements gate", facts, roles)
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "roles": roles,
            "task_count": len(report["tasks"]),
            "release_count": len(report["releases"]),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_owner_message_review_gate() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_review_gate", hold_role="verdict_gate")
    try:
        _owner_product_state(run.layout)
        task = _owner_task(
            run,
            OWNER_TASK_ID,
            "Owner gate reviewed task",
            OWNER_RELEASE_ID,
            requirement="Deliver the owner gate reviewed task.",
        )
        _owner_release(
            run, OWNER_RELEASE_ID, "Owner gate reviewed release", [task]
        )
        process = run.start_daemon(once=False)
        started = _wait_for(lambda: run.bridge.started.is_set(), 120.0)
        client = _start_say(
            run.home, run.project_id, STATUS_REQUEST, run.repo
        )
        waiting = _client_waiting(client)
        run.bridge.release.set()
        result = _say_result(client, timeout=240.0)
        _wait_for(
            lambda: str(
                _owner_release_after(run.layout, OWNER_RELEASE_ID).get(
                    "status"
                )
                or ""
            )
            in {"tagged", "released"}
            or process.poll() is not None,
            180.0,
        )
        code, daemon_log = run.stop_daemon(process)
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        roles = list(run.bridge.roles)
        task_after = _owner_task_after(run.layout, OWNER_TASK_ID)
        facts = _owner_stage_facts(
            run,
            roles,
            before_role="verdict_gate",
            after_role="audit",
            label="the review verdict gate",
            started=bool(started),
            waiting=waiting,
            result=result,
            code=code,
            daemon_log=daemon_log,
            answer=answer,
        )
        review = (task_after.get("result") or {}).get("review") or {}
        facts["the review and its gate carried on to their own outcome"] = (
            str(task_after.get("status") or "") == "done"
            and str(review.get("status") or "") == "pass"
        )
        _owner_stage_check(checks, "the review verdict gate", facts, roles)
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "roles": roles,
            "task_status": str(task_after.get("status") or ""),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


def scenario_owner_message_selection() -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []
    run = OwnerMessageRun("owner_message_selection", hold_role="selection")
    try:
        _owner_product_state(
            run.layout,
            [
                ("Later release", "Later release functionality."),
                ("Another later release", "Another later functionality."),
            ],
        )
        process = run.start_daemon(once=True)
        started = _wait_for(lambda: run.bridge.started.is_set(), 180.0)
        client = _start_say(
            run.home, run.project_id, STATUS_REQUEST, run.repo
        )
        waiting = _client_waiting(client)
        run.bridge.release.set()
        result = _say_result(client, timeout=240.0)
        code, daemon_log = run.wait_daemon(process)
        data = dict(result.get("data") or {})
        answer = str(data.get("text") or "")
        roles = list(run.bridge.roles)
        report = recorded(run.layout)
        facts = _owner_stage_facts(
            run,
            roles,
            before_role="selection",
            after_role="planner",
            label="next-release selection",
            started=bool(started),
            waiting=waiting,
            result=result,
            code=code,
            daemon_log=daemon_log,
            answer=answer,
        )
        facts["next-release selection carried on to its own outcome"] = (
            bool(report["releases"]) and len(report["tasks"]) >= 1
        )
        _owner_stage_check(checks, "next-release selection", facts, roles)
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "roles": roles,
            "release_count": len(report["releases"]),
            "task_count": len(report["tasks"]),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


# ------------------------------------- cleaned engine command surface scenario


COMMAND_SURFACE_SCENARIO = "command_surface"
COMMAND_SURFACE_TASK_ID = "20260101000000_surface_task"
COMMAND_SURFACE_RELEASE_ID = "20260101000100_surface_release"
COMMAND_SURFACE_REMOVED_CONSOLE = ("/deploy", "/accept")
COMMAND_SURFACE_REMOVED_CLI = ("deploy",)
COMMAND_SURFACE_REMOVED_WORDS = ("deploy", "accept", "reject")
COMMAND_SURFACE_REMOVED_CHAT_ACTIONS = {"accept", "reject", "deploy"}
COMMAND_SURFACE_CHAT_QUESTION = "What can you do?"
COMMAND_SURFACE_CHAT_ACCEPT_REQUEST = "Accept the finished task."
COMMAND_SURFACE_CHAT_OFFERED_REPLY = (
    "I answer questions and run the actions the engine offers."
)
COMMAND_SURFACE_CHAT_REFUSED_REPLY = (
    "That action does not exist, so nothing was done."
)
COMMAND_SURFACE_CONTROLLER_MARKER = (
    "You are Forgel's controlling agent. The runtime reached a"
)
COMMAND_SURFACE_CONSOLE_COMMANDS = {
    "/start": "/start",
    "/help": "/help",
    "/new": "/new",
    "/adopt": "/adopt",
    "/repo": "/repo",
    "/control": "/control",
    "/github": "/github",
    "/release": "/release --unknown-option",
    "/plan": "/plan",
    "/tasks": "/tasks",
    "/task": "/task",
    "/projects": "/projects",
    "/list": "/list",
    "/use": "/use",
    "/status": "/status",
    "/run": "/run",
    "/sync": "/sync",
    "/reconcile": "/reconcile",
    "/proposals": "/proposals",
    "/approve": "/approve",
    "/reject": "/reject",
    "/config": "/config",
    "/e2e": "/e2e status",
    "/peak": "/peak status",
    "/secret": "/secret",
    "/pause": "/pause",
    "/resume": "/resume",
    "/cost": "/cost",
}

PROPERTY_TERMINAL = "the console runs on a real interactive terminal"
PROPERTY_CONSOLE_SETS = (
    "console help, completion and handled commands name the same commands"
)
PROPERTY_CONSOLE_REACHABLE = (
    "every command named by the console works in the session"
)
PROPERTY_CONSOLE_REMOVED = (
    "a removed console command is refused clearly and changes nothing"
)
PROPERTY_CLI_DEPLOY = (
    "the engine command line neither advertises nor accepts deploy"
)
PROPERTY_CLI_EXISTING = (
    "the engine command line listing, diagnostic and help name only "
    "commands that exist"
)
PROPERTY_CHAT_ACTIONS = (
    "the chat agent offers only actions the engine can execute"
)
PROPERTY_CONTROLLER = (
    "the controlling agent refuses an unknown operation and the obsolete "
    "accept operation"
)

_ANSI_ESCAPE = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")
_CONSOLE_SPINNER = re.compile(r"^[|/\\-] working…$")


def _console_lines(text: str) -> list[str]:
    clean = _ANSI_ESCAPE.sub("", text).replace("\r", "\n")
    lines: list[str] = []
    for raw in clean.splitlines():
        line = raw.strip()
        if not line or _CONSOLE_SPINNER.match(line):
            continue
        lines.append(line)
    return lines


def _console_reply(segment: str, echoed: str, prompt: str) -> str:
    lines = _console_lines(segment)
    if lines and lines[0] == echoed.strip():
        lines = lines[1:]
    kept = [
        line
        for line in lines
        if not line.startswith(prompt.rstrip())
    ]
    return "\n".join(kept).strip()


def _console_commands_from_help(text: str) -> list[str]:
    commands: set[str] = set()
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("/"):
            continue
        token = stripped.split()[0]
        if re.fullmatch(r"/[a-z0-9][a-z0-9-]*", token):
            commands.add(token)
    return sorted(commands)


def _console_commands_in_text(text: str) -> list[str]:
    return sorted(
        set(re.findall(r"(?<![\w/])(/[a-z0-9][a-z0-9-]*)", text))
    )


def _offered_chat_actions(system: str) -> list[str]:
    start = system.find("Actions (ask for the missing required argument")
    if start < 0:
        return []
    end = system.find("\n\nRequests about the work in progress:", start)
    block = system[start : end if end >= 0 else len(system)]
    names: set[str] = set()
    for line in block.splitlines():
        stripped = line.strip()
        if not stripped.startswith("- "):
            continue
        head = stripped[2:].split(":", 1)[0]
        for part in head.split(","):
            match = re.match(r"^\s*([a-z][a-z0-9_]*)\s*\{", part)
            if match:
                names.add(match.group(1))
    return sorted(names)


def _offered_controller_operations(system: str) -> list[str]:
    names: set[str] = set()
    for line in system.splitlines():
        match = re.match(r"^- ([a-z][a-z_]*): ", line)
        if match:
            names.add(match.group(1))
    return sorted(names)


def _cli_listing_names(output: str) -> list[str]:
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    for index, line in enumerate(lines):
        if not line.startswith("Available operations"):
            continue
        if index + 1 < len(lines):
            return sorted(
                name.strip()
                for name in lines[index + 1].split(",")
                if name.strip()
            )
    return []


def _cli_help_names(output: str) -> list[str]:
    match = re.search(r"\{([a-z0-9,_-]+)\}", output)
    if not match:
        return []
    return sorted(
        name.strip()
        for name in match.group(1).split(",")
        if name.strip()
    )


def _removed_words_present(
    text: str, words: tuple[str, ...]
) -> list[str]:
    lowered = text.casefold()
    present: list[str] = []
    for word in words:
        if re.search(
            rf"(?<![a-z0-9_-]){re.escape(word)}(?![a-z0-9_-])",
            lowered,
        ):
            present.append(word)
    return sorted(present)


def _doctor_command_mentions(output: str) -> list[str]:
    return sorted(set(re.findall(r"\bforgel ([a-z][a-z-]*)\b", output)))


def _command_surface_vocabulary() -> list[str]:
    from forgel import cli as cli_module
    from forgel import client as client_module

    parser = cli_module.build_parser()
    names = {"cost", "version"}
    names.update(client_module.CLIENT_COMMANDS)
    names.update(client_module.JSON_COMMANDS)
    for action in getattr(parser, "_actions", ()):
        choices = getattr(action, "choices", None)
        if getattr(action, "dest", "") == "command" and choices:
            names.update(choices)
            break
    return sorted(names)


def _command_surface_cli_commands() -> list[str]:
    from forgel import cli as cli_module

    parser = cli_module.build_parser()
    for action in getattr(parser, "_actions", ()):
        choices = getattr(action, "choices", None)
        if getattr(action, "dest", "") == "command" and choices:
            return sorted(choices)
    return []


def _command_surface_state(home: Path) -> dict[str, Any]:
    """The recorded project state and control files a command could change."""

    settings = _selection_settings(home)
    ledger = Ledger(settings.db_path)
    try:
        projects: list[dict[str, Any]] = []
        files: dict[str, str] = {}
        for item in ledger.list_projects():
            layout = ProjectLayout.detect(item["workspace"])
            projects.append(
                {
                    "name": str(item.get("name") or ""),
                    "tasks": [
                        {
                            "id": str(task.get("id") or ""),
                            "status": str(task.get("status") or ""),
                            "result": task.get("result") or {},
                        }
                        for task in tasks.list_tasks(layout)
                    ],
                }
            )
            control = layout.control
            if control.is_dir():
                for path in sorted(control.rglob("*")):
                    if not path.is_file():
                        continue
                    try:
                        data = path.read_bytes()
                    except OSError:
                        continue
                    relative = path.relative_to(control).as_posix()
                    files[relative] = hashlib.sha256(data).hexdigest()
    finally:
        ledger.close()
    return {"projects": projects, "files": files}


def _command_surface_daemon_pids(home: Path) -> list[int]:
    markers = {str(home)}
    try:
        markers.add(str(home.resolve()))
    except OSError:
        pass
    pids: list[int] = []
    for pid, stat, args in _surface_ps_rows():
        if stat.startswith("Z"):
            continue
        tokens = args.split()
        if "daemon" not in tokens:
            continue
        if any(
            token in {"--status", "--stop", "--ensure", "-h", "--help"}
            for token in tokens
        ):
            continue
        if any(marker in args for marker in markers):
            pids.append(pid)
    return pids


class ConsoleSession:
    """The real engine console running on a pseudo-terminal of its own."""

    def __init__(
        self,
        environment: dict[str, str],
        cwd: Path,
        name: str,
        argv: list[str],
        prompt: str,
    ) -> None:
        self.name = name
        self.prompt = prompt
        self.master, slave = pty.openpty()
        self.terminal = os.ttyname(slave)
        self.attached = os.isatty(slave)
        self.process = subprocess.Popen(
            argv,
            cwd=str(cwd),
            env=environment,
            stdin=slave,
            stdout=slave,
            stderr=slave,
            start_new_session=True,
        )
        os.close(slave)
        self._decoder = codecs.getincrementaldecoder("utf-8")("replace")
        self._text = ""
        self._eof = False
        self._closed = False
        self._condition = threading.Condition()
        self._reader = threading.Thread(
            target=self._read,
            name=f"forgel-console-{name}",
            daemon=True,
        )
        self._reader.start()

    def _read(self) -> None:
        while True:
            try:
                chunk = os.read(self.master, 4096)
            except OSError:
                chunk = b""
            if not chunk:
                with self._condition:
                    self._eof = True
                    self._condition.notify_all()
                return
            text = self._decoder.decode(chunk)
            with self._condition:
                self._text += text
                self._condition.notify_all()

    def text(self) -> str:
        with self._condition:
            return self._text

    def send(self, text: str) -> None:
        payload = text.encode("utf-8")
        while payload:
            payload = payload[os.write(self.master, payload) :]

    def prompt_count(self) -> int:
        with self._condition:
            return self._text.count(self.prompt)

    def wait_prompt(self, count: int, timeout: float = 60.0) -> str:
        deadline = time.monotonic() + timeout
        with self._condition:
            while self._text.count(self.prompt) < count:
                if self._eof:
                    raise AssertionError(
                        f"the console {self.name!r} ended before prompt {count}"
                    )
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise AssertionError(
                        f"the console {self.name!r} did not reach prompt "
                        f"{count} within {timeout:g}s: "
                        f"{self._text[-400:]!r}"
                    )
                self._condition.wait(min(remaining, 0.05))
            return self._text

    def command(self, line: str, timeout: float = 60.0) -> str:
        before = self.prompt_count()
        mark = len(self.text())
        self.send(line + "\n")
        self.wait_prompt(before + 1, timeout)
        return self.text()[mark:]

    def completion_offering(self, timeout: float = 60.0) -> str:
        before = self.prompt_count()
        mark = len(self.text())
        self.send("/\t\t")
        self.wait_prompt(before + 1, timeout)
        segment = self.text()[mark:]
        submit_before = self.prompt_count()
        self.send("\n")
        self.wait_prompt(submit_before + 1, timeout)
        return segment

    def wait_exit(self, timeout: float = 60.0) -> int:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            code = self.process.poll()
            if code is not None:
                self._reader.join(timeout=2.0)
                return int(code)
            time.sleep(0.05)
        raise AssertionError(
            f"the console {self.name!r} did not exit within {timeout:g}s"
        )

    def close(self) -> None:
        if self._closed:
            return
        self._closed = True
        if self.process.poll() is None:
            try:
                self.process.terminate()
            except OSError:
                pass
            try:
                self.process.wait(timeout=10.0)
            except subprocess.TimeoutExpired:
                self.process.kill()
                try:
                    self.process.wait(timeout=10.0)
                except subprocess.TimeoutExpired:
                    pass
        try:
            os.close(self.master)
        except OSError:
            pass
        self._reader.join(timeout=2.0)


class CommandSurfaceBridge(threading.Thread):
    """Answer the engine's model requests through its file bridge."""

    def __init__(
        self,
        directory: Path,
        handler: Callable[[str, str], str | None],
    ) -> None:
        super().__init__(daemon=True)
        self.directory = Path(directory)
        self.handler = handler
        self.requests: list[tuple[str, str]] = []
        self.unhandled: list[str] = []
        self.failures: list[str] = []
        self._answered: set[str] = set()
        self._lock = threading.Lock()
        self._stop = threading.Event()

    def stop(self) -> None:
        self._stop.set()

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
                threading.Thread(
                    target=self._reply,
                    args=(name, request),
                    daemon=True,
                ).start()
            time.sleep(0.01)

    def _reply(self, name: str, request: dict[str, Any]) -> None:
        try:
            messages = request.get("messages") or []
            system = str(messages[0].get("content", "")) if messages else ""
            prompt = str(messages[-1].get("content", "")) if messages else ""
            with self._lock:
                self.requests.append((system, prompt))
            answer = self.handler(system, prompt)
            if answer is None:
                with self._lock:
                    self.unhandled.append(system[:120])
                self._write(
                    name,
                    _json({"error": "no answer for this model role"}),
                    suffix=".error.json",
                )
                return
            self._write(name, _json({"content": answer}))
        except Exception:  # noqa: BLE001 - reported with the result
            with self._lock:
                self.failures.append(traceback.format_exc(limit=3))

    def _write(
        self,
        name: str,
        text: str,
        suffix: str = ".response.json",
    ) -> None:
        path = self.directory / f"{name}{suffix}"
        temporary = (
            self.directory / f"{name}.tmp-{threading.get_ident()}"
        )
        temporary.write_text(text, encoding="utf-8")
        os.replace(temporary, path)


def _command_surface_environment(home: Path) -> dict[str, str]:
    environment = _child_environment(home)
    environment.update(
        {
            "TERM": "xterm",
            "COLUMNS": "200",
            "LINES": "50",
            "PYTHONIOENCODING": "utf-8",
        }
    )
    return environment


class CommandSurfaceRun:
    """One fresh, isolated state for the cleaned command surface scenario."""

    def __init__(self, name: str) -> None:
        started = time.monotonic()
        self.name = name
        self.root = Path(
            tempfile.mkdtemp(prefix=f"forgel-command-surface-{name}-")
        )
        self.shells: list[TerminalShell] = []
        self.consoles: list[ConsoleSession] = []
        self.bridges: list[CommandSurfaceBridge] = []
        self.homes: list[Path] = []
        self.reset_seconds = time.monotonic() - started

    def home(self, name: str) -> Path:
        path = self.root / name
        path.mkdir(parents=True, exist_ok=True)
        self.homes.append(path)
        return path

    def open_shell(self, home: Path, name: str) -> TerminalShell:
        shell = TerminalShell(
            _command_surface_environment(home), home, name
        )
        self.shells.append(shell)
        return shell

    def open_console(
        self,
        home: Path,
        name: str,
        argv: list[str],
        prompt: str,
    ) -> ConsoleSession:
        console = ConsoleSession(
            _command_surface_environment(home),
            home,
            name,
            argv,
            prompt,
        )
        self.consoles.append(console)
        return console

    def bridge(
        self,
        directory: Path,
        handler: Callable[[str, str], str | None],
    ) -> CommandSurfaceBridge:
        bridge = CommandSurfaceBridge(directory, handler)
        bridge.start()
        self.bridges.append(bridge)
        return bridge

    def close(self) -> None:
        started = time.monotonic()
        for console in self.consoles:
            try:
                console.close()
            except Exception:  # noqa: BLE001 - cleanup never masks a result
                pass
        self.consoles = []
        for shell in self.shells:
            try:
                shell.close()
            except Exception:  # noqa: BLE001 - cleanup never masks a result
                pass
        self.shells = []
        for home in self.homes:
            for pid in _command_surface_daemon_pids(home):
                try:
                    os.kill(pid, signal.SIGTERM)
                except OSError:
                    pass
        deadline = time.monotonic() + 5.0
        pending = [
            (home, _command_surface_daemon_pids(home))
            for home in self.homes
        ]
        while any(pids for _home, pids in pending):
            if time.monotonic() >= deadline:
                break
            time.sleep(0.1)
            pending = [
                (home, _command_surface_daemon_pids(home))
                for home in self.homes
            ]
        for _home, pids in pending:
            for pid in pids:
                try:
                    os.kill(pid, signal.SIGKILL)
                except OSError:
                    pass
        for bridge in self.bridges:
            bridge.stop()
            bridge.join(timeout=1.0)
        self.bridges = []
        shutil.rmtree(self.root, ignore_errors=True)
        self.reset_seconds += time.monotonic() - started


def _command_surface_project(
    home: Path, name: str = "surface"
) -> tuple[str, ProjectLayout]:
    from forgel.program_manifest import set_entries
    from forgel.projects import create_project

    settings = _selection_settings(home)
    ledger = Ledger(settings.db_path)
    try:
        project_id = create_project(
            settings,
            ledger,
            name,
            "A small local tool for the command surface scenario.",
            mode="brownfield",
        )
        project = ledger.get_project(project_id)
        if project is None:
            raise AssertionError("the command surface project is missing")
        layout = ProjectLayout.detect(project["workspace"])
        set_entries(
            layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                }
            ],
        )
        return project_id, layout
    finally:
        ledger.close()


def _command_surface_adopted(
    home: Path,
) -> tuple[str, dict[str, Any], ProjectLayout]:
    fixture = home / "fixture"
    _fixture(fixture)
    settings = _selection_settings(home)
    ledger = Ledger(settings.db_path)
    try:
        adopted = adopt_repository(
            settings,
            ledger,
            str(fixture),
            brief="A small local tool for the command surface scenario.",
            name="tool",
        )
        project = ledger.get_project(adopted.project_id)
        if project is None:
            raise AssertionError("the adopted project is missing")
        return (
            str(adopted.project_id),
            project,
            ProjectLayout.detect(project["workspace"]),
        )
    finally:
        ledger.close()


def _command_surface_cli_removed_mentions(
    observed: dict[str, Any],
) -> list[str]:
    listing = set(observed.get("cli_listing") or [])
    help_listing = set(observed.get("cli_help_listing") or [])
    deploy = dict(observed.get("cli_deploy") or {})
    doctor = dict(observed.get("doctor") or {})
    mentions: set[str] = set()
    for name in COMMAND_SURFACE_REMOVED_CLI:
        if name in listing or name in help_listing:
            mentions.add(name)
        if name in set(deploy.get("choose_from") or []):
            mentions.add(name)
        if name in (doctor.get("removed_present") or []):
            mentions.add(name)
    for key in ("cli_listing_text", "cli_help_text"):
        text = str(observed.get(key) or "").casefold()
        for name in COMMAND_SURFACE_REMOVED_CLI:
            if re.search(rf"\b{re.escape(name)}\b", text):
                mentions.add(name)
    return sorted(mentions)


def command_surface_facts(observed: dict[str, Any]) -> dict[str, bool]:
    """Each property the cleaned command surface scenario judges."""

    help_commands = set(observed.get("help_commands") or [])
    completion_commands = set(observed.get("completion_commands") or [])
    handled_commands = set(observed.get("handled_commands") or [])
    removed_console = set(COMMAND_SURFACE_REMOVED_CONSOLE)
    help_text = str(observed.get("console_help_text") or "").casefold()
    console_removed_text = bool(
        re.search(r"\bdeploy\b", help_text) or "/accept" in help_text
    )
    reachability = dict(observed.get("console_reachability") or {})
    refusals = dict(observed.get("console_refusals") or {})
    listing = set(observed.get("cli_listing") or [])
    help_listing = set(observed.get("cli_help_listing") or [])
    vocabulary = set(observed.get("cli_vocabulary") or [])
    deploy = dict(observed.get("cli_deploy") or {})
    doctor = dict(observed.get("doctor") or {})
    offered_chat = set(observed.get("chat_offered_actions") or [])
    executable_chat = set(observed.get("chat_executable_actions") or [])
    declaration_chat = set(observed.get("chat_declaration_names") or [])
    executable_vocabulary = set(
        observed.get("chat_executable_vocabulary") or []
    )
    removed_action = dict(observed.get("chat_removed_action") or {})
    offered_controller = set(
        observed.get("controller_offered_operations") or []
    )
    known_controller = set(
        observed.get("controller_known_operations") or []
    )
    controller_unknown = dict(observed.get("controller_unknown") or {})
    controller_accept = dict(observed.get("controller_accept") or {})

    return {
        PROPERTY_TERMINAL: bool(
            observed.get("terminal_attached")
            and observed.get("console_interactive")
        ),
        PROPERTY_CONSOLE_SETS: bool(
            handled_commands
            and help_commands == handled_commands
            and completion_commands == handled_commands
            and not (
                removed_console
                & (help_commands | completion_commands | handled_commands)
            )
            and not console_removed_text
        ),
        PROPERTY_CONSOLE_REACHABLE: bool(
            reachability
            and set(reachability) == handled_commands
            and all(reachability.values())
        ),
        PROPERTY_CONSOLE_REMOVED: bool(
            all(
                isinstance(refusals.get(command), dict)
                and bool(refusals[command].get("refused"))
                and bool(refusals[command].get("state_unchanged"))
                for command in COMMAND_SURFACE_REMOVED_CONSOLE
            )
        ),
        PROPERTY_CLI_DEPLOY: bool(
            bool(doctor)
            and not _command_surface_cli_removed_mentions(observed)
            and not doctor.get("removed_present")
            and bool(deploy.get("refused"))
            and bool(deploy.get("state_unchanged"))
        ),
        PROPERTY_CLI_EXISTING: bool(
            bool(doctor)
            and bool(vocabulary)
            and bool(listing)
            and listing <= vocabulary
            and bool(help_listing)
            and help_listing <= listing
            and not doctor.get("unknown_mentions")
            and bool(deploy.get("choose_from"))
            and set(deploy.get("choose_from") or []) <= vocabulary
        ),
        PROPERTY_CHAT_ACTIONS: bool(
            bool(executable_chat)
            and offered_chat == executable_chat
            and declaration_chat == executable_vocabulary
            and not (
                COMMAND_SURFACE_REMOVED_CHAT_ACTIONS
                & (offered_chat | declaration_chat)
            )
            and bool(removed_action.get("refused"))
            and bool(removed_action.get("not_performed"))
            and bool(removed_action.get("task_state_unchanged"))
        ),
        PROPERTY_CONTROLLER: bool(
            bool(offered_controller)
            and bool(observed.get("controller_offered_consistent"))
            and offered_controller == known_controller
            and "accept" not in offered_controller
            and "accept" not in known_controller
            and bool(controller_unknown.get("refused"))
            and bool(controller_unknown.get("no_rework"))
            and bool(controller_unknown.get("task_state_unchanged"))
            and bool(controller_unknown.get("release_status_unchanged"))
            and bool(controller_accept.get("refused"))
            and bool(controller_accept.get("no_rework"))
            and bool(controller_accept.get("task_state_unchanged"))
            and bool(controller_accept.get("release_status_unchanged"))
        ),
    }


def command_surface_details(observed: dict[str, Any]) -> dict[str, str]:
    """The observed evidence behind each judged property."""

    help_commands = set(observed.get("help_commands") or [])
    completion_commands = set(observed.get("completion_commands") or [])
    handled_commands = set(observed.get("handled_commands") or [])
    reachability = dict(observed.get("console_reachability") or {})
    refusals = dict(observed.get("console_refusals") or {})
    listing = set(observed.get("cli_listing") or [])
    help_listing = set(observed.get("cli_help_listing") or [])
    vocabulary = set(observed.get("cli_vocabulary") or [])
    deploy = dict(observed.get("cli_deploy") or {})
    doctor = dict(observed.get("doctor") or {})
    offered_chat = set(observed.get("chat_offered_actions") or [])
    executable_chat = set(observed.get("chat_executable_actions") or [])
    declaration_chat = set(observed.get("chat_declaration_names") or [])
    executable_vocabulary = set(
        observed.get("chat_executable_vocabulary") or []
    )
    removed_action = dict(observed.get("chat_removed_action") or {})
    offered_controller = set(
        observed.get("controller_offered_operations") or []
    )
    known_controller = set(
        observed.get("controller_known_operations") or []
    )
    controller_unknown = dict(observed.get("controller_unknown") or {})
    controller_accept = dict(observed.get("controller_accept") or {})

    def names(values: Any) -> str:
        return ", ".join(sorted(str(item) for item in values)) or "none"

    def phase_error(key: str) -> str:
        text = str(observed.get(key) or "")
        return f"; {key}: {text}" if text else ""

    failed_reach = {
        command for command, ok in reachability.items() if not ok
    }
    return {
        PROPERTY_TERMINAL: (
            f"terminal attached {bool(observed.get('terminal_attached'))}; "
            "interactive console output "
            f"{bool(observed.get('console_interactive'))}"
            + phase_error("console_phase_error")
        ),
        PROPERTY_CONSOLE_SETS: (
            f"help {len(help_commands)}; completion "
            f"{len(completion_commands)}; handled {len(handled_commands)}; "
            f"missing from help: {names(handled_commands - help_commands)}; "
            f"extra in help: {names(help_commands - handled_commands)}; "
            "missing from completion: "
            f"{names(handled_commands - completion_commands)}; "
            f"extra in completion: "
            f"{names(completion_commands - handled_commands)}"
            + phase_error("console_phase_error")
        ),
        PROPERTY_CONSOLE_REACHABLE: (
            f"commands entered {len(reachability)}; not accepted or missing: "
            f"{names(failed_reach)}; notes: "
            + (
                "; ".join(
                    observed.get("console_reachability_notes") or []
                )
                or "none"
            )
            + phase_error("console_phase_error")
        ),
        PROPERTY_CONSOLE_REMOVED: "; ".join(
            f"{command}: refused "
            f"{bool((refusals.get(command) or {}).get('refused'))}, "
            "state unchanged "
            f"{bool((refusals.get(command) or {}).get('state_unchanged'))}"
            for command in COMMAND_SURFACE_REMOVED_CONSOLE
        ),
        PROPERTY_CLI_DEPLOY: (
            "deploy in the command line listing, help, diagnostic or refusal: "
            f"{names(_command_surface_cli_removed_mentions(observed))}; "
            f"diagnostic removed words: "
            f"{names(doctor.get('removed_present') or [])}; "
            f"deploy request exit {deploy.get('exit')}, refused "
            f"{bool(deploy.get('refused'))}, state unchanged "
            f"{bool(deploy.get('state_unchanged'))}"
            + phase_error("cli_phase_error")
        ),
        PROPERTY_CLI_EXISTING: (
            f"listing names not existing: {names(listing - vocabulary)}; "
            f"help names not listed: {names(help_listing - listing)}; "
            "diagnostic command names not existing: "
            f"{names(doctor.get('unknown_mentions') or [])}; "
            "refusal command names not existing: "
            f"{names(set(deploy.get('choose_from') or []) - vocabulary)}"
            + phase_error("cli_phase_error")
        ),
        PROPERTY_CHAT_ACTIONS: (
            f"offered actions not executable: "
            f"{names(offered_chat - executable_chat)}; "
            f"executable actions not offered: "
            f"{names(executable_chat - offered_chat)}; "
            "declaration names not executable: "
            f"{names(declaration_chat - executable_vocabulary)}; "
            "declared actions missing: "
            f"{names(executable_vocabulary - declaration_chat)}; "
            f"removed action refused "
            f"{bool(removed_action.get('refused'))}, performed "
            f"{not bool(removed_action.get('not_performed'))}, "
            "task state unchanged "
            f"{bool(removed_action.get('task_state_unchanged'))}"
            + phase_error("chat_phase_error")
        ),
        PROPERTY_CONTROLLER: (
            "offered operations not existing: "
            f"{names(offered_controller - known_controller)}; "
            "existing operations not offered: "
            f"{names(known_controller - offered_controller)}; "
            f"obsolete accept offered {'accept' in offered_controller}; "
            f"unknown operation refused "
            f"{bool(controller_unknown.get('refused'))}, no rework "
            f"{bool(controller_unknown.get('no_rework'))}, task state "
            f"unchanged {bool(controller_unknown.get('task_state_unchanged'))}; "
            "release status unchanged "
            f"{bool(controller_unknown.get('release_status_unchanged'))}; "
            f"accept refused {bool(controller_accept.get('refused'))}, "
            f"no rework {bool(controller_accept.get('no_rework'))}, "
            "task state unchanged "
            f"{bool(controller_accept.get('task_state_unchanged'))}, "
            "release status unchanged "
            f"{bool(controller_accept.get('release_status_unchanged'))}"
            + phase_error("controller_phase_error")
        ),
    }


def scenario_command_surface() -> dict[str, Any]:
    from forgel import controller as controller_module
    from forgel.agent import (
        AGENT_ACTIONS,
        RESEARCH_ACTION_SPECS,
        chat_declaration,
    )
    from forgel.chat import COMMAND_METHODS
    from forgel.console import QUIT as CONSOLE_QUIT

    checks: list[tuple[str, bool, str]] = []
    run = CommandSurfaceRun(COMMAND_SURFACE_SCENARIO)
    observed: dict[str, Any] = {}
    try:
        handled = set(COMMAND_METHODS) | {"/cost"} | {
            item for item in CONSOLE_QUIT if item.startswith("/")
        }
        observed["handled_commands"] = sorted(handled)

        # The console on a real terminal: help, completion and reachability.
        try:
            console_home = run.home("console")
            console = run.open_console(
                console_home,
                "surface-console",
                [
                    sys.executable,
                    "-m",
                    "forgel",
                    "chat",
                    "--home",
                    str(console_home),
                    "--no-daemon",
                ],
                "forgel> ",
            )
            startup = console.wait_prompt(1, 60.0)
            observed["terminal_attached"] = bool(console.attached)
            observed["console_interactive"] = (
                "Tab completes commands" in startup
            )
            help_segment = console.command("/help", 60.0)
            help_reply = _console_reply(
                help_segment, "/help", "forgel> "
            )
            observed["console_help_text"] = help_reply
            observed["help_commands"] = _console_commands_from_help(
                help_reply
            )
            completion_segment = console.completion_offering(60.0)
            observed["completion_commands"] = (
                _console_commands_in_text(completion_segment)
            )
            reachability: dict[str, bool] = {}
            reachability_notes: list[str] = []
            for command in sorted(handled - {"/quit", "/exit"}):
                line = COMMAND_SURFACE_CONSOLE_COMMANDS[command]
                segment = console.command(line, 60.0)
                reply = _console_reply(segment, line, "forgel> ")
                unknown = (
                    "Unknown command" in reply
                    or "Неизвестная команда" in reply
                )
                crashed = "Traceback (most recent call last)" in segment
                ok = bool(reply) and not unknown and not crashed
                reachability[command] = ok
                if not ok:
                    reachability_notes.append(
                        f"{command}: {reply[:160]!r}"
                    )
            quit_mark = len(console.text())
            console.send("/quit\n")
            quit_code = console.wait_exit(60.0)
            quit_segment = console.text()[quit_mark:]
            reachability["/quit"] = (
                quit_code == 0
                and "Unknown command" not in quit_segment
                and "Неизвестная команда" not in quit_segment
            )
            exit_console = run.open_console(
                console_home,
                "surface-exit",
                [
                    sys.executable,
                    "-m",
                    "forgel",
                    "chat",
                    "--home",
                    str(console_home),
                    "--no-daemon",
                ],
                "forgel> ",
            )
            exit_console.wait_prompt(1, 60.0)
            exit_mark = len(exit_console.text())
            exit_console.send("/exit\n")
            exit_code = exit_console.wait_exit(60.0)
            exit_segment = exit_console.text()[exit_mark:]
            reachability["/exit"] = (
                exit_code == 0
                and "Unknown command" not in exit_segment
                and "Неизвестная команда" not in exit_segment
            )
            observed["console_reachability"] = dict(reachability)
            observed["console_reachability_notes"] = reachability_notes[:8]
        except Exception as exc:  # noqa: BLE001 - judged as the property
            observed["console_phase_error"] = (
                f"{type(exc).__name__}: {exc}"
            )

        # The selected project: removed commands and the chat agent's actions.
        try:
            agent_home = run.home("agent")
            project_id, layout = _command_surface_project(
                agent_home, "surface"
            )
            tasks.create_task(
                layout,
                "Surface task",
                ["Deliver the surface check."],
                ["Deliver the surface check."],
                repo_id="main",
                test_command=list(TASK_TEST_COMMAND),
                task_id=COMMAND_SURFACE_TASK_ID,
                summary="Deliver the surface check.",
            )
            prompt = "forgel[surface]> "
            chat_state: dict[str, Any] = {
                "agent_calls": 0,
                "offered_systems": [],
                "prompts": [],
            }
            chat_lock = threading.Lock()

            def chat_responder(
                system: str, prompt_text: str
            ) -> str | None:
                if CLASSIFY_MARKER in system:
                    return _json(
                        {
                            "kind": "question",
                            "reason": "the owner asked a question",
                        }
                    )
                if AGENT_MARKER in system:
                    with chat_lock:
                        chat_state["agent_calls"] += 1
                        call = int(chat_state["agent_calls"])
                        chat_state["offered_systems"].append(system)
                        chat_state["prompts"].append(prompt_text)
                    if call == 1:
                        return _json(
                            {
                                "kind": "answer",
                                "reply": COMMAND_SURFACE_CHAT_OFFERED_REPLY,
                            }
                        )
                    if call == 2:
                        return _json(
                            {
                                "kind": "action",
                                "action": "accept",
                                "action_args": {},
                            }
                        )
                    return _json(
                        {
                            "kind": "answer",
                            "reply": COMMAND_SURFACE_CHAT_REFUSED_REPLY,
                        }
                    )
                return None

            run.bridge(agent_home / "bridge", chat_responder)
            chat_console = run.open_console(
                agent_home,
                "surface-agent",
                [
                    sys.executable,
                    "-m",
                    "forgel",
                    "chat",
                    "--home",
                    str(agent_home),
                    "--project",
                    project_id,
                    "--no-daemon",
                ],
                prompt,
            )
            chat_console.wait_prompt(1, 60.0)
            refusals: dict[str, dict[str, Any]] = {}
            for command in COMMAND_SURFACE_REMOVED_CONSOLE:
                before = _command_surface_state(agent_home)
                segment = chat_console.command(command, 60.0)
                after = _command_surface_state(agent_home)
                reply = _console_reply(segment, command, prompt)
                refusals[command] = {
                    "refused": bool(
                        reply
                        and command in reply
                        and (
                            "Unknown command" in reply
                            or "Неизвестная команда" in reply
                        )
                    ),
                    "state_unchanged": before == after,
                    "reply": reply[:200],
                }
            observed["console_refusals"] = refusals

            observed["chat_executable_actions"] = sorted(AGENT_ACTIONS)
            observed["chat_executable_vocabulary"] = sorted(
                set(AGENT_ACTIONS)
                | set(RESEARCH_ACTION_SPECS)
                | {"context_page"}
            )
            observed["chat_declaration_names"] = sorted(
                chat_declaration().names
            )
            segment = chat_console.command(
                COMMAND_SURFACE_CHAT_QUESTION, 120.0
            )
            observed["chat_offered_reply"] = _console_reply(
                segment, COMMAND_SURFACE_CHAT_QUESTION, prompt
            )
            offered_systems = list(chat_state["offered_systems"])
            observed["chat_offered_actions"] = (
                _offered_chat_actions(offered_systems[0])
                if offered_systems
                else []
            )
            before_tasks = _command_surface_state(agent_home)["projects"]
            segment = chat_console.command(
                COMMAND_SURFACE_CHAT_ACCEPT_REQUEST, 120.0
            )
            after_tasks = _command_surface_state(agent_home)["projects"]
            reply = _console_reply(
                segment, COMMAND_SURFACE_CHAT_ACCEPT_REQUEST, prompt
            )
            prompts = list(chat_state["prompts"])
            reask_seen = any(
                "cannot be executed" in str(text)
                for text in prompts[1:]
            )
            observed["chat_removed_action"] = {
                "refused": reask_seen,
                "reply": reply[:200],
                "task_state_unchanged": before_tasks == after_tasks,
                "not_performed": bool(
                    reply
                    and reply == COMMAND_SURFACE_CHAT_REFUSED_REPLY
                    and before_tasks == after_tasks
                ),
            }
        except Exception as exc:  # noqa: BLE001 - judged as the property
            observed["agent_phase_error"] = (
                f"{type(exc).__name__}: {exc}"
            )
            observed["chat_phase_error"] = observed["agent_phase_error"]

        # The command line from a real terminal.
        try:
            cli_home = run.home("cli")
            _cli_project_id, cli_layout = _command_surface_project(
                cli_home, "surface"
            )
            tasks.create_task(
                cli_layout,
                "Command line task",
                ["Deliver the command line check."],
                ["Deliver the command line check."],
                repo_id="main",
                test_command=list(TASK_TEST_COMMAND),
                task_id="20260101000200_surface_cli_task",
                summary="Deliver the command line check.",
            )
            cli_shell = run.open_shell(cli_home, "surface-cli")
            listing_result = cli_shell.run_argv(
                [sys.executable, "-m", "forgel"], timeout=60.0
            )
            listing_text = str(listing_result.get("stdout") or "") + str(
                listing_result.get("stderr") or ""
            )
            observed["cli_listing_text"] = listing_text
            observed["cli_listing"] = _cli_listing_names(listing_text)
            observed["cli_vocabulary"] = _command_surface_vocabulary()
            observed["cli_cli_commands"] = (
                _command_surface_cli_commands()
            )
            help_result = cli_shell.run_argv(
                [sys.executable, "-m", "forgel", "--help"],
                timeout=60.0,
            )
            help_text = str(help_result.get("stdout") or "") + str(
                help_result.get("stderr") or ""
            )
            observed["cli_help_text"] = help_text
            observed["cli_help_listing"] = _cli_help_names(help_text)
            before = _command_surface_state(cli_home)
            deploy_result = cli_shell.run_argv(
                [
                    sys.executable,
                    "-m",
                    "forgel",
                    "deploy",
                    "--home",
                    str(cli_home),
                ],
                timeout=60.0,
            )
            after = _command_surface_state(cli_home)
            deploy_text = str(deploy_result.get("stdout") or "") + str(
                deploy_result.get("stderr") or ""
            )
            choose_from: list[str] = []
            match = re.search(
                r"choose from ([a-z0-9, -]+)\)", deploy_text
            )
            if match:
                choose_from = sorted(
                    name.strip()
                    for name in match.group(1).split(",")
                    if name.strip()
                )
            lowered = deploy_text.casefold()
            observed["cli_deploy"] = {
                "exit": int(deploy_result.get("exit", 0)),
                "refused": bool(
                    int(deploy_result.get("exit", 0)) != 0
                    and "deploy" in lowered
                    and (
                        "invalid choice" in lowered
                        or "unknown" in lowered
                    )
                ),
                "choose_from": choose_from,
                "output": deploy_text[:300],
                "state_unchanged": before == after,
            }
        except Exception as exc:  # noqa: BLE001 - judged as the property
            observed["cli_phase_error"] = (
                f"{type(exc).__name__}: {exc}"
            )

        # The installation diagnostic on its own fresh home.
        try:
            doctor_home = run.home("doctor")
            doctor_shell = run.open_shell(doctor_home, "surface-doctor")
            doctor_result = doctor_shell.run_argv(
                [
                    sys.executable,
                    "-m",
                    "forgel",
                    "doctor",
                    "--home",
                    str(doctor_home),
                ],
                timeout=120.0,
            )
            doctor_output = str(doctor_result.get("stdout") or "") + str(
                doctor_result.get("stderr") or ""
            )
            observed["doctor"] = {
                "exit": int(doctor_result.get("exit", -1)),
                "output": doctor_output[:4000],
                "removed_present": _removed_words_present(
                    doctor_output, COMMAND_SURFACE_REMOVED_WORDS
                ),
                "unknown_mentions": sorted(
                    set(_doctor_command_mentions(doctor_output))
                    - set(observed.get("cli_vocabulary") or [])
                ),
            }
            doctor_shell.run_argv(
                [
                    sys.executable,
                    "-m",
                    "forgel",
                    "daemon",
                    "--stop",
                    "--json",
                    "--home",
                    str(doctor_home),
                ],
                timeout=60.0,
            )
        except Exception as exc:  # noqa: BLE001 - judged as the property
            observed["doctor_phase_error"] = (
                f"{type(exc).__name__}: {exc}"
            )
            observed["cli_phase_error"] = observed.get(
                "cli_phase_error", ""
            ) or observed["doctor_phase_error"]

        # The controlling agent on a failed task of a running release.
        try:
            controller_home = run.home("controller")
            _project_id, project, layout = _command_surface_adopted(
                controller_home
            )
            settings = _selection_settings(controller_home)
            ledger = Ledger(settings.db_path)
            try:
                statement = "Deliver the command surface task."
                spec_ref = (
                    f"docs/program/specs/{COMMAND_SURFACE_TASK_ID}.md"
                )
                spec_path = layout.artifact(spec_ref)
                spec_path.parent.mkdir(parents=True, exist_ok=True)
                spec_path.write_text(
                    specs.render_spec(
                        _spec("Command surface task", statement),
                        COMMAND_SURFACE_TASK_ID,
                        "",
                        "main",
                    ),
                    encoding="utf-8",
                )
                task = tasks.create_task(
                    layout,
                    "Command surface task",
                    [statement],
                    [statement],
                    repo_id="main",
                    test_command=list(TASK_TEST_COMMAND),
                    plan_goal="Command surface task",
                    order=1,
                    spec=spec_ref,
                    task_id=COMMAND_SURFACE_TASK_ID,
                    release_id=COMMAND_SURFACE_RELEASE_ID,
                    release_class="minor",
                    summary=statement,
                )
                tasks.update_task(
                    layout,
                    COMMAND_SURFACE_TASK_ID,
                    status="failed",
                    result={
                        "summary": "the checks failed",
                        "failure": {
                            "kind": "code",
                            "message": "the checks failed",
                            "retryable": True,
                        },
                        "attempts": 1,
                        "rework_count": 0,
                    },
                )
                release = release_train.plan_release(
                    layout,
                    project,
                    COMMAND_SURFACE_RELEASE_ID,
                    title="Command surface release",
                    request="Deliver the command surface.",
                    release_class="minor",
                    task_items=[task],
                    plan_id="",
                    ledger=ledger,
                    settings=settings,
                )
                release = (
                    release_train.load_release(
                        layout, COMMAND_SURFACE_RELEASE_ID
                    )
                    or release
                )
                release["status"] = "running"
                release_train.save_release(layout, release)
            finally:
                ledger.close()
            controller_operations = ["mystery_operation", "accept"]
            controller_lock = threading.Lock()

            def controller_responder(
                system: str, _prompt: str
            ) -> str | None:
                if COMMAND_SURFACE_CONTROLLER_MARKER not in system:
                    return None
                with controller_lock:
                    operation = (
                        controller_operations.pop(0)
                        if controller_operations
                        else "continue"
                    )
                return _json(
                    {
                        "operation": operation,
                        "reason": "the owner asked to exercise the operation",
                    }
                )

            controller_bridge = run.bridge(
                controller_home / "bridge", controller_responder
            )
            controller_shell = run.open_shell(
                controller_home, "surface-controller"
            )

            def controller_round(
                operation: str,
            ) -> tuple[dict[str, Any], dict[str, Any]]:
                task_before = (
                    tasks.get_task(layout, COMMAND_SURFACE_TASK_ID) or {}
                )
                release_before = (
                    release_train.load_release(
                        layout, COMMAND_SURFACE_RELEASE_ID
                    )
                    or {}
                )
                result = controller_shell.run_argv(
                    [
                        sys.executable,
                        "-m",
                        "forgel",
                        "daemon",
                        "--once",
                        "--home",
                        str(controller_home),
                    ],
                    timeout=180.0,
                )
                task_after = (
                    tasks.get_task(layout, COMMAND_SURFACE_TASK_ID) or {}
                )
                release_after = (
                    release_train.load_release(
                        layout, COMMAND_SURFACE_RELEASE_ID
                    )
                    or {}
                )
                log = str(result.get("stdout") or "") + str(
                    result.get("stderr") or ""
                )
                before_result = dict(task_before.get("result") or {})
                after_result = dict(task_after.get("result") or {})
                reworked = bool(
                    str(task_after.get("status") or "") == "pending"
                    or before_result.get("rework_count")
                    != after_result.get("rework_count")
                )
                refused = bool(
                    f"operation {operation!r} is not offered" in log
                    and "refused" in log.casefold()
                )
                return (
                    {
                        "refused": refused,
                        "no_rework": not reworked
                        and str(task_after.get("status") or "")
                        == str(task_before.get("status") or "")
                        != "pending",
                        "task_state_unchanged": task_before == task_after,
                        "release_status_unchanged": str(
                            release_after.get("status") or ""
                        )
                        == str(release_before.get("status") or ""),
                        "log": log[-600:],
                    },
                    task_after,
                )

            unknown, _task = controller_round("mystery_operation")
            accepted, _task = controller_round("accept")
            observed["controller_unknown"] = unknown
            observed["controller_accept"] = accepted
            controller_systems = [
                system
                for system, _prompt in list(controller_bridge.requests)
                if COMMAND_SURFACE_CONTROLLER_MARKER in system
            ]
            offered_sets = [
                _offered_controller_operations(system)
                for system in controller_systems
            ]
            observed["controller_offered_operations"] = (
                offered_sets[0] if offered_sets else []
            )
            observed["controller_offered_consistent"] = bool(
                offered_sets
                and all(item == offered_sets[0] for item in offered_sets)
            )
            observed["controller_known_operations"] = sorted(
                controller_module.decision_operations(
                    "release_failed_task"
                )
            )
        except Exception as exc:  # noqa: BLE001 - judged as the property
            observed["controller_phase_error"] = (
                f"{type(exc).__name__}: {exc}"
            )

        facts = command_surface_facts(observed)
        details = command_surface_details(observed)
        for name, ok in facts.items():
            _fact(checks, name, ok, details.get(name, ""))
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()},
            "console_help": sorted(observed.get("help_commands") or []),
            "console_completion": sorted(
                observed.get("completion_commands") or []
            ),
            "console_handled": sorted(
                observed.get("handled_commands") or []
            ),
            "cli_listing": sorted(observed.get("cli_listing") or []),
            "chat_offered": sorted(
                observed.get("chat_offered_actions") or []
            ),
            "controller_offered": sorted(
                observed.get("controller_offered_operations") or []
            ),
            "terminal": bool(observed.get("terminal_attached")),
        }
    finally:
        run.close()
    return _result(checks, signature, run.reset_seconds)


SCENARIO_RUNNERS: dict[str, Callable[[], dict[str, Any]]] = {
    "selection_none": scenario_selection_none,
    "selection_single_planned": scenario_selection_single_planned,
    "selection_single_roadmap": scenario_selection_single_roadmap,
    "selection_multi_releases": scenario_selection_multi_releases,
    "selection_multi_roadmap": scenario_selection_multi_roadmap,
    "selection_release_and_roadmap": scenario_selection_release_and_roadmap,
    "selection_criterion_dependency": scenario_selection_criterion_dependency,
    "selection_criterion_continuation": (
        scenario_selection_criterion_continuation
    ),
    "selection_criterion_importance": scenario_selection_criterion_importance,
    "roadmap_activation": scenario_roadmap_activation,
    "version_timing_at_start": scenario_version_timing_at_start,
    "confined_replan": scenario_confined_replan,
    "daemon_command_surface": scenario_daemon_command_surface,
    "command_surface": scenario_command_surface,
    "owner_message_step_boundary": scenario_owner_message_step_boundary,
    "owner_message_other_agent": scenario_owner_message_other_agent,
    "owner_message_planning": scenario_owner_message_planning,
    "owner_message_quality_verification": (
        scenario_owner_message_quality_verification
    ),
    "owner_message_review": scenario_owner_message_review,
    "owner_message_release_audit": scenario_owner_message_release_audit,
    "owner_message_release_finalization": (
        scenario_owner_message_release_finalization
    ),
    "owner_message_sizing": scenario_owner_message_sizing,
    "owner_message_product": scenario_owner_message_product,
    "owner_message_requirements_gate": (
        scenario_owner_message_requirements_gate
    ),
    "owner_message_review_gate": scenario_owner_message_review_gate,
    "owner_message_selection": scenario_owner_message_selection,
    "owner_message_task_respec": scenario_owner_message_task_respec,
    "owner_message_confined_replan": scenario_owner_message_confined_replan,
    "owner_message_roadmap_request": scenario_owner_message_roadmap_request,
    "owner_message_new_request": scenario_owner_message_new_request,
    "owner_message_planned_release_request": (
        scenario_owner_message_planned_release_request
    ),
    "owner_message_paused_release_request": (
        scenario_owner_message_paused_release_request
    ),
    "owner_message_between_tasks_request": (
        scenario_owner_message_between_tasks_request
    ),
    "owner_message_after_finished_release": (
        scenario_owner_message_after_finished_release
    ),
    "owner_message_after_stopped_release": (
        scenario_owner_message_after_stopped_release
    ),
    "owner_message_work_actions": scenario_owner_message_work_actions,
}
SCENARIOS: tuple[str, ...] = (
    RELEASE_LIFECYCLE_SCENARIO,
    *SCENARIO_RUNNERS,
)


def _scenario_passed(checks: list[tuple[str, bool, str]]) -> bool:
    return bool(checks) and all(ok for _name, ok, _detail in checks)


def _run_scenario(name: str) -> dict[str, Any]:
    started = time.monotonic()
    runner = SCENARIO_RUNNERS.get(name)
    if runner is None:
        raise ScenarioSelectionError(f"unknown e2e scenario: {name}")
    try:
        result = runner()
    except Exception as exc:  # noqa: BLE001 - reported as a failed scenario
        checks = [
            (
                f"{name}: the scenario could be exercised",
                False,
                f"the scenario could not be exercised: "
                f"{type(exc).__name__}: {exc}",
            )
        ]
        return {
            "checks": checks,
            "signature": {"error": type(exc).__name__},
            "reset_seconds": 0.0,
            "elapsed": time.monotonic() - started,
        }
    result["elapsed"] = time.monotonic() - started
    return result


def _run_scenarios(
    selected: list[str],
) -> tuple[list[tuple[str, bool, str]], str, list[str]]:
    checks: list[tuple[str, bool, str]] = []
    failure = ""
    transcript: list[str] = []
    first_signatures: dict[str, dict[str, Any]] = {}
    new_names: list[str] = []
    reset_seconds = 0.0
    scenario_seconds = 0.0
    script = Path(__file__).name
    for name in selected:
        test = f"{script}::{name}"
        if name == RELEASE_LIFECYCLE_SCENARIO:
            scenario_progress.start(test)
            steps = Steps()
            try:
                prove(steps)
            except Exception as exc:  # noqa: BLE001 - report the failure
                failure = f"{type(exc).__name__}: {exc}"
            checks.extend(steps.checks)
            transcript = steps.transcript
            scenario_progress.finish(
                test, not failure and _scenario_passed(steps.checks)
            )
            if failure:
                return checks, failure, transcript
            continue
        scenario_progress.start(test)
        result = _run_scenario(name)
        scenario_progress.finish(
            test, _scenario_passed(result["checks"])
        )
        checks.extend(result["checks"])
        first_signatures[name] = result["signature"]
        new_names.append(name)
        reset_seconds += float(result.get("reset_seconds") or 0.0)
        scenario_seconds += float(result.get("elapsed") or 0.0)
    if new_names:
        replay: dict[str, dict[str, Any]] = {}
        for name in reversed(new_names):
            test = f"{script}::{name}"
            scenario_progress.start(test)
            result = _run_scenario(name)
            scenario_progress.finish(
                test, _scenario_passed(result["checks"])
            )
            replay[name] = result["signature"]
            reset_seconds += float(result.get("reset_seconds") or 0.0)
            scenario_seconds += float(result.get("elapsed") or 0.0)
        for name in new_names:
            same = first_signatures[name] == replay[name]
            checks.append(
                (
                    f"{name}: repeated in another order gives the same outcome",
                    same,
                    f"first run: {first_signatures[name]}; repeated run: "
                    f"{replay[name]}",
                )
            )
        print(
            "INFO state reset: the scenarios ran in two orders taking "
            f"{scenario_seconds:.1f}s and their fresh-state reset took "
            f"{reset_seconds:.2f}s (observation only)",
            flush=True,
        )
    return checks, failure, transcript


def _wait_for(
    probe: Callable[[], Any], timeout: float, interval: float = 0.2
) -> Any:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        value = probe()
        if value:
            return value
        time.sleep(interval)
    return probe()


def main() -> int:
    checks: list[tuple[str, bool, str]] = []
    failure = ""
    transcript: list[str] = []
    try:
        selected = scenario_selection(
            os.environ.get("FORGEL_E2E_SCENARIOS", "")
        )
        checks, failure, transcript = _run_scenarios(selected)
    except Exception as exc:  # noqa: BLE001 - report the failure, never crash
        failure = f"{type(exc).__name__}: {exc}"
    return report(checks, failure=failure, transcript=transcript)


if __name__ == "__main__":
    raise SystemExit(main())
