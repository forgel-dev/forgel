"""Complete command output: pages and durable records of command output.

A command the engine runs delivers its complete output; nothing is cut down to
a leading or a trailing part. Output longer than one page stays obtainable in
full without running the command again: pages are numbered from 1, the last
page carries the tail, and all pages taken together are the complete text.

The complete output of a failed command — a non-zero exit, a command the
judge stopped, a command the sandbox refused — is preserved as an artifact of
the project, independent of the run and of the process that ran it. The
complete output of any command whose text is longer than one page is kept the
same way whether the command succeeded or failed, and is read page by page.
"""

from __future__ import annotations

import re
import secrets
import time
from pathlib import Path

from .context_window import PAGE_CHARS, page_text
from .layout import ProjectLayout

OUTPUT_DIR = "docs/program/command-output"
KEEP_ARTIFACTS = 200


def page_count(text: str, size: int = PAGE_CHARS) -> int:
    """How many pages ``text`` takes; an empty output is one page."""

    if not text:
        return 1
    return max(1, (len(text) + size - 1) // size)


def page(text: str, number: int, size: int = PAGE_CHARS) -> str:
    """One 1-based page of ``text``; its pages together are the whole text."""

    return page_text(text, number, size)


def render_page(
    text: str,
    number: int,
    size: int = PAGE_CHARS,
    *,
    source: str = "",
) -> str:
    """One page with a note naming the page, the total and the way to the rest."""

    total = page_count(text, size)
    body = page(text, number, size)
    header = (
        f"[page {number} of {total}; the complete output is "
        f"{len(text)} chars]"
    )
    lines = [header]
    if source:
        lines.append(f"[source: {source}]")
    lines.append(body)
    if number < total:
        lines.append(
            f"[more output exists: {total - number} page(s) remain and "
            f"page {total} carries the tail; request any page 1..{total} "
            "through the engine instead of running the command again]"
        )
    return "\n".join(lines)


def closing_part(text: str, size: int = PAGE_CHARS) -> str:
    """The part of ``text`` that carries its end.

    It is the whole text when it fits one page, and its tail page otherwise.
    """

    if not text:
        return ""
    total = page_count(text, size)
    if total <= 1:
        return text
    return page(text, total, size)


def tail_withheld(text: str, material: str, size: int = PAGE_CHARS) -> bool:
    """True when ``material`` lacks the closing part of ``text``."""

    ending = closing_part(text, size)
    return bool(ending) and ending not in material


def missing_tail_message(
    *,
    role: str,
    kind: str,
    command: str,
    exit_code: object,
    output: str,
    size: int = PAGE_CHARS,
) -> str:
    """Name the closing part of an output that did not reach a role."""

    total = page_count(output, size)
    if total > 1:
        return (
            f"missing tail: the complete output of {kind} `{command}` "
            f"(exit {exit_code}, {len(output)} chars, {total} page(s)) was "
            f"withheld from the {role}; tail page {total} of {total} is "
            "missing"
        )
    return (
        f"missing output: the complete output of {kind} `{command}` "
        f"(exit {exit_code}, {len(output)} chars) was withheld from the "
        f"{role}"
    )


def _slug(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug[:40] or "command"


class CommandOutputStore:
    """The preserved complete output of long and failed commands in a project."""

    def __init__(self, directory: Path) -> None:
        self.directory = Path(directory)

    @classmethod
    def for_layout(cls, layout: ProjectLayout) -> CommandOutputStore:
        return cls(layout.artifact(OUTPUT_DIR))

    def preserve(
        self,
        *,
        command: str,
        exit_code: int,
        output: str,
    ) -> Path | None:
        """Keep a command's complete output when it must outlive the run.

        A failed command always keeps its complete output; a successful
        command keeps it when the output is longer than one page. Returns the
        record's path, or ``None`` when a successful command's output fits one
        page and nothing is stored.
        """

        if exit_code == 0 and page_count(output) <= 1:
            return None
        self.directory.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
        stem = f"{stamp}-{_slug(command)}-exit{exit_code}"
        path = self.directory / f"{stem}.txt"
        if path.exists():
            path = self.directory / f"{stem}-{secrets.token_hex(3)}.txt"
        path.write_text(output, encoding="utf-8")
        self._prune()
        return path

    def artifacts(self) -> list[Path]:
        """Every preserved artifact of the project, oldest first."""

        if not self.directory.is_dir():
            return []
        return sorted(self.directory.glob("*.txt"))

    def latest(self) -> Path | None:
        items = self.artifacts()
        return items[-1] if items else None

    def _resolve(self, artifact: Path | str) -> Path:
        path = Path(artifact)
        return path if path.is_absolute() else self.directory / path

    def read(self, artifact: Path | str) -> str:
        """The complete preserved output of one command."""

        return self._resolve(artifact).read_text(encoding="utf-8")

    def pages(self, artifact: Path | str, size: int = PAGE_CHARS) -> int:
        return page_count(self.read(artifact), size)

    def page(
        self, artifact: Path | str, number: int, size: int = PAGE_CHARS
    ) -> str:
        return page(self.read(artifact), number, size)

    def render(
        self, artifact: Path | str, number: int, size: int = PAGE_CHARS
    ) -> str:
        path = self._resolve(artifact)
        return render_page(
            self.read(path), number, size, source=str(path)
        )

    def _prune(self) -> None:
        items = self.artifacts()
        excess = len(items) - KEEP_ARTIFACTS
        for old in items[: max(0, excess)]:
            try:
                old.unlink()
            except OSError:
                continue
