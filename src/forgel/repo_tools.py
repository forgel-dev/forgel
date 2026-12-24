"""Read-only repository inspection for model-driven research."""

from __future__ import annotations

import fnmatch
import re
from pathlib import Path
from typing import Any, Mapping, Sequence

from .context_window import PAGE_CHARS
from .layout import ProjectLayout
from .web_tools import (
    MAX_SEARCH_RESULTS,
    DuckDuckGoProvider,
    ResearchProvider,
    WebError,
    format_search,
)

MAX_READ_CHARS = 200_000
MAX_LIST_ENTRIES = 200
MAX_SEARCH_RESULTS = 100
READ_DEFAULT_LINES = 2_000
READ_MAX_LINES = 5_000
RESEARCH_ACTIONS = {
    "list_files",
    "read_file",
    "search_files",
    "web_search",
    "web_fetch",
}
SKIP_PARTS = {
    ".git",
    ".forgel",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "dist",
    "build",
    ".next",
    "coverage",
}


class RepoActionError(ValueError):
    """A research action is invalid or leaves the repository."""


def _repo_id(
    repos: Sequence[Mapping[str, Any]], action: Mapping[str, Any]
) -> str:
    known = [str(entry["id"]) for entry in repos]
    requested = str(action.get("repo_id") or "").strip()
    if not requested:
        requested = "main" if "main" in known else (known[0] if known else "")
    if requested not in known:
        raise RepoActionError(f"unknown repository: {requested or '(none)'}")
    return requested


def _repo(
    layout: ProjectLayout,
    repos: Sequence[Mapping[str, Any]],
    action: Mapping[str, Any],
) -> Path:
    return layout.repo_path(_repo_id(repos, action)).resolve()


def _path(repo: Path, value: Any) -> Path:
    if not isinstance(value, str) or not value.strip():
        raise RepoActionError("a path is required")
    relative = Path(value)
    if relative.is_absolute():
        raise RepoActionError("absolute paths are not allowed")
    candidate = (repo / relative).resolve()
    try:
        candidate.relative_to(repo.resolve())
    except ValueError as exc:
        raise RepoActionError("path escapes the repository") from exc
    if any(part in {".git", ".forgel"} for part in relative.parts):
        raise RepoActionError(
            "the .git and .forgel directories are off-limits"
        )
    if relative.parts[:2] == ("docs", "program"):
        raise RepoActionError(
            "process artifacts under docs/program are not readable"
        )
    return candidate


def _read_range(
    path: Path,
    offset: Any = 1,
    limit: Any = READ_DEFAULT_LINES,
    display: str = "",
) -> tuple[str, list[str], int, int, int] | str:
    """Read the requested line range: text, lines, total, start and end."""

    name = display or path.name
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        return f"cannot read {name}: {exc}"
    all_lines = text.splitlines()
    total = len(all_lines)
    try:
        start = max(1, int(offset))
    except (TypeError, ValueError):
        start = 1
    try:
        count = max(1, min(int(limit), READ_MAX_LINES))
    except (TypeError, ValueError):
        count = READ_DEFAULT_LINES
    if total == 0:
        return f"{name}: empty file"
    if start > total:
        return f"{name}: {total} lines; offset {start} is past the end"
    end = min(total, start + count - 1)
    return name, all_lines, total, start, end


def _line_prefix(number: int) -> str:
    return f"{number:04d}| "


def read_text_range(
    path: Path,
    offset: Any = 1,
    limit: Any = READ_DEFAULT_LINES,
    display: str = "",
) -> str:
    """Read a line range whole, with numbering and a continuation hint.

    No character budget cuts a line: a long line is delivered in full. A
    caller that delivers content page by page uses ``read_text_page`` on the
    same range instead.
    """

    loaded = _read_range(path, offset, limit, display)
    if isinstance(loaded, str):
        return loaded
    name, all_lines, total, start, end = loaded
    numbered = [
        _line_prefix(number) + all_lines[number - 1]
        for number in range(start, end + 1)
    ]
    header = f"{name}: lines {start}-{end} of {total}"
    footer = ""
    if end < total:
        footer = (
            f"\n... use read_file with offset={end + 1} to continue"
        )
    return header + "\n" + "\n".join(numbered) + footer


def _text_pages(
    all_lines: Sequence[str], start: int, end: int
) -> list[tuple[list[str], int, int]]:
    """Split the numbered lines into pages of at most ``PAGE_CHARS``.

    A page boundary may fall inside a line; the continued part carries the
    line's number again so the numbering stays correct for the part delivered.
    """

    pages: list[tuple[list[str], int, int]] = []
    current: list[str] = []
    used = 0
    first = start
    last = start

    def flush() -> None:
        nonlocal current, used, first, last
        if current:
            pages.append((current, first, last))
            current = []
            used = 0

    for number in range(start, end + 1):
        line = all_lines[number - 1]
        prefix = _line_prefix(number)
        position = 0
        while True:
            separator = 1 if current else 0
            room = PAGE_CHARS - used - separator
            needed = len(prefix) + (1 if position < len(line) else 0)
            if room < needed:
                if current:
                    flush()
                    continue
                room = PAGE_CHARS
            available = max(1, room - len(prefix))
            if position >= len(line):
                chunk = ""
            else:
                chunk = line[position : position + available]
                position += len(chunk)
            if not current:
                first = number
            current.append(prefix + chunk)
            used += separator + len(prefix) + len(chunk)
            last = number
            if position >= len(line):
                break
            flush()
    flush()
    return pages or [([_line_prefix(start)], start, start)]


def read_text_page(
    path: Path,
    offset: Any = 1,
    limit: Any = READ_DEFAULT_LINES,
    display: str = "",
    page: Any = 1,
) -> str:
    """Read one page of a line range, whole when it fits one page.

    Every character of the range, including the end of a line longer than one
    page, is obtainable by following the continuation from page to page. No
    line is cut and no marker hides a remainder.
    """

    loaded = _read_range(path, offset, limit, display)
    if isinstance(loaded, str):
        return loaded
    name, all_lines, total, start, end = loaded
    pages = _text_pages(all_lines, start, end)
    try:
        wanted = max(1, int(page))
    except (TypeError, ValueError):
        wanted = 1
    count = len(pages)
    if wanted > count:
        return (
            f"{name}: page {wanted} is past the last page {count}; "
            f"lines {start}-{end} of {total} take {count} page(s)"
        )
    parts, first, last = pages[wanted - 1]
    header = f"{name}: lines {first}-{last} of {total}"
    if count > 1:
        header += f" (page {wanted} of {count})"
    footer = ""
    if wanted < count:
        footer = (
            f"\n... more exists: request page {wanted + 1} of {count} with "
            f"read_file (offset={start}, limit="
            f"{max(1, min(end - start + 1, READ_MAX_LINES))}, "
            f"page={wanted + 1})"
        )
    elif end < total:
        footer = (
            f"\n... more lines exist: use read_file with offset={end + 1} "
            f"to continue"
        )
    return header + "\n" + "\n".join(parts) + footer


_TOOL_FAILURE_MARKERS = (
    "error:",
    "file not found:",
    "not found:",
    "not a directory:",
    "invalid pattern:",
    "search_files needs",
    "web search failed:",
    "web fetch failed:",
)


def _action_target(action: Mapping[str, Any]) -> str:
    for key in ("path", "url", "query", "pattern"):
        value = str(action.get(key) or "").strip()
        if value:
            return value
    return str(action.get("action") or "")


def execute_repo_action(
    layout: ProjectLayout,
    repos: Sequence[Mapping[str, Any]],
    action: Mapping[str, Any],
    research: ResearchProvider | None = None,
    *,
    actor: str = "",
    stage: str = "",
    work: str = "",
    work_id: str = "",
    title: str = "",
) -> str:
    """Run one read-only research action and return an observation."""

    from . import preemption

    preemption.checkpoint()
    if actor:
        from . import activity

        with activity.action(
            layout,
            actor=actor,
            stage=stage or "research",
            action=str(action.get("action") or "research"),
            target=_action_target(action),
            work=work,
            work_id=work_id,
            title=title,
        ) as step:
            observation = _execute_repo_action(
                layout, repos, action, research
            )
            text = str(observation or "").strip()
            for marker in _TOOL_FAILURE_MARKERS:
                if text.startswith(marker):
                    step.finish(activity.STATE_FAILED, text[:500])
                    break
            preemption.checkpoint()
            return observation
    observation = _execute_repo_action(layout, repos, action, research)
    preemption.checkpoint()
    return observation


def _execute_repo_action(
    layout: ProjectLayout,
    repos: Sequence[Mapping[str, Any]],
    action: Mapping[str, Any],
    research: ResearchProvider | None = None,
) -> str:
    kind = str(action.get("action"))
    if kind in {"web_search", "web_fetch"}:
        provider: ResearchProvider = (
            research or DuckDuckGoProvider()
        )
        if kind == "web_search":
            query = str(action.get("query") or "").strip()
            if not query:
                raise RepoActionError("web_search needs a query")
            try:
                limit = int(
                    action.get("limit") or MAX_SEARCH_RESULTS
                )
            except (TypeError, ValueError):
                limit = MAX_SEARCH_RESULTS
            try:
                results = provider.search(
                    query,
                    limit=max(1, min(limit, MAX_SEARCH_RESULTS)),
                )
            except WebError as exc:
                return f"web search failed: {exc}"
            return format_search(query, results)
        url = str(action.get("url") or "").strip()
        if not url:
            raise RepoActionError("web_fetch needs a url")
        try:
            return provider.fetch(url)
        except WebError as exc:
            return f"web fetch failed: {exc}"
    repo = _repo(layout, repos, action)
    if kind == "list_files":
        path = _path(repo, action.get("path") or ".")
        if not path.exists():
            return f"not found: {action.get('path')}"
        if not path.is_dir():
            return f"not a directory: {action.get('path')}"
        lines: list[str] = []
        for item in sorted(path.rglob("*")):
            relative = item.relative_to(repo)
            if any(part in SKIP_PARTS for part in relative.parts):
                continue
            if relative.parts[:2] == ("docs", "program"):
                continue
            if item.name.endswith((".pyc", ".sqlite3", ".sqlite")):
                continue
            lines.append(
                relative.as_posix() + ("/" if item.is_dir() else "")
            )
            if len(lines) >= MAX_LIST_ENTRIES:
                lines.append("... [list truncated]")
                break
        return "\n".join(lines) or "(empty)"
    if kind == "search_files":
        pattern = str(action.get("pattern") or "").strip()
        if not pattern:
            return "search_files needs a pattern"
        if len(pattern) > 256:
            return "search pattern is too long"
        path = _path(repo, action.get("path") or ".")
        if not path.exists():
            return f"not found: {action.get('path')}"
        try:
            regex = re.compile(pattern)
        except re.error as exc:
            return f"invalid pattern: {exc}"
        glob = str(action.get("glob") or "").strip()
        files = [path] if path.is_file() else sorted(path.rglob("*"))
        matches: list[str] = []
        for item in files:
            if not item.is_file():
                continue
            relative = item.relative_to(repo)
            if any(part in SKIP_PARTS for part in relative.parts):
                continue
            if relative.parts[:2] == ("docs", "program"):
                continue
            if glob and not fnmatch.fnmatch(item.name, glob):
                continue
            if item.name.startswith(".env") or item.suffix in {
                ".pem",
                ".key",
            }:
                continue
            try:
                text = item.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            for number, line in enumerate(text.splitlines(), 1):
                if regex.search(line):
                    matches.append(
                        f"{relative.as_posix()}:{number}: {line[:300]}"
                    )
                    if len(matches) >= MAX_SEARCH_RESULTS:
                        matches.append("... [search truncated]")
                        break
            if len(matches) >= MAX_SEARCH_RESULTS:
                break
        return "\n".join(matches) or "no matches"
    if kind == "read_file":
        path = _path(repo, action.get("path"))
        if (
            path.name.startswith(".env")
            or path.name in {"id_rsa", "id_ed25519", "ledger.sqlite3"}
            or path.suffix in {".pem", ".key"}
        ):
            return "secret-like files are not readable"
        if not path.exists() or not path.is_file():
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
    raise RepoActionError(f"unknown action: {kind}")
