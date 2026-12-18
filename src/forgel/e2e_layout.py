"""Where a project's end-to-end tests live.

Two layouts are supported. When the control repository is combined with the
code repository, e2e tests live in a dedicated folder of that repository,
separate from product code. When the control repository is separate, or the
project started with several repositories, e2e tests live in their own
repository with the acceptance role.

The location follows the e2e setting: a project with e2e disabled has no e2e
repository or folder created for it. Enabling e2e creates the location.
"""

from __future__ import annotations

import re
import subprocess
from dataclasses import replace
from pathlib import Path
from typing import Any, Mapping

from . import __version__, git_ops, tasks
from .artifacts import write_text
from .config import Settings
from .environment import (
    Environment,
    EnvironmentError,
    environment_path,
    load_environment,
    parse_environment,
    render_environment,
)
from .layout import ProjectLayout
from .ledger import Ledger
from .program_manifest import (
    add_entry,
    entries,
    slugify_repo_id,
    write_program,
)
from .project_config import e2e_enabled

E2E_ID = "e2e"
E2E_ROLE = "acceptance"
E2E_FOLDER = "e2e"

_ENV_PREFIX = re.compile(r"^env\s+((?:[A-Za-z_][A-Za-z0-9_]*=\S+\s+)*)")
_DECLARATION_COMMIT = "Declare the end-to-end launch contract"


def e2e_entry(layout: ProjectLayout) -> dict[str, Any] | None:
    """The repository that owns e2e tests, when it is its own repository."""

    for entry in entries(layout):
        if str(entry["id"]) == E2E_ID or str(
            entry.get("role") or ""
        ) == E2E_ROLE:
            return entry
    return None


def combined_repository(layout: ProjectLayout) -> dict[str, Any] | None:
    """The repository that also holds the control state, if any.

    The project may have more than one product repository: the control state
    is combined with one of them, and the e2e folder lives in that one.
    """

    for entry in entries(layout):
        repo = layout.repo_path(str(entry["id"]))
        if layout.control.resolve() == repo.resolve():
            return entry
    return None


def e2e_path(layout: ProjectLayout) -> Path | None:
    """The repository or folder where e2e tests live, or ``None``."""

    entry = e2e_entry(layout)
    if entry is not None:
        return layout.repo_path(str(entry["id"]))
    combined = combined_repository(layout)
    if combined is not None:
        return layout.repo_path(str(combined["id"])) / layout.e2e_dir
    return None


def e2e_repository(layout: ProjectLayout) -> str:
    """The id of the repository that owns e2e tests, or ``""``."""

    entry = e2e_entry(layout)
    return str(entry["id"]) if entry is not None else ""


def e2e_location(layout: ProjectLayout) -> str:
    """A short statement every role can use to place e2e work."""

    entry = e2e_entry(layout)
    if entry is not None:
        return (
            f"repository {entry['id']} (role {entry.get('role') or E2E_ROLE})"
        )
    combined = combined_repository(layout)
    if combined is not None:
        return (
            f"the {layout.e2e_dir}/ folder of repository {combined['id']}, "
            "separate from product code"
        )
    return "no location yet; enabling e2e creates it"


def _acceptance_command(command: str) -> str:
    """The same command without the working repository's source path.

    The acceptance repository does not contain the working repository's
    sources, so a leading ``env`` assignment that points the interpreter at
    them is dropped. Every other assignment is kept as declared.
    """

    match = _ENV_PREFIX.match(command)
    if not match:
        return command
    rest = command[match.end():]
    assignments = [
        item
        for item in match.group(1).split()
        if not item.startswith("PYTHONPATH=")
    ]
    return " ".join(["env", *assignments, rest]) if assignments else rest


def _launch_declaration(environment: Environment) -> Environment:
    """The launch declaration the acceptance repository carries.

    It holds the declared e2e commands, the named scenarios each exposes, the
    requirements they state and the preparation step that installs the engine
    as an installed version, so the scenarios are aimed at that installation
    instead of the working repository's sources.
    """

    commands: list[str] = []
    for command in environment.e2e:
        adjusted = _acceptance_command(command)
        if adjusted not in commands:
            commands.append(adjusted)
    scenarios: dict[str, tuple[str, ...]] = {}
    for command, names in environment.e2e_scenarios:
        adjusted = _acceptance_command(command)
        if adjusted in commands and adjusted not in scenarios:
            scenarios[adjusted] = names
    return Environment(
        image=environment.image,
        build=environment.build,
        repo=E2E_ID,
        setup=(f"python -m pip install forgel=={__version__}",),
        e2e=tuple(commands),
        e2e_scenarios=tuple(scenarios.items()),
        e2e_requires=environment.e2e_requires,
        env=tuple(
            (name, value)
            for name, value in environment.env
            if name != "PYTHONPATH"
        ),
    )


def _clear_e2e_declarations(
    path: Path, environment: Environment
) -> None:
    """Stop the working repository's contract from declaring e2e runs."""

    if not (
        environment.e2e
        or environment.e2e_scenarios
        or environment.e2e_requires
    ):
        return
    write_text(
        path,
        render_environment(
            replace(
                environment,
                e2e=(),
                e2e_scenarios=(),
                e2e_requires=(),
            )
        ),
    )


def write_launch_declaration(
    layout: ProjectLayout,
    environment: Environment | None = None,
) -> Path | None:
    """Write the end-to-end launch declaration into the acceptance repository.

    The declaration that launches the scenarios lives where the scenarios
    live, so nothing is left declaring e2e runs in the working repository.
    Every other declaration of the working repository's contract stays as it
    is. Preparing the same project again leaves the single declaration the
    acceptance repository already holds. Returns the declaration's path, or
    ``None`` when the project has no separate acceptance repository or no
    environment contract to move.
    """

    entry = e2e_entry(layout)
    if entry is None:
        return None
    declaration = layout.repo_path(str(entry["id"])) / "environment.yaml"
    if environment is None:
        environment = load_environment(layout)
    if environment is None or not environment.e2e:
        return None
    if not declaration.is_file():
        write_text(
            declaration,
            render_environment(_launch_declaration(environment)),
        )
    elif not _declares_e2e(declaration):
        return None
    _clear_e2e_declarations(environment_path(layout), environment)
    _commit_declaration(declaration)
    return declaration


def _declares_e2e(declaration: Path) -> bool:
    """Whether the declaration already held declares e2e runs."""

    try:
        text = declaration.read_text(encoding="utf-8")
        environment = parse_environment(
            text, source=str(declaration), base=declaration.parent
        )
    except (OSError, EnvironmentError):
        return False
    return bool(environment.e2e)


def _commit_declaration(declaration: Path) -> None:
    try:
        git_ops.commit_paths(
            declaration.parent,
            [declaration.name],
            _DECLARATION_COMMIT,
        )
    except git_ops.GitOperationError:
        pass


def _init_repository(path: Path, project_name: str) -> None:
    path.mkdir(parents=True, exist_ok=True)
    write_text(
        path / "README.md",
        f"# {project_name} end-to-end tests\n\n"
        "This repository holds the project's real end-to-end verification.\n",
    )
    result = subprocess.run(
        ["git", "init", "-q", "-b", "main"],
        cwd=path,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise ValueError(
            "git init failed: "
            + (result.stderr or result.stdout).strip()
        )
    try:
        git_ops.commit_all(path, "Initialize e2e repository")
    except git_ops.GitOperationError as exc:
        raise ValueError(str(exc)) from exc


def _control_paths(
    layout: ProjectLayout, repo_id: str
) -> list[Path]:
    paths = [
        layout.control / "program.yaml",
        layout.artifact(f"docs/program/repos/{repo_id}.md"),
    ]
    if layout.is_linked:
        paths.append(layout.root / ".forgel" / "project.json")
    return paths


def ensure_e2e_location(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
) -> tuple[str, dict[str, Any] | None]:
    """Create the e2e repository or folder the project layout requires.

    Returns ``(kind, entry)``: ``disabled``, ``folder``, ``repository`` or
    ``existing``. Nothing is created while e2e is disabled.
    """

    layout = ProjectLayout.detect(str(project["workspace"]))
    if not e2e_enabled(layout.control):
        return "disabled", None
    existing = e2e_entry(layout)
    if existing is not None:
        layout.repo_path(str(existing["id"])).mkdir(
            parents=True, exist_ok=True
        )
        write_launch_declaration(layout)
        return "existing", existing
    combined = combined_repository(layout)
    if combined is not None:
        folder = layout.repo_path(str(combined["id"])) / layout.e2e_dir
        folder.mkdir(parents=True, exist_ok=True)
        return "folder", combined
    name = slugify_repo_id(str(project.get("name") or E2E_ID))
    if layout.is_linked:
        path = (layout.root.parent / f"{name}-{E2E_ID}").resolve()
    else:
        path = layout.repo_path(E2E_ID)
    if path.exists() and any(path.iterdir()):
        raise ValueError(f"e2e repository path is not empty: {path}")
    _init_repository(path, str(project.get("name") or E2E_ID))
    depends_on = [
        str(entry["id"])
        for entry in entries(layout)
        if str(entry["id"]) != E2E_ID
    ]
    entry = {
        "id": E2E_ID,
        "role": E2E_ROLE,
        "provider": "local",
        "url": "",
        "depends_on": depends_on,
    }
    if layout.is_linked:
        entry["path"] = str(path)
    entry = add_entry(layout, entry)
    write_program(
        layout,
        str(project.get("name") or ""),
        str(project.get("recipe_id") or ""),
    )
    write_text(
        layout.artifact(f"docs/program/repos/{E2E_ID}.md"),
        f"# Repository: {E2E_ID}\n\n"
        f"- Role: {E2E_ROLE}\n"
        "- Provider: local\n"
        "- URL: —\n"
        f"- Depends on: {', '.join(depends_on) or 'none'}\n",
    )
    tasks.commit_control(
        layout,
        f"Create e2e repository {E2E_ID}",
        _control_paths(layout, E2E_ID),
    )
    write_launch_declaration(layout)
    ledger.append_event(
        str(project["id"]),
        "repo_create",
        status="completed",
        payload={
            "repo": E2E_ID,
            "role": E2E_ROLE,
            "path": str(path),
        },
        generation=ledger.current_generation(str(project["id"])),
    )
    return "repository", entry
