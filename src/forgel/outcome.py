"""Structured outcomes from the shared command router.

``forgel say`` must answer with the same decision the console and Telegram
get: an answer, a queued task, a plan or a control action. The router stays the
only dispatcher; this module observes one routed call and reports what it
became, so the client never grows a second dispatch table.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .chat import CommandRouter

ANSWER_COMMANDS = {"/start", "/help"}


@dataclass(frozen=True)
class Outcome:
    """One routed message: its kind, the reply text and its payload."""

    kind: str
    text: str
    payload: dict[str, Any] = field(default_factory=dict)
    # Whether the request could not be carried out.
    failed: bool = False


class _Recorder:
    """Remember the agent result that the router used for this message."""

    def __init__(self, agent: Any) -> None:
        self._agent = agent
        self.result: Any = None

    def __getattr__(self, name: str) -> Any:
        return getattr(self._agent, name)

    def handle(self, *args: Any, **kwargs: Any) -> Any:
        result = self._agent.handle(*args, **kwargs)
        self.result = result
        return result


def _message_outcome(
    router: CommandRouter, chat_id: int, text: str, actor: str
) -> Outcome:
    agent = router.agent
    recorder = _Recorder(agent) if agent is not None else None
    if recorder is not None:
        router.agent = recorder
    try:
        reply = router.handle(chat_id, text, actor)
    finally:
        router.agent = agent
    result = recorder.result if recorder is not None else None
    failed = bool(reply.failed) or (
        str(getattr(result, "kind", "")) == "error"
    )
    if result is None:
        return Outcome("answer", reply.text, {}, failed=failed)
    if result.kind in {"action", "actions"}:
        actions = list(result.actions or [])
        payload: dict[str, Any] = {"actions": actions}
        if getattr(result, "request", None):
            payload["request"] = result.request
        if (
            len(actions) == 1
            and str(actions[0].get("action") or "") == "plan"
        ):
            return Outcome("plan", reply.text, payload, failed=failed)
        return Outcome("action", reply.text, payload, failed=failed)
    if result.kind == "file_changes":
        return Outcome(
            "file_changes",
            reply.text,
            {
                "changes": list(result.changes or []),
                "repo": str(result.repo_id or ""),
            },
            failed=failed,
        )
    return Outcome("answer", reply.text, {}, failed=failed)


def handle_outcome(
    router: CommandRouter, chat_id: int, text: str, actor: str
) -> Outcome:
    """Route one message exactly like the console and report its kind."""

    raw = str(text or "")
    stripped = raw.strip()
    if not stripped:
        return Outcome("answer", "Send a command or a message. /help", {})
    if not stripped.startswith("/"):
        # A message reaches the work exactly as it was submitted.
        return _message_outcome(router, chat_id, raw, actor)
    command = stripped.partition(" ")[0].split("@", 1)[0].lower()
    reply = router.handle(chat_id, stripped, actor)
    if command == "/plan":
        return Outcome(
            "plan", reply.text, {"command": command}, failed=reply.failed
        )
    if command in ANSWER_COMMANDS:
        return Outcome(
            "answer", reply.text, {"command": command}, failed=reply.failed
        )
    return Outcome(
        "action", reply.text, {"command": command}, failed=reply.failed
    )
