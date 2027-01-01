"""Paged context windows for every model turn.

A prompt is a window over a larger set of artifacts: the task record, its
specification, reports, the diff, the environment, the instructions, the
history. When an artifact does not fit, it is split into pages; the prompt
carries the manifest and as many first pages as fit, and the model asks for
any page it needs with a ``context_page`` action. Nothing is silently
truncated: the model always sees how much exists and can scroll to it.

The same mechanism serves every role that receives a context: the chat agent,
the controlling agent, the reviewer, the specification writer and the session
handoff. A role that supports actions handles ``context_page`` exactly like
its other read actions.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Iterable

PAGE_CHARS = 8_000

CONTEXT_ACTION = (
    '{"action": "context_page", "key": "<item key>", "page": <number>}'
)


@dataclass(frozen=True)
class Item:
    """One named artifact in the window."""

    key: str
    title: str
    text: str

    @property
    def pages(self) -> int:
        if not self.text:
            return 1
        return max(1, (len(self.text) + PAGE_CHARS - 1) // PAGE_CHARS)


def page_text(text: str, page: int, size: int = PAGE_CHARS) -> str:
    """One 1-based page of ``text``; an out-of-range page is an error."""

    if page < 1:
        raise ValueError("a page number starts at 1")
    total = max(1, (len(text) + size - 1) // size) if text else 1
    if page > total:
        raise ValueError(f"page {page} is outside 1..{total}")
    start = (page - 1) * size
    return text[start : start + size]


# Material condensed out of a model request stays stored here in full, under a
# key derived from its own content. Every role reaches it page by page through
# the context_page path it already uses: asking for a part never repeats the
# step that produced it.
_CONDENSED: dict[str, Item] = {}


def remember(text: str, title: str, key: str = "") -> str:
    """Store the full text of condensed material and return its key."""

    if not key:
        digest = hashlib.sha1(
            text.encode("utf-8", "replace")
        ).hexdigest()[:12]
        key = f"condensed-{digest}"
    if key not in _CONDENSED:
        _CONDENSED[key] = Item(key, title, text)
    return key


class ContextWindow:
    """A paged view over named artifacts."""

    def __init__(self, items: Iterable[Item]) -> None:
        self._items: dict[str, Item] = {}
        for item in items:
            self._items[item.key] = item

    def keys(self) -> list[str]:
        return list(self._items)

    def _item(self, key: str) -> Item | None:
        """The item named by ``key``, including stored condensed material."""

        item = self._items.get(key)
        if item is not None:
            return item
        return _CONDENSED.get(key)

    def manifest(self) -> str:
        lines = [
            "Paged context. Every item is available in full; nothing is "
            "truncated.",
        ]
        for key, item in self._items.items():
            lines.append(
                f"- {key} ({item.title}): {len(item.text)} chars, "
                f"{item.pages} page(s)"
            )
        lines.append(
            "Read any page with " + CONTEXT_ACTION + "."
        )
        return "\n".join(lines)

    def _paged_block(self, key: str, item: Item) -> str:
        """One item delivered whole, or as its first page and its tail page."""

        total = item.pages
        if total <= 1:
            body = item.text or "(empty)"
            return (
                f"### {key} — {item.title} "
                f"(page 1/1; {len(item.text)} chars, 1 page(s))\n{body}"
            )
        action = CONTEXT_ACTION.replace("<item key>", key)
        return (
            f"### {key} — {item.title} (page 1 of {total} and page "
            f"{total} of {total} — the tail; {len(item.text)} chars, "
            f"{total} page(s))\n"
            f"{page_text(item.text, 1)}\n"
            f"[page {total} of {total} — the tail]\n"
            f"{page_text(item.text, total)}\n"
            "[more output exists: request any page 1.."
            f"{total} with {action} instead of running the command again]"
        )

    def render(
        self,
        budget: int = 60_000,
        *,
        tails: Iterable[str] = (),
    ) -> str:
        """The first pages that fit, plus the manifest of everything.

        Items named in ``tails`` are delivered whole when they fit one page
        and otherwise as their first page and their tail page with the way
        to request every other page. They are always shown, so a required
        command output never disappears from the material.
        """

        tail_keys = set(tails)
        parts = [self.manifest(), ""]
        used = 0
        for key, item in self._items.items():
            if key in tail_keys:
                block = self._paged_block(key, item)
                parts.append(block)
                used += len(block)
                continue
            header = f"### {key} — {item.title} (page 1/{item.pages})"
            first = page_text(item.text, 1) if item.text else "(empty)"
            block = f"{header}\n{first}"
            if item.pages > 1:
                block += (
                    f"\n[page 1 of {item.pages}; read more with "
                    + CONTEXT_ACTION.replace("<item key>", key)
                    + "]"
                )
            if used + len(block) > budget and used > 0:
                parts.append(
                    f"### {key} — {item.title}: not shown yet "
                    f"({item.pages} page(s)); read page 1 with "
                    + CONTEXT_ACTION.replace("<item key>", key)
                )
                continue
            parts.append(block)
            used += len(block)
        return "\n\n".join(parts)

    def section(self, key: str) -> str:
        """One item's first and tail pages, with the way to every page."""

        item = self._item(key)
        if item is None:
            raise KeyError(
                f"unknown context {key!r}; known: "
                + ", ".join(self._items)
            )
        total = item.pages
        lines = [
            f"[{item.title}: {len(item.text)} chars, {total} page(s)]"
        ]
        if total == 1:
            lines.append(item.text or "(empty)")
            return "\n".join(lines)
        lines.append(f"[page 1 of {total}]")
        lines.append(page_text(item.text, 1))
        lines.append(f"[page {total} of {total} — the tail]")
        lines.append(page_text(item.text, total))
        lines.append(
            f"[more exists: read any page 1..{total} with "
            + CONTEXT_ACTION.replace("<item key>", key)
            + "]"
        )
        return "\n".join(lines)

    def read(self, key: str, page: int) -> str:
        item = self._item(key)
        if item is None:
            raise KeyError(
                f"unknown context {key!r}; known: "
                + ", ".join(self._items)
            )
        text = page_text(item.text, page)
        return (
            f"### {key} — {item.title} (page {page}/{item.pages})\n{text}"
        )

    def deliver(self, key: str, title: str, text: str) -> str:
        """Store one named observation and return it whole or page by page.

        Whole when it fits one page; otherwise its first page and its tail
        page with a manifest naming its full size, its page count and how
        to request any page.
        """

        item = Item(key, title, text)
        self._items[key] = item
        if item.pages <= 1:
            return text
        return self.section(key)

    def store(self, title: str, text: str, prefix: str = "obs") -> str:
        """Store an observation under the next free key and deliver it."""

        index = 1
        while f"{prefix}-{index}" in self._items:
            index += 1
        return self.deliver(f"{prefix}-{index}", title, text)

    def has(self, key: str) -> bool:
        return self._item(key) is not None


def read_page(
    window: ContextWindow, key: object, page: object, label: str = "context"
) -> str:
    """One requested page of a stored item, or an error naming the cause."""

    name = str(key or "").strip()
    if not name:
        return "error: context_page needs the key from the manifest"
    try:
        number = int(page)
    except (TypeError, ValueError):
        number = 0
    try:
        return window.read(name, number)
    except (KeyError, ValueError) as exc:
        return f"cannot read that {label} page: {exc}"
