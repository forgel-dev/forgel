"""Context budgeting and session handoff.

The runtime, not the model, owns the context window. A long task is split
into sessions: when the estimated prompt size approaches the budget, the run
writes durable state to a file and starts a new session from that state plus
the task. The model never has to guess token counts, warn about them or ask a
human: it simply continues from the handoff.

The estimate is deliberately conservative (about three characters per token)
and dependency-free. A real tokenizer belongs to the model plugin later.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Sequence

from .context_window import CONTEXT_ACTION, PAGE_CHARS, Item
from .tokens import count_tokens

DEFAULT_WINDOW = 1_000_000
# The working context is the model's advertised window, not a fraction of it.
# The reserve keeps room for the model's output; the conversation is handed
# off only when it reaches the usable size (800k for a 1M window).
WORKING_CONTEXT = 1_000_000
MAX_RESERVE = 200_000
COMPACT_AT = 1.0
KEEP_RECENT = 3
MAX_ACTION_LINES = 20
MAX_COMMAND_LINES = 10
STATE_CONTEXT_RATIO = 0.05
MAX_STATE_TOKENS_FALLBACK = 50_000


def estimate_tokens(text: str, model: str = "") -> int:
    return count_tokens(text, model)


def messages_tokens(messages: Sequence[Any], model: str = "") -> int:
    total = 0
    for message in messages:
        total += (
            count_tokens(str(getattr(message, "content", message)), model)
            + 4
        )
        for call in getattr(message, "tool_calls", ()) or ():
            total += count_tokens(
                f"{call.name} {call.arguments}", model
            )
    return total


@dataclass(frozen=True)
class ContextBudget:
    """A window, an output reserve and the compaction threshold."""

    window: int = DEFAULT_WINDOW
    reserve: int = MAX_RESERVE
    compact_at: float = COMPACT_AT

    @property
    def usable(self) -> int:
        return max(2_048, self.window - self.reserve)

    @property
    def threshold(self) -> int:
        return int(self.usable * self.compact_at)

    def usage(self, messages: Sequence[Any], model: str = "") -> int:
        return messages_tokens(messages, model)

    def should_compact(
        self, messages: Sequence[Any], model: str = ""
    ) -> bool:
        return self.usage(messages, model) >= self.threshold


def budget_for(window: int) -> ContextBudget:
    """A budget bounded by the working context, not the model's limit."""

    working = min(int(window), WORKING_CONTEXT) if window else WORKING_CONTEXT
    reserve = min(MAX_RESERVE, max(1_024, working // 4))
    return ContextBudget(window=working, reserve=reserve)


@dataclass
class SessionState:
    """Durable state handed from one session to the next."""

    task_id: str
    title: str
    session: int
    requirements: list[str] = field(default_factory=list)
    acceptance: list[str] = field(default_factory=list)
    constraints: list[str] = field(default_factory=list)
    assumptions: list[str] = field(default_factory=list)
    files_changed: list[str] = field(default_factory=list)
    actions: list[str] = field(default_factory=list)
    commands: list[dict[str, Any]] = field(default_factory=list)
    observations: list[str] = field(default_factory=list)
    status: str = "in progress"
    next_step: str = ""
    last_test_outcome: str = ""
    failing_check: str = ""

    def _observation_lines(self) -> str:
        """Recent observations, with a long one only as a bounded reference."""

        omitted = max(0, len(self.observations) - KEEP_RECENT)
        shown = self.observations[-KEEP_RECENT:]
        lines: list[str] = []
        for index, value in enumerate(shown, start=omitted + 1):
            text = str(value)
            if len(text) <= PAGE_CHARS:
                lines.append(f"- {text}")
                continue
            pages = Item(
                f"observation-{index}", "a long observation", text
            ).pages
            lines.append(
                f"- [long observation of {len(text)} chars, {pages} "
                "page(s), not copied into this state; the run record keeps "
                "it and any page is read with "
                + CONTEXT_ACTION.replace(
                    "<item key>", f"observation-{index}"
                )
                + "]"
            )
        if omitted:
            lines.append(
                f"- ... [{omitted} earlier observations omitted from this "
                "state; the run record keeps them]"
            )
        return "\n".join(lines) or "- none"

    def to_markdown(
        self,
        max_tokens: int | None = None,
        model: str = "",
    ) -> str:
        def bullets(
            values: Sequence[str],
            empty: str = "none",
            omitted: int = 0,
            what: str = "items",
        ) -> str:
            text = "\n".join(f"- {item}" for item in values)
            if omitted > 0:
                text += (
                    f"\n- ... [{omitted} earlier {what} omitted from this "
                    "state; the run record keeps them]"
                )
            return text or f"- {empty}"

        command_lines = (
            "\n".join(
                f"- `{item.get('command')}` -> exit {item.get('exit_code')}"
                for item in self.commands[-MAX_COMMAND_LINES:]
            )
            or "- none"
        )
        omitted_commands = max(0, len(self.commands) - MAX_COMMAND_LINES)
        if omitted_commands:
            command_lines += (
                f"\n- ... [{omitted_commands} earlier commands omitted from "
                "this state; the run record keeps them]"
            )
        observation_lines = self._observation_lines()
        action_values = self.actions[-MAX_ACTION_LINES:]
        omitted_actions = max(0, len(self.actions) - MAX_ACTION_LINES)
        text = f"""# Session State: {self.title}

- Task: `{self.task_id}`
- Session: {self.session}
- Status: {self.status}

## Goal

Continue the task in the repository. The repository on disk is the source of
truth; re-read files with read_file when needed.

## Requirements

{bullets(self.requirements)}

## Acceptance Criteria

{bullets(self.acceptance)}

## Constraints

{bullets(self.constraints)}

## Assumptions

{bullets(self.assumptions)}

## Files Changed

{bullets(self.files_changed)}

## Actions

{bullets(action_values, omitted=omitted_actions, what="actions")}

## Commands

{command_lines}

## Last Test Outcome

{self.last_test_outcome or 'not run'}

## Failing Check

{self.failing_check or 'none'}

## Recent Observations

{observation_lines}

## Next Step

{self.next_step or 'Continue from the current repository state and the changed files.'}
"""
        limit = (
            max_tokens
            if max_tokens and max_tokens > 0
            else MAX_STATE_TOKENS_FALLBACK
        )
        tokens = count_tokens(text, model)
        if tokens <= limit:
            return text
        # The state is a compact progress summary, not a transcript. Drop the
        # duplicated task sections first, then trim with an explicit notice.
        # A long observation is already only a bounded reference; keep that
        # reference so its pages stay reachable from the next session.
        compact_observations = "\n".join(
            line
            for line in observation_lines.splitlines()
            if line.startswith("- [long observation")
        ) or "- ... [omitted from this compact state; the run record keeps them]"
        compact = f"""# Session State: {self.title}

- Task: `{self.task_id}`
- Session: {self.session}
- Status: {self.status}

## Assumptions

{bullets(self.assumptions)}

## Files Changed

{bullets(self.files_changed)}

## Actions

{bullets(action_values, omitted=omitted_actions, what="actions")}

## Commands

{command_lines}

## Last Test Outcome

{self.last_test_outcome or 'not run'}

## Failing Check

{self.failing_check or 'none'}

## Recent Observations

{compact_observations}

## Next Step

{self.next_step or 'Continue from the current repository state and the changed files.'}
"""
        if count_tokens(compact, model) <= limit:
            return compact
        notice = (
            "\n\n... [state compacted to the context budget; "
            "re-read files with read_file]"
        )
        current = count_tokens(compact, model)
        allowed = max(0, int(len(compact) * limit / max(1, current)))
        allowed = max(0, allowed - len(notice))
        return compact[:allowed] + notice


def handoff_prompt(
    state: SessionState,
    max_tokens: int | None = None,
    model: str = "",
) -> str:
    """The user message that starts a new session."""

    return (
        "SESSION HANDOFF. A previous session of this task ran out of context. "
        "Continue from the durable state below; the repository on disk is the "
        "source of truth. Do not repeat work already reported as done.\n\n"
        + state.to_markdown(max_tokens=max_tokens, model=model)
        + "\n\nContinue with one JSON action."
    )
