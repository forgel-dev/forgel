"""The controlling agent: one operator for every stopped process.

The runtime has a one-way pipeline from the task statement to the release.
While nothing goes wrong it walks that pipeline directly. When any step
reports a finding, an execution or environment error, or a lack of
information, the deterministic ladders stop and this agent takes over: it
receives the whole situation and the runtime's operations, decides the next
step and keeps going until the work reaches its result.

Asking the owner is one of its operations, not a separate process. It is the
last resort, used only when the decision needs a product choice the owner
must make.
"""

from __future__ import annotations

import json
import shlex
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

from . import (
    activity,
    command_output,
    conversation as conversation_store,
    tasks,
    test_wrapper,
    transcripts,
    watchdog,
)
from .control_flow import CONTROLLER_OPERATIONS
from .config import Settings
from .context_window import CONTEXT_ACTION, ContextWindow, Item
from .environment import load_environment, render_environment
from .instructions import instruction_context
from .layout import ProjectLayout
from .ledger import Ledger
from .native_tools import Action, ActionDeclaration, ParsedAction
from .program_manifest import entries as manifest_entries
from .repo_tools import RepoActionError, execute_repo_action
from .runtime_model import process_model
from .model import (
    ModelClient,
    ModelError,
    ModelMessage,
    ModelUnavailable,
    cache_tokens,
    project_model_name,
)
from .model_output import json_objects, looks_like_tool_markup

OPERATIONS = CONTROLLER_OPERATIONS
# A release is a train that must reach its publication. A failed model call
# is not a decision. Retry a transport error a few times and only then report
# the model as unavailable. Do not replace this with an immediate stop: that
# parks every unreleased release on one transient call. This rule is
# architectural; do not revert it.
MAX_CONTROLLER_TRANSPORT_ERRORS = 3


class ControllerError(RuntimeError):
    """The controlling agent could not produce a usable decision."""


class ControllerOperationRefused(ControllerError, ValueError):
    """The controlling agent named an operation not offered at this stop."""

    def __init__(
        self,
        operation: str,
        *,
        stage: str = "",
        message: str = "",
    ) -> None:
        self.operation = str(operation)
        self.stage = str(stage)
        if not message:
            if self.stage:
                message = (
                    f"operation {self.operation!r} is not offered at "
                    f"{self.stage}; refused"
                )
            else:
                message = (
                    f"unknown controller operation {self.operation!r}; "
                    "refused"
                )
        super().__init__(message)


@dataclass(frozen=True)
class Decision:
    operation: str
    reason: str = ""
    summary: str = ""
    feedback: list[str] = field(default_factory=list)
    issue: str = ""
    question: str = ""
    release_id: str = ""
    args: dict[str, Any] = field(default_factory=dict)


_SYSTEM_PROMPT_HEAD = """You are Forgel's controlling agent. The runtime reached a
point where it needs your decision: a stage failed, or a long-running attempt
reached its progress checkpoint. You see the whole situation and the operations
offered at this stop. Decide the next step that gets the work to its result; do
not follow a fixed retry ladder.

Operations offered at this stop:
"""

# One description per decision operation for the text prompt. A stop lists
# only the operations it offers, so the prompt never offers an operation the
# stop refuses.
_OPERATION_PROMPTS: dict[str, str] = {
    "continue": (
        "the current attempt is healthy; let it go on from the same place\n"
        "  and check again at its next checkpoint. The task keeps its status;"
    ),
    "finish": (
        "the work is complete; stop the current attempt, run its final test\n"
        "  gate and hand the task to QA and review. Use it at a progress\n"
        "  checkpoint when the change set meets the acceptance criteria and\n"
        "  the repository gate passes; do not keep working on a finished task;"
    ),
    "retry": "run the same work again unchanged;",
    "task_retry": "queue the task again unchanged;",
    "task_restart": (
        "rewrite the specification from the task request and run it again\n"
        "  from the beginning;"
    ),
    "rework": "send the work back with concrete product or test findings;",
    "task_rework": "send the work back with concrete product or test findings;",
    "respec": (
        "the specification is the defect; rewrite it for the given issue;"
    ),
    "reject": (
        "the work does not meet the requirements; send it back with\n"
        "  concrete product or test findings;"
    ),
    "cancel": "the work is no longer wanted;",
    "block": "stop the work and keep the reason;",
    "run_task": "run a task operation now;",
    "task_process": "run a task operation now;",
    "task_qa": "run a task operation now;",
    "task_review": (
        "run a task operation now. task_review re-runs QA and the independent\n"
        "  review; when you believe a failed review's verdict is wrong, put the\n"
        "  concrete reason in \"reason\" (or \"feedback\") and the reviewer\n"
        "  re-examines the diff with that note;"
    ),
    "task_finalize": (
        "run the completion finalizer on this task's uncommitted files. It\n"
        "  decides commit, revert, ignore or escalate for every path and commits\n"
        "  the selected set. Use it before QA when the QA failure says the task\n"
        "  repository still has uncommitted files; the finalizer's verdict is\n"
        "  final unless you return the paths with a concrete note;"
    ),
    "task_pause": (
        "pause this task without cancelling it; its place in the plan stays\n"
        "  and a later retry resumes it;"
    ),
    "task_handover": (
        "write a requirements document and queue a new task — for an unrelated\n"
        "  defect that blocks this task, or for escalated files that are useful\n"
        "  but unrelated. Pause this task when it cannot proceed until the new\n"
        "  one lands; retry it after that;"
    ),
    "release_resume": "run a release operation now;",
    "release_replan": "run a release operation now;",
    "release_audit": "run a release operation now;",
    "release_finalize": "run a release operation now;",
    "release_fix": "run a release operation now;",
    "ask_user": (
        "stop and ask the owner; only when required access is missing or the\n"
        "  action is irreversible and only the owner can make it. A product\n"
        "  choice after the intake clarification is decided by the runtime,\n"
        "  never asked;"
    ),
    "stop": "stop and report the current state.",
}

_SYSTEM_PROMPT_TAIL = """
A rework or reject finding is a product or test defect with evidence. Never
ask the coding agent to commit, revert, ignore, stage, clean or keep
repository files or artifacts: the runtime's completion step owns the commit
set and the reviewer owns the review.

Tools (read-only; you never edit, commit or run a write command):
{"action": "list_files", "repo_id": "main", "path": "."}
{"action": "read_file", "repo_id": "main", "path": "relative/path"}
{"action": "search_files", "repo_id": "main", "pattern": "text or regex", "path": ".", "glob": "*.py"}
{"action": "run", "repo_id": "main", "command": ["git", "diff", "--stat"]}
Use them before deciding when the context does not show the current code,
the uncommitted change, the last failing command or the test output. A recent
successful command does not prove the work is healthy.

Return exactly one JSON object:
{
  "operation": "one of the operations above",
  "reason": "why this step follows from the state",
  "summary": "the outcome in one paragraph",
  "feedback": ["concrete instruction for rework or reject"],
  "issue": "the specification defect for respec",
  "question": "the one question for ask_user",
  "release_id": "the release for a release operation, when not the current one",
  "args": {"task_id": "task for a task operation",
           "note": "the controller's note to the finalizer",
           "title": "title for task_handover",
           "request": "the behaviour task_handover must deliver",
           "repo_id": "repository for task_handover",
           "paths": ["escalated or uncommitted paths for task_handover"],
           "pause": true}
}

Return JSON only. Never emit tool-call markup such as <｜｜DSML｜｜> or XML;
the runtime understands only the JSON forms above.

Use only the facts in the context. Do not repeat what is already proven to
work. Do not ask the owner to choose between internal process options.
Every inactive task carries its full record and specification in the context.
The "stopped" list names the tasks a release operation acts on; the other
inactive tasks are context. Read the tasks before choosing. A last_error
item reports a runtime step that failed before it changed the work; account
for it when choosing the next step. Before repeating a step, decide whether
it can produce a different result. If the same failure is unavoidable, stop
and report the concrete reason and evidence instead of repeating it.

The context is paged, not truncated. The manifest lists every item and its
page count; the first pages that fit are shown. To read any page, answer only
with {"action": "context_page", "key": "<item key>", "page": <n>}; the
runtime returns that page and asks again. Use it before deciding when a fact
you need is not shown.
"""


NATIVE_SYSTEM_PROMPT = """You are Forgel's controlling agent. The runtime reached a
point where it needs your decision: a stage failed, or a long-running attempt
reached its progress checkpoint. You see the whole situation and the actions
this stop offers as tools. Decide the next step that gets the work to its
result; do not follow a fixed retry ladder.

Act only through the provided tools. Each tool call is one action; call several
in one turn when they do not depend on each other, and wait for their results
when they do. When you are ready to decide, call exactly one decision action:
the action you call is the next step the runtime carries out. Do not answer
with JSON text or tool-call markup while tools are available. Use the read-only
inspection tools and the declared context-page action before deciding when the
context does not show the current code, the uncommitted change, the last
failing command or the test output. A recent successful command does not prove
the work is healthy.

The inspection tools are read-only. You never edit, commit or run a write
command yourself: a decision action chooses the next step and the runtime
carries it out.

A rework or reject finding is a product or test defect with evidence. Never
ask the coding agent to commit, revert, ignore, stage, clean or keep
repository files or artifacts: the runtime's completion step owns the commit
set and the reviewer owns the review.

Use only the facts in the context. Do not repeat what is already proven to
work. Do not ask the owner to choose between internal process options.
Every inactive task carries its full record and specification in the context.
The "stopped" list names the tasks a release operation acts on; the other
inactive tasks are context. Read the tasks before choosing. A last_error
item reports a runtime step that failed before it changed the work; account
for it when choosing the next step. Before repeating a step, decide whether
it can produce a different result. If the same failure is unavoidable, stop
and report the concrete reason and evidence instead of repeating it.

The context is paged, not truncated. The manifest lists every item and its
page count; the first pages that fit are shown. To read any page, call the
declared context-page action with the item key and the page number. Use it
before deciding when a fact you need is not shown.
"""


TASK_ACTIONS = {
    "retry",
    "task_retry",
    "task_restart",
    "rework",
    "respec",
    "cancel",
    "task_process",
    "task_qa",
    "task_review",
    "task_finalize",
    "task_pause",
    "task_handover",
    "block",
    "ask_user",
}
RELEASE_ACTIONS = {
    "replan",
    "audit",
    "fix",
    "block",
    "ask_user",
    "task_retry",
    "task_restart",
    "task_review",
    "task_handover",
    "task_finalize",
    "respec",
    "review",
    "handover",
    "finalize",
}
# Every controller operation maps explicitly to the action its stop carries
# out. An operation outside this vocabulary is refused, never substituted by
# a default operation.
_TASK_ACTION_BY_OPERATION: dict[str, str] = {
    "continue": "rework",
    "finish": "rework",
    "retry": "retry",
    "run_task": "retry",
    "task_retry": "task_retry",
    "task_restart": "task_restart",
    "rework": "rework",
    "reject": "rework",
    "task_rework": "rework",
    "respec": "respec",
    "task_respec": "respec",
    "cancel": "cancel",
    "task_cancel": "cancel",
    "block": "block",
    "stop": "block",
    "task_process": "task_process",
    "task_qa": "task_qa",
    "task_review": "task_review",
    "task_finalize": "task_finalize",
    "task_pause": "task_pause",
    "task_handover": "task_handover",
    "release_resume": "rework",
    "release_replan": "rework",
    "release_audit": "rework",
    "release_finalize": "rework",
    "release_fix": "rework",
    "ask_user": "ask_user",
}
_RELEASE_ACTION_BY_OPERATION: dict[str, str] = {
    "continue": "fix",
    "finish": "fix",
    "retry": "fix",
    "run_task": "fix",
    "task_retry": "task_retry",
    "task_restart": "task_restart",
    "rework": "fix",
    "reject": "fix",
    "task_rework": "fix",
    "respec": "respec",
    "task_respec": "respec",
    "cancel": "block",
    "task_cancel": "block",
    "block": "block",
    "stop": "block",
    "task_process": "fix",
    "task_qa": "fix",
    "task_review": "review",
    "review": "review",
    "task_finalize": "finalize",
    "task_pause": "fix",
    "task_handover": "handover",
    "release_resume": "audit",
    "release_replan": "audit",
    "release_audit": "audit",
    "release_finalize": "fix",
    "release_fix": "fix",
    "ask_user": "ask_user",
}


def task_action(operation: str) -> str:
    name = str(operation or "").strip().lower()
    action = _TASK_ACTION_BY_OPERATION.get(name)
    if action is None:
        raise ControllerOperationRefused(name)
    return action


def release_action(operation: str) -> str:
    name = str(operation or "").strip().lower()
    action = _RELEASE_ACTION_BY_OPERATION.get(name)
    if action is None:
        raise ControllerOperationRefused(name)
    return action


PERMISSIONS = """You decide the next step; you do not edit files, run commands or change a check.
- retry: requeue the same work unchanged. The agent runs again with the same task and the same repository tests.
- rework: send the work back with feedback. The same repository tests run again; feedback cannot change a test command or a missing tool.
- respec: rewrite the specification text from "issue"; the repository test commands and the environment gate stay as they are. The issue states the behavior defect in plain product terms: never a command, file path, code, tool name or runtime mechanic.
- reject: send work that misses the requirements back with concrete findings.
- cancel/block/stop: end the work and report the state.
The coding agent edits files and runs repository commands; its git is read-only. The runtime commits the selected change set. Never send work back to make the agent run a git write command or perform a commit. Never ask the coding agent to commit, revert, ignore, stage, clean or keep repository files or artifacts: the completion step owns the commit set and the reviewer owns the review.
Before retry or rework, compare the failure with the checks and the environment: if the same command would produce the same result, a repeat cannot help; stop when the task cannot succeed as written.

When QA fails because the task repository still has uncommitted files, do not run QA again: use task_finalize first and let it decide commit, revert, ignore or escalate for every file, then continue the stage. If the finalizer escalates files that are useful but unrelated to this task, hand them over as a new task. If its decision was wrong — the files belong to this task or must be removed — return them to the finalizer with a concrete note.
When a task is blocked by an unrelated defect in the product or in its tests, do not rework the task for that defect: pause the task, hand over a new task that fixes the unrelated defect, and retry the paused task after the new one lands. The failure record carries the command output that shows the defect; use it to decide.
When the stop is a review rejection, the review verdict is fail. If you believe the verdict is wrong, use task_review with your concrete note so the reviewer re-examines the attributed diff; otherwise use rework with the reviewer's blocking findings. A rework after a review rejection carries the reviewer's blocking findings in its feedback, never an earlier stage error or an unavailable-controller note."""


_REASON_SCHEMA: dict[str, Any] = {
    "type": "string",
    "description": (
        "One short sentence on why this action follows from the state."
    ),
}
_SUMMARY_SCHEMA: dict[str, Any] = {
    "type": "string",
    "description": "The outcome in one paragraph.",
}
_FEEDBACK_SCHEMA: dict[str, Any] = {
    "type": "array",
    "items": {"type": "string"},
    "description": "Concrete product or test findings for rework or reject.",
}
_ISSUE_SCHEMA: dict[str, Any] = {
    "type": "string",
    "description": "The specification defect for respec.",
}
_QUESTION_SCHEMA: dict[str, Any] = {
    "type": "string",
    "description": "The one question for the owner.",
}
_RELEASE_ID_SCHEMA: dict[str, Any] = {
    "type": "string",
    "description": (
        "The release a release operation acts on, when not the current one."
    ),
}
_ARGS_SCHEMA: dict[str, Any] = {
    "type": "object",
    "description": "Operation-specific arguments.",
    "properties": {
        "task_id": {
            "type": "string",
            "description": "The task the operation acts on.",
        },
        "note": {
            "type": "string",
            "description": "The controller's note to the finalizer.",
        },
        "title": {
            "type": "string",
            "description": "The title of the task to hand over.",
        },
        "request": {
            "type": "string",
            "description": "The behaviour the task to hand over must deliver.",
        },
        "repo_id": {
            "type": "string",
            "description": "The repository of the task to hand over.",
        },
        "paths": {
            "type": "array",
            "items": {"type": "string"},
            "description": "The paths the task to hand over takes over.",
        },
        "pause": {
            "type": "boolean",
            "description": "Whether the source task is paused.",
        },
    },
}
_REPO_ID_SCHEMA: dict[str, Any] = {
    "type": "string",
    "description": (
        "Repository identifier from the project repositories; the project's "
        "default repository when omitted."
    ),
}

INSPECTION_ACTIONS: tuple[Action, ...] = (
    Action(
        "list_files",
        (
            "List the files of a project repository or of one directory in "
            "it; read-only."
        ),
        {
            "repo_id": _REPO_ID_SCHEMA,
            "path": {
                "type": "string",
                "description": (
                    "The directory to list, relative to the repository root; "
                    "the repository root when omitted."
                ),
            },
            "reason": _REASON_SCHEMA,
        },
    ),
    Action(
        "read_file",
        (
            "Read the numbered text of one file in a project repository; "
            "read-only."
        ),
        {
            "repo_id": _REPO_ID_SCHEMA,
            "path": {
                "type": "string",
                "description": (
                    "The file to read, relative to the repository root."
                ),
            },
            "offset": {
                "type": "integer",
                "description": "The first line to read, starting at 1.",
            },
            "limit": {
                "type": "integer",
                "description": "How many lines to read.",
            },
            "page": {
                "type": "integer",
                "description": (
                    "The page of the read range to return, starting at 1."
                ),
            },
            "reason": _REASON_SCHEMA,
        },
        ["path"],
    ),
    Action(
        "search_files",
        (
            "Search text or a regular expression in project repository files "
            "and return the matching lines; read-only."
        ),
        {
            "repo_id": _REPO_ID_SCHEMA,
            "pattern": {
                "type": "string",
                "description": "The text or regular expression to search for.",
            },
            "path": {
                "type": "string",
                "description": (
                    "The directory or file to search, relative to the "
                    "repository root; the repository root when omitted."
                ),
            },
            "glob": {
                "type": "string",
                "description": "A file-name pattern to limit the search.",
            },
            "reason": _REASON_SCHEMA,
        },
        ["pattern"],
    ),
    Action(
        "run",
        (
            "Run one read-only inspection command in a project repository "
            "and return its exit code and output."
        ),
        {
            "repo_id": _REPO_ID_SCHEMA,
            "command": {
                "type": "array",
                "items": {"type": "string"},
                "description": "The command and its arguments as a list.",
            },
            "reason": _REASON_SCHEMA,
        },
        ["command"],
    ),
)

CONTEXT_PAGE_ACTION = Action(
    "context_page",
    "Read one further page of a named item of the paged context.",
    {
        "key": {
            "type": "string",
            "description": "The context item key from the context manifest.",
        },
        "page": {
            "type": "integer",
            "description": "The 1-based page number to read.",
        },
        "reason": _REASON_SCHEMA,
    },
    ["key", "page"],
)

_DECISION_FIELDS: dict[str, dict[str, Any]] = {
    "reason": _REASON_SCHEMA,
    "summary": _SUMMARY_SCHEMA,
    "feedback": _FEEDBACK_SCHEMA,
    "issue": _ISSUE_SCHEMA,
    "question": _QUESTION_SCHEMA,
    "release_id": _RELEASE_ID_SCHEMA,
    "args": _ARGS_SCHEMA,
}
_DECISION_SPECS: dict[
    str, tuple[str, tuple[str, ...], tuple[str, ...]]
] = {
    "continue": (
        "The current attempt is healthy; let it go on from the same place "
        "and check again at its next checkpoint.",
        ("reason",),
        (),
    ),
    "finish": (
        "The work is complete; end the current attempt, run its final test "
        "gate and hand the task to the quality check and review.",
        ("reason", "summary"),
        (),
    ),
    "retry": (
        "Run the same work again unchanged.",
        ("reason",),
        (),
    ),
    "run_task": (
        "Run the task again now; feedback carries a note for the new run.",
        ("reason", "feedback"),
        (),
    ),
    "task_retry": (
        "Queue the task again unchanged.",
        ("reason",),
        (),
    ),
    "task_restart": (
        "Rewrite the specification from the task request and run the task "
        "again from the beginning.",
        ("reason",),
        (),
    ),
    "rework": (
        "Send the work back with concrete product or test findings in "
        "feedback.",
        ("reason", "feedback"),
        (),
    ),
    "task_rework": (
        "Send the work back with concrete product or test findings in "
        "feedback.",
        ("reason", "feedback"),
        (),
    ),
    "reject": (
        "Send work that does not meet the requirements back with concrete "
        "product or test findings in feedback.",
        ("reason", "feedback"),
        (),
    ),
    "respec": (
        "Rewrite the specification for the defect stated in issue and run "
        "the task again.",
        ("issue", "reason", "summary"),
        ("issue",),
    ),
    "cancel": (
        "End the work because it is no longer wanted.",
        ("reason", "summary"),
        (),
    ),
    "block": (
        "Stop the work and keep the reason.",
        ("reason", "summary"),
        (),
    ),
    "stop": (
        "Stop and report the current state.",
        ("reason", "summary"),
        (),
    ),
    "task_process": (
        "Run the task processing operation now.",
        ("reason",),
        (),
    ),
    "task_qa": (
        "Run the quality check for the task now.",
        ("reason",),
        (),
    ),
    "task_review": (
        "Run the quality check and the independent review for the task now; "
        "a concrete note in reason or feedback makes the reviewer re-examine "
        "the change with that note.",
        ("reason", "feedback"),
        (),
    ),
    "task_finalize": (
        "Run the completion finalizer on this task's uncommitted files; it "
        "decides commit, revert, ignore or escalate for every path, and args "
        "may carry a note for it.",
        ("reason", "summary", "args"),
        (),
    ),
    "task_pause": (
        "Pause this task without cancelling it; a later retry resumes it.",
        ("reason",),
        (),
    ),
    "task_handover": (
        "Write a requirements document and queue a new task for an unrelated "
        "defect or for escalated files that are useful but unrelated; args "
        "carries the title, request, repository and paths of the new task.",
        ("reason", "summary", "args"),
        (),
    ),
    "release_resume": (
        "Resume the stopped release and continue its train.",
        ("reason", "release_id"),
        (),
    ),
    "release_replan": (
        "Replan the stopped release.",
        ("reason", "release_id"),
        (),
    ),
    "release_audit": (
        "Run the release audit for the stopped release.",
        ("reason", "release_id"),
        (),
    ),
    "release_finalize": (
        "Run the release finalization for the stopped release.",
        ("reason", "release_id"),
        (),
    ),
    "release_fix": (
        "Send the stopped release's change set back for a fix.",
        ("reason", "feedback", "release_id"),
        (),
    ),
    "ask_user": (
        "Stop and ask the owner the one question in question; use it only "
        "when required access is missing or the action is irreversible and "
        "only the owner can make it.",
        ("question", "reason", "summary"),
        ("question",),
    ),
}
DECISION_ACTIONS: dict[str, Action] = {
    name: Action(
        name,
        description,
        {field: _DECISION_FIELDS[field] for field in fields},
        list(required),
    )
    for name, (description, fields, required) in _DECISION_SPECS.items()
}

_PROGRESS_OPERATIONS = (
    "continue",
    "finish",
    "retry",
    "task_retry",
    "task_restart",
    "rework",
    "reject",
    "task_rework",
    "respec",
    "cancel",
    "block",
    "task_pause",
    "task_handover",
    "task_finalize",
    "ask_user",
    "stop",
)
_TASK_FAILURE_OPERATIONS = (
    "retry",
    "run_task",
    "task_retry",
    "task_restart",
    "rework",
    "reject",
    "task_rework",
    "respec",
    "cancel",
    "block",
    "task_process",
    "task_qa",
    "task_review",
    "task_finalize",
    "task_pause",
    "task_handover",
    "ask_user",
    "stop",
)
_RELEASE_OPERATIONS = (
    "task_retry",
    "task_restart",
    "task_review",
    "rework",
    "reject",
    "task_rework",
    "respec",
    "task_handover",
    "task_finalize",
    "cancel",
    "block",
    "ask_user",
    "stop",
)
_RELEASE_AUDIT_OPERATIONS = (
    "release_resume",
    "release_replan",
    "release_audit",
    "release_finalize",
    "release_fix",
    "cancel",
    "block",
    "ask_user",
    "stop",
)
_DEPENDENCY_OPERATIONS = ("respec", "ask_user", "block", "stop")

STAGE_DECISION_OPERATIONS: dict[str, tuple[str, ...]] = {
    "task_progress": _PROGRESS_OPERATIONS,
    "task_failure": _TASK_FAILURE_OPERATIONS,
    "release_failed_task": _RELEASE_OPERATIONS,
    "release_audit": _RELEASE_AUDIT_OPERATIONS,
    "dependency_blocked": _DEPENDENCY_OPERATIONS,
}
ALL_DECISION_OPERATIONS: tuple[str, ...] = tuple(_DECISION_SPECS)


def decision_operations(stage: str) -> tuple[str, ...]:
    """The decision actions the controlling agent may take at one stop."""

    return STAGE_DECISION_OPERATIONS.get(stage, ALL_DECISION_OPERATIONS)


def _operations_prompt(stage: str) -> str:
    """One line per decision operation offered at this stop."""

    return "\n".join(
        f"- {name}: {_OPERATION_PROMPTS[name]}"
        for name in decision_operations(stage)
    )


def _system_prompt(stage: str) -> str:
    """The system prompt of the text answer path for one stop.

    It offers exactly the operations the stop carries out, and never one the
    stop would refuse.
    """

    return (
        _SYSTEM_PROMPT_HEAD
        + _operations_prompt(stage)
        + _SYSTEM_PROMPT_TAIL
    )


SYSTEM_PROMPT = _system_prompt("")


def controller_declaration(stage: str) -> ActionDeclaration:
    """The actions the controlling agent may take at this stop.

    Decision actions first, then the read-only inspection actions and the
    request for a further page of the paged context. Nothing a role or stage
    other than the controlling agent owns is ever declared, and every
    inspection action only reads.
    """

    return ActionDeclaration(
        [
            *(DECISION_ACTIONS[name] for name in decision_operations(stage)),
            *INSPECTION_ACTIONS,
            CONTEXT_PAGE_ACTION,
        ]
    )


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def _conversation(layout: ProjectLayout) -> str:
    from . import conversation

    return conversation.context(layout)


def _history(
    ledger: Ledger, project_id: str, data: Mapping[str, Any]
) -> str:
    decisions: list[dict[str, Any]] = []
    try:
        events = ledger.events(project_id)
    except Exception:  # noqa: BLE001 - history is optional context
        events = []
    for event in events[-40:]:
        if str(event.get("stage")) != "controller":
            continue
        payload = event.get("payload") or {}
        if isinstance(payload, str):
            try:
                payload = json.loads(payload)
            except json.JSONDecodeError:
                payload = {}
        decisions.append(
            {
                "at": event.get("created_at"),
                "stage": (payload or {}).get("stage"),
                "operation": (payload or {}).get("operation"),
            }
        )
    return json.dumps(
        {
            "attempts": data.get("attempts"),
            "rework_count": data.get("rework_count"),
            "resume_count": data.get("resume_count"),
            "feedback": data.get("feedback"),
            "last_failure": data.get("last_failure"),
            "previous_controller_decisions": decisions[-10:],
        },
        ensure_ascii=False,
        indent=1,
    )


def _task_id(context: Mapping[str, Any]) -> str:
    task = context.get("task")
    if not isinstance(task, Mapping):
        return ""
    return str(task.get("id") or "").strip()


def _transcript_tail(
    layout: ProjectLayout, task_id: str, limit: int = 120
) -> str:
    """The agent's last actions and observations, as decision evidence."""

    path = transcripts.transcript_path(layout, task_id)
    if not path.is_file():
        return ""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return ""
    entries: list[str] = []
    for line in lines[-limit:]:
        try:
            data = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(data, dict):
            continue
        entries.append(
            f"step {data.get('step')}: {data.get('action')} "
            f"{data.get('target')}\n"
            + (
                f"why: {str(data.get('reason') or '')}\n"
                if data.get("reason")
                else ""
            )
            + str(data.get("observation") or "")
        )
    return "\n\n".join(entries)


def _task_items(
    layout: ProjectLayout,
    ledger: Ledger,
    project: Mapping[str, Any],
    task: Mapping[str, Any],
    key_suffix: str = "",
    details: bool = False,
) -> list[Item]:
    """The record, specification and optional evidence for one task."""

    task_id = str(task.get("id") or "")
    label = str(task.get("title") or task_id)
    suffix = f":{key_suffix}" if key_suffix else ""
    items = [
        Item(
            f"task{suffix}",
            f"the full task record: {label}",
            json.dumps(task, ensure_ascii=False, indent=1),
        )
    ]
    result = task.get("result") or {}
    items.append(
        Item(
            f"history{suffix}",
            f"attempts and previous decisions: {label}",
            _history(ledger, str(project.get("id")), result),
        )
    )
    spec_ref = str(task.get("spec") or "").strip()
    spec = _read(
        layout.artifact(spec_ref)
        if spec_ref
        else layout.artifact(f"docs/program/specs/{task_id}.md")
    )
    if spec:
        items.append(
            Item(
                f"specification{suffix}",
                f"the task specification: {label}",
                spec,
            )
        )
    if details:
        for report_suffix, key, title in (
            (".md", "agent_report", "the agent's report"),
            (".qa.md", "qa_report", "the QA report"),
            (".review.md", "review_report", "the review report"),
        ):
            text = _read(
                layout.artifact(
                    f"docs/program/agent/{task_id}{report_suffix}"
                )
            )
            if text:
                items.append(Item(f"{key}{suffix}", f"{title}: {label}", text))
        state = _read(
            layout.artifact(f"docs/program/agent/{task_id}.state.md")
        )
        if state:
            items.append(
                Item(
                    f"state{suffix}",
                    f"the agent's current state: {label}",
                    state,
                )
            )
        tail = _transcript_tail(layout, task_id)
        if tail:
            items.append(
                Item(
                    f"transcript{suffix}",
                    f"the agent's work history, recent actions and "
                    f"observations: {label}",
                    tail,
                )
            )
        release_id = str(task.get("release_id") or "").strip()
        if release_id:
            record = _read(
                layout.artifact(
                    f"docs/program/releases/{release_id}/release.json"
                )
            )
            if record:
                items.append(
                    Item(
                        f"release{suffix}",
                        f"the task's release record: {release_id}",
                        record,
                    )
                )
            audit = _read(
                layout.artifact(
                    f"docs/program/releases/{release_id}/audit.md"
                )
            )
            if audit:
                items.append(
                    Item(
                        f"release_audit{suffix}",
                        f"the task's release audit: {release_id}",
                        audit,
                    )
                )
            plan = _read(
                layout.artifact(
                    f"docs/program/releases/{release_id}/plan.md"
                )
            )
            if plan:
                items.append(
                    Item(
                        f"release_plan{suffix}",
                        f"the task's release plan and task statuses: "
                        f"{release_id}",
                        plan,
                    )
                )
        try:
            from .task_review import task_diff, _commit_series

            diff = task_diff(layout, task)
            series = _commit_series(layout, task)
        except Exception:  # noqa: BLE001 - the diff is optional context
            diff = ""
            series = ""
        if diff:
            items.append(
                Item(
                    f"diff{suffix}",
                    f"the task's net change: {label}",
                    diff,
                )
            )
        if series:
            items.append(
                Item(
                    f"commit_series{suffix}",
                    f"the task's commits in order: {label}",
                    series,
                )
            )
    return items


READ_ONLY_EXECUTABLES = {
    "ls",
    "pwd",
    "find",
    "stat",
    "file",
    "readlink",
    "basename",
    "dirname",
    "wc",
    "head",
    "tail",
    "cat",
    "grep",
    "rg",
    "sort",
    "uniq",
    "cut",
    "tr",
    "diff",
    "cmp",
    "printf",
    "echo",
    "date",
    "uname",
    "which",
}
READ_ONLY_GIT = {
    "status",
    "diff",
    "log",
    "show",
    "rev-parse",
    "ls-files",
    "grep",
    "describe",
    "cat-file",
    "for-each-ref",
    "blame",
    "shortlog",
    "rev-list",
    "merge-base",
    "reflog",
    "show-ref",
    "ls-remote",
    "var",
    "version",
    "help",
    "config",
    "remote",
    "branch",
    "tag",
}
READ_ONLY_GIT_FLAGS = {
    "--get",
    "--get-all",
    "--get-regexp",
    "--list",
    "-l",
    "--show-origin",
    "-v",
    "--verbose",
    "show",
    "get-url",
    "-a",
    "-r",
    "--all",
    "--remotes",
    "--show-current",
    "--contains",
    "--merged",
    "--no-merged",
    "--format",
    "--sort",
    "--points-at",
    "-n",
}
GIT_WRITE_FLAGS = {
    "-d",
    "-D",
    "-m",
    "-M",
    "-f",
    "--force",
    "--hard",
    "--delete",
    "--move",
    "--set-upstream",
    "--unset",
    "--add",
    "--replace-all",
    "--global",
    "--system",
}
FIND_WRITE_FLAGS = {"-delete", "-exec", "-execdir", "-ok", "-okdir"}


def _read_only_command(value: Any) -> list[str]:
    """A command the controller may run: inspection and tests only."""

    if isinstance(value, str):
        command = shlex.split(value)
    elif isinstance(value, list) and all(
        isinstance(item, str) for item in value
    ):
        command = [str(item) for item in value]
    else:
        raise ValueError("run needs a command list")
    if not command:
        raise ValueError("the command is empty")
    if any(
        item in {"|", ">", ">>", "<", "&&", "||", ";"} for item in command
    ):
        raise ValueError("shell operators are not allowed")
    executable = Path(command[0]).name
    if executable == "git":
        if len(command) < 2 or command[1] not in READ_ONLY_GIT:
            raise ValueError("only read-only git commands are allowed")
        if command[1] == "config" and not any(
            item in {"--get", "--get-all", "--get-regexp", "--list", "-l"}
            for item in command[2:]
        ):
            raise ValueError("only read-only git config is allowed")
        if any(
            item in GIT_WRITE_FLAGS for item in command[2:]
        ):
            raise ValueError("only read-only git commands are allowed")
        return command
    if executable in {"python", "python3"}:
        if "-m" not in command or not any(
            item in {"unittest", "pytest"} for item in command
        ):
            raise ValueError("python is only allowed to run the tests")
        return command
    if executable in {"sh", "bash", "dash", "zsh"}:
        if "-c" in command[1:] or "-n" not in command[1:]:
            raise ValueError(
                "a shell may only syntax-check a repository script"
            )
        scripts = [
            item
            for item in command[1:]
            if item.endswith(".sh") and not item.startswith("-")
        ]
        if not scripts:
            raise ValueError(
                "a shell may only syntax-check a repository script"
            )
        for item in scripts:
            path = Path(item)
            if path.is_absolute() or ".." in path.parts:
                raise ValueError("the script must stay in the repository")
        return command
    if executable == "find":
        if any(item in FIND_WRITE_FLAGS for item in command[1:]):
            raise ValueError("find may only inspect")
        return command
    if executable not in READ_ONLY_EXECUTABLES:
        raise ValueError(f"command {executable!r} is not allowed")
    return command


def _controller_repo(
    layout: ProjectLayout,
    data: Mapping[str, Any],
    repo_id: str,
) -> Path | None:
    value = str(data.get("repo_id") or repo_id or "").strip()
    if not value:
        return None
    try:
        return layout.repo_path(value)
    except Exception:  # noqa: BLE001 - an unknown repository is an answer
        return None


def _cap_observation(
    text: str, limit: int = 16_000, tail: int = 8_000
) -> str:
    """Kept for callers; an observation is delivered whole."""

    return text


def _tool_observation(
    layout: ProjectLayout,
    data: Mapping[str, Any],
    repo_id: str,
    runner: Any | None,
    diagnoser: Any | None = None,
) -> str:
    action = str(data.get("action") or "")
    if action == "run":
        try:
            command = _read_only_command(data.get("command"))
        except ValueError as exc:
            return f"error: {exc}"
        repo = _controller_repo(layout, data, repo_id)
        if repo is None:
            return "error: no repository to run in"
        test = test_wrapper.is_test_command(command)
        try:
            if runner is not None:
                if test:
                    run_test = getattr(runner, "run_test", None)
                    if callable(run_test):
                        code, output = run_test(command)
                    else:
                        code, output = runner.run(command)
                else:
                    code, output = runner.run(command)
            else:
                argv = list(command)
                env = None
                if test:
                    argv, env = test_wrapper.wrap_local(argv, None)
                code, output = watchdog.run_command(
                    argv,
                    cwd=repo,
                    env=env,
                    context=watchdog.CallContext(
                        kind="tool",
                        caller="controlling agent",
                        detail=shlex.join(list(command)),
                        cwd=str(repo),
                    ),
                    diagnoser=diagnoser,
                    preserve=command_output.CommandOutputStore.for_layout(
                        layout
                    ),
                )
        except Exception as exc:  # noqa: BLE001 - a tool failure is evidence
            return f"cannot run: {exc}"
        return f"exit code {code}\n{_cap_observation(output)}"
    args = dict(data)
    args["action"] = action
    args.setdefault("repo_id", repo_id)
    try:
        return execute_repo_action(
            layout, manifest_entries(layout), args
        )
    except RepoActionError as exc:
        return f"error: {exc}"


def _window(
    layout: ProjectLayout,
    project: Mapping[str, Any],
    ledger: Ledger,
    stage: str,
    context: Mapping[str, Any],
) -> ContextWindow:
    items: list[Item] = [
        Item(
            "failure",
            "the failure that stopped the work",
            json.dumps(
                context.get("failure") or {},
                ensure_ascii=False,
                indent=1,
            ),
        ),
    ]
    stopped_ids = context.get("stopped")
    if isinstance(stopped_ids, list) and stopped_ids:
        lines = []
        for entry_id in stopped_ids:
            found = tasks.get_task(layout, str(entry_id))
            if found is None:
                continue
            lines.append(
                f"- {found.get('id')}: {found.get('status')} — "
                f"{found.get('title')}"
            )
        if lines:
            items.append(
                Item(
                    "stopped_tasks",
                    "the tasks that stopped the release",
                    "\n".join(lines),
                )
            )
    items.append(
        Item(
            "situation",
            "the stage context",
            json.dumps(dict(context), ensure_ascii=False, indent=1),
        )
    )
    last_error = context.get("last_error")
    if isinstance(last_error, Mapping) and last_error:
        items.append(
            Item(
                "last_error",
                "the last internal failure",
                json.dumps(last_error, ensure_ascii=False, indent=1),
            )
        )
    seen_tasks: set[str] = set()
    task_id = _task_id(context)
    if task_id:
        task = tasks.get_task(layout, task_id)
        if task is not None:
            seen_tasks.add(task_id)
            items.extend(
                _task_items(
                    layout, ledger, project, task, details=True
                )
            )
    stopped_tasks = context.get("tasks")
    if isinstance(stopped_tasks, list):
        for entry in stopped_tasks:
            if not isinstance(entry, Mapping):
                continue
            stopped_id = str(entry.get("id") or "").strip()
            if not stopped_id or stopped_id in seen_tasks:
                continue
            task = tasks.get_task(layout, stopped_id)
            if task is None:
                continue
            seen_tasks.add(stopped_id)
            items.extend(
                _task_items(
                    layout,
                    ledger,
                    project,
                    task,
                    key_suffix=stopped_id,
                    details=str(task.get("status") or "")
                    in {"failed", "blocked"},
                )
            )
    try:
        environment = load_environment(layout)
    except Exception:  # noqa: BLE001 - a broken contract is context too
        environment = None
    if environment is not None:
        items.append(
            Item(
                "environment",
                "the environment contract",
                render_environment(environment),
            )
        )
    repositories = manifest_entries(layout)
    if repositories:
        items.append(
            Item(
                "repositories",
                "the project repositories and their ids",
                json.dumps(repositories, ensure_ascii=False, indent=1),
            )
        )
    instructions = instruction_context(layout)
    if instructions:
        items.append(
            Item(
                "instructions",
                "project and repository instructions",
                instructions,
            )
        )
    items.append(
        Item(
            "permissions",
            "what you can and cannot change",
            PERMISSIONS,
        )
    )
    release = context.get("release")
    if isinstance(release, Mapping):
        items.append(
            Item(
                "release",
                "the stopped release",
                json.dumps(dict(release), ensure_ascii=False, indent=1),
            )
        )
    release_tasks = context.get("tasks")
    if isinstance(release_tasks, list):
        items.append(
            Item(
                "release_tasks",
                "the release's inactive tasks",
                json.dumps(
                    release_tasks, ensure_ascii=False, indent=1
                ),
            )
        )
    escalations = layout.artifact("docs/program/escalations")
    if escalations.is_dir():
        blocks = []
        for path in sorted(escalations.glob("*.md"))[-5:]:
            text = _read(path)
            if text.strip():
                blocks.append(f"--- {path.name} ---\n{text}")
        if blocks:
            items.append(
                Item(
                    "escalations",
                    "changes escalated to the planner",
                    "\n\n".join(blocks),
                )
            )
    conversation = _conversation(layout)
    if conversation:
        items.append(
            Item("conversation", "the project conversation", conversation)
        )
    return ContextWindow(items)


STAGE_NOTES: dict[str, str] = {
    "release_failed_task": (
        "The release waits because its tasks are not all done. A task "
        "in paused status is an explicit hold, not a failure: task_retry "
        "resumes it from the stage its result shows; do not rework or "
        "restart it just to clear the pause. If the release must wait for "
        "the owner, block or ask_user and name the paused task. A failed "
        "or blocked task follows its failure record; a task whose files "
        "are uncommitted needs task_finalize before QA. A task in review "
        "whose reviewer produced no verdict (review error) is not waiting "
        "for the owner: task_review runs QA and the review again, and "
        "task_retry resumes at that stage. A task that failed review with "
        "a verdict and blocking findings is a defect in the change: send "
        "it back to implementation with those findings (rework or "
        "task_retry), not through the same review again. A review task "
        "whose result lists escalated files is held: task_handover creates "
        "a separate task (with title, request and paths) and clears those "
        "paths, or task_finalize decides commit/revert/ignore for them. The "
        "task's own result is independent of those files; a green review "
        "already made it done."
    ),
    "task_progress": (
        "This is a progress checkpoint, not a failure. The task is still "
        "running and has produced work. If the change set meets the "
        "acceptance criteria and the repository test gate passes, choose "
        "finish: the attempt stops, its final test gate runs and the task "
        "goes to QA and review; do not keep a finished task running. "
        "Choose continue only while the attempt still has real work left; "
        "the runtime asks again after the same number of steps. Choose "
        "another operation only when the current approach cannot produce "
        "the result: task_retry (same work again), task_restart (rewrite "
        "the specification and start over), respec (rewrite the "
        "requirements for the issue, then run), task_rework (same "
        "specification, concrete feedback), cancel, task_pause, "
        "task_handover, task_finalize, block, ask_user, or stop. The task "
        "keeps its status unless your "
        "operation changes it."
    ),
}


def _prompt(
    project: Mapping[str, Any],
    stage: str,
    window: ContextWindow,
    process: str = "",
    native: bool = False,
) -> str:
    note = STAGE_NOTES.get(stage, "")
    if native:
        ending = (
            "\n\nThe tools are declared natively: decide by calling one of "
            "them, never by writing a JSON action as text. Call one decision "
            "action now, or use an inspection action or the context_page "
            "tool first. The context manifest describes context_page as an "
            "action; request a page by calling the declared context_page "
            "tool with the item key and the page number."
        )
    else:
        ending = (
            "\n\nReturn the next-step JSON now, or request a context page "
            "with " + CONTEXT_ACTION + "."
        )
    return (
        f"Project: {project.get('name')} ({project.get('id')})\n"
        f"Stage: {stage}\n\n"
        + (f"Stage note:\n{note}\n\n" if note else "")
        + f"Runtime process and role:\n{process or '- (not provided)'}\n\n"
        + window.render()
        + ending
    )


def _native_supported(client: Any) -> bool:
    if not bool(getattr(client, "supports_tools", False)):
        return False
    return callable(getattr(client, "complete_with_tools", None))


def _native_action_call(
    call: Any, declaration: ActionDeclaration
) -> tuple[ParsedAction | None, str]:
    """One returned native call as a declared action, or a failure result."""

    name = str(getattr(call, "name", "") or "").strip()
    if name not in declaration:
        return None, (
            f"call failed: unknown action {name!r}; available actions: "
            + ", ".join(declaration.names)
        )
    raw_arguments = getattr(call, "arguments", "{}")
    if isinstance(raw_arguments, Mapping):
        arguments: Any = dict(raw_arguments)
    elif isinstance(raw_arguments, str) or raw_arguments is None:
        try:
            arguments = json.loads(raw_arguments or "{}")
        except (json.JSONDecodeError, TypeError) as exc:
            return None, (
                f"call failed: arguments for {name!r} are not valid JSON: "
                f"{exc}"
            )
    else:
        return None, (
            f"call failed: arguments for {name!r} cannot be interpreted"
        )
    if not isinstance(arguments, dict):
        return None, (
            f"call failed: arguments for {name!r} must be a JSON object"
        )
    return ParsedAction(name, arguments), ""


def _native_observation(
    layout: ProjectLayout,
    window: ContextWindow,
    action: ParsedAction,
    repo_id: str,
    runner: Any | None,
    client: ModelClient,
    stage: str,
    log: Callable[[str], None],
) -> str:
    """The real project evidence or context page one read action returns."""

    if action.name == "context_page":
        key = str(action.arguments.get("key") or "").strip()
        try:
            page = int(action.arguments.get("page") or 1)
        except (TypeError, ValueError):
            page = 0
        try:
            text = window.read(key, page)
        except (KeyError, ValueError) as exc:
            text = f"cannot read that context: {exc}"
        log(f"[controller] {stage}: context {key} page {page}")
        return text
    payload = dict(action.arguments)
    payload["action"] = action.name
    observation = _tool_observation(
        layout,
        payload,
        repo_id,
        runner,
        watchdog.diagnoser_from(
            client, project_model_name(layout.control)
        ),
    )
    log(f"[controller] {stage}: {action.name}")
    if action.name in {"list_files", "search_files"}:
        return window.store(f"{action.name} observation", observation)
    return observation


def _decision_from_operation(
    operation: str, data: Mapping[str, Any]
) -> Decision:
    feedback = data.get("feedback")
    if isinstance(feedback, str):
        feedback = [feedback]
    if not isinstance(feedback, list):
        feedback = []
    args = data.get("args") or data.get("action_args")
    if isinstance(args, Mapping):
        args = dict(args)
    else:
        args = {}
    return Decision(
        operation=operation,
        reason=str(data.get("reason") or "").strip(),
        summary=str(data.get("summary") or "").strip(),
        feedback=[
            str(item).strip() for item in feedback if str(item).strip()
        ],
        issue=str(data.get("issue") or "").strip(),
        question=str(data.get("question") or "").strip(),
        release_id=str(data.get("release_id") or "").strip(),
        args=args,
    )


def _record_decision(
    ledger: Ledger,
    project: Mapping[str, Any],
    stage: str,
    decision: Decision,
    *,
    calls: int,
    input_tokens: int,
    output_tokens: int,
    cache_hit: int,
    cache_miss: int,
    log: Callable[[str], None],
) -> Decision:
    ledger.append_event(
        str(project["id"]),
        "controller",
        status=decision.operation,
        idempotency_key=(
            f"{project['id']}:controller:{stage}:{uuid.uuid4().hex}"
        ),
        payload={
            "stage": stage,
            "operation": decision.operation,
            "model_calls": calls,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "cache_hit_tokens": cache_hit,
            "cache_miss_tokens": cache_miss,
        },
        generation=ledger.current_generation(str(project["id"])),
    )
    log(
        f"[controller] {stage}: {decision.operation}"
        + (f" — {decision.reason}" if decision.reason else "")
    )
    return decision


def _decide_native(
    ledger: Ledger,
    project: Mapping[str, Any],
    layout: ProjectLayout,
    stage: str,
    context: Mapping[str, Any],
    client: ModelClient,
    log: Callable[[str], None],
    runner: Any | None,
    repo_id: str,
) -> Decision:
    """Ask the controlling agent for its next step through native actions."""

    window = _window(layout, project, ledger, stage, context)
    declaration = controller_declaration(stage)
    decision_names = set(decision_operations(stage))
    tools = declaration.tool_specs()
    model = project_model_name(layout.control)
    messages = [
        ModelMessage("system", NATIVE_SYSTEM_PROMPT),
        ModelMessage(
            "user",
            _prompt(
                project,
                stage,
                window,
                process_model(layout, project, role="controlling agent"),
                native=True,
            ),
        ),
    ]
    input_tokens = 0
    output_tokens = 0
    cache_hit = 0
    cache_miss = 0
    calls = 0
    transport_errors = 0
    previous_call = ""
    decision: Decision | None = None
    while decision is None:
        decision_call = activity.begin(
            layout,
            actor="controlling agent",
            stage=str(stage or "control"),
            action="decide the next step",
            target=str(project.get("name") or project.get("id") or ""),
            retry_of=previous_call,
            attempt=transport_errors + 1,
        )
        try:
            reply = client.complete_with_tools(
                messages, tools, model=model
            )
        except ModelError as exc:
            decision_call.finish(activity.STATE_FAILED, str(exc))
            previous_call = decision_call.id
            transport_errors += 1
            log(
                f"[controller] {stage}: transport error "
                f"{transport_errors}/{MAX_CONTROLLER_TRANSPORT_ERRORS}: "
                f"{exc}"
            )
            if transport_errors >= MAX_CONTROLLER_TRANSPORT_ERRORS:
                raise ModelUnavailable(
                    "the controlling model is unavailable after "
                    f"{transport_errors} transport attempts: {exc}"
                ) from exc
            continue
        decision_call.finish(activity.STATE_COMPLETED)
        transport_errors = 0
        previous_call = ""
        calls += 1
        usage = getattr(client, "last_usage", None)
        if isinstance(usage, dict):
            input_tokens += int(usage.get("prompt_tokens") or 0)
            output_tokens += int(usage.get("completion_tokens") or 0)
            hit, miss = cache_tokens(usage)
            cache_hit += hit
            cache_miss += miss
        reply_calls = tuple(getattr(reply, "tool_calls", ()) or ())
        reply_text = str(getattr(reply, "text", "") or "")
        if not reply_calls:
            preview = " ".join(reply_text.split())[:300]
            log(
                f"[controller] {stage}: no answer: the reply carried no "
                "declared action call"
                + (f": {preview}" if preview else "")
            )
            raise ControllerError(
                "no answer could be obtained from the model service: the "
                "reply carried no declared action call"
                + (f": {preview}" if preview else "")
            )
        messages.append(
            ModelMessage("assistant", reply_text, tool_calls=reply_calls)
        )
        chosen: tuple[str, dict[str, Any]] | None = None
        for call in reply_calls:
            from . import preemption

            preemption.checkpoint()
            call_id = str(getattr(call, "id", "") or "")
            action, failure = _native_action_call(call, declaration)
            if action is None:
                messages.append(
                    ModelMessage("tool", failure, tool_call_id=call_id)
                )
                continue
            if action.name in decision_names:
                chosen = (action.name, dict(action.arguments))
                messages.append(
                    ModelMessage(
                        "tool",
                        f"decision recorded: {action.name}",
                        tool_call_id=call_id,
                    )
                )
                continue
            observation = _native_observation(
                layout,
                window,
                action,
                repo_id,
                runner,
                client,
                stage,
                log,
            )
            messages.append(
                ModelMessage("tool", observation, tool_call_id=call_id)
            )
        if chosen is not None:
            operation, arguments = chosen
            decision = _decision_from_operation(operation, arguments)
    assert decision is not None
    return _record_decision(
        ledger,
        project,
        stage,
        decision,
        calls=calls,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        cache_hit=cache_hit,
        cache_miss=cache_miss,
        log=log,
    )


def decide(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    layout: ProjectLayout,
    stage: str,
    context: Mapping[str, Any],
    client: ModelClient,
    log: Callable[[str], None] = print,
    runner: Any | None = None,
    repo_id: str = "",
) -> Decision:
    """Ask the controlling agent for the next step."""

    if _native_supported(client):
        return _decide_native(
            ledger,
            project,
            layout,
            stage,
            context,
            client,
            log,
            runner,
            repo_id,
        )
    window = _window(layout, project, ledger, stage, context)
    messages = [
        ModelMessage("system", _system_prompt(stage)),
        ModelMessage(
            "user",
            _prompt(
                project,
                stage,
                window,
                process_model(layout, project, role="controlling agent"),
            ),
        ),
    ]
    input_tokens = 0
    output_tokens = 0
    cache_hit = 0
    cache_miss = 0
    calls = 0
    data: Any = None
    transport_errors = 0
    previous_call = ""
    while True:
        decision_call = activity.begin(
            layout,
            actor="controlling agent",
            stage=str(stage or "control"),
            action="decide the next step",
            target=str(project.get("name") or project.get("id") or ""),
            retry_of=previous_call,
            attempt=transport_errors + 1,
        )
        try:
            raw = client.complete(
                messages, model=project_model_name(layout.control)
            )
        except ModelError as exc:
            decision_call.finish(activity.STATE_FAILED, str(exc))
            previous_call = decision_call.id
            transport_errors += 1
            log(
                f"[controller] {stage}: transport error "
                f"{transport_errors}/{MAX_CONTROLLER_TRANSPORT_ERRORS}: "
                f"{exc}"
            )
            if transport_errors >= MAX_CONTROLLER_TRANSPORT_ERRORS:
                raise ModelUnavailable(
                    "the controlling model is unavailable after "
                    f"{transport_errors} transport attempts: {exc}"
                ) from exc
            continue
        decision_call.finish(activity.STATE_COMPLETED)
        transport_errors = 0
        previous_call = ""
        calls += 1
        usage = getattr(client, "last_usage", None)
        if isinstance(usage, dict):
            input_tokens += int(usage.get("prompt_tokens") or 0)
            output_tokens += int(usage.get("completion_tokens") or 0)
            hit, miss = cache_tokens(usage)
            cache_hit += hit
            cache_miss += miss
        page_before = conversation_store.page_request(raw)
        if page_before is not None:
            messages.append(ModelMessage("assistant", raw.strip()))
            messages.append(
                ModelMessage(
                    "user",
                    "Earlier conversation:\n"
                    + conversation_store.page_reply(
                        layout, page_before
                    )
                    + "\n\nReply with another page request or the next "
                    "decision JSON object.",
                )
            )
            continue
        objects = json_objects(raw)
        parsed = objects[-1] if objects else None
        if not isinstance(parsed, dict):
            preview = " ".join(str(raw).split())[:300]
            if looks_like_tool_markup(raw):
                # Provider tool markup (including DSML/XML) is a malformed
                # answer, not a refusal. Ask again with the contract. There
                # is no retry count here: the model client and the watchdog
                # own availability, and an early refusal would stop the
                # release on one bad answer. This behaviour is deliberate;
                # do not revert it to "the decision ends".
                log(
                    f"[controller] {stage}: tool-call markup instead of "
                    "a JSON decision; asking again"
                    + (f": {preview}" if preview else "")
                )
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        "Return exactly one JSON object, not tool-call "
                        "markup, DSML or XML. Use the \"operation\" field "
                        "and one of the listed operations.",
                    )
                )
                continue
            log(
                f"[controller] {stage}: no answer: the reply carried "
                "no JSON decision"
                + (f": {preview}" if preview else "")
            )
            raise ControllerError(
                "no answer could be obtained from the model service: "
                "the reply carried no JSON decision"
            )
        if (
            isinstance(parsed, dict)
            and str(parsed.get("action") or "") == "context_page"
        ):
            key = str(parsed.get("key") or "").strip()
            try:
                page = int(parsed.get("page") or 1)
            except (TypeError, ValueError):
                page = 0
            try:
                text = window.read(key, page)
            except (KeyError, ValueError) as exc:
                text = f"cannot read that context: {exc}"
            messages.append(ModelMessage("assistant", raw))
            messages.append(
                ModelMessage(
                    "user",
                    text + "\n\nReturn the next-step JSON now.",
                )
            )
            log(
                f"[controller] {stage}: context {key} page {page}"
            )
            continue
        tool = str(parsed.get("action") or "").strip()
        if tool in {
            "list_files",
            "read_file",
            "search_files",
            "run",
        }:
            observation = _tool_observation(
                layout,
                parsed,
                repo_id,
                runner,
                watchdog.diagnoser_from(
                    client, project_model_name(layout.control)
                ),
            )
            if tool in {"list_files", "search_files"}:
                observation = window.store(
                    f"{tool} observation", observation
                )
            messages.append(ModelMessage("assistant", raw.strip()))
            messages.append(
                ModelMessage(
                    "user",
                    "OBSERVATION:\n"
                    + observation
                    + "\n\nReturn the next-step JSON now.",
                )
            )
            log(f"[controller] {stage}: {tool}")
            continue
        data = parsed
        if (
            not data.get("operation")
            and not data.get("action")
            and isinstance(data.get("actions"), list)
            and len(data["actions"]) == 1
            and isinstance(data["actions"][0], dict)
        ):
            data = data["actions"][0]
        operation = str(
            data.get("operation") or data.get("action") or ""
        ).strip().lower()
        if operation not in decision_operations(stage):
            # A reply that names an operation not offered at this stop is
            # refused before anything is recorded or changed; the decision
            # ends here, without asking again.
            preview = " ".join(str(raw).split())[:300]
            log(
                f"[controller] {stage}: refused operation "
                f"{operation!r}: not offered"
                + (f": {preview}" if preview else "")
            )
            raise ControllerOperationRefused(
                operation,
                stage=stage,
                message=(
                    "no answer could be obtained from the model service: "
                    f"operation {operation!r} is not offered at {stage}; "
                    "refused"
                    + (f": {preview}" if preview else "")
                ),
            )
        break
    decision = _decision_from_operation(operation, data)
    return _record_decision(
        ledger,
        project,
        stage,
        decision,
        calls=calls,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        cache_hit=cache_hit,
        cache_miss=cache_miss,
        log=log,
    )
