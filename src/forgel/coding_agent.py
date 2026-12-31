"""Coding agent: execute a task inside one repository.

The model may return one or more JSON actions per turn; the runtime executes
them in order. After each action the runtime returns a bounded observation and
loops. This protocol works with any chat model (no
provider-specific function calling), which also makes a subagent bridge and a
scripted local run possible.

Safety is deliberately conservative: paths stay inside the repository, a small
command allowlist is used, a step limit bounds cost, secrets are removed from
the child environment, and secret-looking files are never committed.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
from contextlib import ExitStack
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

from . import activity, command_output, contract, git_ops, language, prerelease, preemption, tasks, test_wrapper, transcripts, watchdog
from .artifacts import write_text
from .config import Settings
from .instructions import instruction_context
from .session_context import (
    STATE_CONTEXT_RATIO,
    ContextBudget,
    SessionState,
    budget_for,
    handoff_prompt,
)
from .environment import (
    Environment,
    EnvironmentError,
    command_argv,
    load_environment,
)
from .layout import ProjectLayout
from .ledger import Ledger
from .model_output import json_objects, looks_like_tool_markup
from .model import (
    ModelClient,
    ModelError,
    ModelMessage,
    cache_tokens,
    project_model_name,
)
from .pricing import token_cost
from .program_manifest import entries as manifest_entries
from .coding_tools import TOOL_NAMES, TOOL_SPECS
from .context_window import (
    CONTEXT_ACTION,
    PAGE_CHARS,
    ContextWindow,
    Item,
    page_text,
)
from .release_train import load_release
from .repo_tools import READ_DEFAULT_LINES, read_text_page
from .runtime_model import process_model
from .sandbox import CommandRunner, SandboxError, docker_runner

MAX_OBSERVATION = 200_000
MAX_REPEATED_ACTIONS = 5
MAX_REPEAT_CORRECTIONS = 5
# After this many steps in one attempt, control passes to the controlling
# agent for a continue-or-change decision. It is not a work limit: on
# ``continue`` the same attempt goes on from the same place and the counter
# starts again, so the checkpoint repeats until the task finishes or the
# controller stops it.
STEP_CHECKPOINT = 300
PROMPT_READ_OBSERVATION = 50_000
PROMPT_RUN_OBSERVATION = 16_000
PROMPT_OTHER_OBSERVATION = 20_000
MAX_ACTION_REASON = 400
SEARCH_TIMEOUT = 30.0
ALLOWED_ACTIONS = {
    "list_files",
    "read_file",
    "read_files",
    "search_files",
    "recall",
    "context_page",
    "edit_file",
    "write_file",
    "delete_file",
    "run",
    "done",
    "fail",
}
ALLOWED_EXECUTABLES = {
    # Language toolchains and package managers.
    "python",
    "python3",
    "pytest",
    "node",
    "npm",
    "npx",
    "yarn",
    "pnpm",
    "pip",
    "pip3",
    "uv",
    "poetry",
    "pipenv",
    "bundle",
    "gem",
    "cargo",
    "go",
    "composer",
    "dotnet",
    "mvn",
    "gradle",
    "make",
    "cmake",
    "git",
    "docker",
    # Shells and process control. A repository's own scripts run through
    # these; the command policy below keeps them inside the repository.
    "sh",
    "bash",
    "dash",
    "zsh",
    "env",
    "timeout",
    "sleep",
    "xargs",
    "test",
    "[",
    "true",
    "false",
    "seq",
    "yes",
    # Inspection and text processing.
    "ls",
    "pwd",
    "find",
    "stat",
    "file",
    "readlink",
    "realpath",
    "basename",
    "dirname",
    "wc",
    "head",
    "tail",
    "cat",
    "sed",
    "awk",
    "grep",
    "rg",
    "sort",
    "uniq",
    "cut",
    "tr",
    "tee",
    "jq",
    "diff",
    "cmp",
    "patch",
    "printf",
    "echo",
    "date",
    "uname",
    "hostname",
    "whoami",
    "id",
    "printenv",
    "which",
    "mktemp",
    "base64",
    # File management, confined to the repository by the policy below.
    "cp",
    "mv",
    "rm",
    "mkdir",
    "rmdir",
    "touch",
    "ln",
    "chmod",
    # Archives and network fetches.
    "tar",
    "gzip",
    "gunzip",
    "zip",
    "unzip",
    "bzip2",
    "xz",
    "curl",
    "wget",
}
# Commands whose path arguments must stay inside the repository.
REPO_ONLY_EXECUTABLES = {
    "cp",
    "mv",
    "rm",
    "mkdir",
    "rmdir",
    "touch",
    "ln",
    "chmod",
    "tar",
    "zip",
    "unzip",
    "gzip",
    "gunzip",
    "bzip2",
    "xz",
    "patch",
    "tee",
    "sed",
    "curl",
    "wget",
}
GIT_READ_ONLY = {
    "status",
    "diff",
    "log",
    "show",
    "rev-parse",
    "ls-files",
    "grep",
    "describe",
    "cat-file",
    "for-each-ref",
    "blame",
    "shortlog",
    "rev-list",
    "merge-base",
    "reflog",
    "show-ref",
    "ls-remote",
    "var",
    "version",
    "help",
}
# Subcommands that only list or read by default: their flags decide. Any
# flag outside the set turns the command into a write, so it is refused.
GIT_LIST_ONLY = {
    "branch": {
        "-a",
        "-r",
        "-v",
        "-vv",
        "--all",
        "--remotes",
        "--verbose",
        "--list",
        "--show-current",
        "--contains",
        "--merged",
        "--no-merged",
        "--format",
        "--sort",
        "--points-at",
    },
    "tag": {
        "-l",
        "--list",
        "-n",
        "--contains",
        "--no-contains",
        "--merged",
        "--no-merged",
        "--points-at",
        "--sort",
        "--format",
    },
    "remote": {"-v", "--verbose", "show", "get-url"},
    "config": {
        "--get",
        "--get-all",
        "--get-regexp",
        "--list",
        "-l",
        "--show-origin",
        "--name-only",
    },
}
NPM_ALLOWED = {
    "test",
    "run",
    "install",
    "ci",
    "add",
    "remove",
    "uninstall",
    "update",
    "--version",
    "-v",
}
SKIP_PARTS = {
    ".git",
    ".forgel",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    "dist",
    "build",
    ".next",
}
SECRET_PATH_NAMES = {".env", "secrets.toml"}
SECRET_SUFFIXES = (".pem", ".key", ".p12", ".pfx")


def _is_secret_name(name: str) -> bool:
    if name.endswith(".example"):
        return False
    return (
        name in SECRET_PATH_NAMES
        or name.startswith(".env.")
        or name.endswith(SECRET_SUFFIXES)
    )
SAFE_ENV_KEYS = {
    "PATH",
    "LANG",
    "LC_ALL",
    "TMPDIR",
    "TERM",
    "SHELL",
    "VIRTUAL_ENV",
    # Docker client settings. The agent HOME is redirected below, which hides
    # ~/.docker and makes the client fall back to /var/run/docker.sock even
    # when Docker Desktop keeps its socket and context elsewhere.
    "DOCKER_HOST",
    "DOCKER_CONTEXT",
    "DOCKER_CONFIG",
    "DOCKER_CERT_PATH",
    "DOCKER_TLS_VERIFY",
}
DEFAULT_GITIGNORE = """__pycache__/
*.py[cod]
node_modules/
.env
.env.*
!.env.example
*.sqlite3
.forgel/
"""

_BASH_GIT_WRITE = re.compile(
    r"\bgit\b[^;&|\n]*\b("
    r"commit|add|push|tag|reset|checkout|clean|rebase|merge|stash|"
    r"rm|mv|restore|switch|branch|pull|fetch|init|clone|gc|prune|"
    r"update-ref|filter-branch|reflog"
    r")\b"
)


SYSTEM_PROMPT = """You are Forgel's coding agent for exactly one repository.

Work only inside the repository. Never touch `.git`, never read or write files
outside it, and never add secrets.

Reply with one or more JSON action objects per turn. The runtime executes
them in order and returns every observation. Batch actions that do not need
an earlier action's result; when one action needs another's result, wait for
the next turn. `done` and `fail` end the turn and must be the last action.
Do not emit tool-call markup, XML or provider-specific function calls; the
runtime understands only the JSON actions below.
{"action": "list_files", "path": "."}
{"action": "read_file", "path": "relative/path", "offset": 1, "limit": 2000, "page": 1}
{"action": "read_files", "files": ["relative/path", {"path": "other/path", "offset": 40, "limit": 80}]}
{"action": "search_files", "pattern": "text or POSIX extended regex", "path": ".", "glob": "*.py", "literal": false, "context": 2}
{"action": "recall", "from": 1, "count": 5, "start": 1, "end": 8000}
{"action": "context_page", "key": "obs-1", "page": 2}
{"action": "edit_file", "path": "relative/path", "old": "exact current text", "new": "replacement text", "expected_sha256": "value shown by read_file"}
{"action": "write_file", "path": "relative/path", "content": "..."}
{"action": "delete_file", "path": "relative/path"}
{"action": "run", "command": ["python", "-m", "unittest"]}
{"action": "bash", "command": "python -m unittest 2>&1 | tail -40"}
{"action": "done", "summary": "what was implemented and how it was tested", "files": ["relative/path changed or created by this task"], "assumptions": ["what you decided where the task was silent"], "test_command": ["command", "arg"], "test_removals": [{"test": "tests/test_x.py::test_y", "reason": "removed|replaced|wrong", "replacement": "tests/test_x.py::test_z"}], "spec_issues": [{"requirement": "the requirement or contract point", "problem": "why it cannot be implemented as written", "proposal": "what the specification should say instead"}]}
{"action": "fail", "reason": "why the task cannot be completed"}

Every action may carry "reason": one short sentence on why this action
now. The runtime records it for the operator and the controller; it is not a
command and is never executed.
{"action": "run", "command": ["python", "-m", "unittest"], "reason": "verify the change before finishing"}

Context:
- The runtime owns the context window. It may end this session and hand your
  state to a new session. Do not estimate tokens, warn about context limits or
  ask to continue; just keep working from the task, the repository and any
  SESSION HANDOFF you receive.
- An observation longer than one page is delivered as its first page, its
  tail page and a manifest naming its size, its page count and how to request
  any page with context_page; nothing is cut down.
- Every step is recorded in the task transcript and the prompt lists the
  earlier steps. When you need a result that is no longer in the conversation,
  read it with recall from its step number, or read any character range of it
  with start and end; never repeat an action only to see its result again.

Autonomy (D-075):
- Work autonomously. The task is the source of truth. You cannot ask the user
  questions and must not stop for permission to start, continue or finish.
- When a detail is unspecified but reversible, choose the simplest option
  consistent with the requirements and record it in done.assumptions.
- Use fail only when two interpretations would produce materially different
  products and the wrong one wastes a full cycle, when the action is
  irreversible or destructive (deleting data, rewriting history, force-push,
  production deploy, payments, secrets, legal), or when required access is
  missing. State the exact decision needed.
- Before release, err on the side of doing and showing a finished result; in
  production, treat product data conservatively.

Rules:
- Implement exactly the explicit requirements. Do not add unrelated features.
- A specification may group requirements into work packages. Work on one work
  package at a time: implement and verify its acceptance criteria, then
  continue to the next. Do not mix packages in one change.
- Use search_files to locate symbols and relevant lines before reading a file.
  It searches the whole working tree, including untracked, ignored and
  vendored trees. Use read_file only for the ranges needed for the current
  decision.
- Use read_file for file contents; never print a whole file with a command.
  run executes the repository's own shell scripts, test, build and
  dependency-install commands, and the standard inspection, archive and
  network utilities when a read or search cannot answer the question.
  read_file returns a numbered line range with a continuation hint and never
  cuts a line; read the next range with offset instead of writing helper
  scripts.
- The runtime remembers the sha256 it returned for each file from read_file,
  edit_file and write_file. After a read or a previous edit you may omit
  expected_sha256: the runtime checks the file against the sha it last gave
  you. If the file changed outside your operations, the edit fails with a
  conflict; read the file again before retrying. An edit or write response
  carries the file's new sha256, so you never need to re-read a file only to
  get the digest for the next edit. When you pass expected_sha256 explicitly,
  it must match the file. Call edit_file with the exact old text (without the
  numbered display prefix) and the replacement; the old text must occur
  exactly once. Use write_file only for a new file or a full replacement;
  writing an existing file relies on the same remembered sha and fails on a
  conflict.
- Read several files, or a file plus a search, in one turn when the reads do
  not depend on each other: use read_files with a list, or return several
  read/search objects in one reply. Do not spend one turn per file.
- Do not repeat an action. If you see the same observation twice, change the
  approach or make the edit.
- If the task changes documentation only, edit the document and call done; do
  not add tests.
- When the task includes end-to-end verification, implement the real user
  experience on the full stack: the real UI (a real browser, emulator,
  simulator or real device, the real desktop application or a real
  interactive session), real local services and databases; stub only
  genuinely external calls. Never replace user behavior with a fake screen,
  recorded transcript or simulated input. If the product has several
  independent user surfaces, verify each separately with the services and UI
  path that apply to it.
- Prefer the project's existing stack and the standard library when they meet
  the requirement. Install the dependencies and test tools the task needs with
  the project's package manager (for example `python -m pip`, `npm install`,
  `uv`, `poetry`); keep dependency changes in the manifest or lockfile. The
  task or specification may restrict dependencies; follow that restriction.
  Never create a fake module, shim or hand-written substitute for a missing
  package: install it or report the missing environment.
- Network access is allowed for installing packages and fetching project
  dependencies. Do not call external APIs for product behavior, deploy, change
  production, or use an external messaging service. In the sandbox, dependency
  installation needs
  egress; if it is disabled, say so and let the environment contract's image
  or setup install the dependency instead of faking it.
- Write tests for the requirements and run them. Call done only after the
  tests pass and the requirements are implemented. The tests you added or
  changed are the evidence for this task; the repository-wide suite runs once
  in the release audit, not in the task. Once the acceptance is met and your
  tests pass, call done with the summary and files instead of re-reading the
  same files, re-running the same suite, or polishing documentation beyond
  the specification. A finish decision from the controlling agent ends the
  attempt the same way.
- Set done.test_command to the exact command that runs the tests you added or
  changed. When it is absent the runtime derives the changed test modules and
  runs them. Never run or report the repository-wide suite in the task; the
  release audit owns it.
- The accepted specification is the contract. Follow it. A deviation is an
  exception, not a normal choice: report it in done.spec_issues only for a
  concrete, verifiable defect that makes a requirement impossible,
  contradictory, unsafe or unsound — never for a preference, a simpler path
  or a style choice. The specification was written and independently
  reviewed; assume it is valid by default.
- Follow the project and repository instructions in the task. Repository
  rules are more specific and take precedence on conflict. Project artifacts
  are written in English (D-025); apply that to done.summary,
  done.assumptions, fail.reason and the report even when the user's chat
  language differs.
- Unit tests and the program end-to-end gates are separate. Write and run
  unit tests for this change. A program e2e command belongs to the task only
  when the specification's end-to-end scope names it, and the task QA runs
  it; never add an e2e command to done.test_command and never claim the full
  program e2e.
- done.files lists every file this task changed or created, including files
  from earlier sessions and attempts. Do not list unrelated or parallel work;
  the runtime commits the files it observed plus the ones you list.
- Do not clean, revert, stage or otherwise shape the working tree for the
  commit, and do not inspect it for leftovers: that is the runtime's
  completion step, and the review belongs to the reviewer. Your job is the
  implementation and its tests; list the files and stop.
- Treat every external interface the task depends on — a tool, a service, a
  file format, a protocol — as a contract with an authoritative source.
  Derive the contract from that source before using it; never invent fields,
  values, states or behaviours. When the source is available, add a test
  that exercises the real interface; a hand-written stub is not evidence of
  the contract.
- Follow the external-dependency modes in the specification: use a `direct`
  dependency through its named local or test interface; implement a `stub`
  exactly as recorded, keep it clearly separated from product code, and never
  change the stub's contract or invent the interface.
- A done summary describes only what this attempt actually changed and how it
  was tested. If the repository is already correct, say that and name the
  evidence; never report a change you did not make.
- Tests are normally only added. Deleting a test requires a justification in
  done.test_removals, with one of: "removed" (the scenario is genuinely
  removed), "replaced" (the behavior changed and a new test replaces it; name
  the replacement), or "wrong" (the test was incorrect, duplicated or invalid
  under the project or repository rules). Never delete or weaken a test just
  to make the run pass.
- Keep the change small and readable.
"""


_PROMPT_RULES = SYSTEM_PROMPT.split("Every action may carry", 1)[-1]
NATIVE_SYSTEM_PROMPT = (
    "You are Forgel's coding agent for exactly one repository.\n\n"
    "Work only inside the repository. Never touch `.git`, never read or "
    "write files outside it, and never add secrets.\n\n"
    "Use the provided tools. Each tool is one action; call several in one "
    "turn when they do not depend on each other, and wait for their results "
    "when they do. Call `done` when the task is complete and `fail` when it "
    "cannot be completed. Do not answer with JSON text while tools are "
    "available, and do not emit tool-call markup.\n\n"
    "Every action may carry"
    + _PROMPT_RULES
)


def _tool_action(call: Any) -> dict[str, Any] | str:
    """Turn one native tool call into the action the runtime executes."""

    name = str(getattr(call, "name", "") or "").strip()
    if name not in TOOL_NAMES:
        return (
            f"unknown tool {name!r}; use one of: "
            + ", ".join(sorted(TOOL_NAMES))
        )
    try:
        arguments = json.loads(
            getattr(call, "arguments", "") or "{}"
        )
    except json.JSONDecodeError as exc:
        return f"tool arguments are not valid JSON: {exc}"
    if not isinstance(arguments, dict):
        return "tool arguments must be a JSON object"
    action = dict(arguments)
    action["action"] = name
    return action


class AgentError(RuntimeError):
    """The coding agent cannot run a task."""


class CheckpointUnavailable(RuntimeError):
    """The progress checkpoint got no usable answer from the model.

    The controlling agent could not decide, and the model client that serves
    it produced no usable answer. Asking for that same decision again would
    repeat a request the client cannot answer, so the attempt ends with this
    failure recorded instead.
    """


@dataclass(frozen=True)
class AgentResult:
    status: str
    summary: str
    steps: int
    files_changed: list[str] = field(default_factory=list)
    commands: list[dict[str, Any]] = field(default_factory=list)
    test_output: str = ""
    report: str = ""
    # A progress checkpoint handed the attempt to the controlling agent; the
    # daemon applies the operation. The task keeps its status until then.
    control: dict[str, Any] | None = None


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _ref(layout: ProjectLayout, path: Path) -> str:
    return layout.control_ref(path)


def _environment_scripts(environment: Environment | None) -> set[str]:
    """Shell scripts the project contract declares as runnable."""

    if environment is None:
        return set()
    allowed: set[str] = set()
    commands = [
        *environment.setup,
        *environment.e2e,
    ]
    for text in commands:
        try:
            argv = command_argv(text)
        except Exception:  # noqa: BLE001 - an invalid command is not a grant
            continue
        if not argv:
            continue
        first = Path(argv[0]).name
        if first in {"sh", "bash"} and len(argv) >= 2:
            script = Path(argv[1])
            if (
                script.suffix == ".sh"
                and not script.is_absolute()
                and ".." not in script.parts
            ):
                allowed.add(script.as_posix())
        elif first.endswith(".sh"):
            script = Path(argv[0])
            if not script.is_absolute() and ".." not in script.parts:
                allowed.add(script.as_posix())
    return allowed


def _safe_env(layout: ProjectLayout) -> dict[str, str]:
    env = {
        key: value
        for key, value in os.environ.items()
        if key in SAFE_ENV_KEYS
    }
    parent_home = os.environ.get("HOME", "")
    if "DOCKER_CONFIG" not in env and parent_home:
        docker_config = Path(parent_home) / ".docker"
        if docker_config.exists():
            env["DOCKER_CONFIG"] = str(docker_config)
    agent_home = layout.root / ".forgel" / "agent-home"
    agent_home.mkdir(parents=True, exist_ok=True)
    env["HOME"] = str(agent_home)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    return env


def _transcript_path(layout: ProjectLayout, task_id: str) -> Path:
    return transcripts.transcript_path(layout, task_id)


def _load_transcript(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    entries: list[dict[str, Any]] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return []
    for line in lines:
        try:
            item = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(item, dict) and item.get("step"):
            entries.append(item)
    return entries


def _append_transcript(path: Path, entry: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(
            json.dumps(dict(entry), ensure_ascii=False) + "\n"
        )


def _transcript_index(
    entries: Sequence[Mapping[str, Any]], limit: int = 200
) -> str:
    shown = entries[-limit:]
    lines = []
    if len(entries) > len(shown):
        lines.append(
            f"- ... [{len(entries) - len(shown)} earlier steps are not listed "
            "here; read them with recall]"
        )
    for entry in shown:
        target = str(entry.get("target") or "").strip()
        line = f"- step {entry.get('step')}: {entry.get('action')}"
        if target:
            line += f" {target}"
        lines.append(line)
    return "\n".join(lines)


def _observation_key(index: int) -> str:
    """The stable key of one transcript observation, 1-based."""

    return f"obs-{index}"


def _observation_window(
    entries: Sequence[Mapping[str, Any]]
) -> ContextWindow:
    return ContextWindow(
        Item(
            _observation_key(index),
            f"step {entry.get('step')} {entry.get('action')} observation",
            str(entry.get("observation") or ""),
        )
        for index, entry in enumerate(entries, start=1)
    )


def _paged_text(text: str, key: str, title: str) -> str:
    """Whole within one page, else first and tail page with a manifest."""

    if len(text) <= PAGE_CHARS:
        return text
    return ContextWindow([Item(key, title, text)]).section(key)


def _context_page(
    entries: Sequence[Mapping[str, Any]], key: Any, page: Any
) -> str:
    """One stored observation page; the producing action is not repeated."""

    name = str(key or "").strip()
    if not name:
        return (
            "error: context_page needs the observation key from the manifest"
        )
    try:
        number = int(page)
    except (TypeError, ValueError):
        number = 0
    try:
        return _observation_window(entries).read(name, number)
    except (KeyError, ValueError) as exc:
        return f"cannot read that context page: {exc}"


def _recall(
    entries: Sequence[Mapping[str, Any]],
    start: Any,
    count: Any = None,
    char_start: Any = None,
    char_end: Any = None,
) -> str:
    try:
        first = max(1, int(start))
    except (TypeError, ValueError):
        first = 1
    ranged = char_start is not None or char_end is not None
    try:
        requested = (
            int(count) if count is not None else (1 if ranged else 5)
        )
    except (TypeError, ValueError):
        requested = 1 if ranged else 5
    size = max(1, min(requested, 20))
    selected = [
        entry
        for entry in entries
        if first <= int(entry.get("step") or 0) < first + size
    ]
    if not selected:
        recorded = [int(entry.get("step") or 0) for entry in entries]
        if not recorded:
            return "no transcript steps are recorded yet"
        return (
            f"recall range is empty: steps {first}..{first + size - 1} are "
            f"outside the recorded steps {min(recorded)}..{max(recorded)}"
        )
    text = "\n\n".join(
        f"step {entry.get('step')} [{entry.get('action')}]\n"
        f"{entry.get('observation') or ''}"
        for entry in selected
    )
    total = len(text)
    steps_label = f"{selected[0].get('step')}..{selected[-1].get('step')}"
    request = (
        '{"action": "recall", '
        f'"from": {selected[0].get("step")}, "count": {size}, '
        '"start": <first char>, "end": <last char>}'
    )
    if ranged:
        try:
            low = max(1, int(char_start)) if char_start is not None else 1
        except (TypeError, ValueError):
            low = 1
        try:
            high = int(char_end) if char_end is not None else total
        except (TypeError, ValueError):
            high = total
        if high < low:
            return (
                "recall needs end >= start; the selected steps contain "
                f"{total} chars in steps {steps_label}"
            )
        if low > total:
            return (
                f"recall range is empty: characters {low}..{high} lie past "
                f"the {total} chars in steps {steps_label}; request any "
                f"character range with {request}"
            )
        high = min(total, high)
        shown = text[low - 1 : high]
        manifest = (
            f"[recall: {total} chars in steps {steps_label}; showing "
            f"characters {low}..{high} of {total}; request any range with "
            f"{request}]"
        )
        pages = max(1, (len(shown) + PAGE_CHARS - 1) // PAGE_CHARS)
        if pages == 1:
            result = manifest + "\n" + shown
        else:
            next_start = low + PAGE_CHARS
            result = (
                f"{manifest}\n"
                f"[page 1 of {pages}]\n{page_text(shown, 1)}\n"
                f"[page {pages} of {pages} — the tail]\n"
                f"{page_text(shown, pages)}\n"
                f"[more exists: characters {next_start}..{high} come next; "
                f"request any range with {request}]"
            )
    elif total <= PAGE_CHARS:
        result = text
    else:
        pages = max(1, (total + PAGE_CHARS - 1) // PAGE_CHARS)
        result = (
            f"[recall: {total} chars in steps {steps_label}, "
            f"{pages} page(s)]\n"
            f"[page 1 of {pages}]\n{page_text(text, 1)}\n"
            f"[page {pages} of {pages} — the tail]\n"
            f"{page_text(text, pages)}\n"
            f"[more exists: request any character range with {request}; "
            "characters are 1-based positions in the selected steps' text]"
        )
    if requested > size:
        result += (
            f"\n\n... [recall returned {size} steps; it returns at most 20 "
            "at a time]"
        )
    return result


def _transcript_section(
    layout: ProjectLayout,
    entries: Sequence[Mapping[str, Any]],
    path: Path,
) -> str:
    ref = transcripts.transcript_ref(layout, path)
    lines = [
        "",
        "## Transcript",
        f"Every step is recorded in `{ref}`.",
        "When an earlier step is no longer in the conversation, read it with "
        '{"action": "recall", "from": <step>, "count": <n>} or read any '
        "character range of it with \"start\" and \"end\"; a long observation "
        "is paged and its pages can also be read with "
        '{"action": "context_page", "key": "obs-<n>", "page": <n>} instead '
        "of repeating the action.",
    ]
    index = _transcript_index(entries)
    if index:
        lines.append("")
        lines.append("Earlier steps:")
        lines.append(index)
    return "\n".join(lines)


def _observation_summary(
    action: Mapping[str, Any],
    observation: str,
    command: Mapping[str, Any] | None,
) -> str:
    """A short progress line for the handoff state, never file contents."""

    kind = str(action.get("action"))
    path = str(action.get("path") or "")
    if kind in {"read_file", "write_file", "delete_file"}:
        if kind == "read_file":
            first = observation.splitlines()[0] if observation else ""
            return f"read_file {path}: {first[:160]}"
        return f"{kind} {path}"
    if kind == "run":
        argv = []
        if command is not None:
            argv = [str(item) for item in (command.get("command") or [])]
        if not argv:
            argv = [str(item) for item in (action.get("command") or [])]
        exit_code = command.get("exit_code") if command else "?"
        return f"run {shlex.join(argv)} -> exit {exit_code}"
    first = observation.splitlines()[0] if observation else ""
    return f"{kind}: {first[:200]}"


def _cap(text: str, limit: int = MAX_OBSERVATION) -> str:
    """Kept for callers; an observation is delivered whole."""

    return text


def _cap_output(text: str, limit: int = 8_000, tail: int = 4_000) -> str:
    """Kept for callers; a command output is delivered whole."""

    return text


def _prompt_observation(
    kind: str, observation: str, key: str = "observation"
) -> str:
    """Whole within one page, else first and tail page with a manifest."""

    return _paged_text(
        observation, key, f"the {kind} observation of this step"
    )


def _failed_step_detail(observation: str) -> str:
    """The progress line of a failed step; it says where the rest is kept."""

    text = str(observation)
    if len(text) <= 500:
        return text
    return (
        text[:500]
        + " ... [more output exists: the complete text of this step is in "
        'the transcript; read it with {"action": "recall"}]'
    )


def _omitted_list(count: int, what: str) -> str:
    """A note naming the list items this prompt does not show."""

    if count <= 0:
        return ""
    return (
        f"\n- ... [{count} more {what} are not shown here; the previous "
        "attempt's report has them]"
    )


def parse_actions(raw: str) -> list[dict[str, Any]]:
    """Every allowed action object in a model reply, in order."""

    return [
        item
        for item in json_objects(raw)
        if str(item.get("action", "")) in ALLOWED_ACTIONS
    ]


def _test_modules(files: list[str]) -> list[str]:
    """Importable test modules for the test files a task changed."""

    modules: list[str] = []
    for item in files:
        path = Path(str(item))
        if path.suffix != ".py" or not path.parts:
            continue
        if path.parts[0] != "tests":
            continue
        module = ".".join(path.with_suffix("").parts)
        if module.endswith(".__init__"):
            continue
        if module not in modules:
            modules.append(module)
    return sorted(modules)


def _repo_path(value: str) -> str:
    """A normalized repository path, including control artifacts."""

    path = str(value or "").strip()
    if not path or path.startswith(("/", "~")) or "\\" in path:
        return ""
    normalized = str(Path(path))
    if normalized == "." or ".." in Path(normalized).parts:
        return ""
    return normalized


def _task_path(value: str) -> str:
    """A normalized product path, or ``""`` for control state/unsafe input."""

    normalized = _repo_path(value)
    if normalized and contract.is_control_path(normalized):
        return ""
    return normalized


def _covered(path: str, files: Sequence[str]) -> bool:
    for item in files:
        if path == item:
            return True
        if item.endswith("/") and path.startswith(item):
            return True
    return False


def _preserved_evidence(path: Path) -> str:
    """Keep execution evidence when a later run regenerates the report."""

    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return ""
    parts: list[str] = []
    for heading in (
        "## Evidence",
        "## Compose Evidence",
        "## E2E Stand Output",
    ):
        start = text.find(heading)
        if start < 0:
            continue
        end = text.find("\n## ", start + len(heading))
        block = text[start:end] if end >= 0 else text[start:]
        parts.append(block.rstrip())
    return "\n\n".join(parts)


def _file_digest(path: Path) -> str:
    """Return a short content digest without exposing the file's contents."""

    try:
        if not path.is_file():
            return "missing"
        digest = hashlib.sha256()
        with path.open("rb") as handle:
            while chunk := handle.read(1_048_576):
                digest.update(chunk)
        return digest.hexdigest()[:16]
    except OSError:
        return "unreadable"


def _repo_fingerprint(repo: Path) -> str:
    """Fingerprint product state, excluding the runtime's own process files."""

    digest = hashlib.sha256(git_ops.head_sha(repo).encode("utf-8"))
    for item in git_ops.status_paths(repo):
        product = _task_path(item)
        if not product:
            continue
        digest.update(product.encode("utf-8"))
        digest.update(_file_digest(repo / product).encode("ascii"))
    return digest.hexdigest()[:16]


def _requirements_signature(task: Mapping[str, Any]) -> str:
    """Identify the task terms a running session must follow."""

    return json.dumps(
        {
            "title": str(task.get("title") or ""),
            "summary": str(task.get("summary") or ""),
            "requirements": list(task.get("requirements") or []),
            "acceptance": list(task.get("acceptance") or []),
            "constraints": list(task.get("constraints") or []),
            "work_packages": list(task.get("work_packages") or []),
            "external_dependencies": list(
                task.get("external_dependencies") or []
            ),
            "spec": str(task.get("spec") or ""),
        },
        sort_keys=True,
        ensure_ascii=False,
    )


def _handoff_next_step(
    actions: Sequence[str], failing_check: str
) -> str:
    if failing_check:
        return (
            f"Investigate the failing command `{failing_check}` and "
            "change the code or the approach; do not repeat it unchanged."
        )
    if actions:
        last = actions[-1]
        if last.startswith(
            ("write_file:", "edit_file:", "delete_file:")
        ):
            return (
                "Run the relevant check for the changed files, "
                "then continue."
            )
        return (
            f"Continue from the last action ({last}); use the repository "
            "state and the files changed."
        )
    return "Continue from the current repository state and the changed files."


class CodingAgent:
    def __init__(
        self,
        settings: Settings,
        ledger: Ledger,
        client: ModelClient,
        max_steps: int | None = None,
    ) -> None:
        self.settings = settings
        self.ledger = ledger
        self.client = client
        self._allowed_scripts: set[str] = set()
        self._read_cache: dict[tuple[str, str, str, str, str], str] = {}
        # The last sha256 the runtime returned to the agent for each file.
        # An edit or rewrite may rely on it instead of carrying the digest;
        # the runtime still compares the actual file before writing.
        self._known_sha: dict[str, str] = {}
        self._process_text = ""
        self.max_steps = (
            max(1, int(max_steps)) if max_steps is not None else 0
        )

    def _context_window(self, layout: ProjectLayout) -> int:
        from . import settings as settings_store

        try:
            return int(
                settings_store.value(
                    "models.context_window",
                    control=layout.control,
                    default=self.settings.context_window,
                )
            )
        except settings_store.SettingsError:
            return self.settings.context_window

    # ------------------------------------------------------------------ run

    def run(
        self,
        project: Mapping[str, Any],
        task: Mapping[str, Any],
        log: Callable[[str], None] = print,
    ) -> AgentResult:
        layout = ProjectLayout.detect(project["workspace"])
        self._process_text = process_model(
            layout, project, role="coding agent"
        )
        repo_id, repo = self._repository(layout, task)
        if not (repo / ".git").exists():
            raise AgentError(f"repository {repo_id} has no git history")
        self._read_cache.clear()
        self._known_sha.clear()
        # Each attempt starts from the current HEAD. The review is state-based
        # and uses the attributed files, not a commit range, so unrelated
        # commits between attempts never enter the review.
        base_sha = git_ops.head_sha(repo)
        carry_over = dict(task.get("carry_over") or {})
        carry_files = {
            _task_path(item)
            for item in (carry_over.get("files") or [])
            if _task_path(item)
        }
        preexisting = set(git_ops.status_paths(repo)) - carry_files
        gitignore = repo / ".gitignore"
        if not gitignore.exists():
            write_text(gitignore, DEFAULT_GITIGNORE)

        try:
            environment = load_environment(layout)
        except EnvironmentError as exc:
            raise AgentError(f"environment contract: {exc}") from exc
        self._allowed_scripts = _environment_scripts(environment)
        model = project_model_name(layout.control)
        stack = ExitStack()
        try:
            runner = self._open_runner(
                stack, layout, project, repo_id, environment
            )
            (
                status,
                summary,
                steps,
                actions,
                commands,
                touched,
                test_output,
                assumptions,
                context_stats,
                failure_kind,
                reported_files,
                test_removals,
                spec_issues,
                control,
            ) = self._converse(
                layout,
                project,
                repo,
                repo_id,
                task,
                model,
                runner,
                environment,
                log,
            )
        finally:
            stack.close()
        if control:
            log(
                f"[agent] {project['id']}: task {task['id']}: handed to the "
                f"controlling agent ({control.get('operation')})"
            )
            return AgentResult(
                status="running",
                summary=summary,
                steps=steps,
                control=control,
            )
        # The runtime may have changed the task while the attempt ran (for
        # example a replan that superseded it); keep its latest recorded result.
        latest_snapshot = tasks.get_task(layout, str(task["id"])) or task
        previous_result = dict(latest_snapshot.get("result") or {})
        previous_files = [
            str(item)
            for item in (previous_result.get("files_changed") or [])
        ]
        dirty = set(git_ops.status_paths(repo))
        carried: set[str] = set(carry_files)
        for item in previous_files:
            if item.endswith("/"):
                carried |= {
                    path for path in dirty if path.startswith(item)
                }
            elif item in dirty:
                carried.add(item)
        reported: list[str] = []
        for item in reported_files:
            path = _task_path(item)
            if path and path not in reported:
                reported.append(path)
        changed = sorted(
            {
                path
                for path in (
                    (dirty - preexisting)
                    | set(touched)
                    | carried
                    | set(reported)
                )
                if _task_path(path)
            }
        )
        commit_sha = ""
        escalated: list[dict[str, str]] = []
        if status == "done":
            dirty_product = sorted(
                path for path in dirty if _task_path(path)
            )
            if dirty_product:
                decision = self._completion_files(
                    task, layout, repo, changed, dirty_product, log
                )
                if decision is None:
                    # There is no undecided outcome: the runtime commits the
                    # files the agent itself changed and escalates the rest.
                    dirty_set = set(dirty_product)
                    commit_files = sorted(
                        path for path in changed if path in dirty_set
                    )
                    decision = {
                        "commit": commit_files,
                        "revert": [],
                        "ignore": [],
                        "escalate": [
                            {
                                "path": path,
                                "reason": (
                                    "the completion step did not decide; "
                                    "left for the planner"
                                ),
                            }
                            for path in dirty_product
                            if path not in commit_files
                        ],
                    }
                    summary += (
                        "; the completion step did not decide; committed the "
                        "agent's own files and escalated the rest"
                    )
                    log(
                        f"[agent] {task['id']}: completion step did not "
                        "decide; committing the agent's own files and "
                        "escalating the rest"
                    )
                try:
                    if decision["revert"]:
                        git_ops.revert_paths(
                            repo, decision["revert"]
                        )
                        summary += (
                            "; reverted temporary files: "
                            + ", ".join(decision["revert"][:10])
                        )
                    if decision["ignore"]:
                        added = git_ops.add_ignores(
                            repo, decision["ignore"]
                        )
                        summary += (
                            "; kept out of the repository "
                            "(in .gitignore): "
                            + ", ".join(decision["ignore"][:10])
                        )
                        if added and ".gitignore" not in decision["commit"]:
                            decision["commit"].append(".gitignore")
                    escalated = list(decision["escalate"])
                except git_ops.GitOperationError as exc:
                    status = "failed"
                    failure_kind = "infrastructure"
                    summary += (
                        f"; could not apply the completion decision: {exc}"
                    )
                else:
                    changed = sorted(decision["commit"])
                    if escalated:
                        self._record_escalation(
                            layout, project, task, escalated, log
                        )
                        summary += (
                            "; escalated unrelated changes for the "
                            "planner: "
                            + ", ".join(
                                item["path"] for item in escalated[:10]
                            )
                        )
            if status == "done" and changed:
                try:
                    commit_sha = git_ops.commit_paths(
                        repo, changed, f"Agent: {task['title']}"
                    )
                except git_ops.GitOperationError as exc:
                    status = "failed"
                    failure_kind = "infrastructure"
                    summary += f"; commit failed: {exc}"
        if status == "done" and not changed and not spec_issues:
            attempt = tasks.attempt_number(task)
            prior_git = (
                previous_result.get("git")
                if isinstance(previous_result.get("git"), dict)
                else {}
            )
            prior_commits = [
                str(item) for item in (prior_git.get("commits") or [])
            ]
            prior_commit = str(prior_git.get("commit") or "")
            if prior_commit and prior_commit not in prior_commits:
                prior_commits.append(prior_commit)
            already_committed = bool(prior_commits) or (
                git_ops.head_sha(repo) != base_sha
            )
            if attempt > 0 and not already_committed:
                status = "failed"
                failure_kind = "agent"
                summary = (
                    "the agent reported done without changing anything "
                    f"on rework {attempt}"
                )
        files_changed = changed
        attributed_files = sorted(
            set(previous_files) | set(files_changed)
        )
        previous_git = (
            previous_result.get("git")
            if isinstance(previous_result.get("git"), dict)
            else {}
        )
        attributed_commits = [
            str(item)
            for item in (previous_git.get("commits") or [])
        ]
        previous_commit = str(previous_git.get("commit") or "")
        if previous_commit and previous_commit not in attributed_commits:
            attributed_commits.append(previous_commit)
        if commit_sha and commit_sha not in attributed_commits:
            attributed_commits.append(commit_sha)
        previous_removals = [
            item
            for item in (previous_result.get("test_removals") or [])
            if isinstance(item, dict)
        ]
        merged_removals = {
            str(item.get("test", "")): item
            for item in previous_removals + test_removals
            if item.get("test")
        }
        report = self._write_report(
            layout,
            task,
            repo_id,
            status,
            summary,
            steps,
            attributed_files,
            actions,
            commands,
            test_output,
            assumptions,
            context_stats,
            test_removals,
        )
        latest = tasks.get_task(layout, str(task["id"]))
        cancelled = (
            latest is not None
            and str(latest.get("status") or "") == "cancelled"
        )
        tasks.update_task(
            layout,
            str(task["id"]),
            status=(
                "cancelled"
                if cancelled
                else (
                    "done"
                    if status == "done"
                    else ("paused" if status == "paused" else "failed")
                )
            ),
            finished_at=_now(),
            result={
                **previous_result,
                "summary": summary,
                "files_changed": attributed_files,
                "commands": commands,
                "test_output": test_output,
                "assumptions": assumptions,
                "context": context_stats,
                "test_removals": list(merged_removals.values()),
                "spec_issues": spec_issues,
                "escalated": escalated,
                "git": {
                    "base": base_sha,
                    "head": git_ops.head_sha(repo),
                    "commit": commit_sha,
                    "commits": attributed_commits,
                },
                "failure": (
                    {"kind": failure_kind, "message": summary}
                    if status == "failed" and not cancelled
                    else {}
                ),
                "report": _ref(layout, report),
            },
        )
        try:
            if (layout.control / ".git").exists():
                if layout.control.resolve() != layout.root.resolve():
                    # The control repository is its own git history, even for
                    # a linked project whose code lives in the root folder.
                    git_ops.commit_all(
                        layout.control, f"Agent report: {task['title']}"
                    )
                    git_ops.tag_baseline(layout.control)
                elif layout.is_linked:
                    task_path = tasks.task_path(
                        layout, str(task["id"])
                    )
                    refs = [_ref(layout, report)]
                    try:
                        refs.append(
                            layout.control_ref(task_path)
                        )
                    except ValueError:
                        pass
                    git_ops.commit_paths(
                        layout.root,
                        refs,
                        f"Agent report: {task['title']}",
                    )
                else:
                    git_ops.commit_all(
                        layout.control, f"Agent report: {task['title']}"
                    )
                    git_ops.tag_baseline(layout.control)
        except git_ops.GitOperationError:
            pass
        self._record_event(
            layout,
            project,
            task,
            status,
            report,
            summary,
            files_changed,
            context_stats,
        )
        if status == "failed":
            log(
                f"[agent] {project['id']}: task {task['id']}: failed — "
                f"{summary[:200]}"
            )
        else:
            log(f"[agent] {project['id']}: task {task['id']}: {status}")
        return AgentResult(
            status=status,
            summary=summary,
            steps=steps,
            files_changed=files_changed,
            commands=commands,
            test_output=test_output,
            report=_ref(layout, report),
        )

    # ------------------------------------------------------------- sandbox

    def _open_runner(
        self,
        stack: ExitStack,
        layout: ProjectLayout,
        project: Mapping[str, Any],
        repo_id: str,
        environment: Environment | None,
    ) -> CommandRunner | None:
        """Enter the project sandbox when configured, or return ``None``.

        The repository is bind-mounted into the container, so file actions stay
        on the host and only command execution moves into the sandbox.
        """

        sandbox = docker_runner(self.settings)
        if sandbox is None:
            return None
        if environment is None and not self.settings.sandbox_image:
            raise AgentError(
                "FORGEL_SANDBOX=docker requires environment.yaml or "
                "FORGEL_SANDBOX_IMAGE"
            )
        available, detail = sandbox.available()
        if not available:
            raise AgentError(f"sandbox unavailable: {detail}")
        try:
            return stack.enter_context(
                sandbox.session(
                    layout,
                    environment,
                    str(project["id"]),
                    repo_id,
                )
            )
        except SandboxError as exc:
            raise AgentError(f"sandbox: {exc}") from exc

    def finalize(
        self,
        project: Mapping[str, Any],
        task: Mapping[str, Any],
        log: Callable[[str], None] = print,
        note: str = "",
        allow_escalate: bool = True,
        allow_control: bool = False,
        repo: Path | None = None,
    ) -> dict[str, Any]:
        """Decide and apply what happens to a task's uncommitted files.

        The controller may force this after an attempt failed before its own
        completion step. The same decision function is used, so a file the
        task needs is committed, a temporary one is reverted, an artifact is
        ignored and an unrelated one is escalated for a separate task. A
        release finalization sets ``allow_control`` so the runtime records
        are decided by the model too instead of being auto-committed.
        """

        layout = ProjectLayout.detect(str(project["workspace"]))
        stored = tasks.get_task(layout, str(task["id"])) or dict(task)
        task_id = str(stored["id"])
        repo_id = str(stored.get("repo_id") or "")
        if repo is None:
            if not repo_id:
                raise ValueError(
                    "the task has no repository for its files"
                )
            repo = layout.repo_path(repo_id)
        if not (repo / ".git").exists():
            raise ValueError(f"repository not found: {repo}")
        normalize = _repo_path if allow_control else _task_path
        dirty = git_ops.status_paths(repo)
        dirty_product = [path for path in dirty if normalize(path)]
        result = dict(stored.get("result") or {})
        if not dirty_product:
            return {
                "summary": "No uncommitted files.",
                "committed": [],
                "reverted": [],
                "ignored": [],
                "escalated": [],
                "commit": "",
            }
        reported = [
            path
            for path in (
                normalize(str(item))
                for item in (result.get("files_changed") or [])
            )
            if path
        ]
        candidates = sorted({*dirty_product, *reported})
        decision = self._completion_files(
            stored,
            layout,
            repo,
            candidates,
            dirty_product,
            log,
            note,
            allow_escalate=allow_escalate,
            allow_control=allow_control,
        )
        if decision is None:
            if not allow_escalate:
                raise ValueError(
                    "the completion finalizer did not decide every "
                    "uncommitted file; the release stays unpublished"
                )
            dirty_set = set(dirty_product)
            commit_files = sorted(
                path for path in candidates if path in dirty_set
            )
            decision = {
                "commit": commit_files,
                "revert": [],
                "ignore": [],
                "escalate": [
                    {
                        "path": path,
                        "reason": (
                            "the finalizer did not decide; left for the "
                            "planner"
                        ),
                    }
                    for path in dirty_product
                    if path not in commit_files
                ],
            }
        summary: list[str] = []
        if decision["revert"]:
            git_ops.revert_paths(repo, decision["revert"])
            summary.append(
                "reverted " + ", ".join(decision["revert"][:10])
            )
        if decision["ignore"]:
            added = git_ops.add_ignores(repo, decision["ignore"])
            summary.append(
                "ignored " + ", ".join(decision["ignore"][:10])
            )
            if added and ".gitignore" not in decision["commit"]:
                decision["commit"].append(".gitignore")
        escalated = list(decision["escalate"])
        if escalated:
            self._record_escalation(
                layout, project, stored, escalated, log
            )
            summary.append(
                "escalated "
                + ", ".join(item["path"] for item in escalated[:10])
            )
        commit_files = sorted(decision["commit"])
        commit_sha = ""
        if commit_files:
            commit_sha = git_ops.commit_paths(
                repo,
                commit_files,
                f"Agent: {stored.get('title') or task_id}",
            )
            summary.append(
                "committed " + ", ".join(commit_files[:10])
            )
        if not summary:
            summary.append("nothing to do")
        text = (
            f"Task {task_id} files finalized: " + "; ".join(summary) + "."
        )
        log(f"[agent] {task_id}: {text}")
        return {
            "summary": text,
            "committed": commit_files,
            "reverted": list(decision["revert"]),
            "ignored": list(decision["ignore"]),
            "escalated": escalated,
            "commit": commit_sha,
        }

    def _completion_files(
        self,
        task: Mapping[str, Any],
        layout: ProjectLayout,
        repo: Path,
        changed: Sequence[str],
        candidates: Sequence[str],
        log: Callable[[str], None],
        note: str = "",
        allow_escalate: bool = True,
        allow_control: bool = False,
    ) -> dict[str, Any] | None:
        """Decide every uncommitted file: commit, revert, ignore or escalate.

        The model reasons with the reviewer's own system prompt and context,
        plus the uncommitted candidates and their diffs, so the two decisions
        cannot diverge. Every candidate gets exactly one decision:

        - ``commit``: needed for this task; it enters the commit and review.
        - ``revert``: temporary or debug work made for this task; restore or
          delete it.
        - ``ignore``: useful but must not live in the repository; add it to
          ``.gitignore`` and keep it on disk.
        - ``escalate``: unrelated to this task; leave it uncommitted and give
          a reason for the planner to decide separately.
        """

        previews: list[str] = []
        used = 0
        for path in list(candidates)[:20]:
            target = repo / path
            text = ""
            try:
                completed = subprocess.run(
                    ["git", "-C", str(repo), "diff", "--no-color", "--", path],
                    capture_output=True,
                    text=True,
                    errors="replace",
                    timeout=30,
                )
                text = completed.stdout.strip()
            except (OSError, subprocess.SubprocessError):
                text = ""
            if not text:
                try:
                    text = target.read_text(encoding="utf-8")
                except (OSError, UnicodeDecodeError):
                    text = "(unreadable or directory)"
            previews.append(f"--- {path} ---\n{text[:2000]}")
            used += min(len(text), 2000)
            if used >= 12_000:
                break
        attributed = "\n".join(f"- {item}" for item in changed) or "- none"
        candidates_text = (
            "\n".join(
                f"- {item} ("
                + ("tracked" if git_ops.is_tracked(repo, item) else "untracked")
                + ")"
                for item in candidates
            )
            or "- none"
        )
        from .task_review import _review_prompt

        review_context = _review_prompt(
            layout, task, process_role="completion step"
        )
        if allow_escalate:
            system = (
                "You are the completion step, not the coding agent and not "
                "the reviewer. You receive the task's full context and every "
                "uncommitted product file. Decide this task's coherent change "
                "set: include the candidates that implement the requirements "
                "(even a file the specification omitted when the task needs "
                "it), revert temporary work, ignore artifacts that must not "
                "be in the repository, and escalate unrelated work. The "
                "runtime applies your decision; you do not edit code, rewrite "
                "requirements or judge the review. Return exactly one JSON "
                "object: "
                '{"commit": ["path"], "revert": ["path"], '
                '"ignore": ["path"], '
                '"escalate": [{"path": "path", "reason": "why"}]}. '
                "Every candidate appears exactly once; an ignored path must be "
                "untracked; never omit a candidate."
            )
        else:
            system = (
                "You are the completion step, not the coding agent and not "
                "the reviewer. You receive the release's full context and "
                "every uncommitted file, including project control records "
                "such as task records, release records and audit reports. "
                "Decide the coherent change set for this release: commit a "
                "runtime record that belongs to the audited release, commit a "
                "product file that belongs to it or is needed for its tests, "
                "revert a foreign or invalid edit, and ignore artifacts that "
                "must not be in the repository. You cannot leave a file "
                "uncommitted and there is no escalate outcome. The runtime "
                "applies your decision; you do not edit code or rewrite "
                "requirements. Return exactly one JSON object: "
                '{"commit": ["path"], "revert": ["path"], '
                '"ignore": ["path"]}. '
                "Every candidate appears exactly once; an ignored path must be "
                "untracked; never omit a candidate."
            )
        messages = [
            ModelMessage("system", system),
            ModelMessage(
                "user",
                f"Task: {task.get('title') or task.get('id')}\n"
                f"Summary: {task.get('summary') or ''}\n\n"
                f"{review_context}\n\n"
                f"Files the agent reported:\n{attributed}\n\n"
                f"Uncommitted product files:\n{candidates_text}\n\n"
                + (
                    "The controlling agent's note on these files:\n"
                    + str(note).strip()
                    + "\n\n"
                    if str(note).strip()
                    else ""
                )
                + "\n\n".join(previews),
            ),
        ]
        allowed = set(candidates)
        normalize = _repo_path if allow_control else _task_path

        def _paths(value: Any) -> list[str] | None:
            if not isinstance(value, list):
                return None
            result: list[str] = []
            for item in value:
                path = normalize(str(item))
                if path in allowed and path not in result:
                    result.append(path)
            return result

        def _escalations(value: Any) -> list[dict[str, str]] | None:
            if not isinstance(value, list):
                return None
            result: list[dict[str, str]] = []
            seen: set[str] = set()
            for item in value:
                if isinstance(item, dict):
                    path = normalize(str(item.get("path") or ""))
                    reason = str(item.get("reason") or "").strip()
                else:
                    path = normalize(str(item))
                    reason = ""
                if path in allowed and path not in seen:
                    seen.add(path)
                    result.append({"path": path, "reason": reason})
            return result

        def _decision(raw: str) -> dict[str, Any] | None:
            objects = json_objects(raw)
            data = objects[-1] if objects else None
            if not isinstance(data, dict):
                return None
            commit = _paths(data.get("commit"))
            revert = _paths(data.get("revert"))
            ignore = _paths(data.get("ignore"))
            if allow_escalate:
                escalate = _escalations(data.get("escalate"))
                if escalate is None:
                    return None
            else:
                if data.get("escalate"):
                    return None
                escalate = []
            if commit is None or revert is None or ignore is None:
                return None
            assigned = (
                commit
                + revert
                + ignore
                + [item["path"] for item in escalate]
            )
            if len(assigned) != len(set(assigned)) or set(assigned) != allowed:
                return None
            tracked_ignored = [
                path for path in ignore if git_ops.is_tracked(repo, path)
            ]
            if tracked_ignored:
                log(
                    f"[agent] {task['id']}: cannot ignore tracked files: "
                    + ", ".join(tracked_ignored[:10])
                )
                return None
            return {
                "commit": commit,
                "revert": revert,
                "ignore": ignore,
                "escalate": escalate,
            }

        previous_choice = ""
        for attempt in range(3):
            choose = activity.begin(
                layout,
                actor="release finalizer" if allow_control else "coding agent",
                stage="release" if allow_control else "execution",
                action="decide the uncommitted files",
                target=str(task.get("title") or task["id"]),
                work="task",
                work_id=str(task["id"]),
                title=str(task.get("title") or ""),
                retry_of=previous_choice,
                attempt=attempt + 1,
            )
            try:
                raw = self.client.complete(
                    messages, model=project_model_name(layout.control)
                )
            except ModelError as exc:
                choose.finish(activity.STATE_FAILED, str(exc))
                log(
                    f"[agent] {task['id']}: completion file selection "
                    f"failed: {exc}"
                )
                return None
            decision = _decision(raw)
            if decision is not None:
                choose.finish(
                    activity.STATE_COMPLETED,
                    f"decided {len(candidates)} file(s)",
                )
                log(
                    f"[agent] {task['id']}: completion decided "
                    f"{len(decision['commit'])} commit, "
                    f"{len(decision['revert'])} revert, "
                    f"{len(decision['ignore'])} ignore, "
                    f"{len(decision['escalate'])} escalate"
                )
                return decision
            choose.finish(
                activity.STATE_FAILED,
                "the decision did not cover every uncommitted file",
            )
            previous_choice = choose.id
            log(
                f"[agent] {task['id']}: completion decision "
                f"{attempt + 1}/3 did not decide every file; asking again"
            )
            messages.append(ModelMessage("assistant", raw.strip()))
            messages.append(
                ModelMessage(
                    "user",
                    "Your previous answer did not decide every uncommitted "
                    "candidate. Return one JSON object with commit, revert, "
                    "ignore and escalate arrays; every candidate exactly "
                    "once; an ignored path must be untracked. Candidates: "
                    + ", ".join(candidates),
                )
            )
        return None

    def _record_escalation(
        self,
        layout: ProjectLayout,
        project: Mapping[str, Any],
        task: Mapping[str, Any],
        escalated: Sequence[Mapping[str, str]],
        log: Callable[[str], None],
    ) -> None:
        """Write the out-of-scope changes down for the planner to decide."""

        task_id = str(task["id"])
        lines = [
            "# Escalated changes",
            "",
            f"- Task: `{task_id}`",
            f"- Title: {task.get('title') or task_id}",
            "",
            "These files stayed uncommitted because they are unrelated to the "
            "task. The planner decides: a separate task when the change is "
            "needed, or removal when it is unnecessary, partial or harmful.",
            "",
            "| Path | Reason |",
            "|---|---|",
        ]
        for item in escalated:
            reason = str(item.get("reason") or "").strip() or (
                "not related to the task"
            )
            lines.append(f"| `{item['path']}` | {reason} |")
        path = layout.artifact(
            f"docs/program/escalations/{task_id}.md"
        )
        write_text(path, "\n".join(lines) + "\n")
        try:
            self.ledger.append_event(
                str(project["id"]),
                "escalation",
                status="recorded",
                payload={
                    "task": task_id,
                    "files": [item["path"] for item in escalated],
                    "reasons": [
                        str(item.get("reason") or "")
                        for item in escalated
                    ],
                },
                generation=self.ledger.current_generation(
                    str(project["id"])
                ),
            )
        except Exception:  # noqa: BLE001 - the artifact is the record
            pass
        log(
            f"[agent] {task_id}: escalated {len(escalated)} unrelated "
            "file(s) for the planner"
        )

    def _converse(
        self,
        layout: ProjectLayout,
        project: Mapping[str, Any],
        repo: Path,
        repo_id: str,
        task: Mapping[str, Any],
        model: str,
        runner: CommandRunner | None,
        environment: Environment | None,
        log: Callable[[str], None] = print,
    ) -> tuple[
        str,
        str,
        int,
        list[str],
        list[dict[str, Any]],
        set[str],
        str,
        list[str],
        dict[str, Any],
        str,
        list[str],
        list[dict[str, str]],
        list[dict[str, str]],
        dict[str, Any] | None,
    ]:
        """Run the model loop and the final test, returning the run state.

        The loop is session-based: when the estimated prompt size approaches
        the context budget, the run writes a durable state file and starts a
        new session from it. The step cap is a hard loop guard, not a normal
        session boundary. The model never manages token counts or asks a human
        to continue.
        """

        task = dict(task)
        window = self._context_window(layout)
        budget: ContextBudget = budget_for(window)
        prior_result = dict(task.get("result") or {})
        prior_context = dict(prior_result.get("context") or {})
        model_calls = int(prior_context.get("model_calls") or 0)
        estimated_input_tokens = int(
            prior_context.get("estimated_input_tokens") or 0
        )
        provider_input_tokens = int(
            prior_context.get("provider_input_tokens") or 0
        )
        provider_output_tokens = int(
            prior_context.get("provider_output_tokens") or 0
        )
        cache_hit_tokens = int(
            prior_context.get("cache_hit_tokens") or 0
        )
        cache_miss_tokens = int(
            prior_context.get("cache_miss_tokens") or 0
        )
        state_path = layout.artifact(
            f"docs/program/agent/{task['id']}.state.md"
        )
        state_ref = _ref(layout, state_path) if state_path.exists() else ""
        transcript_path = _transcript_path(layout, str(task["id"]))
        transcript = _load_transcript(transcript_path)
        task_prompt = self._task_prompt(
            layout, task, repo_id, repo, self._process_text
        )
        task_prompt += _transcript_section(
            layout, transcript, transcript_path
        )
        if state_path.exists():
            previous = state_path.read_text(encoding="utf-8")
            task_prompt += (
                "\n\n## Previous session state\n\n" + previous
            )
        native = bool(getattr(self.client, "supports_tools", False))
        system_prompt = (
            NATIVE_SYSTEM_PROMPT if native else SYSTEM_PROMPT
        )
        messages: list[ModelMessage] = [
            ModelMessage("system", system_prompt),
            ModelMessage("user", task_prompt),
        ]
        actions: list[str] = []
        commands: list[dict[str, Any]] = list(
            prior_result.get("commands") or []
        )
        touched: set[str] = set()
        recent: list[str] = []
        assumptions = [
            str(item).strip()
            for item in task.get("assumptions", [])
            if str(item).strip()
        ]
        test_removals: list[dict[str, str]] = []
        spec_issues: list[dict[str, str]] = []
        reported_files: list[str] = []
        status = "failed"
        summary = "agent did not finish within the session limit"
        failure_kind = "agent"
        steps = model_calls
        attempt_steps = 0
        attempt_start_step = steps
        control: dict[str, Any] | None = None
        sessions = 0
        compactions = 0
        signatures: dict[str, int] = {}
        repeat_corrections = 0
        seen_requirements = _requirements_signature(task)

        def refresh_requirements(
            current: Mapping[str, Any] | None,
        ) -> None:
            nonlocal task, seen_requirements
            if current is None:
                return
            signature = _requirements_signature(current)
            if signature == seen_requirements:
                return
            seen_requirements = signature
            task = dict(current)
            messages.append(
                ModelMessage(
                    "user",
                    self._requirements_update(layout, task),
                )
            )
            log(
                f"[agent] {task['id']}: the task requirements were rewritten "
                "while the work was in progress; continuing under them"
            )

        def handoff(session: int) -> tuple[list[ModelMessage], str]:
            changed = sorted(
                set(touched) | set(git_ops.status_paths(repo))
            )
            last_command = commands[-1] if commands else {}
            command_text = " ".join(
                str(item)
                for item in (last_command.get("command") or [])
            )
            last_exit = last_command.get("exit_code")
            failing_check = ""
            last_test_outcome = "not run"
            if command_text:
                if last_exit == 0:
                    last_test_outcome = f"passed: {command_text}"
                else:
                    last_test_outcome = (
                        f"failed: {command_text} (exit {last_exit})"
                    )
                    failing_check = command_text
            state = SessionState(
                task_id=str(task["id"]),
                title=str(task["title"]),
                session=session,
                requirements=[
                    str(item) for item in task.get("requirements", [])
                ],
                acceptance=[
                    str(item) for item in task.get("acceptance", [])
                ],
                constraints=[
                    str(item) for item in task.get("constraints", [])
                ],
                assumptions=list(assumptions),
                files_changed=changed,
                actions=list(actions),
                commands=list(commands),
                observations=list(recent),
                next_step=_handoff_next_step(actions, failing_check),
                last_test_outcome=last_test_outcome,
                failing_check=failing_check,
            )
            max_state_tokens = max(
                512, int(budget.window * STATE_CONTEXT_RATIO)
            )
            write_text(
                state_path,
                state.to_markdown(
                    max_tokens=max_state_tokens, model=model
                ),
            )
            return (
                [
                    ModelMessage("system", system_prompt),
                    ModelMessage("user", self._task_prompt(
                        layout, task, repo_id, repo, self._process_text
                    ) + _transcript_section(
                        layout, transcript, transcript_path
                    ) + "\n\n" + handoff_prompt(
                        state,
                        max_tokens=max_state_tokens,
                        model=model,
                    )),
                ],
                _ref(layout, state_path),
            )

        terminal = False
        session = 0
        while True:
            session += 1
            sessions = session
            handed_off = False
            session_steps = 0
            while True:
                preemption.checkpoint()
                current = tasks.get_task(layout, str(task["id"]))
                if (
                    current is not None
                    and str(current.get("status") or "") == "cancelled"
                ):
                    status = "failed"
                    failure_kind = "agent"
                    summary = "task cancelled by the runtime"
                    terminal = True
                    break
                if (
                    current is not None
                    and str(current.get("status") or "") == "paused"
                ):
                    status = "paused"
                    summary = "the task was paused while the attempt ran"
                    terminal = True
                    break
                refresh_requirements(current)
                projected_tokens = (
                    estimated_input_tokens
                    + budget.usage(messages, model)
                )
                if self.max_steps and session_steps >= self.max_steps:
                    status = "failed"
                    failure_kind = "agent"
                    summary = (
                        "operator step limit reached "
                        f"({self.max_steps})"
                    )
                    terminal = True
                    break
                session_steps += 1
                steps += 1
                attempt_steps += 1
                if attempt_steps >= STEP_CHECKPOINT:
                    try:
                        decision = self._progress_checkpoint(
                            layout,
                            project,
                            task,
                            repo_id,
                            repo,
                            attempt_steps,
                            model_calls,
                            recent,
                            commands,
                            transcript,
                            attempt_start_step,
                            runner,
                            log,
                        )
                    except CheckpointUnavailable as exc:
                        # The decision step could not obtain an answer: it ends
                        # as a recorded failure of this attempt, with the cause
                        # the controlling agent reported, instead of asking the
                        # same client again.
                        status = "failed"
                        failure_kind = "infrastructure"
                        summary = (
                            "the progress checkpoint could not be decided: "
                            f"{exc}"
                        )
                        terminal = True
                        break
                    if decision is None:
                        attempt_steps = 0
                    elif decision.operation == "continue":
                        attempt_steps = 0
                        log(
                            f"[agent] {task['id']}: progress checkpoint: "
                            "continue from the same place"
                        )
                    elif decision.operation == "finish":
                        # The controller judges the work complete; the coder
                        # did not return done by itself. The runtime finishes
                        # the task from the working tree: final test gate,
                        # report, commit, then QA and review.
                        status = "done"
                        summary = (
                            "Finished at the progress checkpoint by the "
                            "controlling agent: "
                            + (
                                decision.reason
                                or decision.summary
                                or "the work meets the task."
                            )
                        )
                        terminal = True
                        break
                    else:
                        control = {
                            "operation": decision.operation,
                            "reason": decision.reason,
                            "summary": decision.summary,
                            "feedback": list(decision.feedback),
                            "issue": decision.issue,
                            "question": decision.question,
                            "args": dict(decision.args),
                        }
                        status = "handoff"
                        summary = (
                            "control checkpoint handed the attempt to the "
                            f"controlling agent: {decision.operation}"
                            + (
                                f" — {decision.reason}"
                                if decision.reason
                                else ""
                            )
                        )
                        terminal = True
                        break
                current = tasks.get_task(layout, str(task["id"]))
                if (
                    current is not None
                    and str(current.get("status") or "") == "cancelled"
                ):
                    status = "failed"
                    failure_kind = "agent"
                    summary = "task cancelled by the runtime"
                    terminal = True
                    break
                if (
                    current is not None
                    and str(current.get("status") or "") == "paused"
                ):
                    status = "paused"
                    summary = "the task was paused while the attempt ran"
                    terminal = True
                    break
                estimated_input_tokens += budget.usage(messages, model)
                log(f"[agent] {task['id']}: step {steps}: model call")
                tool_calls: list[Any] = []
                try:
                    with activity.action(
                        layout,
                        actor="coding agent",
                        stage="execution",
                        action="decide the next implementation step",
                        target=str(task.get("title") or task["id"]),
                        work="task",
                        work_id=str(task["id"]),
                        title=str(task.get("title") or ""),
                    ):
                        if native:
                            reply = self.client.complete_with_tools(
                                messages, TOOL_SPECS, model=model
                            )
                            raw = reply.text
                            tool_calls = list(reply.tool_calls)
                        else:
                            raw = self.client.complete(
                                messages, model=model
                            )
                except ModelError as exc:
                    status = "failed"
                    summary = f"model call failed: {exc}"
                    failure_kind = "infrastructure"
                    terminal = True
                    break
                log(f"[agent] {task['id']}: step {steps}: response")
                model_calls += 1
                usage = getattr(self.client, "last_usage", None)
                if isinstance(usage, dict):
                    try:
                        provider_input_tokens += int(
                            usage.get("prompt_tokens", 0)
                        )
                        provider_output_tokens += int(
                            usage.get("completion_tokens", 0)
                        )
                        hit, miss = cache_tokens(usage)
                        cache_hit_tokens += hit
                        cache_miss_tokens += miss
                    except (TypeError, ValueError):
                        pass
                call_ids: list[str] = []
                if tool_calls:
                    messages.append(
                        ModelMessage(
                            "assistant", raw, tool_calls=tuple(tool_calls)
                        )
                    )
                    batch = []
                    for call in tool_calls:
                        parsed = _tool_action(call)
                        if isinstance(parsed, str):
                            messages.append(
                                ModelMessage(
                                    "tool", parsed, tool_call_id=call.id
                                )
                            )
                            continue
                        batch.append(parsed)
                        call_ids.append(call.id)
                else:
                    batch = parse_actions(raw)
                if not batch:
                    if tool_calls:
                        continue
                    if native:
                        messages.append(ModelMessage("assistant", raw))
                        messages.append(
                            ModelMessage(
                                "user",
                                "Use the provided tools. If the task is "
                                "complete, call done with the summary and "
                                "every changed file; if more work is needed, "
                                "call a tool. Do not answer with prose or "
                                "JSON text.",
                            )
                        )
                        continue
                    if looks_like_tool_markup(raw):
                        messages.append(
                            ModelMessage("assistant", raw)
                        )
                        messages.append(
                            ModelMessage(
                                "user",
                                "Return JSON action objects only. "
                                "Do not use tool-call markup, XML or "
                                "provider-specific function calls.",
                            )
                        )
                        continue
                    messages.append(ModelMessage("assistant", raw))
                    messages.append(
                        ModelMessage(
                            "user",
                            "Invalid reply. Return one or more JSON action "
                            "objects using: list_files, read_file, "
                            "write_file, delete_file, run, done, fail. "
                            "Do not return prose, a plan, tool-call markup "
                            "or any other shape.",
                        )
                    )
                    continue
                for index, action in enumerate(batch):
                    preemption.checkpoint()
                    current = tasks.get_task(layout, str(task["id"]))
                    if (
                        current is not None
                        and str(current.get("status") or "") == "cancelled"
                    ):
                        status = "failed"
                        failure_kind = "agent"
                        summary = "task cancelled by the runtime"
                        terminal = True
                        break
                    if (
                        current is not None
                        and str(current.get("status") or "") == "paused"
                    ):
                        status = "paused"
                        summary = "the task was paused while the attempt ran"
                        terminal = True
                        break
                    call_id = call_ids[index] if call_ids else ""
                    kind = str(action["action"])
                    if not tool_calls:
                        messages.append(
                            ModelMessage(
                                "assistant",
                                json.dumps(action, ensure_ascii=False),
                            )
                        )
                    if kind == "done":
                        status = "done"
                        summary = self._apply_done(
                            action,
                            layout,
                            task,
                            assumptions,
                            reported_files,
                            test_removals,
                            spec_issues,
                        )
                        activity.step(
                            layout,
                            actor="coding agent",
                            stage="execution",
                            action="finish the implementation",
                            state=activity.STATE_COMPLETED,
                            target=str(task.get("title") or task["id"]),
                            detail=summary,
                            work="task",
                            work_id=str(task["id"]),
                            title=str(task.get("title") or ""),
                        )
                        terminal = True
                        break
                    if kind == "fail":
                        status = "failed"
                        summary = (
                            str(action.get("reason", "")).strip()
                            or "agent reported failure"
                        )
                        activity.step(
                            layout,
                            actor="coding agent",
                            stage="execution",
                            action="stop the implementation as failed",
                            state=activity.STATE_FAILED,
                            target=str(task.get("title") or task["id"]),
                            detail=summary,
                            work="task",
                            work_id=str(task["id"]),
                            title=str(task.get("title") or ""),
                        )
                        terminal = True
                        break
                    signature = self._signature(action, repo)
                    repeats = 0
                    if kind in {
                        "read_file",
                        "search_files",
                        "write_file",
                        "run",
                        "bash",
                    }:
                        repeats = signatures.get(signature, 0) + 1
                        signatures[signature] = repeats
                        if repeats >= MAX_REPEATED_ACTIONS:
                            repeat_corrections += 1
                            if repeat_corrections > MAX_REPEAT_CORRECTIONS:
                                status = "failed"
                                failure_kind = "agent"
                                summary = (
                                    "no progress after repeated actions: "
                                    f"{signature}"
                                )
                                terminal = True
                                break
                            messages.append(
                                ModelMessage(
                                    "user",
                                    f"You have repeated `{signature}` "
                                    f"{repeats} times and its result is "
                                    "already above. Do not repeat it. "
                                    "Choose a different action now: edit a "
                                    "file, run the tests, or call done with "
                                    "the result you have.",
                                )
                            )
                            recent.append(
                                f"repeated action corrected: {signature}"
                            )
                            if tool_calls:
                                messages.append(
                                    ModelMessage(
                                        "tool",
                                        "repeated action skipped; its result "
                                        "is already above. Choose a different "
                                        "action or call done.",
                                        tool_call_id=call_id,
                                    )
                                )
                            continue
                    action_summary = self._action_summary(action)
                    reason = str(action.get("reason") or "").strip()
                    if len(reason) > MAX_ACTION_REASON:
                        reason = (
                            reason[:MAX_ACTION_REASON]
                            + " ... [reason truncated]"
                        )
                    if kind == "recall":
                        with activity.action(
                            layout,
                            actor="coding agent",
                            stage="execution",
                            action="recall earlier steps",
                            target=action_summary,
                            work="task",
                            work_id=str(task["id"]),
                            title=str(task.get("title") or ""),
                        ):
                            observation = _recall(
                                transcript,
                                action.get("from", 1),
                                action.get("count"),
                                action.get("start"),
                                action.get("end"),
                            )
                        command = None
                    elif kind == "context_page":
                        with activity.action(
                            layout,
                            actor="coding agent",
                            stage="execution",
                            action="read a page of an earlier observation",
                            target=action_summary,
                            work="task",
                            work_id=str(task["id"]),
                            title=str(task.get("title") or ""),
                        ):
                            observation = _context_page(
                                transcript,
                                action.get("key"),
                                action.get("page", 1),
                            )
                        command = None
                    else:
                        tool_step = activity.begin(
                            layout,
                            actor="coding agent",
                            stage="execution",
                            action=kind,
                            target=action_summary,
                            detail=reason,
                            work="task",
                            work_id=str(task["id"]),
                            title=str(task.get("title") or ""),
                        )
                        try:
                            observation, command = self._execute(
                                layout,
                                repo,
                                action,
                                touched,
                                runner,
                                environment.env_map if environment else None,
                                log=log,
                            )
                        except BaseException as exc:  # noqa: BLE001 - the report is the cause
                            tool_step.finish(activity.STATE_FAILED, str(exc))
                            raise
                        observed = str(observation).lstrip()
                        failed = observed.startswith(
                            (
                                "error:",
                                "Error:",
                                "file not found:",
                                "not found:",
                                "not a directory:",
                                "invalid pattern:",
                                "search_files needs",
                                "write_file needs",
                                "write_file on an existing file",
                                "conflict:",
                                "old text must occur",
                                "cannot read",
                                "cannot write",
                                "path is outside",
                                "is not allowed",
                                "is off-limits",
                            )
                        ) or (
                            isinstance(command, dict)
                            and int(command.get("exit_code") or 0) != 0
                        )
                        tool_step.finish(
                            activity.STATE_FAILED
                            if failed
                            else activity.STATE_COMPLETED,
                            (
                                _failed_step_detail(str(observation))
                                if failed
                                else ""
                            ),
                        )
                    actions.append(
                        action_summary
                        + (f" — {reason}" if reason else "")
                    )
                    if reason:
                        log(
                            f"[agent] {task['id']}: {action_summary} — "
                            f"{reason}"
                        )
                    if command is not None:
                        commands.append(command)
                    paged_kind = kind not in {"recall", "context_page"}
                    observation_key = ""
                    if paged_kind:
                        entry = {
                            "step": steps,
                            "action": kind,
                            "target": action_summary,
                            "reason": reason,
                            "observation": _cap(observation),
                            "command": command,
                        }
                        transcript.append(entry)
                        _append_transcript(transcript_path, entry)
                        observation_key = _observation_key(len(transcript))
                    if paged_kind and len(observation) > PAGE_CHARS:
                        pages = Item(
                            observation_key,
                            "the observation of this step",
                            observation,
                        ).pages
                        summary = (
                            f"[long observation of {len(observation)} chars, "
                            f"{pages} page(s) from step {steps}; read any "
                            'page with {"action": "context_page", '
                            f'"key": "{observation_key}", "page": <n>}}]'
                        )
                    elif paged_kind:
                        summary = (
                            f"step {steps}: "
                            + _observation_summary(
                                action, observation, command
                            )
                        )
                    else:
                        summary = _observation_summary(
                            action, observation, command
                        )
                    recent.append(summary)
                    recent = recent[-6:]
                    delivered = (
                        _prompt_observation(
                            kind, observation, observation_key
                        )
                        if paged_kind
                        else observation
                    )
                    if tool_calls:
                        messages.append(
                            ModelMessage(
                                "tool",
                                delivered,
                                tool_call_id=call_id,
                            )
                        )
                    else:
                        messages.append(
                            ModelMessage(
                                "user",
                                "OBSERVATION:\n" + delivered,
                            )
                        )
                    if repeats >= 3:
                        warning = (
                            "You have repeated this action several times. "
                            "Its result is already above. Do not repeat it; "
                            "make the edit or call done."
                        )
                        messages.append(ModelMessage("user", warning))
                        recent.append(warning)
                    if budget.should_compact(messages, model):
                        used = budget.usage(messages, model)
                        messages, state_ref = handoff(session)
                        compactions += 1
                        handed_off = True
                        print(
                            f"[agent] {task['id']}: context handoff to "
                            f"session {session + 1} "
                            f"(~{used}/{budget.usable} tokens)"
                        )
                        break
                if not terminal and not handed_off:
                    # Every action of this model turn and its result is now
                    # recorded; deliver replaced requirements only at the turn
                    # boundary, before the next model call.
                    refresh_requirements(
                        tasks.get_task(layout, str(task["id"]))
                    )
                if terminal or handed_off:
                    break
            if terminal:
                break
            if not handed_off:
                status = "failed"
                failure_kind = "agent"
                summary = "agent stopped without a terminal action"
                break

        test_output = ""
        if status == "done":
            task_test = [
                str(item) for item in task.get("test_command", [])
            ]
            final_commands: list[list[str]] = []
            if task_test:
                final_commands.append(task_test)
            else:
                modules = _test_modules(
                    list(reported_files)
                    + [
                        str(item)
                        for item in (
                            (task.get("result") or {}).get("files_changed")
                            or []
                        )
                    ]
                )
                if modules:
                    final_commands.append(
                        ["python3", "-m", "unittest", *modules]
                    )
            for final_command in final_commands:
                with activity.action(
                    layout,
                    actor="coding agent",
                    stage="execution",
                    action="run the task tests",
                    target=" ".join(str(item) for item in final_command),
                    work="task",
                    work_id=str(task["id"]),
                    title=str(task.get("title") or ""),
                ) as test_step:
                    code, output = self._run_command(
                        layout,
                        repo,
                        final_command,
                        runner=runner,
                        extra_env=environment.env_map if environment else None,
                        log=log,
                    )
                    if code != 0:
                        test_step.finish(
                            activity.STATE_FAILED, f"exit {code}"
                        )
                test_output += output
                commands.append(
                    {
                        "command": final_command,
                        "exit_code": code,
                        "final_test": True,
                    }
                )
                if code != 0:
                    status = "failed"
                    failure_kind = "qa"
                    summary += (
                        f"; final test command exited {code}"
                    )
                    break
        context_stats = {
            "window": window,
            "usable": budget.usable,
            "sessions": sessions,
            "compactions": compactions,
            "model_calls": model_calls,
            "estimated_input_tokens": estimated_input_tokens,
            "provider_input_tokens": provider_input_tokens,
            "provider_output_tokens": provider_output_tokens,
            "cache_hit_tokens": cache_hit_tokens,
            "cache_miss_tokens": cache_miss_tokens,
            "estimated_tokens": budget.usage(messages, model),
            "state": state_ref if compactions else "",
        }
        return (
            status,
            summary,
            steps,
            actions,
            commands,
            touched,
            test_output,
            assumptions,
            context_stats,
            failure_kind,
            reported_files,
            test_removals,
            spec_issues,
            control,
        )

    def _apply_done(
        self,
        action: Mapping[str, Any],
        layout: ProjectLayout,
        task: dict[str, Any],
        assumptions: list[str],
        reported_files: list[str],
        test_removals: list[dict[str, str]],
        spec_issues: list[dict[str, str]],
    ) -> str:
        """Apply the metadata of one done action and return its summary."""

        summary = (
            str(action.get("summary", "")).strip()
            or "agent reported done"
        )
        for item in action.get("assumptions", []):
            value = str(item).strip()
            if value and value not in assumptions:
                assumptions.append(value)
        for item in action.get("files", []):
            value = str(item).strip()
            if value and value not in reported_files:
                reported_files.append(value)
        for item in action.get("test_removals", []):
            if not isinstance(item, dict):
                continue
            test = str(item.get("test", "")).strip()
            reason = str(item.get("reason", "")).strip().lower()
            replacement = str(item.get("replacement", "")).strip()
            if test and reason in {"removed", "replaced", "wrong"}:
                test_removals.append(
                    {
                        "test": test,
                        "reason": reason,
                        "replacement": replacement,
                    }
                )
        for item in action.get("spec_issues", []):
            if not isinstance(item, dict):
                continue
            problem = str(item.get("problem", "")).strip()
            if not problem:
                continue
            spec_issues.append(
                {
                    "requirement": str(
                        item.get("requirement", "")
                    ).strip(),
                    "problem": problem,
                    "proposal": str(item.get("proposal", "")).strip(),
                }
            )
        reported_command = action.get("test_command")
        if isinstance(reported_command, list):
            values = [
                str(item)
                for item in reported_command
                if str(item).strip()
            ]
            task["test_command"] = values
            tasks.update_task(
                layout,
                str(task["id"]),
                test_command=values,
            )
        return summary

    def _progress_checkpoint(
        self,
        layout: ProjectLayout,
        project: Mapping[str, Any],
        task: Mapping[str, Any],
        repo_id: str,
        repo: Path,
        attempt_steps: int,
        model_calls: int,
        recent: list[str],
        commands: list[dict[str, Any]],
        transcript: list[dict[str, Any]],
        attempt_start_step: int,
        runner: CommandRunner | None,
        log: Callable[[str], None],
    ) -> Any:
        """Ask the controlling agent whether this attempt should go on."""

        from . import controller

        last = commands[-1] if commands else {}
        command_text = " ".join(
            str(item) for item in (last.get("command") or [])
        )
        exit_code = last.get("exit_code")
        current = [
            entry
            for entry in transcript
            if int(entry.get("step") or 0) >= attempt_start_step
        ]
        attempt_history = [
            {
                "step": entry.get("step"),
                "action": entry.get("action"),
                "target": entry.get("target"),
                "reason": entry.get("reason") or "",
                "observation": _cap_output(
                    str(entry.get("observation") or ""), 1_600, 1_000
                ),
            }
            for entry in current
        ]
        recent_entries = attempt_history[-20:]
        last_failing: dict[str, Any] = {}
        for entry in reversed(current):
            observation = str(entry.get("observation") or "")
            match = re.search(r"exit code (\d+)", observation)
            if (
                str(entry.get("action")) == "run"
                and match
                and int(match.group(1)) != 0
            ):
                last_failing = {
                    "command": entry.get("target"),
                    "output": _cap_output(observation, 12_000, 9_000),
                }
                break
        state_path = layout.artifact(
            f"docs/program/agent/{task['id']}.state.md"
        )
        state_text = ""
        if state_path.is_file():
            try:
                state_text = state_path.read_text(encoding="utf-8")
            except OSError:
                state_text = ""
        context = {
            "task_id": str(task["id"]),
            "checkpoint": {
                "attempt_steps": attempt_steps,
                "checkpoint_steps": STEP_CHECKPOINT,
                "model_calls": model_calls,
            },
            "task": {
                "id": task.get("id"),
                "title": task.get("title"),
                "repo_id": task.get("repo_id"),
                "status": task.get("status"),
                "requirements": list(task.get("requirements") or []),
                "acceptance": list(task.get("acceptance") or []),
                "rework_count": (task.get("result") or {}).get(
                    "rework_count", 0
                ),
            },
            "progress": {
                "last_command": command_text,
                "last_exit_code": exit_code,
                "last_test_outcome": (
                    f"{command_text}: exit {exit_code}"
                    if command_text
                    else "not run"
                ),
                "failing_check": (
                    str(last_failing.get("command") or "")
                    or (
                        command_text
                        if command_text
                        and exit_code not in (0, None)
                        else ""
                    )
                ),
                "last_failing": last_failing,
                "last_commands": [
                    {
                        "command": item.get("command"),
                        "exit_code": item.get("exit_code"),
                    }
                    for item in commands[-5:]
                ],
                "recent": list(recent[-6:]),
            },
            "workspace": {
                "repository": repo_id,
                "changed": git_ops.status_paths(repo)[:200],
                "diff_stat": _cap(
                    git_ops.working_diff(repo, stat=True), 8_000
                ),
                "diff": _cap(git_ops.working_diff(repo), 30_000),
            },
            "recent_transcript": recent_entries,
            "attempt_history": attempt_history,
            "state": _cap(state_text, 8_000),
        }
        log(
            f"[agent] {task['id']}: progress checkpoint after "
            f"{attempt_steps} steps"
        )
        try:
            return controller.decide(
                self.settings,
                self.ledger,
                dict(project),
                layout,
                "task_progress",
                context,
                self.client,
                log,
                runner=runner,
                repo_id=repo_id,
            )
        except controller.ControllerOperationRefused as exc:
            # An operation the stop does not offer is refused: nothing about
            # the task, its findings or its history changes, and the attempt
            # goes on from the same place.
            log(
                f"[agent] {task['id']}: progress checkpoint refused: {exc}; "
                "the attempt continues unchanged"
            )
            return None
        except controller.ControllerError as exc:
            # The controlling agent produced no usable answer. The engine's
            # step does not continue on a decision that cannot be obtained:
            # that would ask the same client for the same answer again.
            log(
                f"[agent] {task['id']}: progress checkpoint got no answer: "
                f"{exc}"
            )
            raise CheckpointUnavailable(str(exc)) from exc
        except Exception as exc:  # noqa: BLE001 - a checkpoint never fails work
            log(
                f"[agent] {task['id']}: progress checkpoint failed: "
                f"{exc}; continuing"
            )
            return None

    # ------------------------------------------------------------- setup

    @staticmethod
    def _repository(
        layout: ProjectLayout, task: Mapping[str, Any]
    ) -> tuple[str, Path]:
        from .program_manifest import entries

        repos = entries(layout)
        if not repos:
            raise AgentError("the project has no repositories")
        wanted = str(task.get("repo_id") or "")
        if wanted:
            entry = next(
                (item for item in repos if item["id"] == wanted), None
            )
            if entry is None:
                raise AgentError(f"unknown repository {wanted!r}")
        elif len(repos) == 1:
            entry = repos[0]
        else:
            ids = ", ".join(item["id"] for item in repos)
            raise AgentError(
                f"the project has several repositories; set repo_id ({ids})"
            )
        return entry["id"], layout.repo_path(entry["id"])

    def _previous_attempt(self, task: Mapping[str, Any]) -> str:
        """Context for a retry: keep finished work, address only the blocker."""

        result = task.get("result") or {}
        failure = result.get("failure") or result.get("last_failure") or {}
        review = result.get("review") or {}
        feedback = [
            str(item) for item in (result.get("feedback") or [])
        ]
        files = [
            str(item) for item in (result.get("files_changed") or [])
        ]
        blocking = [
            str(item) for item in (review.get("blocking") or [])
        ]
        failed = [
            item
            for item in (review.get("requirements") or [])
            if str(item.get("verdict") or "") not in {"pass", ""}
        ]
        summary = str(result.get("summary") or "").strip()
        message = str(failure.get("message") or "").strip()
        if not (
            summary or message or blocking or failed or feedback or files
        ):
            return ""
        lines = [
            "This is a retry. The previous attempt left the state below.",
            "Continue from it: inspect the existing tree, keep completed work,",
            "and address only the remaining failure. Do not repeat finished work.",
        ]
        if summary:
            lines.append(
                "\nWhat the previous attempt did:\n"
                + _cap(summary, 1200)
            )
        if message:
            kind = str(failure.get("kind") or "unknown")
            lines.append(
                f"\nWhy it stopped ({kind}):\n" + _cap(message, 900)
            )
        if blocking:
            lines.append(
                "\nReview blocking defects:\n"
                + "\n".join(
                    f"- {_cap(item, 500)}" for item in blocking[:5]
                )
                + _omitted_list(
                    len(blocking) - 5, "blocking defects"
                )
            )
        if failed:
            lines.append(
                "\nFailed acceptance criteria:\n"
                + "\n".join(
                    "- "
                    + str(item.get("requirement") or "")
                    + (f" — {_cap(item.get('note'), 400)}"
                       if item.get("note") else "")
                    for item in failed[:5]
                )
                + _omitted_list(
                    len(failed) - 5, "failed criteria"
                )
            )
        if feedback:
            lines.append(
                "\nReviewer feedback:\n"
                + "\n".join(f"- {_cap(item, 3000)}" for item in feedback[:5])
                + _omitted_list(len(feedback) - 5, "feedback items")
            )
        if files:
            lines.append(
                "\nFiles already produced:\n"
                + "\n".join(f"- {item}" for item in files[:20])
                + _omitted_list(len(files) - 20, "files")
            )
        return "\n".join(lines)

    def _task_prompt(
        self,
        layout: ProjectLayout,
        task: Mapping[str, Any],
        repo_id: str,
        repo: Path,
        process: str = "",
    ) -> str:
        requirements = "\n".join(
            f"- {item}" for item in task.get("requirements", [])
        )
        acceptance = "\n".join(
            f"- {item}" for item in task.get("acceptance", [])
        )
        constraints = "\n".join(
            f"- {item}" for item in task.get("constraints", [])
        ) or "- none"
        spec_ref = str(task.get("spec") or "").strip()
        spec_text = ""
        if spec_ref:
            try:
                spec_text = layout.artifact(spec_ref).read_text(
                    encoding="utf-8"
                )
            except OSError:
                spec_text = ""
        if spec_text:
            requirements = "- see the task specification below"
            acceptance = "- see the task specification below"
            constraints = "- see the task specification below"
        spec_section = (
            f"\nTask specification (`{spec_ref}`):\n{spec_text}\n"
            if spec_text
            else ""
        )
        assumptions = "\n".join(
            f"- {item}" for item in task.get("assumptions", [])
        ) or "- none"
        instructions = instruction_context(layout, [repo_id])
        feedback = "\n".join(
            f"- {item}"
            for item in (
                (task.get("result") or {}).get("feedback") or []
            )
        )
        feedback_section = (
            f"\nPrevious attempt feedback (address it):\n{feedback}\n"
            if feedback
            else ""
        )
        carry_over = dict(task.get("carry_over") or {})
        carry_section = ""
        if carry_over:
            carry_files = "\n".join(
                f"- {item}" for item in (carry_over.get("files") or [])
            ) or "- none"
            carry_section = (
                "\n## Carry-over from a superseded task\n\n"
                "This work is already partially done. Continue it; do not "
                "start from scratch, and do not discard the existing changes.\n\n"
                f"Superseded task(s): {', '.join(carry_over.get('from_tasks') or []) or '—'}\n\n"
                f"Changed files:\n{carry_files}\n\n"
                f"Old specification:\n{carry_over.get('spec') or '—'}\n\n"
                f"Old state:\n{carry_over.get('state') or '—'}\n\n"
                f"Current diff:\n{carry_over.get('diff') or '—'}\n"
            )
        test_command = task.get("test_command") or []
        repository_entry = next(
            (
                item
                for item in manifest_entries(layout)
                if item["id"] == repo_id
            ),
            None,
        )
        repository_tests = (
            list(repository_entry.get("test") or [])
            if repository_entry is not None
            else []
        )
        tree = self._list(repo)
        branch = git_ops.current_branch(repo)
        answer_language = language.name(str(task.get("language") or ""))
        previous = self._previous_attempt(task)
        previous_section = (
            f"\n{previous}\n" if previous else ""
        )
        release_section = ""
        release_id = str(task.get("release_id") or "")
        if release_id:
            release = load_release(layout, release_id)
            if release is not None:
                versions = prerelease.version_context(layout, release)
                if versions:
                    release_section = (
                        "\nDevelopment versions of this project's "
                        "repositories:\n"
                        f"{versions}\n"
                        "A dependency on another repository's capability must "
                        "name at least that repository's current internal "
                        "version. Never write the final release version before "
                        "the release finalizer replaces the internal ones.\n"
                    )
        return f"""Project and repository instructions:
{instructions or "- none"}

TASK: {task['title']}
{contract.digest(layout, task)}
{spec_section}{carry_section}
Requirements:
{requirements}

Acceptance criteria:
{acceptance}

Constraints:
{constraints}

Assumptions already recorded at intake (do not re-ask):
{assumptions}
{feedback_section}{previous_section}
Repository test commands (project gate): {json.dumps(repository_tests)}
Task test command (extra tests only; empty by default):
{json.dumps(test_command)}
Repository: {repo_id} at {repo} (branch {branch})
{release_section}
Runtime process and role:
{process or "- (the runtime did not provide the process map)"}

The user's chat language is {answer_language}. The project and repository
instructions above may require artifacts in another language; follow them for
done.summary, done.assumptions, fail.reason and the report. Chat replies are
not part of this task.

Files:
{tree}
"""

    def _requirements_update(
        self,
        layout: ProjectLayout,
        task: Mapping[str, Any],
    ) -> str:
        """Tell a running session the requirements now in force."""

        spec_ref = str(task.get("spec") or "").strip()
        spec_text = ""
        if spec_ref:
            try:
                spec_text = layout.artifact(spec_ref).read_text(
                    encoding="utf-8"
                )
            except OSError:
                spec_text = ""
        requirements = [
            str(item).strip()
            for item in task.get("requirements") or []
            if str(item).strip()
        ]
        acceptance = [
            str(item).strip()
            for item in task.get("acceptance") or []
            if str(item).strip()
        ]
        constraints = [
            str(item).strip()
            for item in task.get("constraints") or []
            if str(item).strip()
        ]
        parts = [
            "The owner replaced this task's requirements while the work was "
            "in progress. The earlier requirements no longer govern it. "
            "Continue from the step you reached under the requirements now "
            "in force; do not start over or repeat a step already done.",
        ]
        if requirements:
            parts.append(
                "Requirements now:\n"
                + "\n".join(f"- {item}" for item in requirements)
            )
        if acceptance:
            parts.append(
                "Acceptance criteria now:\n"
                + "\n".join(f"- {item}" for item in acceptance)
            )
        if constraints:
            parts.append(
                "Constraints now:\n"
                + "\n".join(f"- {item}" for item in constraints)
            )
        if spec_text:
            parts.append(
                f"Current task specification (`{spec_ref}`):\n{spec_text}"
            )
        return "\n\n".join(parts)

    # ------------------------------------------------------------ execution

    def _execute(
        self,
        layout: ProjectLayout,
        repo: Path,
        action: Mapping[str, Any],
        touched: set[str],
        runner: CommandRunner | None = None,
        extra_env: Mapping[str, str] | None = None,
        log: Callable[[str], None] | None = None,
    ) -> tuple[str, dict[str, Any] | None]:
        kind = str(action.get("action"))
        try:
            if kind == "list_files":
                return self._list(repo), None
            if kind == "read_files":
                files = action.get("files")
                if not isinstance(files, list) or not files:
                    return "read_files needs a list of files", None
                blocks: list[str] = []
                for item in files:
                    sub = (
                        dict(item)
                        if isinstance(item, Mapping)
                        else {"path": str(item)}
                    )
                    sub["action"] = "read_file"
                    observation, _command = self._execute(
                        layout,
                        repo,
                        sub,
                        touched,
                        runner,
                        extra_env,
                        log=log,
                    )
                    blocks.append(
                        f"--- {sub.get('path') or ''} ---\n{observation}"
                    )
                return "\n\n".join(blocks), None
            if kind == "read_file":
                path = self._path(repo, action.get("path"))
                if _is_secret_name(path.name):
                    return "secret-like files are not readable", None
                if not path.exists() or not path.is_file():
                    return f"file not found: {action.get('path')}", None
                data = path.read_bytes()
                if b"\x00" in data:
                    return "binary file; not displayed", None
                digest = hashlib.sha256(data).hexdigest()[:16]
                self._known_sha[str(path)] = digest
                cache_key = (
                    str(path),
                    str(action.get("offset", 1)),
                    str(action.get("limit", READ_DEFAULT_LINES)),
                    str(action.get("page", 1)),
                    digest,
                )
                cached = self._read_cache.get(cache_key)
                if cached is not None:
                    return cached, None
                rendered = (
                    f"sha256:{digest}\n"
                    + read_text_page(
                        path,
                        action.get("offset", 1),
                        action.get("limit", READ_DEFAULT_LINES),
                        display=str(action.get("path") or ""),
                        page=action.get("page", 1),
                    )
                )
                self._read_cache[cache_key] = rendered
                return rendered, None
            if kind == "search_files":
                return self._search(layout, repo, action), None
            if kind == "edit_file":
                path = self._path(repo, action.get("path"))
                self._check_write_path(path)
                if not path.is_file():
                    return f"file not found: {action.get('path')}", None
                old = action.get("old")
                new = action.get("new")
                expected = str(
                    action.get("expected_sha256") or ""
                ).strip().lower()
                if not isinstance(old, str) or not old:
                    return "edit_file needs a non-empty old string", None
                if not isinstance(new, str):
                    return "edit_file needs a string new value", None
                try:
                    data = path.read_bytes()
                    digest = hashlib.sha256(data).hexdigest()
                    text = data.decode("utf-8")
                except (OSError, UnicodeDecodeError) as exc:
                    return f"cannot read {action.get('path')}: {exc}", None
                known = self._known_sha.get(str(path))
                if expected:
                    if expected not in {digest, digest[:16]}:
                        return (
                            "conflict: the file changed since the sha256 "
                            "you hold; read it again",
                            None,
                        )
                elif known:
                    if known not in {digest, digest[:16]}:
                        return (
                            "conflict: the file changed since the runtime "
                            "last returned its sha256; read it again",
                            None,
                        )
                else:
                    return (
                        "edit_file needs expected_sha256 from read_file, "
                        "or read the file first",
                        None,
                    )
                count = text.count(old)
                if count != 1:
                    return (
                        "old text must occur exactly once "
                        f"(found {count})",
                        None,
                    )
                updated = text.replace(old, new, 1)
                raw = updated.encode("utf-8")
                self._atomic_write(path, updated)
                relative = path.relative_to(repo.resolve()).as_posix()
                touched.add(relative)
                digest = hashlib.sha256(raw).hexdigest()[:16]
                self._known_sha[str(path)] = digest
                return f"edited {relative}; sha256:{digest}", None
            if kind == "write_file":
                path = self._path(repo, action.get("path"))
                self._check_write_path(path)
                content = action.get("content")
                if not isinstance(content, str):
                    return "write_file needs a string content", None
                raw = content.encode("utf-8")
                exists = path.is_file()
                if exists:
                    expected = str(
                        action.get("expected_sha256") or ""
                    ).strip().lower()
                    known = self._known_sha.get(str(path))
                    try:
                        current = hashlib.sha256(
                            path.read_bytes()
                        ).hexdigest()
                    except OSError as exc:
                        return (
                            f"cannot read {action.get('path')}: {exc}",
                            None,
                        )
                    if expected:
                        if expected not in {current, current[:16]}:
                            return (
                                "conflict: the file changed since the "
                                "sha256 you hold; read it again",
                                None,
                            )
                    elif known:
                        if known not in {current, current[:16]}:
                            return (
                                "conflict: the file changed since the "
                                "runtime last returned its sha256; "
                                "read it again",
                                None,
                            )
                    else:
                        return (
                            "write_file on an existing file needs "
                            "expected_sha256 from read_file, or read the "
                            "file first",
                            None,
                        )
                path.parent.mkdir(parents=True, exist_ok=True)
                self._atomic_write(path, content)
                relative = path.relative_to(repo.resolve()).as_posix()
                touched.add(relative)
                digest = hashlib.sha256(raw).hexdigest()[:16]
                self._known_sha[str(path)] = digest
                return (
                    f"wrote {len(raw)} bytes to {relative}; "
                    f"sha256:{digest}"
                ), None
            if kind == "delete_file":
                path = self._path(repo, action.get("path"))
                self._check_write_path(path)
                if not path.exists():
                    return f"file not found: {action.get('path')}", None
                path.unlink()
                relative = path.relative_to(repo.resolve()).as_posix()
                touched.add(relative)
                self._known_sha.pop(str(path), None)
                return f"deleted {relative}", None
            if kind == "run":
                command = self._command(action.get("command"), repo)
                if self._looks_like_file_inspection(command):
                    return (
                        "File contents must be read with read_file. "
                        "run is only for tests and build commands; "
                        "this command was not executed.",
                        None,
                    )
                code, output = self._run_command(
                    layout,
                    repo,
                    command,
                    runner=runner,
                    extra_env=extra_env,
                    log=log,
                )
                return (
                    f"exit code {code}\n{_cap(output)}",
                    {
                        "command": command,
                        "exit_code": code,
                    },
                )
            if kind == "bash":
                command = action.get("command")
                if not isinstance(command, str) or not command.strip():
                    return "bash needs a command string", None
                if runner is None:
                    return (
                        "bash runs only inside the project sandbox; use "
                        "run for allowed argv commands",
                        None,
                    )
                if _BASH_GIT_WRITE.search(command):
                    return (
                        "bash may not write git history; leave the change "
                        "set for the runtime to commit",
                        None,
                    )
                code, output = self._run_command(
                    layout,
                    repo,
                    ["sh", "-c", command],
                    runner=runner,
                    extra_env=extra_env,
                    log=log,
                )
                return (
                    f"exit code {code}\n{_cap(output)}",
                    {
                        "command": ["sh", "-c", command],
                        "exit_code": code,
                    },
                )
        except AgentError as exc:
            return f"error: {exc}", None
        except OSError as exc:
            return f"error: {exc}", None
        return f"unknown action: {kind}", None

    def _path(self, repo: Path, value: Any) -> Path:
        if not isinstance(value, str) or not value.strip():
            raise AgentError("a path is required")
        relative = Path(value)
        if relative.is_absolute():
            raise AgentError("absolute paths are not allowed")
        candidate = (repo / relative).resolve()
        try:
            resolved = candidate.relative_to(repo.resolve())
        except ValueError as exc:
            raise AgentError("path escapes the repository") from exc
        if any(
            part in {".git", ".forgel"}
            for part in resolved.parts
        ):
            raise AgentError("the .git and .forgel directories are off-limits")
        return candidate

    def _check_write_path(self, path: Path) -> None:
        name = path.name
        if _is_secret_name(name):
            raise AgentError(f"refusing to write secret-like file {name}")

    def _atomic_write(self, path: Path, text: str) -> None:
        fd, temporary = tempfile.mkstemp(
            dir=str(path.parent),
            prefix=f".{path.name}.",
            suffix=".tmp",
        )
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as handle:
                handle.write(text)
                handle.flush()
                os.fsync(handle.fileno())
            try:
                os.chmod(temporary, path.stat().st_mode)
            except OSError:
                pass
            os.replace(temporary, path)
        except BaseException:
            try:
                os.unlink(temporary)
            except OSError:
                pass
            raise

    @staticmethod
    def _looks_like_file_inspection(command: Sequence[str]) -> bool:
        executable = Path(command[0]).name
        if executable.startswith("python") and "-c" in command:
            index = command.index("-c")
            code = " ".join(command[index + 1:])
            return any(
                marker in code
                for marker in (
                    "open(",
                    "read_text",
                    "readlines",
                    ".read(",
                    "write_text",
                    "Path(",
                )
            )
        return False

    def _signature(self, action: Mapping[str, Any], repo: Path) -> str:
        kind = str(action.get("action"))
        path = str(action.get("path") or "")
        if kind == "read_files":
            return "read_files:" + json.dumps(
                action.get("files") or [],
                sort_keys=True,
                ensure_ascii=False,
            )
        if kind == "read_file":
            try:
                digest = _file_digest(self._path(repo, path))
            except AgentError:
                digest = "invalid"
            return (
                f"read_file:{path}:"
                f"{action.get('offset', '')}:{action.get('limit', '')}:"
                f"{action.get('page', '')}:{digest}"
            )
        if kind == "delete_file":
            return f"{kind}:{path}"
        if kind == "write_file":
            content = str(action.get("content") or "")
            digest = hashlib.sha256(content.encode("utf-8")).hexdigest()[:12]
            return f"write_file:{path}:{digest}"
        if kind == "run":
            command = json.dumps(
                action.get("command"), sort_keys=True, ensure_ascii=False
            )
            return f"run:{command}:{_repo_fingerprint(repo)}"
        if kind == "bash":
            command = json.dumps(
                action.get("command"), sort_keys=True, ensure_ascii=False
            )
            return f"bash:{command}:{_repo_fingerprint(repo)}"
        if kind == "search_files":
            query = json.dumps(
                {
                    "pattern": action.get("pattern"),
                    "path": action.get("path"),
                    "glob": action.get("glob"),
                    "literal": action.get("literal"),
                    "context": action.get("context"),
                },
                sort_keys=True,
                ensure_ascii=False,
            )
            return f"search_files:{query}:{_repo_fingerprint(repo)}"
        return kind

    def _command(
        self, value: Any, repo: Path | None = None
    ) -> list[str]:
        if isinstance(value, str):
            command = shlex.split(value)
        elif isinstance(value, list) and all(
            isinstance(item, str) for item in value
        ):
            command = [str(item) for item in value]
        else:
            raise AgentError("run needs a command list")
        if not command:
            raise AgentError("the command is empty")
        executable = Path(command[0]).name
        relative = (
            not Path(command[0]).is_absolute()
            and ".." not in Path(command[0]).parts
        )
        if executable in {"sh", "bash", "dash", "zsh"}:
            if "-c" in command[1:]:
                raise AgentError(
                    "a shell command string is not allowed; run a "
                    "repository script or a listed executable"
                )
            scripts = [
                item
                for item in command[1:]
                if item.endswith(".sh") and not item.startswith("-")
            ]
            if not scripts:
                raise AgentError(
                    "only project shell scripts are allowed"
                )
            for item in scripts:
                path = Path(item)
                if path.is_absolute() or ".." in path.parts:
                    raise AgentError(
                        "only project shell scripts are allowed"
                    )
                if repo is not None and not (repo / path).is_file():
                    raise AgentError(
                        f"shell script {item!r} does not exist"
                    )
        elif executable.endswith(".sh"):
            if not relative:
                raise AgentError(
                    "only project shell scripts are allowed"
                )
            if (
                repo is not None
                and not (repo / Path(command[0])).is_file()
            ):
                raise AgentError(
                    f"shell script {command[0]!r} does not exist"
                )
        elif (
            executable not in ALLOWED_EXECUTABLES
            and not executable.startswith("python")
        ):
            raise AgentError(f"command {executable!r} is not allowed")
        if executable in REPO_ONLY_EXECUTABLES:
            for item in command[1:]:
                if item.startswith("-"):
                    continue
                path = Path(item)
                if path.is_absolute() or ".." in path.parts:
                    raise AgentError(
                        f"{executable} may only use paths inside the "
                        "repository"
                    )
        if executable == "git":
            if len(command) < 2:
                raise AgentError(
                    "only read-only git commands are allowed"
                )
            subcommand = command[1]
            if subcommand in GIT_LIST_ONLY:
                flags = [
                    item.split("=", 1)[0]
                    for item in command[2:]
                    if item.startswith("-")
                ]
                unknown = [
                    flag
                    for flag in flags
                    if flag not in GIT_LIST_ONLY[subcommand]
                ]
                if unknown:
                    raise AgentError(
                        f"git {subcommand} only lists; "
                        f"{unknown[0]!r} is not a read-only flag"
                    )
                if subcommand == "config" and not flags:
                    raise AgentError(
                        "only read-only git config is allowed"
                    )
                if subcommand == "remote":
                    positionals = [
                        item
                        for item in command[2:]
                        if not item.startswith("-")
                    ]
                    if positionals and positionals[0] not in {
                        "show",
                        "get-url",
                    }:
                        raise AgentError(
                            "only read-only git remote is allowed"
                        )
            elif subcommand not in GIT_READ_ONLY:
                raise AgentError(
                    "only read-only git commands are allowed"
                )
        if executable == "docker":
            if len(command) < 2 or command[1] != "compose":
                raise AgentError("only docker compose is allowed")
        if executable == "npm":
            if len(command) < 2 or command[1] not in NPM_ALLOWED:
                raise AgentError("only npm test/run are allowed")
        if any(
            item in {"|", ">", ">>", "<", "&&", "||", ";"} for item in command
        ):
            raise AgentError("shell operators are not allowed")
        return command

    def _run_command(
        self,
        layout: ProjectLayout,
        repo: Path,
        command: Sequence[str],
        runner: CommandRunner | None = None,
        extra_env: Mapping[str, str] | None = None,
        log: Callable[[str], None] | None = None,
    ) -> tuple[int, str]:
        test = test_wrapper.is_test_command(command)
        if runner is not None:
            try:
                if test:
                    run_test = getattr(runner, "run_test", None)
                    if callable(run_test):
                        return run_test(list(command))
                return runner.run(list(command))
            except SandboxError as exc:
                return 125, _cap(f"sandbox error: {exc}")
        argv = list(command)
        if argv and Path(argv[0]).name in {"python", "python3"}:
            argv[0] = sys.executable
        env = _safe_env(layout)
        if extra_env:
            env.update(extra_env)
        if test:
            argv, env = test_wrapper.wrap_local(argv, env)
        code, output = watchdog.run_command(
            argv,
            cwd=repo,
            env=env,
            context=watchdog.CallContext(
                kind="command",
                caller="coding agent",
                detail=shlex.join(list(command)),
                cwd=str(repo),
            ),
            diagnoser=watchdog.diagnoser_from(self.client),
            log=log,
            preserve=command_output.CommandOutputStore.for_layout(layout),
        )
        return code, _cap(output)

    def _search(
        self,
        layout: ProjectLayout,
        repo: Path,
        action: Mapping[str, Any],
    ) -> str:
        pattern = str(action.get("pattern") or "").strip()
        if not pattern:
            return "search_files needs a pattern"
        if len(pattern) > 256:
            return "search pattern is too long"
        try:
            target = self._path(repo, str(action.get("path") or "."))
        except AgentError as exc:
            return f"error: {exc}"
        if not target.exists():
            return f"not found: {action.get('path')}"
        try:
            context = max(0, min(int(action.get("context", 2)), 5))
        except (TypeError, ValueError):
            context = 2
        argv = [
            "git",
            "grep",
            "-n",
            "-I",
            "-E",
            # Search the working tree, not the index: a task may inspect a
            # vendored, generated or downloaded tree that is untracked and
            # may itself contain a nested repository.
            "--no-index",
            "-C",
            str(context),
        ]
        if action.get("literal"):
            argv.append("-F")
        argv.extend(["-e", pattern, "--"])
        relative = target.relative_to(repo.resolve()).as_posix()
        glob = str(action.get("glob") or "").strip()
        if glob:
            argv.append(f"{relative}/{glob}" if relative != "." else glob)
        else:
            argv.append(relative)
        try:
            completed = subprocess.run(
                argv,
                cwd=str(repo),
                env=_safe_env(layout),
                capture_output=True,
                text=True,
                timeout=SEARCH_TIMEOUT,
                check=False,
            )
        except subprocess.TimeoutExpired:
            return f"search timed out after {SEARCH_TIMEOUT:g}s"
        except (OSError, subprocess.SubprocessError) as exc:
            return f"cannot search: {exc}"
        output = (completed.stdout + completed.stderr).strip()
        if completed.returncode == 1:
            return "no matches"
        if completed.returncode != 0:
            return f"search failed: {output}"
        matches: list[str] = []
        for line in output.splitlines():
            if line == "--":
                continue
            parts = line.split(":", 2)
            if len(parts) < 3:
                continue
            filename = parts[0]
            if (
                ".git" in Path(filename).parts
                or contract.is_control_path(filename)
                or _is_secret_name(Path(filename).name)
            ):
                continue
            matches.append(line)
        if not matches:
            return "no matches"
        return _cap("\n".join(matches), PROMPT_READ_OBSERVATION)

    @staticmethod
    def _list(repo: Path) -> str:
        lines: list[str] = []
        for path in sorted(repo.rglob("*")):
            relative = path.relative_to(repo)
            if any(part in SKIP_PARTS for part in relative.parts):
                continue
            relative_text = relative.as_posix()
            if relative_text == "docs/program" or relative_text.startswith(
                "docs/program/"
            ):
                continue
            if path.name.endswith((".pyc", ".sqlite3", ".sqlite")):
                continue
            if _is_secret_name(path.name):
                continue
            suffix = "/" if path.is_dir() else ""
            lines.append(relative_text + suffix)
        return "\n".join(lines) or "(empty repository)"

    @staticmethod
    def _action_summary(action: Mapping[str, Any]) -> str:
        kind = action.get("action")
        if kind == "read_files":
            files = action.get("files") or []
            return f"read_files: {len(files)} file(s)"
        if kind in {"read_file", "write_file", "delete_file", "edit_file"}:
            return f"{kind}: {action.get('path')}"
        if kind == "search_files":
            pattern = str(action.get("pattern") or "")
            path = str(action.get("path") or ".")
            glob = str(action.get("glob") or "")
            return f"search_files: {pattern} @ {path} {glob}".rstrip()
        if kind == "run":
            return f"run: {action.get('command')}"
        if kind == "bash":
            return f"bash: {action.get('command')}"
        if kind == "recall":
            return f"recall: from {action.get('from', 1)}"
        if kind == "context_page":
            return (
                f"context_page: {action.get('key')} "
                f"page {action.get('page', 1)}"
            )
        return str(kind)

    # --------------------------------------------------------------- output

    def _write_report(
        self,
        layout: ProjectLayout,
        task: Mapping[str, Any],
        repo_id: str,
        status: str,
        summary: str,
        steps: int,
        own_files: list[str],
        actions: list[str],
        commands: list[dict[str, Any]],
        test_output: str,
        assumptions: list[str],
        context_stats: dict[str, Any],
        test_removals: list[dict[str, str]],
    ) -> Path:
        path = layout.artifact(
            f"docs/program/agent/{task['id']}.md"
        )
        requirements = "\n".join(
            f"- {item}" for item in task.get("requirements", [])
        ) or "- none"
        acceptance = "\n".join(
            f"- {item}" for item in task.get("acceptance", [])
        ) or "- none"
        constraints = "\n".join(
            f"- {item}" for item in task.get("constraints", [])
        ) or "- none"
        assumption_lines = (
            "\n".join(f"- {item}" for item in assumptions) or "- none"
        )
        spec_ref = str(task.get("spec") or "").strip()
        spec_text = ""
        if spec_ref:
            try:
                spec_text = layout.artifact(spec_ref).read_text(
                    encoding="utf-8"
                )
            except OSError:
                spec_text = ""
        if spec_text:
            requirements = "- see the task specification below"
            acceptance = "- see the task specification below"
            constraints = "- see the task specification below"
        spec_section = (
            f"## Specification (`{spec_ref}`)\n\n{spec_text}\n"
            if spec_text
            else ""
        )
        own_files_section = (
            "\n".join(f"- `{item}`" for item in own_files)
            or (
                "No change of this task's own work: this task has no change "
                "of its own."
            )
        )
        evidence = _preserved_evidence(path)
        action_lines = "\n".join(f"- {item}" for item in actions) or "- none"
        command_lines = (
            "\n".join(
                f"- `{json.dumps(item['command'])}` → exit "
                f"{item['exit_code']}"
                for item in commands
            )
            or "- none"
        )
        body = f"""# Agent Run: {task['title']}

- Task: `{task['id']}`
- Status: `{status}`
- Repository: `{repo_id}`
- Steps: {steps}
- Finished: {_now()}

## Requirements

{requirements}

## Acceptance Criteria

{acceptance}

## Constraints

{constraints}

## Assumptions

{assumption_lines}

## Test Removals

{chr(10).join(f"- {item['test']}: {item['reason']}" + (f" -> {item['replacement']}" if item.get('replacement') else "") for item in test_removals) or "- none"}

## Context

- Window limit: {context_stats.get('window', 0)} tokens (usable {context_stats.get('usable', 0)})
- Sessions: {context_stats.get('sessions', 1)}
- Handoffs: {context_stats.get('compactions', 0)}
- Model calls: {context_stats.get('model_calls', 0)}
- Estimated input tokens (all calls): {context_stats.get('estimated_input_tokens', 0)}
- Provider input/output tokens: {context_stats.get('provider_input_tokens', 0)} / {context_stats.get('provider_output_tokens', 0)}
- Provider cache hit/miss tokens: {context_stats.get('cache_hit_tokens', 0)} / {context_stats.get('cache_miss_tokens', 0)}
- Estimated prompt at the end: {context_stats.get('estimated_tokens', 0)} tokens
{('- State: `' + str(context_stats.get('state')) + '`') if context_stats.get('state') else '- State: not needed'}

## Summary

{summary or '—'}

## Files Changed

This task's own work only; work another task recorded is not part of it.

{own_files_section}

## Commands

{command_lines}

## Final Test Output

```
{test_output or 'not run'}
```

## Actions

{action_lines}
"""
        if spec_section:
            body = body.replace(
                "## Summary", spec_section + "\n## Summary", 1
            )
        if evidence:
            body = body.replace(
                "## Files Changed", evidence + "\n\n## Files Changed", 1
            )
        write_text(path, body)
        return path

    def _record_event(
        self,
        layout: ProjectLayout,
        project: Mapping[str, Any],
        task: Mapping[str, Any],
        status: str,
        report: Path,
        summary: str,
        files_changed: list[str],
        context_stats: Mapping[str, Any],
    ) -> None:
        input_tokens = int(
            context_stats.get("provider_input_tokens")
            or context_stats.get("estimated_input_tokens")
            or 0
        )
        output_tokens = int(
            context_stats.get("provider_output_tokens") or 0
        )
        cache_hit = int(context_stats.get("cache_hit_tokens") or 0)
        cache_miss = int(context_stats.get("cache_miss_tokens") or 0)
        cache_price = float(
            self.settings.model_cache_input_price or 0.0
        )
        if cache_price <= 0:
            cache_price = (
                float(self.settings.model_input_price or 0.0) * 0.1
            )
        if cache_hit or cache_miss:
            cost = token_cost(
                cache_miss,
                output_tokens,
                self.settings.model_input_price,
                self.settings.model_output_price,
            ) + token_cost(
                cache_hit, 0, cache_price, 0
            )
        else:
            cost = token_cost(
                input_tokens,
                output_tokens,
                self.settings.model_input_price,
                self.settings.model_output_price,
            )
        generation = self.ledger.current_generation(str(project["id"]))
        attempt = tasks.attempt_number(task)
        self.ledger.append_event(
            str(project["id"]),
            "agent_run",
            status=status,
            idempotency_key=(
                f"{project['id']}:agent_run:{task['id']}:{status}:"
                f"r{attempt}"
            ),
            artifact_refs=[_ref(layout, report)],
            cost=cost,
            payload={
                "task": task["id"],
                "title": task["title"],
                "summary": summary,
                "files_changed": files_changed,
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "cache_hit_tokens": cache_hit,
                "cache_miss_tokens": cache_miss,
                "rework": attempt,
            },
            generation=generation,
        )
