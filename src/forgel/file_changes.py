"""Proposed file changes of one session request.

A request made in a session that would change the project's files does not
write them: the engine states each intended change as its own proposal. A
proposal names the file it changes, whether it is created, modified or deleted,
and the lines it adds and removes. Every proposal waits for the owner's own
decision, outlives the client, is decided once, and is applied exactly as it
was shown; deciding one change never applies another.

Nothing here talks to a model or a client. A proposal is built from the change
the session agent declared, kept beside the session record, and applied by the
engine after an explicit confirmation.
"""

from __future__ import annotations

import difflib
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping, Sequence

from .agent import _session_key, conversations_dir
from .artifacts import write_text

PENDING = "awaiting_confirmation"
ACCEPTED = "accepted"
REJECTED = "rejected"
SUPERSEDED = "superseded"
FAILED = "failed"

CREATED = "created"
MODIFIED = "modified"
DELETED = "deleted"

#: A decided proposal is kept for this many decisions, so a repeated decision
#: still reports its recorded outcome; older ones are dropped.
KEPT_DECISIONS = 20

SECRET_NAMES = {".env", "secrets.toml", "id_rsa", "id_ed25519"}
SECRET_SUFFIXES = (".pem", ".key", ".p12", ".pfx")
OFF_LIMITS = {".git", ".forgel"}


class ChangeError(ValueError):
    """A declared file change cannot become a proposal or be applied."""


@dataclass(frozen=True)
class FileChange:
    """One file of a proposal: what it is, and what it adds and removes."""

    path: str
    change: str
    base: str
    content: str
    added: tuple[str, ...] = ()
    removed: tuple[str, ...] = ()

    def view(self) -> dict[str, Any]:
        """The state a reviewer sees: the file, its nature and its lines."""

        return {
            "path": self.path,
            "change": self.change,
            "added": list(self.added),
            "removed": list(self.removed),
            "added_lines": len(self.added),
            "removed_lines": len(self.removed),
        }

    def record(self) -> dict[str, Any]:
        """The durable form: the base and the content that must be applied."""

        return {
            "path": self.path,
            "change": self.change,
            "base": self.base,
            "content": self.content,
        }

    @classmethod
    def from_record(cls, data: Mapping[str, Any]) -> "FileChange":
        path = str(data.get("path") or "")
        if not path:
            raise ChangeError("a recorded change has no path")
        base = str(data.get("base") or "")
        content = str(data.get("content") or "")
        added, removed = _diff(base, content if data.get("change") != DELETED else "")
        return cls(
            path=path,
            change=str(data.get("change") or MODIFIED),
            base=base,
            content=content,
            added=added,
            removed=removed,
        )


@dataclass(frozen=True)
class Proposal:
    """One reviewable file change of a session request."""

    id: str
    session: str
    request: str
    repo_id: str
    status: str
    lang: str
    created: str
    files: tuple[FileChange, ...]

    @property
    def pending(self) -> bool:
        return self.status == PENDING

    @property
    def added_lines(self) -> int:
        return sum(len(item.added) for item in self.files)

    @property
    def removed_lines(self) -> int:
        return sum(len(item.removed) for item in self.files)

    @property
    def paths(self) -> list[str]:
        return [item.path for item in self.files]

    def decided(self, status: str) -> "Proposal":
        return Proposal(
            id=self.id,
            session=self.session,
            request=self.request,
            repo_id=self.repo_id,
            status=status,
            lang=self.lang,
            created=self.created,
            files=self.files,
        )

    def view(self) -> dict[str, Any]:
        """What the session shows: the proposal and every affected file."""

        return {
            "proposal": self.id,
            "request": self.request,
            "repo": self.repo_id,
            "status": self.status,
            "files": [item.view() for item in self.files],
            "files_count": len(self.files),
            "added_lines": self.added_lines,
            "removed_lines": self.removed_lines,
        }

    def record(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "session": self.session,
            "request": self.request,
            "repo": self.repo_id,
            "status": self.status,
            "lang": self.lang,
            "created": self.created,
            "files": [item.record() for item in self.files],
        }

    @classmethod
    def from_record(cls, data: Mapping[str, Any]) -> "Proposal":
        files = [
            FileChange.from_record(item)
            for item in (data.get("files") or [])
            if isinstance(item, Mapping)
        ]
        proposal_id = str(data.get("id") or "")
        if not proposal_id:
            raise ChangeError("a recorded proposal has no id")
        return cls(
            id=proposal_id,
            session=str(data.get("session") or ""),
            request=str(data.get("request") or ""),
            repo_id=str(data.get("repo") or ""),
            status=str(data.get("status") or PENDING),
            lang=str(data.get("lang") or "en"),
            created=str(data.get("created") or ""),
            files=tuple(files),
        )


def _diff(base: str, content: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """The added and the removed lines between two versions of a file."""

    added: list[str] = []
    removed: list[str] = []
    for line in difflib.unified_diff(
        base.splitlines(), content.splitlines(), lineterm="", n=0
    ):
        if line.startswith(("+++", "---", "@@")):
            continue
        if line.startswith("+"):
            added.append(line[1:])
        elif line.startswith("-"):
            removed.append(line[1:])
    return tuple(added), tuple(removed)


def _repo_root(layout: Any, repo_id: str) -> Path:
    known = [str(item) for item in layout.repo_ids()]
    if not repo_id:
        repo_id = "main" if "main" in known else (known[0] if known else "")
    if repo_id not in known:
        raise ChangeError(
            f"unknown repository: {repo_id or '(none)'}"
        )
    return layout.repo_path(repo_id).resolve()


def repo_for(layout: Any, repo_id: str) -> tuple[str, Path]:
    """The repository a change belongs to and its root."""

    known = [str(item) for item in layout.repo_ids()]
    name = repo_id or ("main" if "main" in known else (known[0] if known else ""))
    return name, _repo_root(layout, name)


def _safe_path(root: Path, value: Any) -> tuple[Path, str]:
    if not isinstance(value, str) or not value.strip():
        raise ChangeError("every proposed file needs a path")
    relative = Path(value)
    if relative.is_absolute():
        raise ChangeError("a proposed path must be relative to the repository")
    candidate = (root / relative).resolve()
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise ChangeError(
            f"a proposed path may not leave the repository: {value}"
        ) from exc
    if any(part in OFF_LIMITS for part in relative.parts):
        raise ChangeError(
            f"the .git and .forgel directories are off-limits: {value}"
        )
    if relative.parts[:2] == ("docs", "program"):
        raise ChangeError(
            f"process artifacts under docs/program are not changed this way: "
            f"{value}"
        )
    name = candidate.name
    if (
        name in SECRET_NAMES
        or name.startswith(".env")
        or name.endswith(SECRET_SUFFIXES)
    ):
        raise ChangeError(f"a secret-looking file is not proposed: {value}")
    return candidate, candidate.relative_to(root).as_posix()


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ChangeError(
            f"only text files are proposed: {path.name} cannot be read"
        ) from exc


def plan_changes(
    repo_root: Path, changes: Sequence[Any]
) -> list[FileChange]:
    """Turn the agent's declared change into files with their natures and diffs.

    A file whose content would not change is not part of the proposal, so an
    unchanged declaration produces no proposal at all.
    """

    root = Path(repo_root).resolve()
    files: list[FileChange] = []
    seen: set[str] = set()
    for item in changes or []:
        if not isinstance(item, Mapping):
            raise ChangeError("every proposed file is an object with a path")
        path, relative = _safe_path(root, item.get("path"))
        if relative in seen:
            raise ChangeError(f"{relative} is proposed more than once")
        seen.add(relative)
        delete = bool(item.get("delete")) or str(
            item.get("change") or ""
        ).strip().lower() == DELETED
        exists = path.is_file()
        if delete:
            if not exists:
                raise ChangeError(
                    f"cannot delete {relative}: the file does not exist"
                )
            base = _read(path)
            files.append(
                FileChange(
                    path=relative,
                    change=DELETED,
                    base=base,
                    content="",
                    removed=tuple(base.splitlines()),
                )
            )
            continue
        content = item.get("content")
        if not isinstance(content, str):
            raise ChangeError(f"the change to {relative} needs its content")
        base = _read(path) if exists else ""
        if base == content:
            continue
        added, removed = _diff(base, content)
        files.append(
            FileChange(
                path=relative,
                change=MODIFIED if exists else CREATED,
                base=base,
                content=content,
                added=added,
                removed=removed,
            )
        )
    return files


def create_proposals(
    layout: Any,
    session: str,
    request: str,
    repo_id: str,
    changes: Sequence[Any],
    lang: str = "en",
    number: int = 1,
) -> list[Proposal]:
    """One proposal per file the request would change, in the declared order.

    An empty list means nothing would change. Each proposal carries its own id,
    so each change of the request is shown and decided on its own.
    """

    name, root = repo_for(layout, repo_id)
    files = plan_changes(root, changes)
    created = datetime.now(timezone.utc).isoformat(timespec="seconds")
    return [
        Proposal(
            id=f"p{number + index}",
            session=str(session),
            request=str(request),
            repo_id=name,
            status=PENDING,
            lang=lang,
            created=created,
            files=(item,),
        )
        for index, item in enumerate(files)
    ]


def refresh_proposal(proposal: Proposal, repo_root: Path) -> Proposal | None:
    """A fresh proposal for the same request against the current files."""

    files: list[FileChange] = []
    for item in proposal.files:
        path = (Path(repo_root) / item.path).resolve()
        base = _read(path) if path.is_file() else ""
        if base == item.content:
            continue
        added, removed = _diff(base, item.content)
        if not path.is_file():
            change = CREATED
        elif item.change == DELETED:
            change = DELETED
        else:
            change = MODIFIED
        files.append(
            FileChange(
                path=item.path,
                change=change,
                base=base,
                content=item.content,
                added=added,
                removed=removed,
            )
        )
    if not files:
        return None
    return Proposal(
        id=proposal.id,
        session=proposal.session,
        request=proposal.request,
        repo_id=proposal.repo_id,
        status=PENDING,
        lang=proposal.lang,
        created=proposal.created,
        files=tuple(files),
    )


def _state(repo_root: Path, item: FileChange) -> str:
    """What is actually in the file now, after an attempt to apply it."""

    path = Path(repo_root) / item.path
    if not path.is_file():
        return "deleted" if item.change == DELETED else "missing"
    try:
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return "unreadable"
    if item.change != DELETED and content == item.content:
        return "applied"
    if content == item.base:
        return "unchanged"
    return "other"


def apply_proposal(layout: Any, proposal: Proposal) -> dict[str, Any]:
    """Apply exactly the shown change, or nothing at all.

    Every file is checked against the content the proposal was built from
    first: when any of them changed since, nothing is written and the stale
    paths are reported. Then the files are written in the proposal's order; a
    failure stops the attempt and every file is reported as it actually is.
    """

    _, root = repo_for(layout, proposal.repo_id)
    stale = [
        item.path
        for item in proposal.files
        if (_read((root / item.path)) if (root / item.path).is_file() else "")
        != item.base
    ]
    if stale:
        return {"stale": stale, "applied": [], "failures": [], "files": []}
    applied: list[str] = []
    failures: list[dict[str, str]] = []
    for item in proposal.files:
        path = root / item.path
        try:
            if item.change == DELETED:
                path.unlink()
            else:
                write_text(path, item.content)
        except OSError as exc:
            failures.append({"path": item.path, "error": str(exc)})
            break
        applied.append(item.path)
    return {
        "stale": [],
        "applied": applied,
        "failures": failures,
        "files": [
            {
                "path": item.path,
                "change": item.change,
                "state": _state(root, item),
            }
            for item in proposal.files
        ],
    }


def describe(layout: Any, proposal: Proposal) -> list[dict[str, Any]]:
    """Every file of a proposal as it actually is now."""

    _, root = repo_for(layout, proposal.repo_id)
    return [
        {
            "path": item.path,
            "change": item.change,
            "state": _state(root, item),
        }
        for item in proposal.files
    ]


# --------------------------------------------------------------- durability


def store_path(layout: Any, session: str = "") -> Path:
    """Where a session's proposals live, beside its conversation record."""

    return conversations_dir(layout) / (
        f"{_session_key(session)}.proposals.json"
    )


def load_proposals(
    layout: Any, session: str = ""
) -> tuple[int, int, list[Proposal]]:
    """The recorded proposals of a session and the counters reached so far."""

    path = store_path(layout, session)
    if not path.exists():
        return 0, 0, []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return 0, 0, []
    if not isinstance(data, Mapping):
        return 0, 0, []
    proposals: list[Proposal] = []
    for item in data.get("proposals") or []:
        if not isinstance(item, Mapping):
            continue
        try:
            proposals.append(Proposal.from_record(item))
        except ChangeError:
            continue
    try:
        requests = max(0, int(data.get("requests") or 0))
    except (TypeError, ValueError):
        requests = 0
    try:
        total = max(0, int(data.get("proposals_total") or 0))
    except (TypeError, ValueError):
        total = 0
    return requests, total, proposals


def save_proposals(
    layout: Any,
    session: str,
    requests: int,
    total: int,
    proposals: Sequence[Proposal],
) -> None:
    """Keep the pending proposals and the most recent decisions."""

    pending = [item for item in proposals if item.pending]
    decided = [item for item in proposals if not item.pending]
    kept = pending + decided[-KEPT_DECISIONS:]
    data = {
        "version": 1,
        "requests": int(requests),
        "proposals_total": int(total),
        "proposals": [item.record() for item in kept],
    }
    write_text(
        store_path(layout, session),
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
    )
