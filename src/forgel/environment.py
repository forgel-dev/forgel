"""The project environment contract (``environment.yaml``).

An environment is a declarative project artifact (D-071, PLAN §7.13): a
container image or a build context, plus the commands Forgel runs. The core
never knows a language's test or e2e command; it reads this file and runs what
it says inside the project sandbox.

The file lives in the control repository (``program/environment.yaml`` for a
container project, the project root for a legacy one), or in the sole
repository of a brownfield project, where it is committed next to the code.
``build`` and ``services`` paths are relative to the file's own directory.
Commands run in the repository named by ``repo``; when it is omitted, the sole
repository is used, otherwise the project root. ``mounts`` lists sibling
repositories the commands need; the sandbox mounts them read-only, so a
repository's e2e can inspect the product without exposing the rest of the
project. ``env`` adds variables to every command, both in the sandbox and in
the local fallback.

Only a strict YAML subset is accepted: top-level ``key: value`` pairs, scalar
values, flow lists (``[a, b]``), block lists and one level of nested mapping
(for ``env``). That is the whole contract, so a richer document is a mistake
worth reporting, not silently ignoring.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import sys
import tempfile
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Mapping

from .layout import ProjectLayout
from .program_manifest import entries

FILENAME = "environment.yaml"
FIELDS = {
    "image",
    "build",
    "repo",
    "mounts",
    "services",
    "setup",
    "e2e",
    "e2e_scenarios",
    "e2e_requires",
    "env",
    "ports",
    "health",
}
COMMAND_FIELDS = ("setup", "e2e")
# Heavy tools the QA runner probes on the current machine. A browser is not
# listed: it is installable almost everywhere and the e2e command reports a
# missing browser itself.
E2E_REQUIREMENTS = {
    "ios-simulator",
    "android-emulator",
    "mobile-simulator",
    "docker",
}
REPO_NAME = re.compile(r"[A-Za-z0-9_-]{1,64}")
E2E_REPO_ID = "e2e"
ENV_NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,127}")
RESERVED_ENV = {"HOME", "TMPDIR"}
PYTHON_NAMES = {"python", "python3"}
ENV_ASSIGNMENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,127}=")


class EnvironmentError(ValueError):
    """The environment contract is malformed or inconsistent with the project."""


def mount_env_name(repo_id: str) -> str:
    """The environment variable that names a mounted sibling repository."""

    return "FORGEL_REPO_" + re.sub(r"[^A-Za-z0-9]", "_", repo_id).upper()


@dataclass(frozen=True)
class Environment:
    """A parsed environment contract."""

    image: str = ""
    build: str = ""
    repo: str = ""
    mounts: tuple[str, ...] = ()
    services: tuple[str, ...] = ()
    setup: tuple[str, ...] = ()
    e2e: tuple[str, ...] = ()
    e2e_scenarios: tuple[tuple[str, tuple[str, ...]], ...] = ()
    e2e_requires: tuple[str, ...] = ()
    env: tuple[tuple[str, str], ...] = ()
    ports: tuple[int, ...] = ()
    health: str = ""
    # The directory the contract was loaded from; build and services resolve
    # against it. Not part of the contract's value or identity.
    base: Path | None = field(default=None, compare=False, repr=False)

    @property
    def env_map(self) -> dict[str, str]:
        return dict(self.env)

    def scenarios(self, command: str) -> tuple[str, ...]:
        """The named scenarios one e2e command exposes, if it declares any."""

        return dict(self.e2e_scenarios).get(command, ())

    def commands(self, name: str) -> tuple[str, ...]:
        if name not in COMMAND_FIELDS:
            raise ValueError(f"unknown command field: {name}")
        return tuple(getattr(self, name))

    @property
    def has_commands(self) -> bool:
        return any(self.commands(name) for name in COMMAND_FIELDS)

    def repository(self, layout: ProjectLayout) -> str:
        """The repository the commands run in, or ``""`` for the project root."""

        if self.repo:
            return self.repo
        known = [entry["id"] for entry in entries(layout)]
        return known[0] if len(known) == 1 else ""

    def workdir(self, layout: ProjectLayout) -> Path:
        repo_id = self.repository(layout)
        return layout.repo_path(repo_id) if repo_id else layout.root

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {}
        if self.image:
            data["image"] = self.image
        if self.build:
            data["build"] = self.build
        if self.repo:
            data["repo"] = self.repo
        for key in (
            "mounts",
            "services",
            "setup",
            "e2e_requires",
        ):
            values = getattr(self, key)
            if values:
                data[key] = list(values)
        if self.e2e:
            data["e2e"] = list(self.e2e)
        if self.e2e_scenarios:
            data["e2e_scenarios"] = [
                f"{command} :: {', '.join(names)}"
                for command, names in self.e2e_scenarios
            ]
        if self.env:
            data["env"] = self.env_map
        if self.ports:
            data["ports"] = list(self.ports)
        if self.health:
            data["health"] = self.health
        return data


# --------------------------------------------------------------------- YAML


def _strip_comment(line: str) -> str:
    """Remove a trailing ``#`` comment, respecting quoted strings."""

    out: list[str] = []
    quote = ""
    index = 0
    while index < len(line):
        char = line[index]
        if quote:
            out.append(char)
            if char == "\\" and quote == '"' and index + 1 < len(line):
                out.append(line[index + 1])
                index += 2
                continue
            if char == quote:
                quote = ""
        elif char in "\"'":
            quote = char
            out.append(char)
        elif char == "#" and (not out or out[-1].isspace()):
            break
        else:
            out.append(char)
        index += 1
    return "".join(out).rstrip()


def _unquote(value: str, number: int) -> str:
    if value.startswith('"'):
        if len(value) < 2 or not value.endswith('"'):
            raise EnvironmentError(
                f"line {number}: unterminated double-quoted string"
            )
        try:
            return str(json.loads(value))
        except json.JSONDecodeError as exc:
            raise EnvironmentError(
                f"line {number}: invalid double-quoted string: {exc}"
            ) from exc
    if value.startswith("'"):
        if len(value) < 2 or not value.endswith("'"):
            raise EnvironmentError(
                f"line {number}: unterminated single-quoted string"
            )
        return value[1:-1].replace("''", "'")
    if value[:1] in "[{":
        raise EnvironmentError(
            f"line {number}: only scalar values and [a, b] lists are supported"
        )
    return value


def _flow_list(body: str, number: int) -> list[str]:
    items: list[str] = []
    current: list[str] = []
    quote = ""
    index = 0
    while index < len(body):
        char = body[index]
        if quote:
            current.append(char)
            if char == "\\" and quote == '"' and index + 1 < len(body):
                current.append(body[index + 1])
                index += 2
                continue
            if char == quote:
                quote = ""
        elif char in "\"'":
            quote = char
            current.append(char)
        elif char == ",":
            items.append("".join(current))
            current = []
        else:
            current.append(char)
        index += 1
    if quote:
        raise EnvironmentError(f"line {number}: unterminated quoted list item")
    items.append("".join(current))
    if items == [""]:
        return []
    return [_unquote(item.strip(), number) for item in items]


def _scalar(value: str, number: int) -> Any:
    value = value.strip()
    if not value:
        return ""
    if value.startswith("["):
        if not value.endswith("]"):
            raise EnvironmentError(f"line {number}: unterminated list")
        return _flow_list(value[1:-1], number)
    return _unquote(value, number)


def _split_key(line: str, number: int) -> tuple[str, str]:
    quote = ""
    index = 0
    while index < len(line):
        char = line[index]
        if quote:
            if char == "\\" and quote == '"':
                index += 2
                continue
            if char == quote:
                quote = ""
        elif char in "\"'":
            quote = char
        elif char == ":" and (
            index + 1 == len(line) or line[index + 1] in " \t"
        ):
            key = line[:index].strip()
            if not key or not all(part.isalnum() or part in "_-" for part in key):
                raise EnvironmentError(f"line {number}: invalid key {key!r}")
            return key, line[index + 1 :].strip()
        index += 1
    raise EnvironmentError(f"line {number}: expected 'key: value'")


def parse_yaml(text: str) -> dict[str, Any]:
    """Parse the strict YAML subset used by the environment contract."""

    lines = text.splitlines()
    data: dict[str, Any] = {}
    index = 0
    while index < len(lines):
        number = index + 1
        line = _strip_comment(lines[index])
        index += 1
        if not line.strip():
            continue
        if "\t" in line:
            raise EnvironmentError(f"line {number}: tabs are not allowed")
        if line[:1].isspace():
            raise EnvironmentError(f"line {number}: unexpected indentation")
        key, value = _split_key(line, number)
        if key in data:
            raise EnvironmentError(f"line {number}: duplicate key {key!r}")
        if value:
            data[key] = _scalar(value, number)
            continue
        items: list[Any] = []
        mapping: dict[str, Any] = {}
        indent: int | None = None
        is_map = False
        while index < len(lines):
            nested_number = index + 1
            nested = _strip_comment(lines[index])
            if not nested.strip():
                index += 1
                continue
            if not nested[:1].isspace():
                break
            if "\t" in nested:
                raise EnvironmentError(
                    f"line {nested_number}: tabs are not allowed"
                )
            stripped = nested.strip()
            current = len(nested) - len(nested.lstrip())
            if indent is None:
                indent = current
                is_map = not stripped.startswith("-")
            elif current != indent:
                raise EnvironmentError(
                    f"line {nested_number}: inconsistent indentation"
                )
            if is_map:
                nested_key, nested_value = _split_key(stripped, nested_number)
                if nested_key in mapping:
                    raise EnvironmentError(
                        f"line {nested_number}: duplicate key {nested_key!r}"
                    )
                if not nested_value:
                    raise EnvironmentError(
                        f"line {nested_number}: nested values must be scalar"
                    )
                mapping[nested_key] = _scalar(
                    nested_value, nested_number
                )
            else:
                if not stripped.startswith("-"):
                    raise EnvironmentError(
                        f"line {nested_number}: expected a '- item' list entry"
                    )
                item = stripped[1:].strip()
                if not item:
                    raise EnvironmentError(
                        f"line {nested_number}: empty list entry"
                    )
                items.append(_scalar(item, nested_number))
            index += 1
        data[key] = mapping if is_map else items
    return data


# ----------------------------------------------------------------- contract


def _string(data: dict[str, Any], key: str, source: str) -> str:
    value = data.get(key, "")
    if not isinstance(value, str):
        raise EnvironmentError(f"{source}: '{key}' must be a string")
    return value.strip()


def _strings(data: dict[str, Any], key: str, source: str) -> tuple[str, ...]:
    value = data.get(key, [])
    if isinstance(value, str):
        value = [value] if value.strip() else []
    if not isinstance(value, list):
        raise EnvironmentError(
            f"{source}: '{key}' must be a string or a list of strings"
        )
    items = [str(item).strip() for item in value]
    if any(not item for item in items):
        raise EnvironmentError(f"{source}: '{key}' contains an empty entry")
    return tuple(items)


def _e2e_entries(
    data: dict[str, Any], source: str
) -> tuple[tuple[str, ...], tuple[tuple[str, tuple[str, ...]], ...]]:
    """E2e commands and the named scenarios each of them can run alone.

    The contract lists a command in ``e2e`` and, when the command can run a
    subset of its work alone, names that subset in ``e2e_scenarios`` as
    ``<command> :: <name>,<name>``. A command without a line there is one
    whole unit; the audit always runs every command whole.
    """

    commands = _commands(data, "e2e", source)
    scenario_sets: list[tuple[str, tuple[str, ...]]] = []
    for item in _strings(data, "e2e_scenarios", source):
        command, separator, names = item.partition(" :: ")
        command = command.strip()
        if not separator or not command:
            raise EnvironmentError(
                f"{source}: 'e2e_scenarios' needs '<command> :: <name>,<name>'"
            )
        if command not in commands:
            raise EnvironmentError(
                f"{source}: 'e2e_scenarios' names an undeclared e2e command"
            )
        parsed = tuple(
            dict.fromkeys(
                name.strip()
                for name in names.split(",")
                if name.strip()
            )
        )
        if not parsed:
            raise EnvironmentError(
                f"{source}: 'e2e_scenarios' names no scenario for {command!r}"
            )
        scenario_sets.append((command, parsed))
    return commands, tuple(scenario_sets)


def _commands(data: dict[str, Any], key: str, source: str) -> tuple[str, ...]:
    commands = _strings(data, key, source)
    for command in commands:
        if "\x00" in command:
            raise EnvironmentError(f"{source}: '{key}' contains a NUL byte")
    return commands


def _project_path(value: str, key: str, source: str) -> str:
    if not value:
        return ""
    path = Path(value)
    if path.is_absolute():
        raise EnvironmentError(
            f"{source}: '{key}' must be relative to the contract directory"
        )
    if ".." in path.parts:
        raise EnvironmentError(
            f"{source}: '{key}' must not leave the contract directory"
        )
    return path.as_posix()


def _env_map(data: dict[str, Any], source: str) -> tuple[tuple[str, str], ...]:
    value = data.get("env", {})
    if value in ({}, []):
        return ()
    if not isinstance(value, dict):
        raise EnvironmentError(
            f"{source}: 'env' must be a mapping of NAME: value"
        )
    items: list[tuple[str, str]] = []
    for key, item in value.items():
        if not ENV_NAME.fullmatch(str(key)):
            raise EnvironmentError(f"{source}: invalid env name {key!r}")
        if key in RESERVED_ENV:
            raise EnvironmentError(
                f"{source}: env cannot override {key}; the sandbox sets it"
            )
        if not isinstance(item, str):
            raise EnvironmentError(
                f"{source}: env value for {key} must be a string"
            )
        if "\x00" in item:
            raise EnvironmentError(
                f"{source}: env value for {key} contains a NUL byte"
            )
        items.append((str(key), item))
    return tuple(items)


def _ports(data: dict[str, Any], source: str) -> tuple[int, ...]:
    value = data.get("ports", [])
    if isinstance(value, (int, str)):
        value = [value]
    if not isinstance(value, list):
        raise EnvironmentError(f"{source}: 'ports' must be an integer or a list")
    ports: list[int] = []
    for item in value:
        if isinstance(item, bool):
            raise EnvironmentError(f"{source}: 'ports' must contain integers")
        try:
            port = int(str(item).strip())
        except ValueError as exc:
            raise EnvironmentError(
                f"{source}: 'ports' must contain integers"
            ) from exc
        if not 1 <= port <= 65535:
            raise EnvironmentError(
                f"{source}: port {port} is outside 1..65535"
            )
        ports.append(port)
    return tuple(dict.fromkeys(ports))


def parse_environment(
    text: str, source: str = FILENAME, base: Path | None = None
) -> Environment:
    """Parse and validate an environment contract."""

    data = parse_yaml(text)
    unknown = sorted(set(data) - FIELDS)
    if unknown:
        raise EnvironmentError(
            f"{source}: unknown field(s): {', '.join(unknown)}"
        )
    image = _string(data, "image", source)
    build = _project_path(_string(data, "build", source), "build", source)
    if not image and not build:
        raise EnvironmentError(f"{source}: 'image' or 'build' is required")
    if image and build:
        raise EnvironmentError(
            f"{source}: set either 'image' or 'build', not both"
        )
    repo = _string(data, "repo", source)
    if repo and not REPO_NAME.fullmatch(repo):
        raise EnvironmentError(f"{source}: invalid 'repo' name {repo!r}")
    mounts = tuple(dict.fromkeys(_strings(data, "mounts", source)))
    for item in mounts:
        if not REPO_NAME.fullmatch(item):
            raise EnvironmentError(
                f"{source}: invalid repository id in 'mounts': {item!r}"
            )
        if item == repo:
            raise EnvironmentError(
                f"{source}: 'mounts' repeats the working repository {item!r}"
            )
    services = tuple(
        _project_path(path, "services", source)
        for path in _strings(data, "services", source)
    )
    ports = _ports(data, source)
    health = _string(data, "health", source)
    if health and not (
        health.startswith("/")
        or health.startswith("http://")
        or health.startswith("https://")
    ):
        raise EnvironmentError(
            f"{source}: 'health' must be a path or an http(s) URL"
        )
    e2e, e2e_scenarios = _e2e_entries(data, source)
    e2e_requires = tuple(
        dict.fromkeys(_strings(data, "e2e_requires", source))
    )
    for item in e2e_requires:
        if item not in E2E_REQUIREMENTS:
            raise EnvironmentError(
                f"{source}: unknown e2e requirement {item!r}; expected "
                + ", ".join(sorted(E2E_REQUIREMENTS))
            )
    return Environment(
        image=image,
        build=build,
        repo=repo,
        mounts=mounts,
        services=services,
        setup=_commands(data, "setup", source),
        e2e=e2e,
        e2e_scenarios=e2e_scenarios,
        e2e_requires=e2e_requires,
        env=_env_map(data, source),
        ports=ports,
        health=health,
        base=base,
    )


def command_argv(command: str) -> list[str]:
    """Split a contract command for execution.

    A bare ``python`` or ``python3`` is resolved to the interpreter running
    Forgel, so a committed contract stays portable across hosts where only one
    of those names exists. The same holds when the interpreter is wrapped in
    ``env`` after its ``NAME=value`` assignments (``env PYTHONPATH=src python
    -m unittest``), which is how test commands set extra variables.
    """

    argv = shlex.split(command)
    if not argv:
        raise EnvironmentError("an empty command cannot be run")
    index = 0
    if Path(argv[0]).name == "env":
        index = 1
        while index < len(argv) and ENV_ASSIGNMENT.match(argv[index]):
            index += 1
        if index == len(argv):
            raise EnvironmentError("an env command needs a program to run")
    if Path(argv[index]).name in PYTHON_NAMES:
        argv[index] = sys.executable
    return argv


_PYTHON_SHIM: Path | None = None


def interpreter_shim() -> Path:
    """A directory where ``python`` and ``python3`` name this interpreter."""

    global _PYTHON_SHIM
    if _PYTHON_SHIM is not None:
        return _PYTHON_SHIM
    directory = Path(tempfile.mkdtemp(prefix="forgel-python-"))
    for name in ("python", "python3"):
        try:
            (directory / name).symlink_to(sys.executable)
        except OSError:
            continue
    _PYTHON_SHIM = directory
    return directory


def command_env(base: Mapping[str, str] | None = None) -> dict[str, str]:
    """The environment for a host command, with the interpreter discoverable.

    A check may wrap its command in a shell (``sh -c 'timeout 120 python ...'``).
    Resolving ``argv[0]`` cannot reach an interpreter named inside the script,
    so a shim directory holding ``python`` and ``python3`` is put on PATH.
    """

    env = dict(base if base is not None else os.environ)
    shim = interpreter_shim()
    env["PATH"] = str(shim) + os.pathsep + env.get("PATH", os.defpath)
    return env


def environment_path(layout: ProjectLayout) -> Path:
    """Where the contract lives: control, else the adopted working repo.

    A brownfield project commits its environment next to the code, not in the
    control repository. That stays true after the control state moves into a
    separate repository, and for a multi-repository project the adopted
    ``main`` repository is the one that carries it. The control repository
    still wins when both exist.
    """

    control = layout.control / FILENAME
    if control.is_file():
        return control
    if layout.is_linked:
        candidate = layout.repo_path("main") / FILENAME
        if candidate.is_file():
            return candidate
    known = entries(layout)
    if len(known) == 1:
        candidate = layout.repo_path(known[0]["id"]) / FILENAME
        if candidate.is_file():
            return candidate
    return control


def acceptance_repository(layout: ProjectLayout) -> str:
    """The id of the separate acceptance repository, or ``""``.

    A combined layout keeps its scenarios in the repository that owns the
    code, so it has no separate acceptance repository. The default template
    list names an ``e2e`` entry even when no repository exists; only an actual
    separate repository counts.
    """

    from .e2e_layout import e2e_entry

    if not layout.is_project:
        return ""
    entry = e2e_entry(layout)
    if entry is None:
        return ""
    repo_id = str(entry["id"])
    path = layout.repo_path(repo_id).resolve()
    if layout.is_linked and (
        layout.root.resolve() in path.parents
        and not (path / ".git").exists()
    ):
        return ""
    return repo_id


def _control_extracted(layout: ProjectLayout) -> bool:
    """Whether the project's control was extracted into another repository.

    Control extraction moves the control state out of a linked project's
    working repository; a container project starts with its control separate
    and a combined project keeps it in its working repository.
    """

    return (
        layout.is_linked
        and layout.control.resolve() != layout.root.resolve()
    )


def declared_acceptance(layout: ProjectLayout) -> str:
    """The acceptance repository whose launch declaration the project uses.

    A declaration held in the acceptance repository is the source whenever it
    exists, regardless of the project's layout. When control was extracted,
    the declaration was expected to move with the scenarios, so the
    acceptance repository is named even while its declaration is missing or
    unreadable and verification fails instead of falling back. A project
    whose control was never extracted and whose acceptance repository states
    no declaration keeps using its project environment contract.
    """

    acceptance_id = acceptance_repository(layout)
    if not acceptance_id:
        return ""
    declaration = layout.repo_path(acceptance_id) / FILENAME
    if declaration.is_file():
        return acceptance_id
    if _control_extracted(layout):
        return acceptance_id
    return ""


def declared_engine_version(environment: Environment) -> str:
    """The installed engine version the declaration prepares, or ``""``."""

    found: list[str] = []
    for command in environment.setup:
        try:
            argv = shlex.split(command)
        except ValueError:
            continue
        for token in argv:
            if not token.startswith("forgel=="):
                continue
            version = token.split("==", 1)[1].strip()
            if version and version not in found:
                found.append(version)
    if len(found) > 1:
        raise EnvironmentError(
            "the setup prepares more than one engine version: "
            + ", ".join(found)
        )
    return found[0] if found else ""


def verify_installed_engine(environment: Environment) -> str:
    """Check that the installed engine version named by the declaration runs.

    The launch declaration names the engine version its scenarios run against.
    Verification checks the installed distribution metadata for that version
    and fails when it is unavailable instead of accepting engine sources of a
    working repository. Returns the verified version.
    """

    target = declared_engine_version(environment)
    if not target:
        raise EnvironmentError(
            "the e2e launch declaration names no installed engine version; "
            "provide a setup step that installs it: "
            "python -m pip install forgel==<version>"
        )
    from . import engine_version, versions

    available = engine_version.installed_version()
    same = bool(available) and (
        versions.compare(available, target) == 0
        if versions.parse(available) is not None
        and versions.parse(target) is not None
        else available == target
    )
    if not same:
        raise EnvironmentError(
            f"the declared installed engine version {target} is unavailable "
            f"(installed engine version: {available or 'none'}); install "
            f"forgel=={target}; verification does not fall back to engine "
            "sources of a working repository"
        )
    return target


def load_e2e_environment(layout: ProjectLayout) -> Environment | None:
    """Read the launch declaration of the repository that owns the scenarios.

    When the e2e scenarios live in their own acceptance repository, that
    repository carries their launch declaration: the e2e commands, the named
    scenarios, the requirements those commands state and the installed engine
    version they target. The declaration is read solely from there whenever it
    exists; an unreadable one fails. When control was extracted and the
    declaration is missing, verification fails and states what must be
    provided instead of falling back to another repository. Without a separate
    acceptance repository, or for a project whose control was never extracted
    and whose acceptance repository states no declaration, the project contract
    stays the source as before.
    """

    acceptance_id = acceptance_repository(layout)
    if not acceptance_id:
        return load_environment(layout)
    from .project_config import e2e_enabled

    if not e2e_enabled(layout.control):
        return load_environment(layout)
    e2e_path = layout.repo_path(acceptance_id) / FILENAME
    if not e2e_path.is_file():
        if not declared_acceptance(layout):
            return load_environment(layout)
        raise EnvironmentError(
            f"the acceptance repository {acceptance_id!r} has no readable "
            f"e2e launch declaration ({e2e_path} is missing); provide "
            f"{FILENAME} there declaring the end-to-end commands, their named "
            "scenarios, the e2e requirements and the installed engine version "
            "the scenarios run against"
        )
    try:
        text = e2e_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise EnvironmentError(
            f"{e2e_path}: cannot read the acceptance repository's e2e launch "
            f"declaration: {exc}"
        ) from exc
    environment = parse_environment(
        text, source=str(e2e_path), base=e2e_path.parent
    )
    known = {entry["id"] for entry in entries(layout)}
    if environment.repo and environment.repo != acceptance_id:
        raise EnvironmentError(
            f"{e2e_path}: the launch declaration runs in repository "
            f"{environment.repo!r}; the scenarios live in the acceptance "
            f"repository {acceptance_id!r}"
        )
    if environment.repo and environment.repo not in known:
        raise EnvironmentError(
            f"{e2e_path}: the repository {environment.repo!r} is not in the project"
        )
    unknown_mounts = sorted(set(environment.mounts) - known)
    if unknown_mounts:
        raise EnvironmentError(
            f"{e2e_path}: unknown repository id(s) in 'mounts': "
            + ", ".join(unknown_mounts)
        )
    if not environment.repo:
        environment = replace(environment, repo=acceptance_id)
    if not environment.e2e:
        raise EnvironmentError(
            f"{e2e_path}: the acceptance repository's launch declaration "
            "declares no end-to-end commands; provide the e2e commands, their "
            "named scenarios and the installed engine version the scenarios "
            "run against"
        )
    if not declared_engine_version(environment):
        raise EnvironmentError(
            f"{e2e_path}: the acceptance repository's launch declaration names "
            "no installed engine version; add a setup step that installs it: "
            "python -m pip install forgel==<version>"
        )
    return environment


def load_environment(layout: ProjectLayout) -> Environment | None:
    """Read the project's environment contract, or ``None`` when absent.

    A malformed contract raises :class:`EnvironmentError`; it never falls back
    silently, because a broken environment must be visible in QA. The fallback
    is only for projects that do not define one yet.
    """

    path = environment_path(layout)
    if not path.is_file():
        return None
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise EnvironmentError(f"{path}: cannot read: {exc}") from exc
    environment = parse_environment(
        text, source=str(path), base=path.parent
    )
    known = {entry["id"] for entry in entries(layout)}
    repo_id = environment.repository(layout)
    if environment.repo and repo_id not in known:
        raise EnvironmentError(
            f"{path}: unknown repository {repo_id!r}; known: "
            + ", ".join(sorted(known))
        )
    unknown_mounts = sorted(set(environment.mounts) - known)
    if unknown_mounts:
        raise EnvironmentError(
            f"{path}: unknown repository id(s) in 'mounts': "
            + ", ".join(unknown_mounts)
        )
    base = path.parent
    if environment.build:
        target = base / environment.build
        if not target.exists():
            raise EnvironmentError(
                f"{path}: build path does not exist: {environment.build}"
            )
    for service in environment.services:
        if not (base / service).is_file():
            raise EnvironmentError(
                f"{path}: service file does not exist: {service}"
            )
    return environment


def render_environment(environment: Environment) -> str:
    """Render the contract in the canonical shape used by the templates."""

    data = environment.to_dict()
    lines = [
        "# environment.yaml — the project environment contract.",
        "# The core reads this file; it contains no language-specific logic.",
    ]
    for key in ("image", "build", "repo"):
        if key in data:
            lines.append(f"{key}: {data[key]}")
    for key in (
        "mounts",
        "services",
        "setup",
        "e2e",
        "e2e_scenarios",
        "e2e_requires",
    ):
        if key not in data:
            continue
        values = data[key]
        if len(values) == 1:
            lines.append(f"{key}: [{json.dumps(values[0])}]")
            continue
        lines.append(f"{key}:")
        lines.extend(f"  - {json.dumps(value)}" for value in values)
    if "env" in data:
        lines.append("env:")
        lines.extend(
            f"  {key}: {json.dumps(value)}"
            for key, value in data["env"].items()
        )
    if "ports" in data:
        lines.append("ports: [" + ", ".join(str(port) for port in data["ports"]) + "]")
    if "health" in data:
        lines.append(f"health: {json.dumps(data['health'])}")
    return "\n".join(lines) + "\n"
