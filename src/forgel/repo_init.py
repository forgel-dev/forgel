"""Repository initialization: establish and verify the repository test gate.

The model inspects one repository, determines the command or commands that
run its tests, and runs them before reporting. A new repository may need a
minimal test setup first; an existing repository is only read and run, never
modified. A command counts only when the process starts and returns; test
failures and an empty suite are acceptable, a missing executable or a timeout
is not.
"""

from __future__ import annotations

import os
import shlex
from pathlib import Path
from typing import Any, Callable, Mapping

from . import command_output, test_wrapper, watchdog
from .coding_agent import ALLOWED_EXECUTABLES, NPM_ALLOWED
from .context_window import ContextWindow, read_page
from .model import ModelClient, ModelError, ModelMessage
from .native_tools import (
    Action,
    ActionDeclaration,
    DecisionRule,
    context_page_action,
    run_decision,
)
from .repo_tools import READ_DEFAULT_LINES, read_text_page

SKIP_DIRS = {
    ".git",
    ".forgel",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    ".pytest_cache",
}
SAFE_ENV_KEYS = {
    "PATH",
    "HOME",
    "LANG",
    "LC_ALL",
    "TMPDIR",
    "TERM",
    "SHELL",
    "SYSTEMROOT",
    "COMSPEC",
}
INVALID_EXIT_CODES = {124, 125, 126, 127, 137}
REPO_INIT_DECISION = "done"

SYSTEM_PROMPT = """You initialize one repository for a project.

Your job is to establish the command or commands that run this repository's
test suite, and to prove that they run. You may inspect files, run commands,
and, only for a new repository, write files. You never write to an existing
repository and never touch git.

Rules:
- Determine the stack from the repository and the project. For a new
  repository without a test setup, create the minimal configuration and an
  empty test set, then run the test command with that empty set. For an
  existing repository, use the command it already has; do not create a new
  test framework or rewrite its setup.
- Run every command you intend to report. A command is valid when the process
  starts and returns, whatever its exit code: tests may be absent or failing.
  A missing executable or a command stopped as hung is not valid.
- Prefer one command that runs the whole suite. If several commands are
  needed, return them in execution order.
- If no command can be established, report an empty list.

Reply with exactly one JSON object per turn:
{"action": "list_files", "path": "."}
{"action": "read_file", "path": "relative/path"}
{"action": "write_file", "path": "relative/path", "content": "..."}
{"action": "run", "command": ["command", "arg"]}
{"action": "done", "test": ["command string", "another command"]}
{"action": "fail"}

On done, list only commands you actually ran and that were valid. Return JSON
only; do not emit tool-call markup or prose.
"""

NATIVE_SYSTEM_PROMPT = """You initialize one repository for a project.

Your job is to establish the command or commands that run this repository's
test suite, and to prove that they run. You may inspect files, run commands,
and, only for a new repository, write files. You never write to an existing
repository and never touch git.

Rules:
- Determine the stack from the repository and the project. For a new
  repository without a test setup, create the minimal configuration and an
  empty test set, then run the test command with that empty set. For an
  existing repository, use the command it already has; do not create a new
  test framework or rewrite its setup.
- Run every command you intend to report. A command is valid when the process
  starts and returns, whatever its exit code: tests may be absent or failing.
  A missing executable or a command stopped as hung is not valid.
- Prefer one command that runs the whole suite. If several commands are
  needed, return them in execution order.
- If no command can be established, report an empty list.

The actions allowed at this stage are declared natively: call the provided
inspection, write, run and completion actions. On done, list only commands you
actually ran and that were valid. Never write an action as text and never emit
tool-call markup.
"""


def _text_schema(description: str) -> dict[str, Any]:
    return {"type": "string", "description": description}


def repo_init_declaration() -> ActionDeclaration:
    """The actions the repository-init role may take in its stage.

    Inspecting files, writing a new repository's setup, running allowed
    commands and reporting the test gate; no action of another role's stage
    is offered.
    """

    return ActionDeclaration(
        [
            Action(
                "list_files",
                "List the files of the repository; read-only.",
                {},
            ),
            Action(
                "read_file",
                "Read one text file of the repository; read-only.",
                {
                    "path": _text_schema(
                        "The file path relative to the repository."
                    ),
                    "offset": {
                        "type": "integer",
                        "description": "The first line to read, starting at 1.",
                    },
                    "limit": {
                        "type": "integer",
                        "description": "How many lines to read.",
                    },
                    "page": {
                        "type": "integer",
                        "description": (
                            "The page of the read range to return, "
                            "starting at 1."
                        ),
                    },
                },
                ["path"],
            ),
            Action(
                "write_file",
                "Create or overwrite one file; allowed only for a new "
                "repository.",
                {
                    "path": _text_schema(
                        "The file path relative to the repository."
                    ),
                    "content": _text_schema("The complete file content."),
                },
                ["path", "content"],
            ),
            Action(
                "run",
                "Run one allowed command in the repository and return its "
                "output.",
                {
                    "command": {
                        "type": "array",
                        "description": "The command and its arguments.",
                        "items": {"type": "string"},
                    },
                },
                ["command"],
            ),
            context_page_action(),
            Action(
                "done",
                "Finish repository initialization with the test commands that "
                "were run and are valid.",
                {
                    "test": {
                        "type": "array",
                        "description": (
                            "The test commands, in execution order, that were "
                            "run and are valid."
                        ),
                        "items": {"type": "string"},
                    },
                },
                ["test"],
                decision=True,
            ),
            Action(
                "fail",
                "Report that no test gate can be established for this "
                "repository.",
                {},
                decision=True,
            ),
        ]
    )


class RepoInitError(RuntimeError):
    """The repository test gate could not be established."""


def _native_supported(client: Any) -> bool:
    return bool(getattr(client, "supports_tools", False)) and callable(
        getattr(client, "complete_with_tools", None)
    )


def _missing_required(
    declaration: ActionDeclaration,
    name: str,
    arguments: Mapping[str, Any],
) -> str:
    action = next(
        (item for item in declaration.actions if item.name == name), None
    )
    if action is None:
        return (
            f"unknown action {name!r}; available actions: "
            + ", ".join(declaration.names)
        )
    for required in action.required:
        if required not in arguments or arguments[required] is None:
            return f"missing required input {required!r} for {name!r}"
    return ""


class RepoInitAgent:
    def __init__(
        self,
        client: ModelClient | None,
        model: str = "",
        log: Callable[[str], None] = print,
        outputs: command_output.CommandOutputStore | None = None,
    ) -> None:
        self.client = client
        self.model = model
        self.log = log
        self.outputs = outputs
        self._valid: set[str] = set()
        self._observations = ContextWindow([])

    def commands(
        self,
        repo: Path,
        repo_id: str,
        *,
        allow_write: bool,
        preset: str = "",
    ) -> list[str]:
        if self.client is None:
            return []
        self._valid = set()
        self._observations = ContextWindow([])
        repo = repo.resolve()
        if not repo.is_dir():
            return []
        native = _native_supported(self.client)
        declaration = repo_init_declaration()
        messages = [
            ModelMessage(
                "system", NATIVE_SYSTEM_PROMPT if native else SYSTEM_PROMPT
            ),
            ModelMessage(
                "user",
                self._task_prompt(
                    repo, repo_id, allow_write, preset
                ),
            ),
        ]

        def from_call(
            name: str, arguments: Mapping[str, Any]
        ) -> tuple[list[str] | None, str]:
            if name == "fail":
                return [], ""
            if name != REPO_INIT_DECISION:
                return None, f"unknown action {name!r}"
            if "test" not in arguments or arguments.get("test") is None:
                return None, "missing required input 'test' for 'done'"
            reported = arguments.get("test")
            if not isinstance(reported, list):
                return None, "done needs a list of test commands"
            return self._accepted(reported), ""

        def from_text(_raw: str) -> tuple[list[str] | None, str]:
            return None, (
                "Return exactly one JSON action object with an action "
                "from the declared actions."
            )

        def dispatch(
            name: str, arguments: Mapping[str, Any]
        ) -> str:
            missing = _missing_required(declaration, name, arguments)
            if missing:
                return f"call failed: {missing}"
            if name == "context_page":
                return read_page(
                    self._observations,
                    arguments.get("key"),
                    arguments.get("page"),
                    label="observation",
                )
            return self._execute(
                repo, {"action": name, **dict(arguments)}, allow_write=allow_write
            )

        try:
            accepted = run_decision(
                self.client,
                messages,
                declaration,
                DecisionRule(from_call=from_call, from_text=from_text),
                dispatch,
                model=self.model or None,
            )
        except ModelError as exc:
            self.log(f"[init] {repo_id}: model failed: {exc}")
            return []
        return list(accepted)

    def _accepted(self, reported: list[Any]) -> list[str]:
        accepted: list[str] = []
        for item in reported:
            text = str(item).strip()
            if not text:
                continue
            try:
                argv = shlex.split(text)
            except ValueError:
                continue
            key = shlex.join(argv)
            if key in self._valid and key not in accepted:
                accepted.append(key)
        return accepted

    def _task_prompt(
        self,
        repo: Path,
        repo_id: str,
        allow_write: bool,
        preset: str,
    ) -> str:
        tree = self._observations.store(
            f"repository listing: {repo_id}", self._tree(repo)
        )
        return (
            f"Repository: {repo_id} at {repo}\n"
            f"New repository: {'yes' if allow_write else 'no'}\n"
            f"Preset: {preset or 'none'}\n"
            f"Writable: {'yes' if allow_write else 'no'}\n\n"
            "Files:\n"
            f"{tree}\n\n"
            "Establish and run the test command or commands now."
        )

    def _tree(self, repo: Path) -> str:
        paths: list[str] = []
        for root, dirs, files in os.walk(repo):
            dirs[:] = sorted(
                name for name in dirs if name not in SKIP_DIRS
            )
            for name in sorted(files):
                path = Path(root) / name
                try:
                    relative = path.relative_to(repo).as_posix()
                except ValueError:
                    continue
                if relative == "docs/program" or relative.startswith(
                    "docs/program/"
                ):
                    continue
                if (
                    name.startswith(".env")
                    or name in {"id_rsa", "id_ed25519"}
                    or name.endswith((".pem", ".key", ".pyc", ".sqlite3",
                                      ".sqlite"))
                ):
                    continue
                paths.append(relative)
        return "\n".join(paths) or "(empty)"

    def _execute(
        self,
        repo: Path,
        action: Mapping[str, Any],
        *,
        allow_write: bool,
    ) -> str:
        kind = str(action.get("action") or "").strip()
        try:
            if kind == "list_files":
                return self._observations.store(
                    "repository listing", self._tree(repo)
                )
            if kind == "read_file":
                path = self._path(repo, action.get("path"))
                if not path.is_file():
                    return f"file not found: {action.get('path')}"
                data = path.read_bytes()
                if b"\x00" in data:
                    return "binary file; not displayed"
                return read_text_page(
                    path,
                    action.get("offset", 1),
                    action.get("limit", READ_DEFAULT_LINES),
                    display=str(action.get("path") or ""),
                    page=action.get("page", 1),
                )
            if kind == "write_file":
                if not allow_write:
                    return "writing is not allowed for this repository"
                path = self._path(repo, action.get("path"))
                content = action.get("content")
                if not isinstance(content, str):
                    return "write_file needs a string content"
                raw = content.encode("utf-8")
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
                return (
                    "wrote "
                    + str(len(raw))
                    + " bytes to "
                    + path.relative_to(repo).as_posix()
                )
            if kind == "run":
                return self._run(repo, action)
            return f"unknown action: {kind}"
        except (OSError, ValueError) as exc:
            return f"error: {exc}"

    def _path(self, repo: Path, value: Any) -> Path:
        raw = str(value or "").strip()
        if not raw:
            raise ValueError("a path is required")
        path = (repo / raw).resolve()
        if path != repo and repo not in path.parents:
            raise ValueError("the path escapes the repository")
        if ".git" in path.relative_to(repo).parts:
            raise ValueError("the .git directory is not accessible")
        return path

    def _run(self, repo: Path, action: Mapping[str, Any]) -> str:
        command = action.get("command")
        if isinstance(command, str):
            command = shlex.split(command)
        if not isinstance(command, list) or not all(
            isinstance(item, str) for item in command
        ):
            return "run needs a command list"
        command = [str(item) for item in command if str(item).strip()]
        if not command:
            return "the command is empty"
        executable = Path(command[0]).name
        if (
            executable not in ALLOWED_EXECUTABLES
            and not executable.startswith("python")
        ):
            return f"command {executable!r} is not allowed"
        if executable in {"git", "docker"}:
            return f"command {executable!r} is not allowed during setup"
        if executable == "npm" and (
            len(command) < 2 or command[1] not in NPM_ALLOWED
        ):
            return "only npm test/run/install are allowed"
        if any(
            item in {"|", ">", ">>", "<", "&&", "||", ";"}
            for item in command
        ):
            return "shell operators are not allowed"
        env = {
            key: os.environ[key]
            for key in SAFE_ENV_KEYS
            if key in os.environ
        }
        run_command = command
        if test_wrapper.is_test_command(command):
            run_command, env = test_wrapper.wrap_local(command, env)
        code, text = watchdog.run_command(
            run_command,
            cwd=repo,
            env=env,
            context=watchdog.CallContext(
                kind="command",
                caller="repo setup",
                detail=shlex.join(command),
                cwd=str(repo),
            ),
            diagnoser=watchdog.diagnoser_from(
                self.client, self.model or None
            ),
            log=self.log,
            preserve=self.outputs,
        )
        output = text
        if code not in INVALID_EXIT_CODES:
            self._valid.add(shlex.join(command))
        return f"$ {shlex.join(command)}\n{output}"
