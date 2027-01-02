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

Material condensed out of a model request is kept in the engine's own store,
so its full text stays reachable page by page by any role and after any
process ends. Only a bounded cache of small recent texts lives in memory; the
store is the record.
"""

from __future__ import annotations

import codecs
import hashlib
import json
import os
import re
import tempfile
import threading
from collections import OrderedDict
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Union

PAGE_CHARS = 8_000

CONTEXT_ACTION = (
    '{"action": "context_page", "key": "<item key>", "page": <number>}'
)

STORE_DIRNAME = "condensed"
KEY_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
# The bounded in-memory cache: a few small condensed texts for fast paging.
CACHE_ITEMS = 8
CACHE_CHARS = 1_000_000
CACHE_ITEM_CHARS = 200_000


@dataclass(frozen=True)
class Item:
    """One named artifact in the window."""

    key: str
    title: str
    text: str

    @property
    def chars(self) -> int:
        return len(self.text)

    @property
    def pages(self) -> int:
        if not self.text:
            return 1
        return max(1, (len(self.text) + PAGE_CHARS - 1) // PAGE_CHARS)

    def page(self, number: int) -> str:
        return page_text(self.text, number)


@dataclass(frozen=True)
class StoredItem:
    """A condensed text kept in the engine's store, read page by page."""

    key: str
    title: str
    chars: int
    path: Path

    @property
    def pages(self) -> int:
        if self.chars <= 0:
            return 1
        return max(1, (self.chars + PAGE_CHARS - 1) // PAGE_CHARS)

    def page(self, number: int) -> str:
        if number < 1:
            raise ValueError("a page number starts at 1")
        total = self.pages
        if number > total:
            raise ValueError(f"page {number} is outside 1..{total}")
        if self.chars <= 0:
            return ""
        start = (number - 1) * PAGE_CHARS
        return _stored_page(self.path, start, min(start + PAGE_CHARS, self.chars))


Paged = Union[Item, StoredItem]


def page_text(text: str, page: int, size: int = PAGE_CHARS) -> str:
    """One 1-based page of ``text``; an out-of-range page is an error."""

    if page < 1:
        raise ValueError("a page number starts at 1")
    total = max(1, (len(text) + size - 1) // size) if text else 1
    if page > total:
        raise ValueError(f"page {page} is outside 1..{total}")
    start = (page - 1) * size
    return text[start : start + size]


# The store of material condensed out of model requests ---------------------


def store_dir() -> Path:
    """The engine's store for condensed material."""

    from . import settings as settings_store

    return settings_store.current_home() / STORE_DIRNAME


def _store_path(key: str) -> Path | None:
    if not KEY_PATTERN.match(key):
        return None
    return store_dir() / f"{key}.txt"


def _write_stored(path: Path, key: str, title: str, text: str) -> bool:
    """Write one condensed text and its title whole; true when written."""

    header = (
        json.dumps(
            {"key": key, "title": title, "chars": len(text)},
            ensure_ascii=False,
        )
        + "\n"
    )
    temporary = ""
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        handle, temporary = tempfile.mkstemp(
            dir=str(path.parent), prefix=f".{key}.", suffix=".tmp"
        )
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            stream.write(header)
            stream.write(text)
        os.replace(temporary, path)
    except OSError:
        if temporary:
            try:
                os.unlink(temporary)
            except OSError:
                pass
        return False
    return True


def _stored_page(path: Path, start: int, end: int) -> str:
    """Characters ``start..end`` of a stored text, read without loading it."""

    pieces: list[str] = []
    position = 0
    decoder = codecs.getincrementaldecoder("utf-8")("replace")
    try:
        with path.open("rb") as stream:
            stream.readline()  # the header line
            while position < end:
                raw = stream.read(65_536)
                if not raw:
                    break
                text = decoder.decode(raw)
                if not text:
                    continue
                following = position + len(text)
                if following > start:
                    low = max(start, position) - position
                    high = min(end, following) - position
                    pieces.append(text[low:high])
                position = following
            tail = decoder.decode(b"", final=True)
            if tail:
                following = position + len(tail)
                if following > start:
                    low = max(start, position) - position
                    high = min(end, following) - position
                    pieces.append(tail[low:high])
    except OSError:
        return ""
    return "".join(pieces)


def _stored_item(key: str) -> StoredItem | None:
    path = _store_path(key)
    if path is None or not path.is_file():
        return None
    try:
        with path.open("r", encoding="utf-8") as stream:
            header = stream.readline()
        data = json.loads(header)
        if not isinstance(data, dict):
            return None
        chars = int(data.get("chars") or 0)
        title = str(data.get("title") or "condensed material")
    except (OSError, json.JSONDecodeError, TypeError, ValueError):
        return None
    return StoredItem(key=key, title=title, chars=max(0, chars), path=path)


# The bounded in-memory cache -------------------------------------------------

_CACHE: "OrderedDict[str, Item]" = OrderedDict()
_CACHE_CHARS = 0
_CACHE_LOCK = threading.Lock()


def _cache_get(key: str) -> Item | None:
    with _CACHE_LOCK:
        item = _CACHE.get(key)
        if item is not None:
            _CACHE.move_to_end(key)
        return item


def _cache_put(item: Item, *, max_item: int | None = CACHE_ITEM_CHARS) -> None:
    global _CACHE_CHARS

    if max_item is not None and len(item.text) > max_item:
        return
    with _CACHE_LOCK:
        if item.key in _CACHE:
            return
        _CACHE[item.key] = item
        _CACHE_CHARS += len(item.text)
        while _CACHE and len(_CACHE) > CACHE_ITEMS:
            _, old = _CACHE.popitem(last=False)
            _CACHE_CHARS -= len(old.text)
        while _CACHE and _CACHE_CHARS > CACHE_CHARS and len(_CACHE) > 1:
            _, old = _CACHE.popitem(last=False)
            _CACHE_CHARS -= len(old.text)
        if _CACHE_CHARS > CACHE_CHARS and len(_CACHE) == 1:
            if max_item is not None:
                _, old = _CACHE.popitem(last=False)
                _CACHE_CHARS -= len(old.text)


def remember(text: str, title: str, key: str = "") -> str:
    """Store the full text of condensed material and return its key.

    The text is kept in the engine's store under a key derived from its own
    content, so any role, any later request and any later process reach the
    same stored text. Small texts are also kept in the bounded in-memory
    cache; when the store cannot be written the text stays reachable for the
    lifetime of this process.
    """

    if not key:
        digest = hashlib.sha1(
            text.encode("utf-8", "replace")
        ).hexdigest()[:12]
        key = f"condensed-{digest}"
    path = _store_path(key)
    if path is not None:
        if not path.exists():
            _write_stored(path, key, title, text)
        if path.exists():
            _cache_put(Item(key, title, text))
            return key
    _cache_put(Item(key, title, text), max_item=None)
    return key


class ContextWindow:
    """A paged view over named artifacts."""

    def __init__(self, items: Iterable[Item]) -> None:
        self._items: dict[str, Item] = {}
        for item in items:
            self._items[item.key] = item

    def keys(self) -> list[str]:
        return list(self._items)

    def _item(self, key: str) -> Paged | None:
        """The item named by ``key``, including stored condensed material."""

        item = self._items.get(key)
        if item is not None:
            return item
        cached = _cache_get(key)
        if cached is not None:
            return cached
        return _stored_item(key)

    def manifest(self) -> str:
        lines = [
            "Paged context. Every item is available in full; nothing is "
            "truncated.",
        ]
        for key, item in self._items.items():
            lines.append(
                f"- {key} ({item.title}): {item.chars} chars, "
                f"{item.pages} page(s)"
            )
        lines.append(
            "Read any page with " + CONTEXT_ACTION + "."
        )
        return "\n".join(lines)

    def _paged_block(self, key: str, item: Paged) -> str:
        """One item delivered whole, or as its first page and its tail page."""

        total = item.pages
        if total <= 1:
            body = item.page(1) or "(empty)"
            return (
                f"### {key} — {item.title} "
                f"(page 1/1; {item.chars} chars, 1 page(s))\n{body}"
            )
        action = CONTEXT_ACTION.replace("<item key>", key)
        return (
            f"### {key} — {item.title} (page 1 of {total} and page "
            f"{total} of {total} — the tail; {item.chars} chars, "
            f"{total} page(s))\n"
            f"{item.page(1)}\n"
            f"[page {total} of {total} — the tail]\n"
            f"{item.page(total)}\n"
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
            first = item.page(1) if item.chars else "(empty)"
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
            f"[{item.title}: {item.chars} chars, {total} page(s)]"
        ]
        if total == 1:
            lines.append(item.page(1) or "(empty)")
            return "\n".join(lines)
        lines.append(f"[page 1 of {total}]")
        lines.append(item.page(1))
        lines.append(f"[page {total} of {total} — the tail]")
        lines.append(item.page(total))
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
        text = item.page(page)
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


def read_stored_page(
    key: object, page: object, label: str = "context"
) -> str:
    """One requested page of stored condensed material.

    A role without a window of its own reads the material condensed out of
    its request with this call; asking for a part never repeats the step that
    produced it.
    """

    return read_page(ContextWindow([]), key, page, label=label)
