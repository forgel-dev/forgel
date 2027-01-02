"""Keeps every model request inside the context window it addresses.

Every role of the engine turns a model answer into work through its model
client. Before a request leaves the engine it is measured against the context
window of the model it addresses, keeping room for the reply. Material that
does not fit is condensed before the request is sent: the request keeps the
role's instructions, the task or request it works on, the progress reached
and an account of what was shortened, how large it is and where the rest is
reached; oversized diffs, command output, transcripts, observations and
specifications are shortened to their head and their tail.

Nothing condensed away is lost. The full text is stored under a stable key
and any part of it is read with the ``context_page`` action every role
already has, so asking for a part never repeats the step that produced it.
The end of a long text is always shown or made reachable.

Fitting is not a gate: it never blocks, pauses, cancels or reworks work and
it introduces no duration budget, retry limit or retry counter. The role
simply continues from the condensed material. Only a request that cannot be
fitted at all fails, and that failure names the oversized part and its size
instead of surfacing a rejection from the model service.
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any, Mapping, Sequence

from . import settings as settings_store
from .context_window import CONTEXT_ACTION, PAGE_CHARS, remember
from .model import ModelError, ModelMessage
from .model_profiles import profile_for
from .tokens import count_tokens

# The shortest a shortened part keeps: the account of what was shortened and
# the head and the tail of the text it came from.
FLOOR_CHARS = 600
# The reply keeps at most a quarter of the window and at least this much.
MAX_REPLY_RESERVE = 200_000
MIN_REPLY_RESERVE = 256
# The first messages hold the role's instructions and the task or request it
# works on; they are shortened only when nothing else can be.
PROTECTED_MESSAGES = 2
# The share of the usable window the recent exchange may keep whole when the
# older progress of a session is compacted.
TAIL_SHARE = 0.5
# How many compacted progress previews the summary shows.
PREVIEW_HEAD = 3
PREVIEW_TAIL = 10
# Characters of the compacted material's end kept visible in the summary.
PREVIEW_TAIL_CHARS = 400
# Texts up to this size are counted once and reused across the requests of a
# session; a larger text is counted each time and never pinned in memory.
COUNT_CACHE_CHARS = 16_000


class RequestTooLarge(ModelError):
    """A request that cannot be fitted into its model's context window.

    The failure names the oversized part and how large it is, so a role never
    sees a bare rejection from the model service.
    """

    def __init__(
        self,
        part: str,
        tokens: int,
        limit: int,
        window: int,
        parts: Sequence[str] = (),
    ) -> None:
        self.part = part
        self.tokens = int(tokens)
        self.limit = int(limit)
        self.window = int(window)
        self.parts = tuple(parts)
        holdings = "; ".join(self.parts)
        super().__init__(
            "the request cannot be fitted into the context window of the "
            f"model: {part} is {self.tokens} tokens and only {self.limit} of "
            f"the {self.window}-token window is usable (the rest is kept for "
            "the reply)"
            + (f"; the request holds: {holdings}" if holdings else "")
        )


@lru_cache(maxsize=4096)
def _cached_tokens(text: str, model: str) -> int:
    return count_tokens(text, model)


def _content_tokens(text: str, model: str) -> int:
    if len(text) > COUNT_CACHE_CHARS:
        return count_tokens(text, model)
    return _cached_tokens(text, model)


def context_window_for(
    model: str = "",
    *,
    home: Path | str | None = None,
    control: Path | str | None = None,
    environ: Mapping[str, str] | None = None,
) -> int:
    """The context window of the model a request addresses.

    The model family's own window is the floor: a configured project window
    smaller than it is respected, a larger one never widens the family's.
    """

    profile = profile_for(model)
    configured: Any = None
    try:
        configured = settings_store.value(
            "models.context_window",
            home=home,
            control=control,
            environ=environ,
            default=None,
        )
    except settings_store.SettingsError:
        configured = None
    windows = [int(profile.context_window)]
    try:
        if configured:
            windows.append(int(configured))
    except (TypeError, ValueError):
        pass
    return max(1, min(windows))


def reply_reserve(window: int) -> int:
    """The room kept for the model's reply out of one window."""

    window = max(1, int(window))
    return min(MAX_REPLY_RESERVE, max(MIN_REPLY_RESERVE, window // 4))


def usable_tokens(window: int) -> int:
    """How much of one window a request may use."""

    window = max(1, int(window))
    return max(1, window - reply_reserve(window))


def message_tokens(message: Any, model: str = "") -> int:
    """The size of one message in tokens, conservatively counted."""

    total = _content_tokens(str(getattr(message, "content", "") or ""), model)
    total += 4
    for call in getattr(message, "tool_calls", ()) or ():
        total += _content_tokens(
            f"{getattr(call, 'name', '')} {getattr(call, 'arguments', '')}",
            model,
        )
        total += 4
    return total


def tools_tokens(
    tools: Sequence[Mapping[str, Any]] | None, model: str = ""
) -> int:
    if not tools:
        return 0
    try:
        text = json.dumps(
            [dict(tool) for tool in tools], ensure_ascii=False
        )
    except (TypeError, ValueError):
        text = str(tools)
    return _content_tokens(text, model)


def request_tokens(
    messages: Sequence[Any],
    model: str = "",
    tools: Sequence[Mapping[str, Any]] | None = None,
) -> int:
    """The full size of one request in tokens."""

    return sum(message_tokens(message, model) for message in messages) + (
        tools_tokens(tools, model)
    )


def _replace_content(message: Any, content: str) -> Any:
    if str(getattr(message, "content", "") or "") == content:
        return message
    return ModelMessage(
        role=str(getattr(message, "role", "") or ""),
        content=content,
        tool_calls=tuple(getattr(message, "tool_calls", ()) or ()),
        tool_call_id=str(getattr(message, "tool_call_id", "") or ""),
    )


def _part_name(message: Any, index: int) -> str:
    role = str(getattr(message, "role", "") or "message")
    if index == 0:
        return f"the {role} instructions sent first (message 1)"
    if index == 1:
        return f"the {role} task or request sent second (message 2)"
    return f"message {index + 1} ({role})"


def _shorten(text: str, target: int, part: str, key: str = "") -> str:
    """The text shortened to about ``target`` characters, tail included.

    The full text is stored under a stable key derived from its content; the
    shortening names how large the text is and how any part of it is read.
    """

    if len(text) <= target:
        return text
    if not key:
        key = remember(text, part)
    total = len(text)
    pages = max(1, (total + PAGE_CHARS - 1) // PAGE_CHARS)
    note = (
        f"\n[... {total} chars of {part} shortened for this request; "
        f"{pages} page(s). The full text stays stored as {key} and any part "
        "is read with "
        + CONTEXT_ACTION.replace("<item key>", key)
        + "; the tail is shown below ...]\n"
    )
    keep = max(0, target - len(note))
    head_len = keep // 2
    tail_len = keep - head_len
    head = text[:head_len] if head_len else ""
    tail = text[-tail_len:] if tail_len else ""
    return f"{head}{note}{tail}"


def _tail_start(
    roles: Sequence[str], counts: Sequence[int], limit: int
) -> int:
    """Where the recent exchange kept whole begins."""

    budget = max(1, int(limit * TAIL_SHARE))
    best: int | None = None
    running = 0
    for index in range(len(roles) - 1, PROTECTED_MESSAGES - 1, -1):
        running += counts[index]
        if running > budget:
            break
        if roles[index] == "user":
            best = index
    if best is not None:
        return best
    last = len(roles) - 1
    if last < PROTECTED_MESSAGES:
        return len(roles)
    if roles[last] == "tool":
        index = last
        while index > PROTECTED_MESSAGES and roles[index] == "tool":
            index -= 1
        if roles[index] == "assistant":
            # A tool result never travels without the call that produced it.
            return index
    return max(PROTECTED_MESSAGES, last)


def _collapsed_summary(removed: Sequence[Any], contents: Sequence[str]) -> str:
    """One message accounting for the compacted progress of a session."""

    total_chars = sum(len(content) for content in contents)
    previews: list[str] = []
    index_lines: list[str] = []
    for position, (message, content) in enumerate(zip(removed, contents), 1):
        role = str(getattr(message, "role", "") or "message")
        title = (
            f"message {position} ({role}) of the compacted part of this "
            "session"
        )
        key = remember(content, title) if content else ""
        preview = " ".join(content.split())[:110]
        previews.append(
            f"- [{position}] {role} ({len(content)} chars): {preview}"
        )
        index_lines.append(
            f"- [{position}] {role} ({len(content)} chars) — full text "
            f"stored as {key or '(empty)'}"
        )
    index_text = "\n".join(index_lines)
    index_key = (
        remember(index_text, "the index of the compacted part of this session")
        if index_text
        else ""
    )
    shown = previews
    if len(previews) > PREVIEW_HEAD + PREVIEW_TAIL:
        hidden = len(previews) - PREVIEW_HEAD - PREVIEW_TAIL
        shown = [
            *previews[:PREVIEW_HEAD],
            f"- ... {hidden} more message(s) of this session are compacted; "
            "every one of them is listed with its key in "
            f"{index_key}",
            *previews[-PREVIEW_TAIL:],
        ]
    source = next(
        (content for content in reversed(contents) if len(content) > 200),
        contents[-1] if contents else "",
    )
    tail = source[-PREVIEW_TAIL_CHARS:] if source else ""
    lines = [
        "## Earlier progress of this session (compacted)",
        "",
        f"{len(contents)} earlier message(s) of this session ({total_chars} "
        "chars) were compacted because they did not fit the context window of "
        "the model. The task or request you work on is the message before this "
        "one; continue from the progress below and do not repeat steps already "
        "completed. Nothing is lost: the full text of every compacted message "
        "stays stored, tail included, and any part is read with "
        + CONTEXT_ACTION
        + " using the key named for it.",
        "",
        "Progress reached, in order:",
        *shown,
        "",
    ]
    if index_key:
        lines.append(
            f"Every compacted message is listed, with its stored key, in "
            f"{index_key} ({len(index_text)} chars)."
        )
        lines.append("")
    if tail:
        lines.append("The end of the last compacted message reads:")
        lines.append(tail)
        lines.append("")
    lines.append(
        "[the material above is condensed; its full text stays stored and "
        "reachable]"
    )
    return "\n".join(lines)


def fit_messages(
    messages: Sequence[Any],
    *,
    model: str = "",
    tools: Sequence[Mapping[str, Any]] | None = None,
    window: int | None = None,
    usable: int | None = None,
) -> list[Any]:
    """The request, condensed to fit the window of the model it addresses.

    A request that already fits is returned unchanged. Material that does not
    fit is condensed: the older progress of a session is compacted into one
    summary message, and every oversized part is shortened to its head and its
    tail with an account of its size and the stored key of its full text. A
    request that cannot be fitted at all raises ``RequestTooLarge`` naming the
    oversized part and its size.
    """

    items = list(messages)
    resolved_window = int(window) if window else context_window_for(
        model, control=getattr(model, "control", None)
    )
    limit = int(usable) if usable else usable_tokens(resolved_window)
    base = tools_tokens(tools, model)
    contents = [str(getattr(message, "content", "") or "") for message in items]
    counts = [message_tokens(message, model) for message in items]
    total = sum(counts) + base
    if total <= limit:
        return items
    original = list(contents)
    fixed = [
        counts[index] - _content_tokens(contents[index], model)
        for index in range(len(items))
    ]

    # Older progress of the session is compacted into one summary message,
    # keeping the instructions, the request worked on and the recent tail.
    if len(items) > PROTECTED_MESSAGES + 1:
        roles = [str(getattr(message, "role", "") or "") for message in items]
        start = _tail_start(roles, counts, limit)
        if PROTECTED_MESSAGES < start < len(items):
            removed = items[PROTECTED_MESSAGES:start]
            removed_contents = contents[PROTECTED_MESSAGES:start]
            summary = _collapsed_summary(removed, removed_contents)
            summary_message = ModelMessage("user", summary)
            summary_count = message_tokens(summary_message, model)
            total -= sum(counts[PROTECTED_MESSAGES:start])
            total += summary_count
            items = [
                *items[:PROTECTED_MESSAGES],
                summary_message,
                *items[start:],
            ]
            contents = [
                *contents[:PROTECTED_MESSAGES],
                summary,
                *contents[start:],
            ]
            counts = [
                *counts[:PROTECTED_MESSAGES],
                summary_count,
                *counts[start:],
            ]
            original = [
                *original[:PROTECTED_MESSAGES],
                summary,
                *original[start:],
            ]
            fixed = [
                *fixed[:PROTECTED_MESSAGES],
                summary_count - _content_tokens(summary, model),
                *fixed[start:],
            ]

    # Every part that is still too large is shortened to its head and its
    # tail, the largest first; the instructions and the request go last.
    order = sorted(
        range(len(items)),
        key=lambda index: (
            index < PROTECTED_MESSAGES or index == len(items) - 1,
            -len(contents[index]),
        ),
    )
    keys: dict[int, str] = {}
    for index in order:
        if total <= limit:
            break
        if len(contents[index]) <= FLOOR_CHARS:
            continue
        part = _part_name(items[index], index)
        while total > limit and len(contents[index]) > FLOOR_CHARS:
            current = contents[index]
            content_count = max(1, counts[index] - fixed[index])
            chars_per_token = max(1.0, len(current) / content_count)
            excess = total - limit
            wanted = int(len(current) - excess * chars_per_token)
            target = max(FLOOR_CHARS, min(len(current) * 3 // 4, wanted))
            if target >= len(current):
                target = max(FLOOR_CHARS, len(current) // 2)
            if index not in keys:
                keys[index] = remember(original[index], part)
            shortened = _shorten(
                original[index], target, part, keys[index]
            )
            if len(shortened) >= len(current):
                break
            shortened_count = _content_tokens(shortened, model) + fixed[index]
            total += shortened_count - counts[index]
            contents[index] = shortened
            counts[index] = shortened_count
            items[index] = _replace_content(items[index], shortened)

    if total > limit:
        sized = sorted(
            (
                (counts[index], _part_name(items[index], index))
                for index in range(len(items))
            ),
            reverse=True,
        )
        failures = list(sized)
        if base:
            failures.append((base, "the tool definitions of this stage"))
        failures.sort(reverse=True)
        biggest = failures[0] if failures else (total, "the request")
        holdings = [
            f"{name} {tokens} tokens"
            for tokens, name in failures[:5]
        ]
        holdings.append(f"the request totals {total} tokens")
        raise RequestTooLarge(
            str(biggest[1]), int(biggest[0]), limit, resolved_window, holdings
        )
    return items
