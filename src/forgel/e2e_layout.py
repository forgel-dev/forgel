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

import subprocess
from pathlib import Path
from typing import Any, Mapping

from . import git_ops, tasks
from .artifacts import write_text
from .config import Settings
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
# Combined layouts keep e2e tests in this dedicated folder. A non-standard
# location is not moved automatically: its commands may depend on the code
# repository, so a planned task must migrate it.
E2E_SOURCE_PATHS = (E2E_FOLDER,)


def e2e_entry(layout: ProjectLayout) -> dict[str, Any] | None:
    """The repository that owns e2e tests, when it is its own repository."""

    for entry in entries(layout):
        if str(entry["id"]) == E2E_ID or str(
            entry.get("role") or ""
        ) == E2E_ROLE:
            return entry
    return None


def combined_repository(layout: ProjectLayout) -> dict[str, Any] | None:
    """The one repository that also holds the control state, if any."""

    items = entries(layout)
    if len(items) != 1:
        return None
    entry = items[0]
    repo = layout.repo_path(str(entry["id"]))
    if layout.control.resolve() != repo.resolve():
        return None
    return entry


def e2e_path(layout: ProjectLayout) -> Path | None:
    """The repository or folder where e2e tests live, or ``None``."""

    entry = e2e_entry(layout)
    if entry is not None:
        return layout.repo_path(str(entry["id"]))
    combined = combined_repository(layout)
    if combined is not None:
        repo = layout.repo_path(str(combined["id"]))
        for relative in E2E_SOURCE_PATHS:
            candidate = repo / relative
            if candidate.exists():
                return candidate
        return repo / E2E_FOLDER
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
            f"the {E2E_FOLDER}/ folder of repository {combined['id']}, "
            "separate from product code"
        )
    return "no location yet; enabling e2e creates it"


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
        return "existing", existing
    combined = combined_repository(layout)
    if combined is not None:
        folder = layout.repo_path(str(combined["id"])) / E2E_FOLDER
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
