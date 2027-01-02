"""Release trains: one user request becomes a versioned release per repository.

A release is the unit the user cares about: they asked for a change, the
planner split it into tasks, and when every task is done the runtime audits
the change set as a whole and publishes one version in each repository the
request touched. Repositories release independently: a request that only
touches one repository creates one version, a request across several
repositories creates one release train with a version per repository.

The version comes from the repository itself. Tags or a ``CHANGELOG.md`` set
the base; without history the first release is ``0.1.0``. A patch increments
the patch number, a minor release the minor number, and a major release is
only meaningful from ``1.0.0`` onward (the first product release); before that
a breaking change is still a minor release.

Everything the runtime writes is an artifact in git: the release plan and the
audit live in the project control repository, the changelog and the release
record live in the released repository.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Mapping

from . import (
    activity,
    command_output,
    git_ops,
    prerelease,
    questions as question_store,
    tasks,
    transcripts,
    verdict_gate,
    versions,
)
from . import product as product_layer
from .artifacts import write_json, write_text
from .config import Settings
from .context_window import (
    CONTEXT_ACTION,
    ContextWindow,
    Item,
    PAGE_CHARS,
    read_stored_page,
)
from .instructions import instruction_context
from .layout import ProjectLayout
from .ledger import Ledger
from .model import (
    ModelClient,
    ModelError,
    ModelMessage,
    build_model_client,
    project_model_name,
)
from .model_output import json_objects, looks_like_tool_markup
from .native_tools import (
    Action,
    ActionDeclaration,
    ParsedAction,
    context_page_action,
)
from .program_manifest import entries as manifest_entries
from .session_context import budget_for
from .tokens import count_tokens
from .presets import (
    PresetError,
    find_preset,
    load_presets,
    tag_ref_paths,
    update_tag_refs,
    write_paths,
    write_version,
)
from .providers import ProviderError, get_provider
from .providers.github import GithubProvider
from .providers.github_api import GithubAPIError
from .providers.github_auth import (
    GithubAuth,
    GithubAuthError,
    GithubCredentialMissingError,
)

RELEASES_DIR = "docs/program/releases"
REPO_RELEASES_DIR = "releases"
CHANGELOG = "CHANGELOG.md"
INITIAL_VERSION = "0.1.0"
RELEASE_RETRY_SECONDS = 60
UNRESOLVED_RELEASE_DETAIL = (
    "the release has a failed or cancelled task"
)
RELEASE_CLASSES = {"patch", "minor", "major"}
CHANGELOG_SECTION = re.compile(
    r"^##\s+\[?v?(\d+\.\d+\.\d+(?:[-+][^\]]*)?)\]?", re.MULTILINE
)

CHANGELOG_HEADER = """# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
"""

AUDIT_PROMPT = """You audit a completed release before it is published.
Judge the change set as a whole, not task by task. The runtime process and
your role boundary are in the context; follow them.

You do not write requirements, edit code, commit or publish. You report
findings with evidence and decide the action for every finding: create a new
task, return an existing task to implementation, or take no action. The
runtime applies exactly your decision and never infers one. Write the summary
and findings in English (D-025), the project artifact language.

The owner's complete request history is in the context: every recorded
request and the owner's whole message history, as paged items. Compare the
delivered change set with the complete history directly, not only with the
latest request, a summary or the task specifications: every functional
requirement and named capability the owner ever asked for within the scope
stated below must be delivered and verified; a requirement the latest request
does not repeat is still binding. A requirement that the documents dropped or
silently substituted is a requirement_gap even when every task passed its own
review. Read the pages of the history you need; never decide from the latest
request or a summary alone. The release's requirement coverage matrix
is also in the context: verify every row against the delivered change set
and its evidence. A row with no delivering task, no acceptance or no
evidence is a requirement_gap, and an owner requirement inside the scope
below that is missing from the matrix is a requirement_gap.

Bounded release scope. A request may be sized into several releases that are
delivered one after another. The release record in the context then holds the
bounded scope of the release you audit: that release's own functionality
together with the part of the owner's request that belongs to it, and the
later releases the roadmap records, in their order, each with the
functionality it covers. When that scope is recorded, it is the scope of your
judgement:
- judge the change set against the audited release, and read the request
  history as context for that release rather than as a list of everything this
  change set must deliver;
- report every functionality of the audited release that the change set does
  not deliver;
- functionality the roadmap records for a later release is not missing from
  the audited release: never report it, never describe it as undelivered and
  never add it to the coverage matrix;
- a later release never excuses a gap in the audited release: functionality of
  the audited release is not moved to a later release to pass the audit;
- a prerequisite the audited release needs for its own functionality is part
  of its scope even when a later release needs it too;
- when the release record holds no bounded scope and the roadmap records no
  later release, the whole recorded request is the scope, exactly as
  described above.

Roadmap and other planned releases. The context also holds `roadmap` (every
recorded roadmap item, including items assigned to planned releases) and
`planned_releases` (other active or planned releases, with their tasks and
scope). Functionality assigned to another planned release or recorded on the
roadmap as a future release is outside this release's scope and is forbidden
inside it:
- never report it as missing, never add it to the coverage matrix and never
  create a task for it, even when the owner's request history names it;
- the absence of such a future deliverable is never a requirement_gap or any
  other finding for this release;
- do not include its tasks of other releases in this change set, and do not
  treat another release's planned tasks as this release's work;
- when bounded_scope is empty but roadmap or planned_releases record later
  deliverables, judge this release by its own request and change set alone
  and keep every roadmap or other-release deliverable out of its findings
  and coverage.

Ambiguity. The context lists every recorded owner question of the project with
the owner's recorded answer, or marks it unanswered or declined. Verify the
owner's request the release responds to against those recorded questions and
answers and against the owner's actual conversation, covering every ambiguity
you find rather than only the first:
- a resolution of an ambiguity not backed by a recorded owner question and the
  owner's recorded answer is a blocking finding; a planner assumption, a plan
  note or a summary never counts as the owner's answer;
- a recorded question that shows an ambiguity still unanswered or declined is
  reported as unresolved and is a blocking finding;
- an owner decision or requirement attributed to the owner that the owner's
  real conversation does not contain is a blocking finding;
- report each such ambiguity and each such unattributed owner decision or
  requirement as a finding with severity critical or major, return verdict
  fail, and give it a routable action (new_task, rework or product) so the
  release cannot pass its audit with it. Use action product when a recorded
  decision or the product description does not match the conversation or the
  owner's decision is needed.

Check:
- the product decisions: the change set must not contradict one, every
  decision recorded during this release must be explicitly present in the
  owner's real conversation or explicitly accepted, and two decisions must
  not contradict each other; an owner decision or requirement attributed to
  the owner must be present in, or follow directly from, the owner's real
  conversation;
- the requirements of the user's request against what the tasks changed;
- regressions in existing behaviour and cross-repository contracts;
- security defects, leaked secrets, unsafe input and authorization;
- data migrations, destructive operations and rollback;
- tests and evidence: a criterion is passed only when its command or review
  evidence is present;
- end-to-end verification: a product with a UI was verified through the real
  UI on the full stack; real local services, databases and integral parts
  from sibling repositories ran for real; only genuinely external calls were
  stubbed. A skipped real e2e, a stand-in for user behavior or an acceptance
  that only a stub satisfies is a finding.
- the unit suites and program e2e commands the runtime ran once for this
  audit: `run_results` in the context lists every recorded command with its
  exit code, its working directory when captured, the output key that holds
  its complete output, the output's full size, its page count and the tail
  page that carries its end. An output that fits one page is in the context
  whole; a longer output is delivered as its first page and its tail page
  with the way to request any page through `context_page`. A nonzero exit is
  a release defect when the check belongs to this release's scope. Report it
  as a finding — code_defect for a unit failure, code_defect when a task
  broke an e2e behaviour, requirement_gap when a required behaviour is
  missing.
- documentation is text: judge it by reading. Never propose a test, guard or
  automated check for a documentation file, and never report the absence of
  such a test as a defect.

A finding is blocking only when shipping it would break the product, lose or
leak data, break a contract or leave a required check unverified. Style and
optional improvements are non-blocking. Use only the evidence in the context;
never invent a file, a result or a decision.

Reviewing a large change set. When the change set is larger than you can
read in one pass, delegate chunks to reviewer subagents: with native tools
call the review_chunk tool with the files; without native tools return only
{"action": "review_chunk", "files": ["<repo>:<path>", ...]} as one JSON
object and nothing else. A reviewer subagent examines exactly those files
with these same rules and returns its findings to you. You may delegate
several chunks; chunks may overlap when the same code matters in different
contexts, because the split preserves integrity, not an economical
partition. After the reviewer findings, re-check each concrete finding
against the diff pages yourself and return the final audit verdict: a
subagent finding is evidence to verify, never an accepted verdict. Do not
delegate a change set you can read directly.

Changes outside the request. The change set may contain work that happened in
parallel outside the release: the owner's other edits, another agent's work,
or work delivered earlier. Such a change is not a defect merely because the
owner's request does not mention it; that is exactly what a third-party
change is, and the process must account for it. The default is to keep it:
treat it as valid and attribute it to a task of its own with action
"new_task" (the behaviour it delivers), or to the existing task that already
owns it, so the change is reviewed. Roll a third-party change back only in
two cases: (a) it contradicts an accepted product decision; (b) it is
incomplete or invalid — it breaks the code, a test, an existing behaviour or
a contract. A different but working behaviour is not invalid. Never send work
back, and never report a defect, solely because the request did not name the
change: the absence of a requirement in the request is not a justification
for a rollback. The project instruction files are the owner's record, so a
decision recorded in FORGEL.md is the owner's decision and is not a finding
for lacking a separate message.

Classify every finding by kind:
- "requirement_gap": the change set does not deliver a required behaviour or
  contradicts the request. State the missing or wrong user-visible behaviour
  in product terms, the evidence the release requires, and use action
  "new_task" with the functional request. A gap finding never offers a
  fallback that accepts a record instead of the behaviour. Never propose an
  implementation.
- "code_defect": a concrete fault in the changed code. Name the release task
  that introduced it, the file, line or commit and what is wrong, and use
  action "rework" with that task and concrete feedback; its specification is
  not rewritten.
- "process_defect": the work violates the process — a requirement demanded
  another repository, another role's stage, an unpublished artifact, a
  commit/push/publish step or a test on documentation, or a product change is
  not attributed to a reviewed task. It does not stop the release: use
  "rework" when an existing task should cover the change, or "new_task" with
  the behaviour the change delivers when it needs a reviewed task of its own.
  Attribution is the fix; a third-party change is kept and reviewed, never
  removed for being outside the request, except under the two rollback cases
  above.

Version policy: while the release is being built, a feature whose independent
review passed carries an internal alpha version (for example
``X.Y.Z-alpha.3``) in the code and as a tag, and a dependency names the
internal version it needs. The final version does not exist yet and MUST NOT
be present. The runtime writes the internal version commit and tag itself,
after the feature passed its independent review; they are process-owned and
are not an unreviewed product change. After your audit passes, the release
finalizer replaces every internal alpha with the final version; the runtime
then tags and publishes. Do not report the absence of the final version, or
the presence of an internal alpha, as a defect. A final version written
before publication, or a dependency on a final version the runtime has not
published, is the defect.

Every finding carries an action; the audit does not stop the release and does
not ask the owner to decide. A blocking finding without a usable action is an
unrouted finding: the runtime stops the release for the controlling agent
instead of inventing work.

Actions:
- "new_task": the finding needs work of its own. Put the new task in
  ``task``: a short ``title``, a functional ``request`` in product terms, one
  or more ``acceptance`` criteria, and the ``repo_id`` where the work lives.
  The request must name behaviour only: never a command, file, test,
  interface, schema, commit step or other implementation detail. The
  requirements writer formalizes it.
- "rework": the finding is a concrete defect in an existing release task.
  Put that task's ``task_id`` and concrete ``feedback`` for its implementation.
- "product": a recorded product decision, or the product description, does
  not match the owner's real conversation, or two decisions contradict each
  other. Put the concrete defect in ``feedback``. The product agent re-checks
  the decision list against the conversation and either corrects a recording
  error or returns one question with options for the owner; the release waits
  for that answer.
- "none": the finding is advisory and needs no work.

Never put a command, file list, test or runtime step into a requirement; you
write no requirements. A suggestion is advisory and stays behaviour-level.

Return the current requirement coverage matrix in ``coverage``: one row per
material owner requirement and named capability of the audited scope, the
indices of the tasks that deliver it (from the task list you receive), the
acceptance criteria and the concrete evidence. Correct a stale claim, add a missing row (for example
the installation and engine-version requirement), and give a requirement with
no delivering task an empty task list. The matrix is the release's live
coverage, not the plan-time claim.

Native tools. When the model service supports native tool calls, use the
declared tools instead of JSON text: call context_page to read a page of a
paged context item, call review_chunk with the files to delegate a review
chunk, and call submit_audit with the verdict, summary, coverage and findings
for the final audit. Never write a tool call as JSON text, DSML, XML or
provider-specific function markup when native tools are available. Without
native tools, return exactly one JSON object:
{"verdict": "pass" | "fail",
 "summary": "what the audit concluded",
 "coverage": [
   {"requirement": "owner requirement or capability",
    "tasks": [0, 2],
    "acceptance": ["the acceptance criterion that verifies it"],
    "evidence": "test command, QA or review verdict, or artifact"}],
 "findings": [
   {"kind": "requirement_gap" | "code_defect" | "process_defect",
    "severity": "critical" | "major" | "minor",
    "repo_id": "one repository from the change set",
    "issue": "one sentence naming the defect",
    "behavior": "the missing or wrong user-visible behaviour, or the behaviour the unattributed change delivers (requirement_gap and process_defect)",
    "task_id": "the existing release task for a rework action; when known for the defect",
    "evidence": "file, line, commit or result and what is wrong",
    "suggestion": "advisory, behaviour-level only",
    "action": "new_task" | "rework" | "product" | "none",
    "feedback": ["concrete instruction for a rework"],
    "task": {"title": "short task title",
             "request": "functional request, behaviour only",
             "acceptance": ["observable result that proves it"],
             "repo_id": "one repository from the project"}}
 ]}
"""


_AUDIT_TASK_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "request": {"type": "string"},
        "acceptance": {"type": "array", "items": {"type": "string"}},
        "repo_id": {"type": "string"},
    },
}

_AUDIT_FINDING_SCHEMA = {
    "type": "object",
    "properties": {
        "kind": {
            "type": "string",
            "enum": ["requirement_gap", "code_defect", "process_defect"],
        },
        "severity": {
            "type": "string",
            "enum": ["critical", "major", "minor"],
        },
        "repo_id": {"type": "string"},
        "issue": {"type": "string"},
        "behavior": {"type": "string"},
        "task_id": {"type": "string"},
        "evidence": {"type": "string"},
        "suggestion": {"type": "string"},
        "action": {
            "type": "string",
            "enum": ["new_task", "rework", "product", "none"],
        },
        "feedback": {"type": "array", "items": {"type": "string"}},
        "task": _AUDIT_TASK_SCHEMA,
    },
}

_AUDIT_COVERAGE_SCHEMA = {
    "type": "object",
    "properties": {
        "requirement": {"type": "string"},
        "tasks": {"type": "array", "items": {"type": "integer"}},
        "acceptance": {"type": "array", "items": {"type": "string"}},
        "evidence": {"type": "string"},
    },
}

AUDIT_DECLARATION = ActionDeclaration(
    [
        Action(
            "context_page",
            "Read one page of a paged context item when the first page is "
            "not enough.",
            {
                "key": {
                    "type": "string",
                    "description": "Context item key from the manifest.",
                },
                "page": {
                    "type": "integer",
                    "description": "1-based page number.",
                },
            },
            ["key", "page"],
        ),
        Action(
            "review_chunk",
            "Delegate files of the change set to a reviewer subagent; each "
            "entry is <repo>:<path>.",
            {
                "files": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Files to examine, each as <repo>:<path>.",
                }
            },
            ["files"],
        ),
        Action(
            "submit_audit",
            "Submit the final release audit verdict: verdict, summary, "
            "coverage matrix and findings with the action for every finding.",
            {
                "verdict": {"type": "string", "enum": ["pass", "fail"]},
                "summary": {"type": "string"},
                "coverage": {
                    "type": "array",
                    "items": _AUDIT_COVERAGE_SCHEMA,
                },
                "findings": {
                    "type": "array",
                    "items": _AUDIT_FINDING_SCHEMA,
                },
            },
            ["verdict", "summary", "findings", "coverage"],
        ),
    ]
)

_AUDIT_NATIVE_INSTRUCTION = (
    "\n\nThe tools are declared natively: call context_page to read a page, "
    "review_chunk to delegate files to a reviewer subagent, and submit_audit "
    "with verdict, summary, coverage and findings for the final audit. "
    "Never write a tool call as JSON text or tool-call markup. If you need "
    "a page or a reviewer first, call that tool and wait for its result, "
    "then call submit_audit."
)

AUDIT_REVIEW_DECLARATION = ActionDeclaration(
    [
        Action(
            "report_findings",
            "Report the concrete findings found in the delegated change "
            "chunk.",
            {
                "findings": {
                    "type": "array",
                    "items": _AUDIT_FINDING_SCHEMA,
                }
            },
            ["findings"],
        ),
        context_page_action(),
    ]
)

_AUDIT_SUBAGENT_NATIVE_INSTRUCTION = (
    "\n\nThe tool is declared natively: call report_findings with the "
    "concrete findings and nothing else. Never write JSON or tool-call "
    "markup as text."
)


AUDIT_VERDICT_GATE_PROMPT = """You review one release audit result before
the runtime acts on it, whether the auditor returned pass or fail. You do not
audit the change set again, edit code, write requirements, add findings of
your own or route findings. Your only task is to judge whether the returned
result is valid against the same recorded evidence the audit was performed
on: the delivered change set, the release record and bounded scope,
roadmap, planned releases, request history, recorded run exit codes and
outputs, unit and end-to-end results, the acceptance evidence of the release's
tasks, and the recorded owner decisions.

Agree with the result when its verdict and findings are consistent with that
evidence: a pass while every required check passed, no blocking finding is
recorded and every acceptance criterion has evidence; or a fail with at least
one finding the evidence supports and a usable action where the finding is
blocking. A fail carrying only non-blocking supported findings is valid.
Return the result to the auditor when the result contradicts the evidence: a
pass while a required check failed, while the result records a blocking
finding or while an acceptance criterion has no evidence; a fail that states
no finding or a finding the evidence does not support; a finding outside the
audited release's bounded scope, or a blocking finding without a usable
action; a verdict that is missing or contradicts the result's own content; or
an acceptance criterion or requirement the result was asked to judge that it
does not cover with evidence. Name the concrete errors so the auditor can
correct them. Never add a new finding and never replace the auditor's
verdict: only return the result with the errors it must correct.

Use the declared native tools when the model service supports them: call
agree or return with your reason and errors, and call context_page to read a
page. When you agree with a verdict that carries findings, state for each
finding whether the recorded evidence supports it, with the reason and the
evidence relied on; an unsupported finding is rejected and is not enforced as
blocking. When native tools are not available, reply with exactly one JSON
object and nothing else:
{"decision": "agree" | "return",
 "reason": "one short sentence",
 "findings": [
   {"index": 1, "supported": true, "reason": "why it stands or falls",
    "evidence": "the recorded evidence relied on"}],
 "errors": ["concrete error for the auditor", "another error"]}
Return JSON only; do not use tool-call markup, XML or provider-specific
function calls.
"""

AUDIT_VERDICT_GATE_DECLARATION = verdict_gate.verdict_gate_declaration("audit")


class ReleaseError(RuntimeError):
    """The release cannot be planned or published."""


class ReleaseConflict(RuntimeError):
    """The release changed on disk while a caller held an older copy of it."""


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _today() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def _retry_at(seconds: float = RELEASE_RETRY_SECONDS) -> str:
    return (
        datetime.now(timezone.utc) + timedelta(seconds=seconds)
    ).isoformat(timespec="seconds")


def _due(moment: str) -> bool:
    return not moment or moment <= _now()


def _record_release_error(
    release: dict[str, Any],
    stage: str,
    message: object,
    task_id: str = "",
) -> None:
    """Record an internal failure for the controller; do not retry it."""

    text = str(message).strip() or f"{stage} failed"
    try:
        retries = int(release.get("error_retries") or 0) + 1
    except (TypeError, ValueError):
        retries = 1
    release["error_retries"] = retries
    release["last_error"] = {
        "stage": stage,
        "task": task_id,
        "message": text,
        "retries": retries,
        "at": _now(),
    }


def _hand_back_release(
    release: dict[str, Any],
    layout: ProjectLayout,
    actions: list[str],
    release_id: str,
    log: Callable[[str], None],
) -> None:
    """Return an internal failure to the controller, or stop at the cap."""

    retries = int(release.get("error_retries") or 0)
    release["status"] = "running"
    release["detail"] = ""
    release["next_at"] = ""
    save_release(layout, release)
    actions.append(f"controller:{release_id}")
    log(
        f"[release] {release_id}: internal failure handed back to the "
        f"controller ({retries} attempts)"
    )


def _hand_back_audit(
    release: dict[str, Any],
    layout: ProjectLayout,
    log: Callable[[str], None],
) -> None:
    """Return an audit operation failure to the audit controller."""

    retries = int(release.get("error_retries") or 0)
    release["status"] = "running"
    release["detail"] = ""
    release["next_at"] = ""
    release["controller_retry"] = True
    save_release(layout, release)
    log(
        f"[release] {release['id']}: audit failure handed back to the "
        f"controller ({retries} attempts)"
    )


def _hand_audit_failure_to_controller(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    layout: ProjectLayout,
    release: dict[str, Any],
    items: list[dict[str, Any]],
    client: ModelClient | None,
    log: Callable[[str], None],
) -> str:
    """Let the controlling agent decide after audit findings failed to route.

    A routing failure is an internal error, not a verdict: the auditor is
    not asked again. The controller receives the recorded audit findings and
    the routing error and chooses the next operation; the flag is cleared
    only after that decision is applied.
    """

    audit = dict(release.get("audit") or {})
    blocking = [
        finding
        for finding in audit.get("findings") or []
        if str(finding.get("severity") or "").lower()
        in {"critical", "major"}
    ]
    if ledger is None or client is None:
        error = "no model is configured for the controlling agent"
        decision = None
    else:
        from . import controller

        error = ""
        try:
            decision = controller.decide(
                settings,
                ledger,
                project,
                layout,
                "release_audit",
                {
                    "release": {
                        "id": release.get("id"),
                        "title": release.get("title"),
                        "request": release.get("request"),
                        "status": release.get("status"),
                        "detail": release.get("detail"),
                        "next_at": release.get("next_at"),
                        "retry_at": release.get("next_at"),
                        "error_retries": release.get(
                            "error_retries", 0
                        ),
                        "last_error": release.get("last_error") or {},
                        "repos": release.get("repos") or {},
                    },
                    "last_error": release.get("last_error") or {},
                    "audit": {
                        "rounds": audit.get("rounds"),
                        "verdict": audit.get("verdict"),
                        "summary": audit.get("summary"),
                        "findings": blocking,
                    },
                    "tasks": [
                        {
                            "id": item.get("id"),
                            "title": item.get("title"),
                            "status": item.get("status"),
                        }
                        for item in items
                    ],
                },
                client,
                log,
            )
        except controller.ControllerOperationRefused as exc:
            # An operation not offered at this stop changes nothing; the
            # controlling agent keeps the work.
            log(f"[controller] release audit decision refused: {exc}")
            return "refused"
        except Exception as exc:  # noqa: BLE001 - report the failure
            decision = None
            error = str(exc)
            log(
                f"[controller] release audit decision failed: {exc}"
            )
    if decision is None:
        _record_release_error(
            release, "audit_controller", error or "no decision"
        )
        release["status"] = "failed"
        release["detail"] = (
            "the controlling agent was unavailable: "
            + (error or "no decision")
        )
        release["next_at"] = ""
        release.pop("controller_retry", None)
        save_release(layout, release)
        log(
            f"[release] {release['id']}: {release['detail']}; "
            "no automatic retry"
        )
        return "failed"
    from . import controller

    if decision.operation not in controller.decision_operations(
        "release_audit"
    ):
        log(
            f"[controller] release audit decision: operation "
            f"{decision.operation!r} is not offered at release_audit; "
            "refused"
        )
        return "refused"
    action = controller.release_action(decision.operation)
    if action == "audit":
        release["status"] = "running"
        release["detail"] = ""
        release["next_at"] = ""
        release.pop("controller_retry", None)
        _clear_release_error(release)
        save_release(layout, release)
        log(
            f"[release] {release['id']}: controller chose "
            f"{decision.operation}: audit the release again"
        )
        return "audit"
    if action == "ask_user":
        release["status"] = "blocked"
        release["detail"] = (
            decision.question
            or decision.reason
            or audit.get("summary")
            or "the audit failed"
        )
        release.pop("controller_retry", None)
        _clear_release_error(release)
        save_release(layout, release)
        log(
            f"[release] {release['id']}: needs the owner: "
            f"{release['detail']}"
        )
        return "blocked"
    if action == "block":
        release["status"] = "blocked"
        release["detail"] = (
            decision.reason
            or decision.summary
            or audit.get("summary")
            or "the audit failed"
        )
        release.pop("controller_retry", None)
        _clear_release_error(release)
        save_release(layout, release)
        log(
            f"[release] {release['id']}: blocked by the controller: "
            f"{release['detail']}"
        )
        return "blocked"
    if action == "fix":
        try:
            routed = _route_findings(
                settings,
                ledger,
                project,
                layout,
                release,
                blocking,
                client,
                log,
            )
        except Exception as exc:  # noqa: BLE001 - keep the train
            _record_release_error(release, "audit_fix", exc)
            _hand_back_audit(release, layout, log)
            return "controller"
        if routed:
            release["status"] = "running"
            release["detail"] = ""
            release["next_at"] = ""
            release.pop("controller_retry", None)
            _clear_release_error(release)
            save_release(layout, release)
            return "audit"
    release["status"] = "blocked"
    release["detail"] = (
        decision.reason
        or decision.summary
        or audit.get("summary")
        or "the audit failed"
    )
    release.pop("controller_retry", None)
    _clear_release_error(release)
    save_release(layout, release)
    return "blocked"


def _clear_release_error(release: dict[str, Any]) -> None:
    release.pop("last_error", None)
    release["error_retries"] = 0


def _slug(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug[:48] or "release"


def new_release_id(title: str) -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
    return f"{stamp}_{_slug(title)}"


def parse_version(value: str) -> tuple[int, int, int] | None:
    components = versions.components(value)
    if components is None or len(components) != 3:
        return None
    return (components[0], components[1], components[2])


def _format(version: tuple[int, int, int]) -> str:
    return "%d.%d.%d" % version


def discover_base(repo: Path) -> tuple[str | None, str]:
    """The last released version of a repository and where it came from."""

    versions: list[tuple[int, int, int]] = []
    sources: list[str] = []
    if (repo / ".git").exists():
        for tag in git_ops.tags(repo):
            # Internal alpha tags are development markers, not releases.
            if not prerelease.is_final(tag):
                continue
            parsed = parse_version(tag)
            if parsed is not None:
                versions.append(parsed)
                sources.append(f"tag {tag}")
    changelog = repo / CHANGELOG
    if changelog.is_file():
        try:
            text = changelog.read_text(encoding="utf-8")
        except OSError:
            text = ""
        for match in CHANGELOG_SECTION.finditer(text):
            line_end = text.find("\n", match.start())
            line = text[
                match.start() : line_end if line_end >= 0 else len(text)
            ]
            if "unreleased" in line.lower():
                continue
            if not prerelease.is_final(match.group(1)):
                continue
            parsed = parse_version(match.group(1))
            if parsed is not None:
                versions.append(parsed)
                sources.append(f"changelog {match.group(1)}")
    if not versions:
        return None, "no release history"
    latest = max(versions)
    return _format(latest), sources[-1] if sources else "release history"


def discover_planned(repo: Path) -> str:
    """A version the repository already marks as ``Unreleased``."""

    changelog = repo / CHANGELOG
    if not changelog.is_file():
        return ""
    try:
        text = changelog.read_text(encoding="utf-8")
    except OSError:
        return ""
    planned: list[tuple[int, int, int]] = []
    for match in CHANGELOG_SECTION.finditer(text):
        line_end = text.find("\n", match.start())
        line = text[
            match.start() : line_end if line_end >= 0 else len(text)
        ]
        if "unreleased" not in line.lower():
            continue
        if not prerelease.is_final(match.group(1)):
            continue
        parsed = parse_version(match.group(1))
        if parsed is not None:
            planned.append(parsed)
    return _format(max(planned)) if planned else ""


def _preset_id(
    settings: Settings | None,
    repo: Path,
    entry: Mapping[str, Any],
) -> str:
    if settings is None:
        return ""
    try:
        preset = find_preset(
            load_presets(settings.registry_path), repo, entry
        )
    except PresetError:
        return ""
    return preset.id if preset is not None else ""


def _version_after(base: str | None, planned: str, release_class: str) -> str:
    kind = str(release_class or "").strip().lower()
    if kind == "major":
        current = parse_version(base or "")
        if current is None or current < (1, 0, 0):
            return "1.0.0"
    if planned:
        current = parse_version(base or "")
        target = parse_version(planned)
        if target is not None and (current is None or target > current):
            return planned
    return next_version(base, release_class)


def next_version(base: str | None, release_class: str) -> str:
    """The next version for a release class.

    No history: the first release is 0.1.0. Before 1.0.0 a major release is the
    first product release and becomes 1.0.0; after that a major release opens a
    new major line.
    """

    kind = str(release_class or "").strip().lower()
    if kind not in RELEASE_CLASSES:
        kind = "minor"
    parsed = parse_version(base or "")
    if parsed is None:
        return INITIAL_VERSION
    major, minor, patch = parsed
    if kind == "major":
        if (major, minor, patch) < (1, 0, 0):
            return "1.0.0"
        return "%d.0.0" % (major + 1)
    if kind == "minor":
        return "%d.%d.0" % (major, minor + 1)
    return "%d.%d.%d" % (major, minor, patch + 1)


def fix_release_versions(
    layout: ProjectLayout, release: dict[str, Any]
) -> bool:
    """Fix each repository's version when active work on a release begins.

    The version is derived from the latest version actually published at this
    moment, never from a value recorded while the release was being planned.
    The fixed value stays on the release for the remainder of its life,
    including after a pause and a resume.
    """

    kind = str(release.get("release_class") or "minor")
    changed = False
    for repo_id, data in (release.get("repos") or {}).items():
        if not isinstance(data, dict):
            continue
        repo = layout.repo_path(str(repo_id))
        base_version, source = discover_base(repo)
        version = _version_after(
            base_version, discover_planned(repo), kind
        )
        data["base_version"] = base_version or ""
        data["base_source"] = source
        data["planned_version"] = version
        data["version"] = version
        changed = True
    return changed


def release_dir(layout: ProjectLayout, release_id: str) -> Path:
    return layout.artifact(f"{RELEASES_DIR}/{release_id}")


def release_path(
    layout: ProjectLayout, release_id: str, name: str
) -> Path:
    return release_dir(layout, release_id) / name


def release_tasks(
    layout: ProjectLayout, release_id: str
) -> list[dict[str, Any]]:
    return [
        task
        for task in tasks.list_tasks(layout)
        if str(task.get("release_id") or "") == release_id
    ]


def release_task_ids(
    layout: ProjectLayout, release: Mapping[str, Any]
) -> list[str]:
    """The tasks of the current plan, derived from the release id.

    A task that carries the release id belongs to it; a replanned task is
    excluded both by the release's superseded list and by its own result.
    The recorded list is bookkeeping and must not be trusted over this.
    """

    release_id = str(release.get("id") or "")
    if not release_id:
        return []
    plan_id = str(release.get("plan_id") or "")
    superseded = {
        str(item) for item in release.get("superseded_tasks") or []
    }
    items: list[dict[str, Any]] = []
    for task in release_tasks(layout, release_id):
        task_id = str(task.get("id") or "")
        result = task.get("result") or {}
        if task_id in superseded:
            continue
        if str(result.get("superseded_by") or "") == "release_replan":
            continue
        task_plan = str(task.get("plan_id") or "")
        if plan_id and task_plan and task_plan != plan_id:
            # A task of an abandoned earlier plan, not the current one.
            continue
        items.append(task)
    items.sort(
        key=lambda task: (
            int(task.get("order") or 0),
            str(task.get("id") or ""),
        )
    )
    return [str(task["id"]) for task in items]


def sync_release_tasks(
    layout: ProjectLayout, release: dict[str, Any]
) -> bool:
    """Repair a release's task bookkeeping from the release id.

    Tasks of an abandoned earlier plan are cancelled and recorded as
    superseded; the task list becomes the current plan's tasks. A stale or
    lost list therefore cannot duplicate work or keep ghost tasks in the
    train.
    """

    release_id = str(release.get("id") or "")
    if not release_id:
        return False
    plan_id = str(release.get("plan_id") or "")
    superseded = [
        str(item) for item in release.get("superseded_tasks") or []
    ]
    known = set(superseded)
    changed = False
    if plan_id:
        for task in release_tasks(layout, release_id):
            task_id = str(task.get("id") or "")
            task_plan = str(task.get("plan_id") or "")
            if (
                not task_plan
                or task_plan == plan_id
                or task_id in known
            ):
                continue
            if str(task.get("status") or "") == "done":
                # Completed work is never cancelled by bookkeeping: a task
                # that finished under an earlier plan belongs to the current
                # one with its result kept.
                tasks.update_task(layout, task_id, plan_id=plan_id)
                changed = True
                continue
            result = dict(task.get("result") or {})
            if (
                str(result.get("superseded_by") or "")
                == "release_replan"
            ):
                continue
            result["summary"] = "superseded by release replan"
            result["superseded_by"] = "release_replan"
            tasks.update_task(
                layout, task_id, status="cancelled", result=result
            )
            superseded.append(task_id)
            known.add(task_id)
            changed = True
    if changed:
        release["superseded_tasks"] = superseded
    derived = release_task_ids(layout, release)
    if [str(item) for item in release.get("tasks") or []] != derived:
        release["tasks"] = derived
        changed = True
    if changed:
        save_release(layout, release)
    return changed


def cancel_empty_release(
    layout: ProjectLayout, task_id: str
) -> str:
    """Cancel a task's release when no task in it is left to run.

    Returns the release id when the release was cancelled, else an empty
    string.
    """

    task = tasks.get_task(layout, task_id)
    if task is None:
        return ""
    release_id = str(task.get("release_id") or "")
    if not release_id:
        return ""
    release = load_release(layout, release_id)
    if release is None:
        return ""
    if str(release.get("status") or "") in TERMINAL_RELEASE_STATUSES:
        return ""
    items = release_tasks(layout, release_id)
    if not items:
        return ""
    empty = not any(
        str(item.get("status") or "") != "cancelled" for item in items
    )
    if empty:
        release["status"] = "cancelled"
        release["detail"] = "every task in the release was cancelled"
    # A cancelled task stays in the release record in its own state, so the
    # release plan shows it as cancelled rather than failed, paused or done.
    release["tasks"] = release_task_ids(layout, release)
    save_release(layout, release)
    return release_id if empty else ""


def load_release(
    layout: ProjectLayout, release_id: str
) -> dict[str, Any] | None:
    path = release_path(layout, release_id, "release.json")
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return data if isinstance(data, dict) else None


def list_releases(layout: ProjectLayout) -> list[dict[str, Any]]:
    root = layout.artifact(RELEASES_DIR)
    if not root.is_dir():
        return []
    items: list[dict[str, Any]] = []
    for path in sorted(root.glob("*/release.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(data, dict) and data.get("id"):
            items.append(data)
    return items


def _note_state(release: dict[str, Any]) -> tuple[str, str, int]:
    """Keep the states a release passed through, newest last.

    A release records the stage it is in the way a task does, so the progress
    of a running release is read from its own record and not from a second
    source. A state that is saved again without changing adds nothing. Returns
    the entered state, its moment and its history position, or empty values
    when unchanged.
    """

    status = str(release.get("status") or "")
    if not status:
        return "", "", 0
    history = [
        dict(item)
        for item in (release.get("state_history") or [])
        if isinstance(item, dict) and str(item.get("status") or "")
    ]
    if history and str(history[-1].get("status") or "") == status:
        return "", "", 0
    moment = _now()
    history.append({"status": status, "at": moment})
    release["state_history"] = history[-tasks.STATE_HISTORY_LIMIT :]
    return status, moment, len(history)


def _stored_release_revision(path: Path) -> int:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return 0
    if not isinstance(data, dict):
        return 0
    try:
        return int(data.get("revision") or 0)
    except (TypeError, ValueError):
        return 0


def _ensure_release_current(
    layout: ProjectLayout, release: Mapping[str, Any]
) -> None:
    """Refuse to work from a copy of a release that changed on disk.

    Owner messages are taken up at a step boundary of the work that runs,
    so a replan or another release operation can change the same release
    while a long call still holds the copy it loaded earlier. Comparing the
    recorded revision before writing keeps that older copy from replacing
    the newer state.
    """

    release_id = str(release.get("id") or "")
    if not release_id:
        return
    current = load_release(layout, release_id)
    if current is None:
        return
    known = release.get("revision")
    if known is None:
        return
    if int(current.get("revision") or 0) != int(known):
        raise ReleaseConflict(
            f"release {release_id} changed on disk while it was being "
            f"processed (revision {current.get('revision') or 0}, this "
            f"copy has {known}); reload it before continuing"
        )


def save_release(
    layout: ProjectLayout,
    release: dict[str, Any],
) -> None:
    path = release_path(layout, str(release["id"]), "release.json")
    current = _stored_release_revision(path) if path.exists() else 0
    known = release.get("revision")
    if known is not None:
        try:
            base = int(known)
        except (TypeError, ValueError):
            base = -1
        if base != current:
            raise ReleaseConflict(
                f"release {release['id']} changed on disk since it was "
                f"loaded (revision {current}, this copy has {known}); "
                "reload it before saving"
            )
    release["revision"] = current + 1
    entered, moment, position = _note_state(release)
    write_json(
        path,
        release,
    )
    write_text(
        release_path(layout, str(release["id"]), "plan.md"),
        render_plan(release, release_tasks(layout, str(release["id"]))),
    )
    if entered:
        activity.transition(
            layout,
            work="release",
            work_id=str(release["id"]),
            title=str(release.get("title") or ""),
            status=entered,
            at=moment,
            index=position,
        )


def _repo_tasks(
    release: Mapping[str, Any], tasks_list: list[dict[str, Any]]
) -> dict[str, list[dict[str, Any]]]:
    grouped: dict[str, list[dict[str, Any]]] = {}
    for task in tasks_list:
        repo_id = str(task.get("repo_id") or "")
        if not repo_id:
            continue
        grouped.setdefault(repo_id, []).append(task)
    return grouped


def render_plan(
    release: Mapping[str, Any],
    tasks_list: list[dict[str, Any]],
) -> str:
    grouped = _repo_tasks(release, tasks_list)
    repo_lines: list[str] = []
    for repo_id, items in grouped.items():
        repo = dict((release.get("repos") or {}).get(repo_id) or {})
        base = str(repo.get("base_version") or "")
        version = str(repo.get("version") or "")
        status = str(repo.get("status") or "pending")
        line = f"- `{repo_id}` — {status}"
        if repo.get("preset"):
            line += f", preset {repo['preset']}"
        if base:
            line += f", base {base}"
        if version:
            line += f", releases {version}"
        elif repo.get("planned_version"):
            line += f", planned {repo['planned_version']}"
        repo_lines.append(line)
    task_lines = "\n".join(
        f"- `{task.get('id')}` — {task.get('title')} "
        f"({task.get('repo_id') or '—'}, {task.get('status')})"
        for task in tasks_list
    )
    audit = dict(release.get("audit") or {})
    scope = product_layer.scope_statement(release.get("scope")) or (
        "The whole recorded request."
    )
    return f"""# Release plan {release.get('id')}

- Project: `{release.get('project')}`
- Request: {release.get('title')}
- Class: {release.get('release_class')}
- Status: {release.get('status')}
- Created: {release.get('created_at')}
{'- Plan: `' + str(release.get('plan_id')) + '`' if release.get('plan_id') else ''}

## Release scope

{scope}

## Request

{release.get('request') or '—'}

## Repositories

{chr(10).join(repo_lines) or '- none'}

## Tasks

{task_lines or '- none'}

## Audit

- Rounds: {audit.get('rounds', 0)}
- Verdict: {audit.get('verdict') or 'not run'}
- Report: `{audit.get('report') or '—'}`
"""


def plan_release(
    layout: ProjectLayout,
    project: Mapping[str, Any],
    release_id: str,
    title: str,
    request: str,
    release_class: str,
    task_items: list[dict[str, Any]],
    plan_id: str = "",
    ledger: Ledger | None = None,
    settings: Settings | None = None,
    scope: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Record the release plan for a user request and its tasks.

    An existing release keeps its identity and accumulated state: its attached
    repositories, carried completed tasks, superseded-task bookkeeping and the
    rest of its record are updated in place rather than replaced.
    """

    kind = str(release_class or "").strip().lower()
    if kind not in RELEASE_CLASSES:
        kind = "minor"
    existing = load_release(layout, release_id)
    if existing is not None:
        release = dict(existing)
        release["project"] = str(
            existing.get("project") or project["id"]
        )
        release["title"] = title.strip() or request.strip()[:80]
        release["request"] = request.strip()
        release["release_class"] = kind
        release["plan_id"] = plan_id
        if scope is not None:
            # The bounded scope of this release, empty for a whole request.
            release["scope"] = dict(scope)
        release.setdefault("scope", {})
        release["status"] = "planned"
        release["detail"] = ""
        release["tasks"] = [str(task["id"]) for task in task_items]
        release.setdefault("repos", {})
        # A new plan is not covered by the audit outcome of the plan it
        # replaces; the release awaits audit of its new change set.
        release["audit"] = {
            "rounds": 0,
            "verdict": "",
            "summary": "",
            "report": "",
            "task_ids": [],
        }
    else:
        grouped = _repo_tasks({}, task_items)
        entries = {
            str(entry["id"]): entry for entry in manifest_entries(layout)
        }
        repos: dict[str, dict[str, Any]] = {}
        for repo_id in grouped:
            repo = layout.repo_path(repo_id)
            base_sha = ""
            if (repo / ".git").exists():
                try:
                    base_sha = git_ops.head_sha(repo)
                except git_ops.GitOperationError:
                    base_sha = ""
            base_version, source = discover_base(repo)
            repos[repo_id] = {
                "base_sha": base_sha,
                "base_version": base_version or "",
                "base_source": source,
                "preset": _preset_id(
                    settings, repo, entries.get(repo_id, {})
                ),
                # Determined when active work on the release begins, never at
                # planning time.
                "planned_version": "",
                "version": "",
                "status": "pending",
                "tag": "",
                "sha": "",
                "release": "",
                "detail": "",
            }
        release = {
            "id": release_id,
            "project": project["id"],
            "title": title.strip() or request.strip()[:80],
            "request": request.strip(),
            "release_class": kind,
            "plan_id": plan_id,
            # The bounded scope of this release, empty for a whole request.
            "scope": dict(scope or {}),
            "created_at": _now(),
            "status": "planned",
            "tasks": [str(task["id"]) for task in task_items],
            "repos": repos,
            "audit": {
                "rounds": 0,
                "verdict": "",
                "summary": "",
                "report": "",
                "task_ids": [],
            },
            "control_push": {},
            "finalized_at": "",
            "detail": "",
        }
    save_release(layout, release)
    try:
        tasks.commit_control(
            layout,
            f"Release plan {release_id}",
            tasks.release_control_paths(layout, release_id),
        )
    except Exception:  # noqa: BLE001 - a commit must not undo the plan
        pass
    if ledger is not None:
        refs = [f"{RELEASES_DIR}/{release_id}/plan.md"]
        coverage_ref = f"{RELEASES_DIR}/{release_id}/coverage.md"
        if layout.artifact(coverage_ref).exists():
            refs.append(coverage_ref)
        ledger.append_event(
            str(project["id"]),
            "release_plan",
            status="completed",
            idempotency_key=(
                f"{project['id']}:release:{release_id}:plan:"
                f"{plan_id or 'initial'}"
            ),
            artifact_refs=refs,
            payload={
                "release": release_id,
                "class": kind,
                "tasks": release["tasks"],
                "repos": list(release.get("repos") or {}),
            },
            generation=ledger.current_generation(str(project["id"])),
        )
    return release


def _review_error(task: Mapping[str, Any]) -> bool:
    """A review that produced no verdict is a failed stage, not a wait."""

    if str(task.get("status") or "") != "review":
        return False
    review = (task.get("result") or {}).get("review") or {}
    return str(review.get("status") or "") == "error"


def _escalated_hold(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> bool:
    """A task whose unrelated files still need their own decision.

    A task may already be done after a green review; an escalated file is
    independent of that result and still needs the controlling agent. A path
    another task already committed, reverted or ignored is no longer
    unresolved.
    """

    if str(task.get("status") or "") == "cancelled":
        return False
    result = task.get("result") or {}
    paths = [
        str(item.get("path") or "").strip()
        for item in (result.get("escalated") or [])
        if isinstance(item, dict) and str(item.get("path") or "").strip()
    ]
    if not paths:
        return False
    repo_id = str(task.get("repo_id") or "")
    if not repo_id:
        return True
    repo = layout.repo_path(repo_id)
    if not (repo / ".git").exists():
        return True
    dirty = set(git_ops.status_paths(repo))
    return any(path in dirty for path in paths)


def _finished(task: Mapping[str, Any]) -> bool:
    return str(task.get("status") or "") == "done"


TERMINAL_RELEASE_STATUSES = {
    "released",
    "tagged",
    "cancelled",
}

# A release the owner stopped by hand. It never advances on its own and is
# resumed only by an explicit owner instruction.
STOPPED_RELEASE_STATUS = "stopped"


def stopped_release(
    layout: ProjectLayout,
) -> dict[str, Any] | None:
    """The current release, when the owner stopped it."""

    releases = list_releases(layout)
    if not releases:
        return None
    release = releases[-1]
    if str(release.get("status") or "") != STOPPED_RELEASE_STATUS:
        return None
    return release


def release_repo_ids(
    layout: ProjectLayout, release: Mapping[str, Any]
) -> set[str]:
    repos = {str(key) for key in (release.get("repos") or {})}
    for task in release_tasks(layout, str(release["id"])):
        repo_id = str(task.get("repo_id") or "")
        if repo_id:
            repos.add(repo_id)
    return repos


def blocking_release(
    layout: ProjectLayout,
    repo_id: str,
    release_id: str = "",
) -> dict[str, Any] | None:
    """An earlier unfinished release that owns the same repository."""

    for release in list_releases(layout):
        current = str(release["id"])
        if release_id and current >= release_id:
            break
        status = str(release.get("status") or "")
        if status in TERMINAL_RELEASE_STATUSES:
            continue
        if repo_id in release_repo_ids(layout, release):
            return release
    return None


def eligible_pending_task(
    layout: ProjectLayout, now: Any = None
) -> dict[str, Any] | None:
    """The first pending task whose repository has no earlier open release.

    A pause holds only its own task: the queue skips it and keeps running
    every other pending task. A release the owner stopped starts no further
    task until the owner resumes it.
    """

    stopped = {
        str(release.get("id") or "")
        for release in list_releases(layout)
        if str(release.get("status") or "") == STOPPED_RELEASE_STATUS
    }
    candidates: list[dict[str, Any]] = []
    for task in tasks.list_tasks(layout):
        if task.get("status") != "pending":
            continue
        if not tasks._retry_ready(task, now):
            continue
        release_id = str(task.get("release_id") or "")
        repo_id = str(task.get("repo_id") or "")
        if release_id in stopped:
            continue
        if release_id and repo_id:
            if blocking_release(layout, repo_id, release_id):
                continue
        candidates.append(task)
    if not candidates:
        return None
    return min(candidates, key=tasks.schedule_key)


def attach_blocked_release(
    layout: ProjectLayout,
    project: Mapping[str, Any],
    task: dict[str, Any],
) -> str:
    """Reopen a blocked release for the task's repository instead of a new one."""

    repo_id = str(task.get("repo_id") or "")
    if not repo_id:
        return ""
    for release in list_releases(layout):
        if str(release.get("status") or "") != "blocked":
            continue
        if repo_id not in release_repo_ids(layout, release):
            continue
        if blocking_release(layout, repo_id, str(release["id"])):
            continue
        task_id = str(task["id"])
        release.setdefault("repos", {}).setdefault(
            repo_id,
            {
                "base_sha": "",
                "base_version": "",
                "base_source": "",
                "version": "",
                "status": "pending",
                "tag": "",
                "sha": "",
                "release": "",
                "detail": "",
            },
        )
        task_ids = list(release.get("tasks") or [])
        if task_id not in task_ids:
            task_ids.append(task_id)
        release["tasks"] = task_ids
        release["status"] = "running"
        release["detail"] = ""
        release["next_at"] = ""
        audit = dict(release.get("audit") or {})
        audit["rounds"] = 0
        audit["verdict"] = ""
        release["audit"] = audit
        save_release(layout, release)
        tasks.update_task(
            layout,
            task_id,
            release_id=str(release["id"]),
            release_class=str(release.get("release_class") or "patch"),
        )
        try:
            tasks.commit_control(
                layout,
                f"Attach task {task_id} to release {release['id']}",
                tasks.release_control_paths(
                    layout, str(release["id"]), [task]
                ),
            )
        except Exception:  # noqa: BLE001 - a commit must not undo the attach
            pass
        return str(release["id"])
    return ""


def stop_release(
    layout: ProjectLayout,
    release_id: str = "",
    reason: str = "",
    task_id: str = "",
) -> dict[str, Any]:
    """Stop a release on the owner's instruction.

    No further task of the release starts work. The task running at the
    moment of the request is not interrupted: its iteration finishes and its
    result is kept. The release stays stopped until it is resumed explicitly.
    """

    if release_id:
        release = load_release(layout, release_id)
        if release is None:
            raise ValueError(f"unknown release {release_id!r}")
    else:
        releases = list_releases(layout)
        if not releases:
            raise ValueError("there is no release to stop")
        release = releases[-1]
    status = str(release.get("status") or "")
    if status in {"released", "tagged"}:
        raise ValueError("the release is already published")
    if status == "cancelled":
        raise ValueError("the release is cancelled and cannot be stopped")
    if status == STOPPED_RELEASE_STATUS:
        return release
    release_id = str(release["id"])
    if not task_id:
        items = release_tasks(layout, release_id)
        active = [
            task
            for task in items
            if str(task.get("status") or "")
            not in {"done", "cancelled"}
        ]
        running = [
            task
            for task in active
            if str(task.get("status") or "") in {"running", "review"}
        ]
        waiting = sorted(active, key=tasks.schedule_key)
        chosen = (running or waiting or [None])[0]
        if chosen is not None:
            task_id = str(chosen.get("id") or "")
    release["status"] = STOPPED_RELEASE_STATUS
    release["detail"] = reason or "stopped by the owner"
    release["next_at"] = ""
    release["stopped_at"] = _now()
    release["stopped_at_task"] = task_id
    save_release(layout, release)
    try:
        tasks.commit_control(
            layout,
            f"Stop release {release_id}",
            tasks.release_control_paths(
                layout, release_id, release_tasks(layout, release_id)
            ),
        )
    except Exception:  # noqa: BLE001 - a commit must not undo the stop
        pass
    return release


def resume_release(
    layout: ProjectLayout, release_id: str = ""
) -> dict[str, Any]:
    """Put a stopped release back into the train so it is audited again."""

    if release_id:
        release = load_release(layout, release_id)
        if release is None:
            raise ValueError(f"unknown release {release_id!r}")
    else:
        releases = list_releases(layout)
        if not releases:
            raise ValueError("there is no release to resume")
        release = releases[-1]
    status = str(release.get("status") or "")
    if status == "tagged":
        # The source and tags are already published; only the provider
        # release is missing. Re-enter the train so it retries that call.
        missing = [
            repo_id
            for repo_id, data in (release.get("repos") or {}).items()
            if str(data.get("status") or "") == "tagged"
            and not str(data.get("release") or "").strip()
        ]
        if not missing:
            raise ValueError("the release is already published")
        release["provider_retry_at"] = ""
        save_release(layout, release)
        try:
            tasks.commit_control(
                layout,
                f"Resume release {release['id']}",
                tasks.release_control_paths(layout, str(release["id"])),
            )
        except Exception:  # noqa: BLE001 - a commit must not undo the resume
            pass
        return release
    if status not in {"blocked", "failed", STOPPED_RELEASE_STATUS}:
        raise ValueError(
            "only a stopped release can be resumed "
            f"(status: {status or 'unknown'})"
        )
    if any(
        str(data.get("status") or "") in {"released", "tagged"}
        for data in (release.get("repos") or {}).values()
    ):
        raise ValueError("the release is already published")
    # A failed review is not bypassed by resuming the release: the task goes
    # back to work with the reviewer's blocking findings.
    for task_id in release_task_ids(layout, release):
        task = tasks.get_task(layout, str(task_id))
        if task is None:
            continue
        result = dict(task.get("result") or {})
        failure = dict(result.get("failure") or {})
        review = dict(result.get("review") or {})
        if (
            str(task.get("status") or "") != "failed"
            or str(failure.get("kind") or "") != "review"
        ):
            continue
        result["feedback"] = [
            str(item)
            for item in (review.get("blocking") or [])
            if str(item).strip()
        ] or [str(review.get("summary") or "task review failed")]
        result["rework_count"] = int(result.get("rework_count", 0)) + 1
        result["last_failure"] = failure
        result.pop("failure", None)
        tasks.update_task(
            layout,
            str(task_id),
            status="pending",
            started_at="",
            finished_at="",
            result=result,
        )
    if not any(
        str(data.get("version") or "")
        for data in (release.get("repos") or {}).values()
        if isinstance(data, dict)
    ):
        # A release stopped before active work began has no fixed version yet.
        fix_release_versions(layout, release)
    release["status"] = "running"
    release["detail"] = ""
    release["next_at"] = ""
    audit = dict(release.get("audit") or {})
    audit["rounds"] = 0
    audit["verdict"] = ""
    release["audit"] = audit
    save_release(layout, release)
    try:
        tasks.commit_control(
            layout,
            f"Resume release {release['id']}",
            tasks.release_control_paths(
                layout,
                str(release["id"]),
                release_tasks(layout, str(release["id"])),
            ),
        )
    except Exception:  # noqa: BLE001 - a commit must not undo the resume
        pass
    return release




def _audit_exclude(layout: ProjectLayout, repo: Path) -> str:
    """The control-state path the audit must not read as product code.

    Task records, transcripts, specs and release records are control
    bookkeeping: the auditor already receives the tasks directly in its
    observation, so the path is not part of the product change set.
    """

    resolved = repo.resolve()
    if layout.is_combined and resolved == layout.root.resolve():
        relative = str(layout.paths().get("control") or "")
    else:
        try:
            relative = layout.control.resolve().relative_to(
                resolved
            ).as_posix()
        except ValueError:
            return ""
    relative = relative.strip("/")
    if relative in {"", "."}:
        return ""
    return relative


def _repo_diff(
    layout: ProjectLayout,
    release: Mapping[str, Any],
    repo_id: str,
) -> str:
    repo = layout.repo_path(repo_id)
    if not (repo / ".git").exists():
        return "(no git history)"
    recorded = dict((release.get("repos") or {}).get(repo_id) or {})
    items = [
        task
        for task in release_tasks(layout, str(release["id"]))
        if str(task.get("repo_id") or "") == repo_id
    ]
    base = ""
    for task in items:
        git = (task.get("result") or {}).get("git") or {}
        base = str(git.get("base") or "")
        if base:
            commits = [
                str(item) for item in (git.get("commits") or [])
            ]
            if not commits and git.get("commit"):
                commits = [str(git["commit"])]
            # A rework records the previous attempt's head as its base; when
            # that base is the task's own first commit, the release must
            # start from that commit's parent to include the whole change.
            if commits and base == commits[0]:
                base = f"{commits[0]}^"
            break
    if not base:
        base = str(recorded.get("base_sha") or "")
    if not base:
        return "(no base revision recorded)"
    try:
        head = git_ops.head_sha(repo)
    except git_ops.GitOperationError as exc:
        return f"(cannot read HEAD: {exc})"
    exclude = _audit_exclude(layout, repo)
    stat = git_ops.diff(repo, base, head, stat=True, exclude=exclude)
    diff = git_ops.diff(repo, base, head, exclude=exclude)
    return f"base {base}..{head}\n\nStat:\n{stat or '(empty)'}\n\nDiff:\n{diff or '(empty)'}"


def _task_revision(task: Mapping[str, Any]) -> str:
    """The state of a task's work, so an audit notices a reworked task."""

    result = task.get("result") or {}
    git = result.get("git") or {}
    return "|".join(
        str(item)
        for item in (
            task.get("status") or "",
            git.get("commit") or git.get("head") or "",
            result.get("attempts") or 0,
        )
    )


def _audit_process(
    layout: ProjectLayout, project: Mapping[str, Any]
) -> str:
    # runtime_model imports this module, so the import stays local.
    from .runtime_model import process_model

    return process_model(layout, project, role="release audit")


def _release_scope(
    layout: ProjectLayout, release: Mapping[str, Any]
) -> dict[str, Any]:
    """The bounded scope of the release, as the project record holds it now.

    The roadmap is read at this run, not from a capture taken at planning
    time, so a change the owner made to it before the run is what the run
    sees. A record that holds no sizing at all keeps the scope planning
    recorded for the release.
    """

    scope = product_layer.release_scope(
        layout,
        str(release.get("request") or ""),
        str(release.get("title") or ""),
    )
    if scope:
        return scope
    recorded = dict(release.get("scope") or {})
    if recorded:
        return recorded
    sizing = product_layer.load(layout).get("sizing") or {}
    if str(sizing.get("kind") or ""):
        return {}
    return {}


def _audit_observation(
    layout: ProjectLayout,
    project: Mapping[str, Any],
    release: Mapping[str, Any],
    items: list[dict[str, Any]],
    diffs: Mapping[str, str] | None = None,
    scope: Mapping[str, Any] | None = None,
    run_results: list[Mapping[str, Any]] | None = None,
) -> str:
    # The spec module imports the runtime model, which imports this module;
    # the local import avoids the cycle at load time.
    from . import conversation as conversation_store
    from .specs import _latest_conversation, _latest_request

    if scope is None:
        scope = _release_scope(layout, release)
    owner = _latest_request(layout)
    conversation = _latest_conversation(layout)
    requests_text = conversation_store.request_history(layout)
    questions_text = question_store.history_text(layout)
    coverage_path = layout.artifact(
        f"docs/program/releases/{release.get('id')}/coverage.md"
    )
    try:
        coverage_text = coverage_path.read_text(encoding="utf-8")
    except OSError:
        coverage_text = ""
    grouped = _repo_tasks(release, items)
    if diffs is None:
        diffs = {
            repo_id: _repo_diff(layout, release, repo_id)
            for repo_id in grouped
        }
    repositories = {
        repo_id: {
            "diff_chars": len(diffs.get(repo_id) or ""),
            "diff_pages": max(
                1,
                (len(diffs.get(repo_id) or "") + PAGE_CHARS - 1)
                // PAGE_CHARS,
            ),
        }
        for repo_id in grouped
    }
    roadmap_rows = [
        {
            "title": str(item.get("title") or "").strip(),
            "status": str(item.get("status") or "").strip(),
            "functionality": str(item.get("functionality") or "").strip(),
        }
        for item in (
            (product_layer.load(layout).get("roadmap") or {}).get(
                "milestones"
            )
            or []
        )
        if isinstance(item, Mapping)
        and str(item.get("title") or "").strip()
    ]
    current_id = str(release.get("id") or "")
    planned_releases = []
    for other in list_releases(layout):
        other_id = str(other.get("id") or "")
        if not other_id or other_id == current_id:
            continue
        other_status = str(other.get("status") or "")
        if other_status in TERMINAL_RELEASE_STATUSES | {"cancelled"}:
            continue
        other_tasks = release_tasks(layout, other_id)
        planned_releases.append(
            {
                "id": other_id,
                "title": other.get("title"),
                "request": other.get("request"),
                "status": other_status,
                "plan_id": other.get("plan_id"),
                "scope": dict(other.get("scope") or {}),
                "tasks": [
                    {
                        "id": task.get("id"),
                        "title": task.get("title"),
                        "status": task.get("status"),
                        "repo_id": task.get("repo_id"),
                    }
                    for task in other_tasks
                ],
            }
        )
    task_rows = []
    for index, task in enumerate(items):
        result = task.get("result") or {}
        qa = result.get("qa") or {}
        review = result.get("review") or {}
        task_rows.append(
            {
                "index": index,
                "id": task.get("id"),
                "title": task.get("title"),
                "status": task.get("status"),
                "repo_id": task.get("repo_id"),
                "spec": task.get("spec"),
                "summary": task.get("summary"),
                "requirements": list(task.get("requirements") or []),
                "acceptance": list(task.get("acceptance") or []),
                "files_changed": list(result.get("files_changed") or []),
                "qa": {"status": qa.get("status")},
                "review": {
                    "status": review.get("status"),
                    "summary": review.get("summary"),
                },
                "test_output": result.get("test_output"),
            }
        )
    return json.dumps(
        {
            "project": {
                "id": project.get("id"),
                "name": project.get("name"),
                "brief": project.get("brief"),
            },
            "release": {
                "id": release.get("id"),
                "title": release.get("title"),
                "request": release.get("request"),
                "class": release.get("release_class"),
                # The bounded scope the audit judges; empty when the whole
                # recorded request applies.
                "bounded_scope": dict(scope),
                "bounded_scope_statement": (
                    product_layer.scope_statement(scope)
                ),
            },
            "run_results": [dict(item) for item in (run_results or [])],
            "questions": questions_text,
            "owner_statement": owner,
            "request_history": requests_text,
            "conversation": conversation,
            "coverage": coverage_text,
            "tasks": task_rows,
            "roadmap": roadmap_rows,
            "planned_releases": planned_releases,
            "repositories": repositories,
            "instructions": instruction_context(layout),
            "process": _audit_process(layout, project),
        },
        ensure_ascii=False,
        indent=2,
    )


def _review_request(raw: str) -> list[str] | None:
    """The files the auditor asked a reviewer subagent to examine."""

    for item in reversed(json_objects(raw)):
        if not isinstance(item, dict):
            continue
        if str(item.get("action") or "") != "review_chunk":
            continue
        files = item.get("files")
        if not isinstance(files, list):
            return []
        return [str(entry) for entry in files if str(entry).strip()]
    return None


def _diff_block(text: str, path: str) -> str:
    """The unified-diff block of one file inside a repository diff."""

    marker = f"diff --git a/{path} b/{path}"
    start = text.find(marker)
    if start < 0:
        return ""
    following = text.find("\ndiff --git ", start + 1)
    if following < 0:
        return text[start:]
    return text[start:following + 1]


def _audit_window(settings: Settings, layout: ProjectLayout) -> int:
    """The model context window the audit diff must fit into."""

    from . import settings as settings_store

    try:
        return int(
            settings_store.value(
                "models.context_window",
                control=layout.control,
                default=settings.context_window,
            )
        )
    except settings_store.SettingsError:
        return settings.context_window


def _audit_diff_fits(
    diffs: Mapping[str, str],
    window: int,
    model: str,
    other_texts: tuple[str | None, ...] = (),
) -> bool:
    """Whether the full diff fits the audit model's context capacity.

    A change set fits when it occupies about one third of the capacity or
    less. Between one third and one half it fits only when the rest of the
    audit material — the release record, the audit instructions, the unit and
    end-to-end results and room for the answer — fits beside it. Beyond one
    half it is oversized.
    """

    diff_tokens = sum(
        count_tokens(text, model) + 4 for text in diffs.values()
    )
    if diff_tokens * 3 <= window:
        return True
    if diff_tokens * 2 > window:
        return False
    other_tokens = count_tokens(AUDIT_PROMPT, model) + 4
    other_tokens += sum(
        count_tokens(text or "", model) + 4 for text in other_texts
    )
    answer_room = max(1024, window // 10)
    return diff_tokens + other_tokens + answer_room <= window


_CHUNK_INSTRUCTIONS = (
    "One chunk of a release change set is scoped above. Apply the same "
    "audit task and rules you were given to this chunk only; the release "
    "record is out of scope here. Judge the chunk by those rules, do not "
    "delegate further, and report concrete findings with evidence in the "
    "same JSON finding shape. Return exactly one JSON object "
    '{"findings": [...]} and nothing else.'
)


def _audit_chunk_tokens(window: int, model: str) -> int:
    """How many diff tokens one reviewer subagent chunk may carry."""

    budget = budget_for(window)
    overhead = (
        count_tokens(AUDIT_PROMPT, model)
        + count_tokens(_CHUNK_INSTRUCTIONS, model)
        + 64
    )
    # A chunk stays within one third of the capacity so an oversized change
    # set is always examined in several chunks, while still leaving room for
    # the reviewer prompt.
    fit_cap = max(1, window // 3)
    return max(256, min(fit_cap, budget.usable - overhead))


def _diff_blocks(text: str) -> list[tuple[str, str]]:
    """Split one repository diff into its per-file diff blocks."""

    starts = [
        match.start() for match in re.finditer(r"(?m)^diff --git ", text)
    ]
    if not starts:
        return [("", text)] if text else []
    blocks: list[tuple[str, str]] = []
    preamble = text[: starts[0]]
    for index, start in enumerate(starts):
        end = starts[index + 1] if index + 1 < len(starts) else len(text)
        block = text[start:end]
        first = block.splitlines()[0] if block else ""
        match = re.match(r"diff --git a/(.+?) b/", first)
        path = match.group(1) if match else ""
        if index == 0 and preamble:
            block = preamble + block
        blocks.append((path, block))
    return blocks


def _split_long_text(text: str, max_tokens: int, model: str) -> list[str]:
    pieces: list[str] = []
    remaining = text
    while remaining:
        size = max(1, min(len(remaining), max_tokens * 3))
        while (
            size > 1
            and count_tokens(remaining[:size], model) > max_tokens
        ):
            size = max(1, size // 2)
        pieces.append(remaining[:size])
        remaining = remaining[size:]
    return pieces


def _slice_lines(
    lines: list[str], max_tokens: int, model: str
) -> list[tuple[int, int, str]]:
    """Line ranges that fit the budget, overlapping one boundary line."""

    pieces: list[tuple[int, int, str]] = []
    index = 0
    total = len(lines)
    overlap_line: str | None = None
    overlap_tokens = 0
    while index < total:
        line = lines[index]
        cost = count_tokens(line, model)
        if cost > max_tokens:
            for piece in _split_long_text(line, max_tokens, model):
                pieces.append((index + 1, index + 1, piece))
            index += 1
            overlap_line = None
            overlap_tokens = 0
            continue
        current: list[str] = []
        tokens = 0
        first_line = index + 1
        if overlap_line is not None and overlap_tokens + cost <= max_tokens:
            current.append(overlap_line)
            tokens += overlap_tokens
            first_line = index
        start_index = index
        while index < total:
            next_line = lines[index]
            next_cost = count_tokens(next_line, model)
            if next_cost > max_tokens:
                break
            if current and tokens + next_cost > max_tokens:
                break
            current.append(next_line)
            tokens += next_cost
            index += 1
            if tokens >= max_tokens and index < total:
                break
        if index == start_index:
            break
        pieces.append((first_line, index, "".join(current)))
        last = lines[index - 1]
        overlap_line = last
        overlap_tokens = count_tokens(last, model)
    return pieces


def _split_diff_block(
    repo_id: str,
    path: str,
    block: str,
    max_tokens: int,
    model: str,
) -> list[dict[str, Any]]:
    """Split one oversized file diff into line-ranged chunks."""

    lines = block.splitlines(keepends=True)
    header_end = 0
    for position, line in enumerate(lines):
        if line.startswith("@@ "):
            header_end = position
            break
    header = "".join(lines[:header_end])
    body = lines[header_end:]
    if not body:
        body = lines
        header = ""
    header_tokens = count_tokens(header, model)
    body_budget = max(64, max_tokens - header_tokens)
    label = path or "(unknown file)"
    chunks: list[dict[str, Any]] = []
    for first, last, text in _slice_lines(body, body_budget, model):
        chunks.append(
            {
                "repo_id": repo_id,
                "files": [path] if path else [],
                "scope": (
                    f"repository {repo_id}; file {label} "
                    f"(diff lines {header_end + first}-{header_end + last})"
                ),
                "text": header + text,
            }
        )
    return chunks


def _split_audit_diff(
    diffs: Mapping[str, str], max_tokens: int, model: str
) -> list[dict[str, Any]]:
    """Split the full diff into chunks with stated scopes."""

    chunks: list[dict[str, Any]] = []
    for repo_id, text in diffs.items():
        blocks = _diff_blocks(text)
        files: list[str] = []
        parts: list[str] = []
        tokens = 0

        def flush() -> None:
            nonlocal files, parts, tokens
            if not parts:
                return
            label = (
                ", ".join(files) if files and all(files) else "full diff"
            )
            chunks.append(
                {
                    "repo_id": repo_id,
                    "files": list(files),
                    "scope": f"repository {repo_id}; files: {label}",
                    "text": "".join(parts),
                }
            )
            files = []
            parts = []
            tokens = 0

        for path, block in blocks:
            block_tokens = count_tokens(block, model)
            if block_tokens > max_tokens:
                flush()
                chunks.extend(
                    _split_diff_block(
                        repo_id, path, block, max_tokens, model
                    )
                )
                continue
            if parts and tokens + block_tokens > max_tokens:
                flush()
            files.append(path)
            parts.append(block)
            tokens += block_tokens
        flush()
    return chunks


def _subagent_messages(
    scope: str, content: str, native: bool = False
) -> list[ModelMessage]:
    instructions = _CHUNK_INSTRUCTIONS + (
        _AUDIT_SUBAGENT_NATIVE_INSTRUCTION if native else ""
    )
    return [
        ModelMessage("system", AUDIT_PROMPT),
        ModelMessage(
            "user",
            f"Chunk scope: {scope}.\n{instructions}\n\n{content}",
        ),
    ]


def _complete_review_subagent(
    layout: ProjectLayout,
    release: Mapping[str, Any],
    messages: list[ModelMessage],
    client: ModelClient,
) -> str:
    model = project_model_name(layout.control)
    target = str(release.get("title") or release.get("id") or "")
    if _native_tool_supported(client):
        conversation = list(messages)
        tools = AUDIT_REVIEW_DECLARATION.tool_specs()
        while True:
            with activity.action(
                layout,
                actor="release auditor",
                stage="release",
                action="review delegated change chunk",
                target=target,
                work="release",
                work_id=str(release.get("id") or ""),
                title=str(release.get("title") or ""),
            ):
                reply = client.complete_with_tools(
                    conversation, tools, model=model
                )
            reply_calls = tuple(getattr(reply, "tool_calls", ()) or ())
            reply_text = str(getattr(reply, "text", "") or "")
            if not reply_calls:
                conversation.append(ModelMessage("assistant", reply_text))
                if looks_like_tool_markup(reply_text):
                    reminder = (
                        "That reply carried tool-call markup instead of a "
                        "structured call. Use the declared tool "
                        "report_findings with the findings array."
                    )
                else:
                    reminder = (
                        "That reply carried no usable structured selection. "
                        "An answer written as text is not accepted while "
                        "native tools are available. Call the declared tool "
                        "report_findings with the findings array."
                    )
                conversation.append(ModelMessage("user", reminder))
                continue
            conversation.append(
                ModelMessage(
                    "assistant", reply_text, tool_calls=reply_calls
                )
            )
            accepted: list[dict[str, Any]] | None = None
            for call in reply_calls:
                call_id = str(getattr(call, "id", "") or "")
                action, failure = _native_action_call(
                    call, AUDIT_REVIEW_DECLARATION
                )
                if action is None:
                    conversation.append(
                        ModelMessage(
                            "tool", failure, tool_call_id=call_id
                        )
                    )
                    continue
                if action.name == "context_page":
                    conversation.append(
                        ModelMessage(
                            "tool",
                            read_stored_page(
                                action.arguments.get("key"),
                                action.arguments.get("page"),
                            ),
                            tool_call_id=call_id,
                        )
                    )
                    continue
                if action.name != "report_findings":
                    conversation.append(
                        ModelMessage(
                            "tool",
                            "call failed: unknown action "
                            f"{action.name!r}; available actions: "
                            "report_findings",
                            tool_call_id=call_id,
                        )
                    )
                    continue
                findings = action.arguments.get("findings")
                if not isinstance(findings, list):
                    conversation.append(
                        ModelMessage(
                            "tool",
                            "call failed: report_findings needs a findings "
                            "array.",
                            tool_call_id=call_id,
                        )
                    )
                    continue
                accepted = [
                    dict(finding)
                    for finding in findings
                    if isinstance(finding, Mapping)
                ]
                conversation.append(
                    ModelMessage(
                        "tool",
                        f"findings recorded: {len(accepted)}",
                        tool_call_id=call_id,
                    )
                )
            if accepted is not None:
                return json.dumps(
                    {"findings": accepted}, ensure_ascii=False
                )
    conversation = list(messages)
    while True:
        with activity.action(
            layout,
            actor="release auditor",
            stage="release",
            action="review delegated change chunk",
            target=target,
            work="release",
            work_id=str(release.get("id") or ""),
            title=str(release.get("title") or ""),
        ):
            raw = client.complete(conversation, model=model)
        page = None
        for item in reversed(json_objects(str(raw or ""))):
            if str(item.get("action") or "").strip() != "context_page":
                continue
            page = read_stored_page(item.get("key"), item.get("page"))
            break
        if page is None:
            return raw
        conversation.append(ModelMessage("assistant", str(raw or "")))
        conversation.append(
            ModelMessage("user", f"Result of context_page:\n{page}")
        )


def _run_review_subagent(
    layout: ProjectLayout,
    release: Mapping[str, Any],
    files: list[str],
    client: ModelClient,
    log: Callable[[str], None],
) -> str:
    """One reviewer subagent examines the delegated files and reports."""

    by_repo: dict[str, list[str]] = {}
    for entry in files:
        repo_id, separator, path = str(entry).partition(":")
        if not separator or not repo_id.strip() or not path.strip():
            continue
        by_repo.setdefault(repo_id.strip(), []).append(path.strip())
    scopes: list[str] = []
    blocks: list[str] = []
    for repo_id, paths in by_repo.items():
        scopes.append(
            f"repository {repo_id}; files: {', '.join(paths)}"
        )
        text = _repo_diff(layout, release, repo_id)
        for path in paths:
            block = _diff_block(text, path)
            blocks.append(block or f"(no diff for {repo_id}:{path})")
    if not blocks:
        return "the reviewer subagent received no readable files"
    messages = _subagent_messages(
        "; ".join(scopes),
        "\n\n".join(blocks),
        native=_native_tool_supported(client),
    )
    try:
        return _complete_review_subagent(
            layout, release, messages, client
        )
    except ModelError as exc:
        log(f"[release] {release['id']}: review subagent failed: {exc}")
        return f"the reviewer subagent failed: {exc}"


def _subagent_findings(raw: str) -> list[dict[str, Any]]:
    for item in reversed(json_objects(raw)):
        if isinstance(item, dict) and isinstance(
            item.get("findings"), list
        ):
            return [
                dict(finding)
                for finding in item["findings"]
                if isinstance(finding, dict)
            ]
    return []


def _run_chunk_reviews(
    layout: ProjectLayout,
    release: Mapping[str, Any],
    chunks: list[dict[str, Any]],
    client: ModelClient,
    log: Callable[[str], None],
) -> list[dict[str, Any]]:
    """Run one reviewer subagent per chunk and aggregate its findings."""

    evidence: list[dict[str, Any]] = []
    for index, chunk in enumerate(chunks, 1):
        messages = _subagent_messages(
            str(chunk["scope"]),
            str(chunk["text"]),
            native=_native_tool_supported(client),
        )
        raw = _complete_review_subagent(
            layout, release, messages, client
        )
        findings = _subagent_findings(raw)
        entry: dict[str, Any] = {
            "scope": chunk["scope"],
            "findings": findings,
        }
        if not any(
            isinstance(item, dict) and "findings" in item
            for item in json_objects(raw)
        ):
            entry["review"] = raw
        evidence.append(entry)
        log(
            f"[release] {release['id']}: reviewer subagent {index}/"
            f"{len(chunks)} examined {chunk['scope']}"
        )
    return evidence


def _aggregate_findings(
    evidence: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """One set of findings reported by all chunk reviewers."""

    aggregated: list[dict[str, Any]] = []
    for entry in evidence:
        for finding in entry.get("findings") or []:
            if isinstance(finding, Mapping):
                aggregated.append(dict(finding))
    return aggregated


def _audit_chunk_message(evidence: list[dict[str, Any]]) -> str:
    findings = _aggregate_findings(evidence)
    return (
        "\n\nThe change set diff did not fit the model context limit, so the "
        "runtime split it into chunks with stated scopes and a reviewer "
        "subagent examined each chunk under the same audit task and rules. "
        "The subagent output below is evidence, not a verdict: aggregate "
        "its findings and re-verify each concrete finding against the full "
        "diff pages (diff:<repo>) yourself, read in parts, before submitting "
        "the final audit verdict. Report a finding only when the full change "
        "set supports it, with the statement confirmed against the full "
        "change set; a finding the full change set does not support must "
        "not appear in the audit result.\n\nAggregated reviewer subagent "
        "findings (evidence only):\n"
        + json.dumps(findings, ensure_ascii=False, indent=2)
        + "\n\nChunk reviews (evidence only):\n"
        + json.dumps(evidence, ensure_ascii=False, indent=2)
    )


def _page_request(raw: str) -> tuple[str, int] | None:
    """A context-page request in any reasonable shape the model returns."""

    for item in reversed(json_objects(raw)):
        if not isinstance(item, dict):
            continue
        action = str(item.get("action") or "").strip().lower()
        key = item.get("key") or item.get("item") or item.get("context")
        page = item.get("page")
        if action in {"context_page", "read_page", "page"}:
            try:
                number = int(page or 1)
            except (TypeError, ValueError):
                number = 0
            return str(key or ""), number
        if key is not None and page is not None and not action:
            try:
                number = int(page)
            except (TypeError, ValueError):
                continue
            return str(key), number
    return None


def _audit_result_from_object(
    item: Mapping[str, Any],
) -> dict[str, Any] | None:
    verdict = str(item.get("verdict") or "").strip().lower()
    if verdict not in {"pass", "fail"}:
        return None
    findings = item.get("findings")
    coverage = item.get("coverage")
    return {
        "verdict": verdict,
        "summary": str(item.get("summary") or "").strip(),
        "findings": [
            dict(finding)
            for finding in (
                findings if isinstance(findings, list) else []
            )
            if isinstance(finding, Mapping)
        ],
        "coverage": [
            dict(row)
            for row in (coverage if isinstance(coverage, list) else [])
            if isinstance(row, Mapping)
        ],
    }


def _parse_audit(raw: str) -> dict[str, Any]:
    for item in reversed(json_objects(raw)):
        if "verdict" not in item:
            continue
        parsed = _audit_result_from_object(item)
        if parsed is not None:
            return parsed
    raise ValueError("the auditor returned no verdict")


def _audit_submit_result(
    arguments: Mapping[str, Any],
) -> tuple[dict[str, Any] | None, str]:
    parsed = _audit_result_from_object(arguments)
    if parsed is None:
        return None, (
            "call failed: submit_audit needs \"verdict\" set to \"pass\" "
            "or \"fail\""
        )
    return parsed, ""


def _native_audit_turn(
    layout: ProjectLayout,
    release: Mapping[str, Any],
    window: ContextWindow,
    messages: list[ModelMessage],
    client: ModelClient,
    model_name: str,
    log: Callable[[str], None],
    audit: dict[str, Any],
    calls: int,
    corrections: int,
    previous_audit: str,
) -> tuple[dict[str, Any], str, int, int, str]:
    """Run the auditor with native tools until it submits a verdict."""

    declaration = AUDIT_DECLARATION
    tools = declaration.tool_specs()
    target = str(release.get("title") or release.get("id") or "")

    def observe(call_id: str, action: ParsedAction) -> str:
        from . import preemption

        preemption.checkpoint()
        if action.name == "context_page":
            key = str(action.arguments.get("key") or "").strip()
            text = _context_page_text(
                window, key, action.arguments.get("page")
            )
            messages.append(
                ModelMessage("tool", text, tool_call_id=call_id)
            )
            return "requested a context page"
        if action.name == "review_chunk":
            raw_files = action.arguments.get("files")
            files = (
                [
                    str(entry)
                    for entry in raw_files
                    if str(entry).strip()
                ]
                if isinstance(raw_files, list)
                else []
            )
            if not files:
                messages.append(
                    ModelMessage(
                        "tool",
                        "call failed: review_chunk needs a non-empty files "
                        "list of <repo>:<path> entries.",
                        tool_call_id=call_id,
                    )
                )
                return "review_chunk call failed"
            findings = _run_review_subagent(
                layout, release, files, client, log
            )
            messages.append(
                ModelMessage(
                    "tool",
                    "Reviewer findings for "
                    + ", ".join(files)
                    + ":\n"
                    + findings
                    + "\n\nRe-check each concrete finding against the "
                    "diff pages yourself; call context_page or review_chunk "
                    "if another look is needed, then call submit_audit.",
                    tool_call_id=call_id,
                )
            )
            return "requested a reviewer subagent"
        return ""

    while True:
        audit_action = activity.begin(
            layout,
            actor="release auditor",
            stage="release",
            action="audit the change set",
            target=target,
            work="release",
            work_id=str(release.get("id") or ""),
            title=str(release.get("title") or ""),
            retry_of=previous_audit,
            attempt=corrections + 1,
        )
        try:
            reply = client.complete_with_tools(
                messages, tools, model=model_name
            )
            calls += 1
            audit["calls"] = calls
        except ModelError as exc:
            audit_action.finish(activity.STATE_FAILED, str(exc))
            raise
        reply_calls = tuple(getattr(reply, "tool_calls", ()) or ())
        reply_text = str(getattr(reply, "text", "") or "")
        if not reply_calls:
            corrections += 1
            previous_audit = audit_action.id
            log(
                f"[release] {release['id']}: the auditor reply had no "
                f"usable structured call; asking again ({corrections})"
            )
            log(f"[release] {release['id']}: auditor reply:\n{reply_text}")
            audit_action.finish(
                activity.STATE_FAILED, "no usable audit verdict"
            )
            messages.append(ModelMessage("assistant", reply_text))
            if looks_like_tool_markup(reply_text):
                reminder = (
                    "Your previous message contained tool-call markup, not "
                    "a native tool call. Use the declared tools: "
                    "context_page, review_chunk or submit_audit with "
                    "\"verdict\", \"summary\", \"findings\" and "
                    "\"coverage\"."
                )
            else:
                reminder = (
                    "An audit verdict or tool request written as text is "
                    "not accepted while native tools are available. Call "
                    "the declared tools: context_page, review_chunk or "
                    "submit_audit with \"verdict\" set to \"pass\" or "
                    "\"fail\", plus \"summary\", \"findings\" and "
                    "\"coverage\"."
                )
            messages.append(ModelMessage("user", reminder))
            continue
        messages.append(
            ModelMessage("assistant", reply_text, tool_calls=reply_calls)
        )
        entries: list[
            tuple[str, ParsedAction | None, str]
        ] = []
        for call in reply_calls:
            call_id = str(getattr(call, "id", "") or "")
            action, failure = _native_action_call(call, declaration)
            entries.append((call_id, action, failure))
        submits = [
            (call_id, action)
            for call_id, action, _failure in entries
            if action is not None and action.name == "submit_audit"
        ]
        others = [
            (call_id, action, failure)
            for call_id, action, failure in entries
            if action is None or action.name != "submit_audit"
        ]
        if submits and others:
            for call_id, action, failure in entries:
                from . import preemption

                preemption.checkpoint()
                if action is None:
                    messages.append(
                        ModelMessage(
                            "tool", failure, tool_call_id=call_id
                        )
                    )
                elif action.name == "submit_audit":
                    messages.append(
                        ModelMessage(
                            "tool",
                            "call failed: submit_audit was not recorded "
                            "because this reply also called other tools. "
                            "Read their results first, then call "
                            "submit_audit alone.",
                            tool_call_id=call_id,
                        )
                    )
                else:
                    observe(call_id, action)
            audit_action.finish(
                activity.STATE_COMPLETED,
                "requested context or reviewer findings",
            )
            previous_audit = audit_action.id
            continue
        if submits:
            accepted: dict[str, Any] | None = None
            errors: list[str] = []
            for call_id, action in submits:
                from . import preemption

                preemption.checkpoint()
                parsed, error = _audit_submit_result(action.arguments)
                if parsed is None:
                    errors.append(error)
                    messages.append(
                        ModelMessage(
                            "tool", error, tool_call_id=call_id
                        )
                    )
                    continue
                accepted = parsed
                messages.append(
                    ModelMessage(
                        "tool",
                        f"audit verdict recorded: {parsed['verdict']}",
                        tool_call_id=call_id,
                    )
                )
            if accepted is not None:
                audit_action.finish(
                    activity.STATE_COMPLETED,
                    f"verdict {accepted.get('verdict')}",
                )
                return (
                    accepted,
                    reply_text,
                    calls,
                    corrections,
                    audit_action.id,
                )
            corrections += 1
            previous_audit = audit_action.id
            log(
                f"[release] {release['id']}: the auditor submit_audit call "
                f"was invalid: {'; '.join(errors)}; asking again "
                f"({corrections})"
            )
            audit_action.finish(
                activity.STATE_FAILED, "no usable audit verdict"
            )
            continue
        summary = "requested context or reviewer findings"
        for call_id, action, failure in entries:
            from . import preemption

            preemption.checkpoint()
            if action is None:
                messages.append(
                    ModelMessage("tool", failure, tool_call_id=call_id)
                )
                continue
            outcome = observe(call_id, action)
            if outcome:
                summary = outcome
        audit_action.finish(activity.STATE_COMPLETED, summary)
        previous_audit = audit_action.id


def _write_audit_coverage(
    layout: ProjectLayout,
    release: Mapping[str, Any],
    audit: Mapping[str, Any],
) -> None:
    """Refresh the release coverage matrix from the audit's own rows."""

    rows = [
        row
        for row in (audit.get("coverage") or [])
        if isinstance(row, Mapping)
    ]
    if not rows:
        return

    def cell(value: object) -> str:
        return (
            str(value or "—")
            .replace("|", "\\|")
            .replace("\n", " ")
        )

    lines = [
        f"# Requirement coverage {release.get('id')}",
        "",
        f"- Updated by release audit round {audit.get('rounds') or 0}",
        f"- At: {audit.get('at') or '—'}",
        "",
        "## Coverage",
        "",
        "| Owner requirement | Tasks | Acceptance | Evidence |",
        "|---|---|---|---|",
    ]
    for row in rows:
        tasks = ", ".join(
            str(item) for item in (row.get("tasks") or [])
        ) or "—"
        acceptance = "; ".join(
            str(item) for item in (row.get("acceptance") or [])
        ) or "—"
        lines.append(
            f"| {cell(row.get('requirement'))} | {tasks} | "
            f"{cell(acceptance)} | {cell(row.get('evidence'))} |"
        )
    lines.append("")
    write_text(
        release_path(
            layout, str(release["id"]), "coverage.md"
        ),
        "\n".join(lines),
    )


def _render_audit_gate(audit: Mapping[str, Any]) -> str:
    gate = audit.get("verdict_gate") or {}
    history = [
        entry
        for entry in (audit.get("verdict_gate_history") or [])
        if isinstance(entry, Mapping)
    ]
    if not gate and not history:
        return ""
    lines = [
        "",
        "## Audit verdict gate",
        "",
        f"- Decision: {gate.get('decision') or '—'}",
    ]
    if gate.get("reason"):
        lines.append(f"- Reason: {gate.get('reason')}")
    errors = [
        str(entry).strip()
        for entry in (gate.get("errors") or [])
        if str(entry).strip()
    ]
    if errors:
        lines.append("- Errors on the returned result:")
        lines.extend("- " + entry for entry in errors)
    if gate.get("evidence"):
        lines.append(
            "- Evidence relied on: "
            + json.dumps(
                gate.get("evidence"), ensure_ascii=False, sort_keys=True
            )
        )
    for label, key in (
        ("Retained findings", "retained_findings"),
        ("Rejected findings", "rejected_findings"),
    ):
        entries = [
            entry
            for entry in (gate.get(key) or [])
            if isinstance(entry, Mapping)
        ]
        if not entries:
            continue
        lines.append(f"- {label}:")
        for entry in entries:
            lines.append(
                f"  - [{entry.get('index')}] {entry.get('text') or '—'} — "
                f"{entry.get('reason') or '—'} "
                f"(evidence: {entry.get('evidence') or '—'})"
            )
    returns = [
        entry
        for entry in history
        if str(entry.get("decision") or "") == "return"
    ]
    if returns:
        lines.append(f"- Re-asks: {len(returns)}")
        lines.append("")
        lines.append("### Gate errors named on a re-ask")
        lines.append("")
        for index, entry in enumerate(returns, 1):
            returned = entry.get("verdict") or "unknown"
            lines.append(
                f"- Return {index} (returned {returned}): "
                f"{entry.get('reason') or '—'}"
            )
            for entry_error in entry.get("errors") or []:
                text = str(entry_error).strip()
                if text:
                    lines.append("  - " + text)
    return "\n".join(lines)


def _render_audit(
    release: Mapping[str, Any], audit: Mapping[str, Any]
) -> str:
    findings = audit.get("findings") or []
    lines = "\n".join(
        "- [{severity}] [{kind}] {repo}: {issue}{detail}".format(
            severity=item.get("severity") or "minor",
            kind=item.get("kind") or "requirement_gap",
            repo=item.get("repo_id") or "—",
            issue=item.get("issue") or "—",
            detail=(
                " — " + str(item.get("suggestion"))
                if item.get("suggestion")
                else ""
            ),
        )
        for item in findings
    )
    scope = product_layer.scope_statement(audit.get("scope"))
    reconciliation = ""
    evidence = [
        entry
        for entry in (audit.get("failing_evidence") or [])
        if isinstance(entry, Mapping)
    ]
    if audit.get("reinvoked_for") or evidence:
        repeats = int(audit.get("reinvocations") or 0) or len(
            audit.get("reinvoked_for") or []
        )
        blocks = []
        for entry in evidence:
            output = str(entry.get("output") or "").strip()
            blocks.append(
                f"- {_failure_label(entry)}:\n\n"
                + (output or "(no output recorded)")
            )
        reconciliation = (
            "\n## Recorded check reconciliation\n\n"
            "The release auditor returned PASS while recorded checks failed. "
            f"The auditor was asked again {repeats} time(s) with the failing "
            "evidence.\n\n"
            "### Failing recorded checks\n\n"
            + ("\n\n".join(blocks) or "- none recorded")
            + "\n\n### Repeated audit outcome\n\n"
            f"- Verdict: {audit.get('verdict')}\n"
            f"- Summary: {audit.get('summary') or '—'}\n"
        )
    return f"""# Release audit {release.get('id')}

- Round: {audit.get('rounds')}
- Verdict: {audit.get('verdict')}
- At: {audit.get('at')}

## Release scope

{scope or 'The whole recorded request.'}

## Summary

{audit.get('summary') or '—'}

## Findings

{lines or '- none'}
{_render_audit_gate(audit)}
{reconciliation}"""


def _run_program_e2e(
    layout: ProjectLayout,
    client: ModelClient,
    log: Callable[[str], None],
) -> tuple[str, list[tuple[str, int, str]]]:
    """Run every declared program e2e command once for the audit.

    Returns the results for the audit context and the failed commands with
    their exit code and output, so a failure is counted even when the audit
    model misses it.
    """

    from . import task_qa, watchdog
    from .environment import (
        EnvironmentError,
        declared_engine_version,
        load_e2e_environment,
        verify_installed_engine,
    )

    try:
        environment = load_e2e_environment(layout)
        if (
            environment is not None
            and declared_engine_version(environment)
        ):
            verify_installed_engine(environment)
    except EnvironmentError as exc:
        message = "The declared end-to-end verification is unusable: " + str(exc)
        return message, [("environment e2e", 2, message)]
    if environment is None or not environment.e2e:
        return (
            "The environment contract declares no program e2e commands.",
            [],
        )
    workdir = environment.workdir(layout)
    checks = [
        {
            "criterion": "environment e2e",
            "command": command,
            "scope": "e2e",
            "repo": environment.repository(layout),
            "workdir": str(workdir),
        }
        for command in environment.e2e
    ]
    log(f"[release] running {len(checks)} program e2e command(s) for the audit")
    results = task_qa._run_local(
        layout,
        environment,
        "",
        checks,
        diagnoser=watchdog.diagnoser_from(
            client, project_model_name(layout.control)
        ),
    )
    lines: list[str] = []
    failures: list[tuple[str, int, str]] = []
    for check, code, text in results:
        output = text.strip()
        lines.append(f"$ {check['command']}\nexit {code}\n" + output)
        if code != 0:
            failures.append((str(check["command"]), code, output))
    return "\n\n".join(lines), failures


def _run_program_units(
    layout: ProjectLayout,
    client: ModelClient,
    log: Callable[[str], None],
) -> tuple[str, list[tuple[str, int, str]]]:
    """Run every declared unit suite once for the release audit.

    A task runs only its own tests; the whole repository suites run here,
    once, and a failure is a release defect routed to work.
    """

    from . import task_qa, watchdog
    from .environment import load_environment

    environment = load_environment(layout)
    checks: list[dict[str, Any]] = []
    for entry in manifest_entries(layout):
        repo_id = str(entry["id"])
        workdir = layout.repo_path(repo_id)
        for command in entry.get("test") or []:
            checks.append(
                {
                    "criterion": "repository test",
                    "command": str(command),
                    "scope": "repo",
                    "repo": repo_id,
                    "workdir": str(workdir),
                }
            )
    if not checks:
        return "No unit suite is declared.", []
    log(f"[release] running {len(checks)} unit command(s) for the audit")
    results = task_qa._run_local(
        layout,
        environment,
        "",
        checks,
        diagnoser=watchdog.diagnoser_from(
            client, project_model_name(layout.control)
        ),
    )
    lines: list[str] = []
    failures: list[tuple[str, int, str]] = []
    for check, code, text in results:
        output = text.strip()
        lines.append(f"$ {check['command']}\nexit {code}\n" + output)
        if code != 0:
            failures.append((str(check["command"]), code, output))
    return "\n\n".join(lines), failures


def _audit_run_path(
    layout: ProjectLayout, release: Mapping[str, Any], name: str
) -> Path:
    return release_path(layout, str(release["id"]), f"audit-{name}.txt")


def _read_audit_run(
    layout: ProjectLayout, release: Mapping[str, Any], name: str
) -> str | None:
    try:
        return _audit_run_path(layout, release, name).read_text(
            encoding="utf-8"
        )
    except OSError:
        return None


def _write_audit_run(
    layout: ProjectLayout,
    release: Mapping[str, Any],
    name: str,
    text: str,
) -> None:
    write_text(_audit_run_path(layout, release, name), text)


_AUDIT_CHECK_RESULT = re.compile(
    r"(?m)^\$ (?P<command>.+)\nexit (?P<code>-?\d+)\n"
)


def _command_output_key(kind: str, index: int) -> str:
    """The paged context key that holds one recorded command's output."""

    return f"output:{kind}:{index}"


def _recorded_command_outputs(
    text: str | None, kind: str
) -> list[dict[str, Any]]:
    """Every recorded command of one run output with its complete output."""

    if not text:
        return []
    matches = list(_AUDIT_CHECK_RESULT.finditer(text))
    entries: list[dict[str, Any]] = []
    for index, match in enumerate(matches, 1):
        end = (
            matches[index].start()
            if index < len(matches)
            else len(text)
        )
        body = text[match.end() : end]
        cwd_match = re.search(r"(?m)^# cwd: (.+)$", body[:4000])
        entry: dict[str, Any] = {
            "kind": kind,
            "index": index,
            "command": match.group("command"),
            "exit_code": int(match.group("code")),
            "output": body.strip(),
            "cwd": (
                cwd_match.group(1).strip()
                if cwd_match is not None
                else ""
            ),
        }
        entries.append(entry)
    return entries


def _recorded_runs(
    text: str | None, kind: str
) -> list[dict[str, Any]]:
    """Every recorded check with its exit code and its paged output record."""

    runs: list[dict[str, Any]] = []
    for entry in _recorded_command_outputs(text, kind):
        output = entry["output"]
        total = command_output.page_count(output)
        run: dict[str, Any] = {
            "kind": entry["kind"],
            "index": entry["index"],
            "command": entry["command"],
            "exit_code": entry["exit_code"],
            "output_key": _command_output_key(entry["kind"], entry["index"]),
            "output_chars": len(output),
            "output_pages": total,
            "tail_page": total,
        }
        if entry["cwd"]:
            run["cwd"] = entry["cwd"]
        runs.append(run)
    return runs


def _audit_output_keys(window: ContextWindow) -> list[str]:
    return [
        key for key in window.keys() if key.startswith("output:")
    ]


def _audit_material(window: ContextWindow) -> str:
    """The audit material: command outputs whole or as first and tail pages."""

    return window.render(tails=_audit_output_keys(window))


def _audit_missing_outputs(
    entries: list[dict[str, Any]], material: str
) -> list[str]:
    missing: list[str] = []
    for entry in entries:
        output = str(entry.get("output") or "")
        if not command_output.tail_withheld(output, material):
            continue
        code = int(entry.get("exit_code") or 0)
        label = f"{entry.get('kind') or 'recorded'} command"
        if code != 0:
            label = "failed " + label
        missing.append(
            command_output.missing_tail_message(
                role="release audit material",
                kind=label,
                command=str(entry.get("command") or ""),
                exit_code=code,
                output=output,
            )
        )
    return missing


def _recorded_failures(
    text: str | None, kind: str
) -> list[dict[str, Any]]:
    """The failing checks recorded in one stored audit run output."""

    if not text:
        return []
    matches = list(_AUDIT_CHECK_RESULT.finditer(text))
    failures: list[dict[str, Any]] = []
    for index, match in enumerate(matches):
        code = int(match.group("code"))
        if code == 0:
            continue
        end = (
            matches[index + 1].start()
            if index + 1 < len(matches)
            else len(text)
        )
        failures.append(
            {
                "kind": kind,
                "command": match.group("command"),
                "exit_code": code,
                "output": text[match.end() : end].strip(),
            }
        )
    return failures


def _failure_entries(
    kind: str, failures: Any
) -> list[dict[str, Any]]:
    """Normalize the failure tuples a check runner returns for the audit."""

    entries: list[dict[str, Any]] = []
    for item in failures or []:
        if isinstance(item, Mapping):
            command = str(item.get("command") or "")
            code = int(item.get("exit_code") or item.get("code") or 0)
            output = str(item.get("output") or "")
        elif isinstance(item, (list, tuple)) and len(item) >= 3:
            command = str(item[0])
            code = int(item[1])
            output = str(item[2])
        else:
            continue
        entries.append(
            {
                "kind": kind,
                "command": command,
                "exit_code": code,
                "output": output,
            }
        )
    return entries


def _failure_name(failure: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "kind": str(failure.get("kind") or ""),
        "command": str(failure.get("command") or ""),
        "exit_code": int(failure.get("exit_code") or 0),
    }


def _failure_label(failure: Mapping[str, Any]) -> str:
    kind = (
        "unit suite"
        if str(failure.get("kind") or "") == "unit"
        else "program end-to-end"
    )
    return (
        f"{kind} check `{failure.get('command') or ''}` exited "
        f"{failure.get('exit_code')}"
    )


def _failing_results_message(
    failures: list[dict[str, Any]]
) -> str:
    blocks: list[str] = []
    for failure in failures:
        kind = (
            "unit suite"
            if str(failure.get("kind") or "") == "unit"
            else "program end-to-end"
        )
        output = str(failure.get("output") or "").strip()
        blocks.append(
            f"Failing {kind} result for `{failure.get('command') or ''}` "
            f"(exit {failure.get('exit_code')}):\n"
            + (output or "(no output recorded)")
        )
    return (
        "Reconcile your verdict with the recorded check results. You "
        "returned PASS, but these recorded checks exited with failure:\n\n"
        + "\n\n".join(blocks)
        + "\n\nReview every failing result above under the same audit "
        "rules and return the same audit JSON: verdict, summary, "
        "findings and coverage."
    )


def _native_tool_supported(client: Any) -> bool:
    return bool(getattr(client, "supports_tools", False)) and callable(
        getattr(client, "complete_with_tools", None)
    )


def _native_action_call(
    call: Any, declaration: ActionDeclaration
) -> tuple[ParsedAction | None, str]:
    return verdict_gate.parse_action_call(call, declaration)


def _context_page_text(
    window: ContextWindow, key: str, page: Any
) -> str:
    try:
        number = int(page or 1)
    except (TypeError, ValueError):
        number = 0
    try:
        return window.read(key, number)
    except (KeyError, ValueError) as exc:
        return f"cannot read that context: {exc}"


def _audit_acceptance_rows(
    items: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for task in items:
        result = task.get("result") or {}
        qa = result.get("qa") if isinstance(result.get("qa"), Mapping) else {}
        review = (
            result.get("review")
            if isinstance(result.get("review"), Mapping)
            else {}
        )
        rows.append(
            {
                "id": task.get("id"),
                "title": task.get("title"),
                "status": task.get("status"),
                "acceptance": list(task.get("acceptance") or []),
                "qa_status": str(qa.get("status") or ""),
                "review_status": str(review.get("status") or ""),
            }
        )
    return rows


def _audit_evidence(
    layout: ProjectLayout,
    run_results: list[dict[str, Any]],
    items: list[dict[str, Any]],
) -> dict[str, Any]:
    known_repos = [
        str(entry.get("id"))
        for entry in manifest_entries(layout)
        if str(entry.get("id") or "").strip()
    ]
    return {
        "required_checks": [dict(item) for item in (run_results or [])],
        "tasks": _audit_acceptance_rows(items),
        "known_repos": known_repos,
    }


def _audit_validity_errors(
    layout: ProjectLayout,
    release: Mapping[str, Any],
    parsed: Mapping[str, Any],
    evidence: Mapping[str, Any],
) -> list[str]:
    """The concrete contradictions a returned audit result has with its data."""

    errors = verdict_gate.audit_result_errors(parsed, evidence)
    if str(parsed.get("verdict") or "").lower() != "pass":
        blocking = [
            finding
            for _index, finding in verdict_gate.blocking_findings(parsed)
        ]
        if blocking:
            problem = _audit_findings_problem(layout, release, blocking)
            if problem:
                errors.append(
                    "the audit findings cannot be acted on: " + problem
                )
    return errors


def _audit_verdict_gate(
    layout: ProjectLayout,
    project: Mapping[str, Any],
    release: Mapping[str, Any],
    window: ContextWindow,
    extra_context: str,
    parsed: Mapping[str, Any],
    evidence: Mapping[str, Any],
    client: ModelClient,
    model_name: str,
    log: Callable[[str], None],
) -> dict[str, Any]:
    """Check an audit result against the same data as the auditor.

    The gate confirms the result with finding-level judgements or returns it
    with concrete errors. A tool-capable client takes the native path; a
    text-only client uses the JSON fallback.
    """

    result = {
        "verdict": parsed.get("verdict"),
        "summary": parsed.get("summary"),
        "findings": list(parsed.get("findings") or []),
        "coverage": list(parsed.get("coverage") or []),
    }
    native = _native_tool_supported(client)
    from .runtime_model import process_model

    context = (
        _audit_material(window)
        + (("\n\n" + extra_context) if extra_context else "")
        + "\n\nRuntime process and role for the audit verdict gate:\n"
        + process_model(layout, project, role="audit verdict gate")
        + "\n\nRecorded evidence used to judge this verdict:\n"
        + json.dumps(
            verdict_gate.evidence_record("audit", evidence),
            ensure_ascii=False,
            indent=2,
        )
        + "\n\nThe auditor returned this result:\n"
        + json.dumps(result, ensure_ascii=False, indent=2)
    )
    if native:
        ending = (
            "\n\nThe tools are declared natively: decide by calling agree "
            "or return with your reason and, for return, concrete errors; "
            "for agree on a verdict that carries findings, state for each "
            "finding whether the recorded evidence supports it with the "
            "reason and the evidence relied on; never write a JSON action "
            "as text. Call context_page first when a page is needed, then "
            "call agree or return."
        )
    else:
        ending = (
            "\n\nDecide whether this audit result is correct. Return "
            "the gate JSON now (agree with per-finding judgements when it "
            "carries findings, or return with concrete errors), or request "
            "a context page with "
            + CONTEXT_ACTION
            + "."
        )
    messages = [
        ModelMessage("system", AUDIT_VERDICT_GATE_PROMPT),
        ModelMessage("user", context + ending),
    ]
    action_meta = {
        "actor": "audit verdict gate",
        "stage": "release",
        "action": "review the audit result",
        "target": str(release.get("title") or release.get("id") or ""),
        "work": "release",
        "work_id": str(release.get("id") or ""),
        "title": str(release.get("title") or ""),
    }

    def call_with_tools(
        conversation: list[ModelMessage],
        tools: list[dict[str, Any]],
        model: str | None,
    ) -> Any:
        with activity.action(layout, **action_meta):
            return client.complete_with_tools(
                conversation, tools, model=model
            )

    def call_text(
        conversation: list[ModelMessage], model: str | None
    ) -> str:
        with activity.action(layout, **action_meta):
            return client.complete(conversation, model=model)

    return verdict_gate.judge_verdict(
        "audit",
        result,
        evidence,
        messages,
        AUDIT_VERDICT_GATE_DECLARATION,
        client,
        model_name,
        page_reader=lambda key, page: _context_page_text(window, key, page),
        call_with_tools=call_with_tools,
        call_text=call_text,
        log=log,
        gate_label=f"[release] {release['id']}: the audit verdict gate",
        native_hint=(
            "Call the agree or return tool now, or call context_page first "
            "when a page is needed."
        ),
    )


def _audit_verdict_gate_message(gate: Mapping[str, Any]) -> str:
    """The correction the auditor receives when the gate returns a result."""

    lines = [
        "The audit verdict gate reviewed your audit result and "
        "returned it as incorrect.",
    ]
    if gate.get("reason"):
        lines.append("Gate reason: " + str(gate.get("reason")))
    errors = [
        str(entry).strip()
        for entry in (gate.get("errors") or [])
        if str(entry).strip()
    ]
    if errors:
        lines.append("Errors to correct:")
        lines.extend("- " + entry for entry in errors)
    lines.append(
        "Re-examine the release on the same context. A finding outside the "
        "bounded scope of this release, or for functionality assigned to "
        "another planned release or recorded on the roadmap for a later "
        "release, is not valid. Correct the verdict and findings to match "
        "the data, or submit the corrected audit result now."
    )
    return "\n".join(lines)


def _release_activity(release: Mapping[str, Any]) -> dict[str, Any]:
    """The attribution every action of a release stage carries."""

    return {
        "stage": "release",
        "target": str(release.get("title") or release.get("id") or ""),
        "work": "release",
        "work_id": str(release.get("id") or ""),
        "title": str(release.get("title") or ""),
    }


def _audit_conclusion(
    layout: ProjectLayout,
    release: Mapping[str, Any],
    verdict: str,
    blocking: list[dict[str, Any]],
    error: str = "",
) -> None:
    """Report the audit's conclusion with its verdict and blocking findings."""

    if error:
        state = activity.STATE_FAILED
        detail = f"error: {error}"
    elif verdict == "pass":
        state = activity.STATE_COMPLETED
        detail = "verdict pass"
    else:
        state = activity.STATE_FAILED
        named = "; ".join(
            _finding_text(finding) for finding in blocking
        )
        detail = f"verdict {verdict or 'fail'}; blocking findings: " + (
            named or "none"
        )
    activity.step(
        layout,
        actor="release auditor",
        action="conclude the release audit",
        state=state,
        detail=detail,
        **_release_activity(release),
    )


def _audit_missing_tail_result(
    layout: ProjectLayout,
    release: dict[str, Any],
    audit: dict[str, Any],
    missing: list[str],
    log: Callable[[str], None],
) -> bool:
    """Report a release audit whose material lost a required command tail."""

    summary = "the release audit is not verified: " + "; ".join(missing)
    audit["verdict"] = "fail"
    audit["summary"] = summary
    audit["findings"] = []
    audit["coverage"] = []
    audit["phase"] = "done"
    audit["at"] = _now()
    audit["missing_tail"] = list(missing)
    report = f"{RELEASES_DIR}/{release['id']}/audit.md"
    write_text(
        release_path(layout, str(release["id"]), "audit.md"),
        _render_audit(release, audit),
    )
    audit["report"] = report
    release["audit"] = audit
    release["status"] = "blocked"
    release["detail"] = summary
    save_release(layout, release)
    log(f"[release] {release['id']}: {summary}")
    _audit_conclusion(layout, release, "fail", [], error=summary)
    return False


def audit_release(
    settings: Settings,
    layout: ProjectLayout,
    project: Mapping[str, Any],
    release: dict[str, Any],
    items: list[dict[str, Any]],
    client: ModelClient | None,
    log: Callable[[str], None] = print,
    ledger: Ledger | None = None,
) -> bool:
    """Run the whole-change-set audit. Returns True when the release passes."""

    _ensure_release_current(layout, release)
    previous = dict(release.get("audit") or {})
    audit = dict(previous)
    current_revisions = {
        str(task["id"]): _task_revision(task) for task in items
    }
    same_change = previous.get("revisions") == current_revisions
    stored_phase = str(previous.get("phase") or "")
    audit["task_ids"] = [str(task["id"]) for task in items]
    audit["revisions"] = current_revisions
    audit["at"] = _now()
    activity.step(
        layout,
        actor=activity.ACTOR_RUNTIME,
        action="start the release audit",
        state=activity.STATE_COMPLETED,
        detail=f"{len(items)} task(s) in scope",
        **_release_activity(release),
    )
    if client is None:
        audit["verdict"] = "skipped"
        audit["summary"] = (
            "no model is configured for the release audit; "
            "the release is not published without an audit"
        )
        release["audit"] = audit
        release["status"] = "blocked"
        release["detail"] = audit["summary"]
        save_release(layout, release)
        log(f"[release] {release['id']}: audit requires a model")
        _audit_conclusion(
            layout,
            release,
            "error",
            [],
            error="no model is configured for the release audit",
        )
        return False
    unit_text: str | None = None
    e2e_text: str | None = None
    unit_failures: Any = None
    e2e_failures: Any = None
    if same_change and stored_phase in {"model", "done"}:
        unit_text = _read_audit_run(layout, release, "units")
        e2e_text = _read_audit_run(layout, release, "e2e")
    if unit_text is None:
        if same_change and stored_phase in {"e2e", "model", "done"}:
            unit_text = _read_audit_run(layout, release, "units")
        if unit_text is None:
            with activity.action(
                layout,
                actor=activity.ACTOR_RUNTIME,
                stage="verification",
                action="run the project unit suite",
                target=str(release.get("title") or release.get("id") or ""),
                work="release",
                work_id=str(release.get("id") or ""),
                title=str(release.get("title") or ""),
            ) as act:
                unit_text, unit_failures = _run_program_units(
                    layout, client, log
                )
                if unit_failures:
                    act.finish(
                        activity.STATE_FAILED,
                        "unit suite failures: " + str(len(unit_failures)),
                    )
            _write_audit_run(layout, release, "units", unit_text)
        audit["phase"] = "e2e"
        release["audit"] = audit
        save_release(layout, release)
        with activity.action(
            layout,
            actor=activity.ACTOR_RUNTIME,
            stage="verification",
            action="run the project end-to-end checks",
            target=str(release.get("title") or release.get("id") or ""),
            work="release",
            work_id=str(release.get("id") or ""),
            title=str(release.get("title") or ""),
        ) as act:
            e2e_text, e2e_failures = _run_program_e2e(
                layout, client, log
            )
            if e2e_failures:
                act.finish(
                    activity.STATE_FAILED,
                    "end-to-end failures: " + str(len(e2e_failures)),
                )
        _write_audit_run(layout, release, "e2e", e2e_text)
    elif e2e_text is None:
        with activity.action(
            layout,
            actor=activity.ACTOR_RUNTIME,
            stage="verification",
            action="run the project end-to-end checks",
            target=str(release.get("title") or release.get("id") or ""),
            work="release",
            work_id=str(release.get("id") or ""),
            title=str(release.get("title") or ""),
        ) as act:
            e2e_text, e2e_failures = _run_program_e2e(
                layout, client, log
            )
            if e2e_failures:
                act.finish(
                    activity.STATE_FAILED,
                    "end-to-end failures: " + str(len(e2e_failures)),
                )
        _write_audit_run(layout, release, "e2e", e2e_text)
    run_results = _recorded_runs(
        unit_text, "unit"
    ) + _recorded_runs(e2e_text, "e2e")
    command_entries = _recorded_command_outputs(
        unit_text, "unit"
    ) + _recorded_command_outputs(e2e_text, "e2e")
    audit["phase"] = "model"
    audit["calls"] = 0
    audit["verdict_gate_history"] = []
    audit.pop("verdict_gate", None)
    audit.pop("reinvoked_for", None)
    audit.pop("reinvocations", None)
    audit.pop("failing_evidence", None)
    release["audit"] = audit
    save_release(layout, release)
    with activity.action(
        layout,
        actor=activity.ACTOR_RUNTIME,
        action="examine the change set",
        **_release_activity(release),
    ) as examine:
        diffs = {
            repo_id: _repo_diff(layout, release, repo_id)
            for repo_id in _repo_tasks(release, items)
        }
        scope = _release_scope(layout, release)
        audit["scope"] = scope
        release["audit"] = audit
        save_release(layout, release)
        observation_text = _audit_observation(
            layout,
            project,
            release,
            items,
            diffs,
            scope,
            run_results=run_results,
        )
        examine.finish(
            activity.STATE_COMPLETED,
            f"{len(diffs)} repository diff(s), {len(items)} task(s)",
        )
    command_items = [
        Item(
            _command_output_key(entry["kind"], int(entry["index"])),
            f"the output of the {entry['kind']} command "
            f"{entry['command']!r} (exit {entry['exit_code']})",
            str(entry["output"]),
        )
        for entry in command_entries
    ]
    fallback_items = []
    if not any(entry["kind"] == "unit" for entry in command_entries):
        fallback_items.append(
            Item("units", "the unit suite results", unit_text)
        )
    if not any(entry["kind"] == "e2e" for entry in command_entries):
        fallback_items.append(
            Item("e2e", "the program e2e results", e2e_text)
        )
    window = ContextWindow(
        [
            Item(
                "observation",
                "the release record",
                observation_text,
            ),
            *command_items,
            *fallback_items,
            *[
                Item(
                    f"diff:{repo_id}",
                    f"the full diff of {repo_id}",
                    text,
                )
                for repo_id, text in diffs.items()
            ],
        ]
    )
    material = _audit_material(window)
    missing_outputs = _audit_missing_outputs(command_entries, material)
    if missing_outputs:
        return _audit_missing_tail_result(
            layout, release, audit, missing_outputs, log
        )
    model_name = project_model_name(layout.control)
    audit_window = _audit_window(settings, layout)
    native = _native_tool_supported(client)
    text_ending = (
        "\n\nThe full diffs are paged context items (diff:<repo>). "
        "To read a page, return only "
        + CONTEXT_ACTION
        + " as one JSON object and nothing else. Otherwise return the "
        "audit JSON now."
    )
    reverify: activity.ActivityHandle | None = None
    try:
        extra_context = ""
        if not _audit_diff_fits(
            diffs,
            audit_window,
            model_name,
            (observation_text, unit_text, e2e_text),
        ):
            with activity.action(
                layout,
                actor=activity.ACTOR_RUNTIME,
                action="split the change set for reviewer subagents",
                **_release_activity(release),
            ) as split_step:
                chunks = _split_audit_diff(
                    diffs,
                    _audit_chunk_tokens(audit_window, model_name),
                    model_name,
                )
                split_step.finish(
                    activity.STATE_COMPLETED, f"{len(chunks)} chunk(s)"
                )
            log(
                f"[release] {release['id']}: the diff does not fit the "
                f"model context limit; reviewer subagents examine "
                f"{len(chunks)} chunk(s)"
            )
            evidence = _run_chunk_reviews(
                layout, release, chunks, client, log
            )
            extra_context = _audit_chunk_message(evidence)
            reverify = activity.begin(
                layout,
                actor="release auditor",
                action="re-verify the reviewer findings",
                detail=(
                    f"{len(_aggregate_findings(evidence))} finding(s) "
                    f"from {len(chunks)} chunk review(s)"
                ),
                **_release_activity(release),
            )
        if native:
            initial = (
                material
                + extra_context
                + _AUDIT_NATIVE_INSTRUCTION
            )
        else:
            initial = (
                material
                + text_ending
                + extra_context
            )
        messages = [
            ModelMessage("system", AUDIT_PROMPT),
            ModelMessage("user", initial),
        ]
        corrections = 0
        gate_returns = 0
        calls = 0
        previous_audit = ""
        while True:
            if native:
                (
                    parsed,
                    raw,
                    calls,
                    corrections,
                    previous_audit,
                ) = _native_audit_turn(
                    layout,
                    release,
                    window,
                    messages,
                    client,
                    model_name,
                    log,
                    audit,
                    calls,
                    corrections,
                    previous_audit,
                )
                last_action_id = previous_audit
            else:
                audit_action = activity.begin(
                    layout,
                    actor="release auditor",
                    stage="release",
                    action="audit the change set",
                    target=str(
                        release.get("title") or release.get("id") or ""
                    ),
                    work="release",
                    work_id=str(release.get("id") or ""),
                    title=str(release.get("title") or ""),
                    retry_of=previous_audit,
                    attempt=corrections + gate_returns + 1,
                )
                try:
                    raw = client.complete(
                        messages,
                        model=model_name,
                    )
                    calls += 1
                    audit["calls"] = calls
                except ModelError as exc:
                    audit_action.finish(activity.STATE_FAILED, str(exc))
                    raise
                try:
                    parsed = _parse_audit(raw)
                except ValueError:
                    audit_action.finish(
                        activity.STATE_FAILED, "no usable audit verdict"
                    )
                    previous_audit = audit_action.id
                    request = _page_request(raw)
                    if request is not None:
                        key, page = request
                        try:
                            text = window.read(key, page)
                        except (KeyError, ValueError) as exc:
                            text = f"cannot read that context: {exc}"
                        messages.append(ModelMessage("assistant", raw))
                        messages.append(
                            ModelMessage(
                                "user",
                                text
                                + "\n\nReturn the audit JSON now, or "
                                "request another page.",
                            )
                        )
                        continue
                    review = _review_request(raw)
                    if review is not None:
                        findings = _run_review_subagent(
                            layout, release, review, client, log
                        )
                        messages.append(ModelMessage("assistant", raw))
                        messages.append(
                            ModelMessage(
                                "user",
                                "Reviewer findings for "
                                + ", ".join(review)
                                + ":\n"
                                + findings
                                + "\n\nRe-check each concrete finding "
                                "against the diff pages yourself, then "
                                "return the final audit JSON.",
                            )
                        )
                        continue
                    corrections += 1
                    log(
                        f"[release] {release['id']}: the auditor reply had "
                        f"no verdict; asking again ({corrections})"
                    )
                    log(
                        f"[release] {release['id']}: auditor reply:\n{raw}"
                    )
                    messages.append(ModelMessage("assistant", raw))
                    messages.append(
                        ModelMessage(
                            "user",
                            (
                                "Your previous message contained tool-call "
                                "markup, not an audit verdict. Return "
                                "exactly one JSON object, not tool-call "
                                "markup, DSML or XML."
                                if looks_like_tool_markup(raw)
                                else "Your previous message contained no "
                                "audit verdict. Return exactly one JSON "
                                "object with \"verdict\" set to \"pass\" or "
                                "\"fail\", plus \"summary\", \"findings\" "
                                "and \"coverage\". To read a page instead, "
                                "return only " + CONTEXT_ACTION + "."
                            ),
                        )
                    )
                    continue
                audit_action.finish(
                    activity.STATE_COMPLETED,
                    f"verdict {parsed.get('verdict') or 'unknown'}",
                )
                last_action_id = audit_action.id
            evidence = _audit_evidence(layout, run_results, items)
            validity_errors = _audit_validity_errors(
                layout, release, parsed, evidence
            )
            if validity_errors:
                gate = verdict_gate.evidence_return_decision(
                    "audit",
                    parsed,
                    evidence,
                    validity_errors,
                    "The audit result contradicts the recorded evidence.",
                )
            else:
                gate = _audit_verdict_gate(
                    layout,
                    project,
                    release,
                    window,
                    extra_context,
                    parsed,
                    evidence,
                    client,
                    model_name,
                    log,
                )
            gate_entry = {
                "decision": gate["decision"],
                "reason": gate.get("reason", ""),
                "errors": list(gate.get("errors") or []),
                "at": _now(),
                "verdict": str(parsed.get("verdict") or ""),
                "findings": len(parsed.get("findings") or []),
                "retained_findings": list(
                    gate.get("retained_findings") or []
                ),
                "rejected_findings": list(
                    gate.get("rejected_findings") or []
                ),
                "evidence": gate.get("evidence") or {},
            }
            audit["verdict_gate"] = {
                "decision": gate["decision"],
                "reason": gate.get("reason", ""),
                "errors": list(gate.get("errors") or []),
                "at": gate_entry["at"],
                "calls": int(gate.get("calls") or 0),
                "retained_findings": list(
                    gate.get("retained_findings") or []
                ),
                "rejected_findings": list(
                    gate.get("rejected_findings") or []
                ),
                "evidence": gate.get("evidence") or {},
            }
            history = list(audit.get("verdict_gate_history") or [])
            history.append(gate_entry)
            audit["verdict_gate_history"] = history
            release["audit"] = audit
            save_release(layout, release)
            if gate["decision"] == "return":
                gate_returns += 1
                previous_audit = last_action_id
                named = "; ".join(
                    str(entry).strip()
                    for entry in (gate.get("errors") or [])
                    if str(entry).strip()
                )
                log(
                    f"[release] {release['id']}: the audit verdict gate "
                    f"returned the audit result: "
                    f"{gate.get('reason') or 'no reason given'}"
                    + (f" (errors: {named})" if named else "")
                    + f"; asking the auditor again ({gate_returns})"
                )
                if not native:
                    messages.append(ModelMessage("assistant", raw))
                messages.append(
                    ModelMessage(
                        "user", _audit_verdict_gate_message(gate)
                    )
                )
                continue
            log(
                f"[release] {release['id']}: the audit verdict gate "
                f"agreed with the audit result: "
                f"{gate.get('reason') or 'no reason given'}"
            )
            blocking_now = [
                finding
                for finding in verdict_gate.effective_findings(
                    gate, parsed
                )
                if str(finding.get("severity") or "").lower()
                in {"critical", "major"}
            ]
            problem = (
                _audit_findings_problem(layout, release, blocking_now)
                if parsed.get("verdict") != "pass" and blocking_now
                else ""
            )
            if problem:
                previous_audit = last_action_id
                corrections += 1
                log(
                    f"[release] {release['id']}: the auditor findings "
                    f"could not be routed: {problem}; asking the auditor "
                    f"to correct them ({corrections})"
                )
                if not native:
                    messages.append(ModelMessage("assistant", raw))
                messages.append(
                    ModelMessage(
                        "user",
                        _audit_routing_correction(
                            layout, release, problem
                        ),
                    )
                )
                continue
            break
    except (ModelError, ValueError) as exc:
        # An infrastructure error says nothing about the change set: it does
        # not consume an audit round and does not stop the release.
        audit["errors"] = int(audit.get("errors") or 0) + 1
        audit["verdict"] = "error"
        audit["summary"] = f"the audit could not run: {exc}"
        release["audit"] = audit
        save_release(layout, release)
        log(f"[release] {release['id']}: audit error: {exc}")
        if reverify is not None:
            reverify.finish(activity.STATE_FAILED, str(exc))
        _audit_conclusion(
            layout, release, "error", [], error=str(exc)
        )
        return False
    except ReleaseConflict:
        # The release changed while the audit ran: its outcome belongs to a
        # plan that no longer applies and is never written over the new one.
        if reverify is not None:
            reverify.finish(
                activity.STATE_COMPLETED,
                "the release changed while the audit ran",
            )
        raise
    except BaseException as exc:  # noqa: BLE001 - the report is the cause
        reason = str(exc) or type(exc).__name__
        if reverify is not None:
            reverify.finish(activity.STATE_FAILED, reason)
        _audit_conclusion(layout, release, "error", [], error=reason)
        raise
    _ensure_release_current(layout, release)
    audit["rounds"] = int(audit.get("rounds") or 0) + 1
    audit["errors"] = 0
    audit["calls"] = calls
    audit.update(parsed)
    audit["phase"] = "done"
    audit["at"] = _now()
    _write_audit_coverage(layout, release, audit)
    report = f"{RELEASES_DIR}/{release['id']}/audit.md"
    write_text(
        release_path(layout, str(release["id"]), "audit.md"),
        _render_audit(release, audit),
    )
    audit["report"] = report
    release["audit"] = audit
    blocking = [
        finding
        for finding in verdict_gate.effective_findings(
            audit.get("verdict_gate"), audit
        )
        if str(finding.get("severity") or "").lower()
        in {"critical", "major"}
    ]
    if reverify is not None:
        reverify.finish(
            activity.STATE_COMPLETED, "reviewer findings re-checked"
        )
    _audit_conclusion(
        layout, release, str(audit.get("verdict") or ""), blocking
    )
    if audit["verdict"] == "pass" or not blocking:
        # Only a critical or major finding holds a release back; a fail with
        # nothing blocking is a non-blocking report, not a permanent stop.
        release["status"] = "ready"
        save_release(layout, release)
        if audit["verdict"] == "pass":
            log(f"[release] {release['id']}: audit passed")
        else:
            findings = len(audit.get("findings") or [])
            log(
                f"[release] {release['id']}: audit found no blocking "
                f"issues ({findings} non-blocking); publishing"
            )
        return True
    # An audit never stops the train: every blocking finding is returned to
    # the channel that fixes it. Only a finding that cannot be routed at all
    # leaves the release where it is.
    try:
        routed = _route_findings(
            settings,
            ledger,
            project,
            layout,
            release,
            blocking,
            client,
            log,
        )
    except Exception as exc:  # noqa: BLE001
        _record_release_error(release, "audit_fix", exc)
        _hand_back_audit(release, layout, log)
        return False
    if routed:
        release["status"] = "running"
        release["detail"] = ""
        release["next_at"] = ""
        release.pop("controller_retry", None)
        _clear_release_error(release)
        save_release(layout, release)
        return False
    release["status"] = "blocked"
    release["detail"] = (
        audit.get("summary")
        or "the audit findings could not be routed to work"
    )
    _clear_release_error(release)
    save_release(layout, release)
    log(
        f"[release] {release['id']}: audit findings could not be routed"
    )
    return False

def _finding_text(finding: Mapping[str, Any]) -> str:
    kind = str(finding.get("kind") or "requirement_gap").strip().lower()
    issue = str(finding.get("issue") or "").strip()
    detail = str(
        finding.get("behavior")
        or finding.get("evidence")
        or finding.get("suggestion")
        or ""
    ).strip()
    text = issue or detail or "release defect"
    if detail and detail != text:
        text += f" — {detail}"
    return f"[{kind}] {text}"


def _defect_feedback(finding: Mapping[str, Any]) -> list[str]:
    issue = str(finding.get("issue") or "").strip()
    evidence = str(finding.get("evidence") or "").strip()
    feedback: list[str] = []
    if issue:
        feedback.append(issue)
    if evidence:
        feedback.append(f"Evidence: {evidence}")
    if not feedback:
        feedback.append("The release audit reports a defect in this work.")
    return feedback


def _create_audit_task(
    layout: ProjectLayout,
    release: dict[str, Any],
    finding: Mapping[str, Any],
    existing: set[str],
    log: Callable[[str], None],
) -> str:
    """Create the task the audit model explicitly asked for.

    The model supplies the title, the functional request, the acceptance and
    the repository. The runtime validates them and applies the decision; it
    never invents a task from an issue text.
    """

    decision = finding.get("task")
    if not isinstance(decision, Mapping):
        raise ReleaseError(
            "the audit chose new_task without a task decision"
        )
    title = str(decision.get("title") or "").strip()
    request = str(decision.get("request") or "").strip()
    acceptance = [
        str(item).strip()
        for item in (decision.get("acceptance") or [])
        if str(item).strip()
    ]
    if not title or not request or not acceptance:
        raise ReleaseError(
            "the audit task decision needs a title, a functional request "
            "and at least one acceptance criterion"
        )
    if title in existing:
        raise ReleaseError(
            f"the audit asked for a task that already exists: {title}"
        )
    known = {str(entry["id"]) for entry in manifest_entries(layout)}
    repo_id = str(
        decision.get("repo_id") or finding.get("repo_id") or ""
    ).strip()
    if repo_id not in known:
        raise ReleaseError(
            f"the audit task names an unknown repository: {repo_id!r}"
        )
    task = tasks.create_task(
        layout,
        title,
        [request],
        acceptance,
        repo_id=repo_id,
        summary=request,
        release_id=str(release["id"]),
        release_class=str(release.get("release_class") or "patch"),
        plan_goal=str(release.get("title") or ""),
    )
    existing.add(title)
    task_ids = list(release.get("tasks") or [])
    if str(task["id"]) not in task_ids:
        task_ids.append(str(task["id"]))
    release["tasks"] = task_ids
    log(
        f"[release] {release['id']}: created audit task "
        f"{task['id']} for {repo_id}"
    )
    return str(task["id"])


def _audit_findings_problem(
    layout: ProjectLayout,
    release: Mapping[str, Any],
    findings: list[dict[str, Any]],
) -> str:
    """The first reason the audit findings cannot be routed as returned."""

    known_repos = sorted(
        {
            str(entry.get("id"))
            for entry in manifest_entries(layout)
            if str(entry.get("id") or "").strip()
        }
    )
    items = release_tasks(layout, str(release["id"]))
    known_ids = {
        str(task.get("id"))
        for task in items
        if str(task.get("status") or "") != "cancelled"
    }
    existing = {str(task.get("title") or "") for task in items}
    for index, finding in enumerate(findings, 1):
        where = f"finding {index}"
        action = str(finding.get("action") or "").strip().lower()
        issue = str(
            finding.get("issue")
            or finding.get("behavior")
            or finding.get("evidence")
            or ""
        )
        if action == "none":
            return (
                f"{where}: a blocking audit finding cannot choose no "
                "action: " + issue
            )
        if action == "new_task":
            decision = finding.get("task")
            if not isinstance(decision, Mapping):
                return (
                    f"{where}: the audit chose new_task without a task "
                    "decision"
                )
            title = str(decision.get("title") or "").strip()
            request = str(decision.get("request") or "").strip()
            acceptance = [
                str(item).strip()
                for item in (decision.get("acceptance") or [])
                if str(item).strip()
            ]
            if not title or not request or not acceptance:
                return (
                    f"{where}: the audit task decision needs a title, "
                    "a functional request and at least one acceptance "
                    "criterion"
                )
            if title in existing:
                return (
                    f"{where}: the audit asked for a task that already "
                    f"exists: {title}"
                )
            repo_id = str(
                decision.get("repo_id") or finding.get("repo_id") or ""
            ).strip()
            if repo_id not in known_repos:
                return (
                    f"{where}: the audit task names an unknown "
                    f"repository: {repo_id!r}; known repositories: "
                    + (", ".join(known_repos) or "(none)")
                )
            existing.add(title)
            continue
        if action == "product":
            continue
        if action == "rework":
            task_id = str(finding.get("task_id") or "").strip()
            if task_id not in known_ids:
                return (
                    f"{where}: the audit chose rework for a task that "
                    f"is not part of the release: {task_id!r}; release "
                    "tasks: " + (", ".join(sorted(known_ids)) or "(none)")
                )
            continue
        return (
            f"{where}: an audit finding has no action decision: "
            + issue
        )
    return ""


def _audit_routing_correction(
    layout: ProjectLayout,
    release: Mapping[str, Any],
    problem: str,
) -> str:
    """A targeted question that asks the auditor to fix its finding."""

    known_repos = sorted(
        {
            str(entry.get("id"))
            for entry in manifest_entries(layout)
            if str(entry.get("id") or "").strip()
        }
    )
    known_ids = sorted(
        {
            str(task.get("id"))
            for task in release_tasks(layout, str(release["id"]))
            if str(task.get("status") or "") != "cancelled"
        }
    )
    return (
        "That audit JSON could not be routed: " + problem + ".\n"
        "Known repository ids: "
        + (", ".join(known_repos) or "(none)")
        + ".\n"
        "Release task ids: "
        + (", ".join(known_ids) or "(none)")
        + ".\n"
        "Return the corrected audit JSON now. Keep the verdict, summary, "
        "other findings and coverage, and change only what is needed for "
        "the reported finding (for example repo_id and task.repo_id must "
        "be one of the known repository ids). For a blocking finding, "
        "\"action\" must be new_task, rework or product."
    )


def _route_findings(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    layout: ProjectLayout,
    release: dict[str, Any],
    findings: list[dict[str, Any]],
    client: ModelClient,
    log: Callable[[str], None],
) -> bool:
    """Apply the action the audit model chose for each finding.

    The runtime makes no routing decision of its own: a finding without a
    usable action stops the release for the controlling agent instead of
    becoming an invented task or rework.
    """

    from . import product, runtime_ops

    items = release_tasks(layout, str(release["id"]))
    known_ids = {
        str(task.get("id"))
        for task in items
        if str(task.get("status") or "") != "cancelled"
    }
    existing = {str(task.get("title") or "") for task in items}
    changed = False
    reworks: dict[str, list[str]] = {}
    for finding in findings:
        action = str(finding.get("action") or "").strip().lower()
        if action == "none":
            raise ReleaseError(
                "a blocking audit finding cannot choose no action: "
                + str(finding.get("issue") or finding.get("behavior") or "")
            )
        if action == "new_task":
            _create_audit_task(
                layout, release, finding, existing, log
            )
            changed = True
            continue
        if action == "product":
            feedback = " ".join(
                str(item).strip()
                for item in (finding.get("feedback") or [])
                if str(item).strip()
            ) or _finding_text(finding)
            update = product.refresh(
                settings,
                ledger,
                project,
                feedback,
                client,
                log,
                allow_correction=True,
            )
            if update.get("declined"):
                raise ReleaseError(
                    "no decision was given: " + str(update["declined"])
                )
            if update.get("question"):
                options = " / ".join(update.get("options") or [])
                raise ReleaseError(
                    "the product decision needs the owner: "
                    + str(update["question"])
                    + (f" Options: {options}" if options else "")
                )
            changed = True
            log(
                f"[release] {release['id']}: product agent re-checked "
                "the recorded decisions"
            )
            continue
        if action == "rework":
            task_id = str(finding.get("task_id") or "").strip()
            if task_id not in known_ids:
                raise ReleaseError(
                    "the audit chose rework for a task that is not part "
                    f"of the release: {task_id!r}"
                )
            feedback = [
                str(item).strip()
                for item in (finding.get("feedback") or [])
                if str(item).strip()
            ] or _defect_feedback(finding)
            reworks.setdefault(task_id, []).extend(feedback)
            continue
        raise ReleaseError(
            "an audit finding has no action decision: "
            + str(finding.get("issue") or finding.get("behavior") or "")
        )
    for task_id, feedback in reworks.items():
        runtime_ops.run_operation(
            settings,
            ledger,
            project,
            "task_rework",
            {"task_id": task_id, "feedback": list(dict.fromkeys(feedback))},
            client,
            log,
        )
        changed = True
        log(
            f"[release] {release['id']}: task {task_id} returned to "
            "implementation by the audit decision"
        )
    return changed


def _prepend_changelog(
    repo: Path,
    version: str,
    section: str,
    entries: list[str] | None = None,
    subsection: str = "",
) -> None:
    path = repo / CHANGELOG
    if not path.exists():
        write_text(path, CHANGELOG_HEADER + "\n" + section)
        return
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        text = CHANGELOG_HEADER + "\n"
    heading = re.compile(
        rf"^##\s+\[{re.escape(version)}\]", re.MULTILINE
    ).search(text)
    if heading is not None:
        start = heading.start()
        end = text.find("\n## [", start + len(heading.group(0)))
        if end < 0:
            end = len(text)
        existing = text[start:end]
        first_break = existing.find("\n")
        if first_break < 0:
            first_break = len(existing)
        heading_line = existing[:first_break]
        if "unreleased" in heading_line.lower():
            heading_line = f"## [{version}] - {_today()}"
        body = existing[first_break + 1 :]
        missing = [
            line
            for line in (entries or [])
            if line.strip() and line.strip() not in body
        ]
        if missing:
            marker = f"### {subsection}" if subsection else ""
            if marker and marker in body:
                position = body.index(marker) + len(marker)
                next_section = body.find("\n### ", position)
                if next_section < 0:
                    next_section = len(body)
                before = body[:next_section].rstrip()
                body = (
                    before
                    + "\n"
                    + "\n".join(missing)
                    + "\n"
                    + body[next_section:]
                )
            else:
                extra = (
                    f"### {subsection}\n\n" if subsection else ""
                )
                body = (
                    body.rstrip()
                    + "\n\n"
                    + extra
                    + "\n".join(missing)
                    + "\n"
                )
        updated = heading_line + "\n" + body
        text = text[:start] + updated + text[end:]
        write_text(path, text)
        return
    match = CHANGELOG_SECTION.search(text)
    if match:
        text = text[: match.start()] + section + "\n\n" + text[match.start() :]
    else:
        text = text.rstrip() + "\n\n" + section
    write_text(path, text)


def _changelog_parts(
    release: Mapping[str, Any], version: str, items: list[dict[str, Any]]
) -> tuple[str, list[str], str]:
    title = "Added"
    if str(release.get("release_class") or "") == "patch":
        title = "Fixed"
    elif str(release.get("release_class") or "") == "major":
        title = "Changed"
    lines: list[str] = []
    for task in items:
        summary = str(task.get("summary") or "").strip()
        line = f"- {task.get('title')}"
        if summary:
            line += f" — {summary}"
        else:
            requirements = list(task.get("requirements") or [])
            if requirements:
                line += " (" + "; ".join(requirements[:3]) + ")"
        lines.append(line)
    section = (
        f"## [{version}] - {_today()}\n\n"
        f"### {title}\n\n"
        + "\n".join(lines or ["- Release."])
        + "\n"
    )
    return section, lines, title


def _changelog_section(
    release: Mapping[str, Any], version: str, items: list[dict[str, Any]]
) -> str:
    return _changelog_parts(release, version, items)[0]


def _repo_plan(
    release: Mapping[str, Any],
    repo_id: str,
    version: str,
    items: list[dict[str, Any]],
    preset_id: str = "",
    version_files: list[str] | None = None,
) -> str:
    staged = "\n".join(
        f"- {task.get('title')} (`{task.get('id')}`, "
        f"{task.get('status')})"
        for task in items
    )
    files = ", ".join(f"`{path}`" for path in (version_files or []))
    return f"""# Release plan {version}

- Repository: `{repo_id}`
- Project: `{release.get('project')}`
- Release train: `{release.get('id')}`
- Request: {release.get('title')}
- Class: {release.get('release_class')}
- Preset: {preset_id or 'none'}
- Version files: {files or 'none'}
- Created: {release.get('created_at')}

## What is included

{staged or '- none'}

## Artifacts

- Changelog: `CHANGELOG.md`
- Release record: `releases/{version}/release.md`
"""


def _repo_record(
    release: Mapping[str, Any],
    version: str,
    items: list[dict[str, Any]],
    release_url: str,
    preset_id: str = "",
    version_files: list[str] | None = None,
) -> str:
    staged = "\n".join(
        f"- {task.get('title')} (`{task.get('id')}`)"
        for task in items
    )
    files = ", ".join(f"`{path}`" for path in (version_files or []))
    return f"""# Release {version}

- Tag: `v{version}`
- Date: {_today()}
- Project: `{release.get('project')}`
- Release train: `{release.get('id')}`
- Preset: {preset_id or 'none'}
- Version files: {files or 'none'}
- GitHub release: {release_url or 'pending'}

## Tasks

{staged or '- none'}
"""


def _push_repo(settings: Settings, path: Path) -> dict[str, str]:
    if not (path / ".git").exists():
        return {"status": "skipped", "detail": "no git history"}
    remote = git_ops.origin_url(path)
    if not remote:
        return {"status": "skipped", "detail": "no remote"}
    try:
        branch = git_ops.current_branch(path)
    except git_ops.GitOperationError as exc:
        return {
            "status": "failed",
            "detail": f"cannot determine the branch: {exc}",
        }
    token: str | None = None
    missing = ""
    if git_ops.is_https(remote):
        try:
            token = GithubAuth(settings.home).resolve("auto").token
        except GithubCredentialMissingError as exc:
            token = None
            if isinstance(get_provider(remote), GithubProvider):
                missing = str(exc)
        except GithubAuthError:
            token = None
    try:
        git_ops.push(path, branch, token)
    except git_ops.GitOperationError as exc:
        detail = str(exc)
        if missing:
            detail = f"{missing}; push failed: {detail}"
        return {"status": "failed", "detail": detail}
    return {"status": "pushed", "branch": branch, "detail": ""}


def _control_state_problem(
    settings: Settings, control: Path
) -> str:
    """Why the control repository is not clean and fully published."""

    if not (control / ".git").exists():
        return ""
    remaining = git_ops.status_paths(control)
    if remaining:
        return (
            "uncommitted control files remain: "
            + ", ".join(remaining[:10])
        )
    remote = git_ops.origin_url(control)
    if not remote:
        return ""
    try:
        branch = git_ops.current_branch(control)
        local = git_ops.head_sha(control)
    except git_ops.GitOperationError as exc:
        return f"cannot read the local control state: {exc}"
    token: str | None = None
    if git_ops.is_https(remote):
        try:
            token = GithubAuth(settings.home).resolve("auto").token
        except (GithubCredentialMissingError, GithubAuthError):
            token = None
    try:
        published = git_ops.remote_branch_sha(control, branch, token)
    except git_ops.GitOperationError as exc:
        return f"cannot read the published control state: {exc}"
    if published != local:
        return (
            "the published control repository does not contain the local "
            f"control state ({published[:12] or 'missing'} != {local[:12]})"
        )
    return ""


def _finish_control_push(
    settings: Settings,
    layout: ProjectLayout,
    release: dict[str, Any],
) -> str:
    """Commit the control record, push it and verify the published state."""

    control = layout.control
    release["control_push"] = {}
    save_release(layout, release)
    tasks.commit_control(
        layout,
        f"Release {release['id']}: control record",
        tasks.release_control_paths(layout, str(release["id"])),
    )
    control_push = _push_repo(settings, control)
    problem = ""
    if control_push.get("status") == "failed":
        problem = str(control_push.get("detail") or "control push failed")
    if not problem:
        problem = _control_state_problem(settings, control)
    if not problem:
        return ""
    release["status"] = "failed"
    release["detail"] = problem
    release["next_at"] = _retry_at()
    release["control_push"] = {
        "status": "failed",
        "branch": str(control_push.get("branch") or ""),
        "detail": problem,
        "next_at": _retry_at(),
    }
    write_text(
        release_path(layout, str(release["id"]), "release.md"),
        _render_release_record(release),
    )
    save_release(layout, release)
    try:
        tasks.commit_control(
            layout,
            f"Release {release['id']}: control state incomplete",
            tasks.release_control_paths(layout, str(release["id"])),
        )
    except Exception:  # noqa: BLE001
        pass
    return problem


def _provider_release(
    settings: Settings,
    release: Mapping[str, Any],
    project: Mapping[str, Any],
    entry: Mapping[str, Any],
    repo: Path,
    tag: str,
    sha: str,
    body: str,
) -> tuple[str, str]:
    remote = str(entry.get("url") or "").strip()
    if not remote:
        remote = git_ops.origin_url(repo)
    if not remote:
        return "", "no remote for a provider release"
    try:
        provider = get_provider(remote)
    except ProviderError as exc:
        return "", str(exc)
    if not isinstance(provider, GithubProvider):
        return "", "the provider has no release API"
    try:
        full_name = provider.parse(remote).slug
    except ProviderError as exc:
        return "", str(exc)
    try:
        auth = GithubAuth(settings.home).resolve("auto")
    except GithubCredentialMissingError as exc:
        return "", str(exc)
    except GithubAuthError as exc:
        return "", f"no API token for a GitHub release: {exc}"
    try:
        data = provider.release(
            settings.home,
            full_name,
            tag,
            sha,
            name=f"{project.get('name') or project['id']} {tag}",
            body=body,
            token=auth.token,
        )
    except (GithubAuthError, GithubAPIError, ProviderError) as exc:
        return "", f"GitHub release not created: {exc}"
    return str(data.get("html_url") or ""), ""


def _publish_dirty_paths(
    repo: Path,
    release: Mapping[str, Any],
    allowed: set[str],
) -> list[str]:
    """Product files that block publishing, ignoring the release's own state.

    The plan, the release record and the audit report live in the project
    repository under ``docs/program/releases/<id>/``. The runtime writes them
    while it works, so they are never product dirt and must not block the
    finalize; every other uncommitted file still does.
    """

    release_id = str(release.get("id") or "").strip()
    control_prefix = (
        f"docs/program/releases/{release_id}/" if release_id else ""
    )
    return [
        path
        for path in git_ops.status_paths(repo)
        if path not in allowed
        and not (control_prefix and path.startswith(control_prefix))
    ]


def _dispose_dirty_files(
    settings: Settings,
    ledger: Ledger | None,
    layout: ProjectLayout,
    project: Mapping[str, Any],
    release: Mapping[str, Any],
    repo_id: str,
    repo: Path,
    dirty: list[str],
    allowed: set[str],
    client: ModelClient | None,
    log: Callable[[str], None],
) -> str:
    """Decide the uncommitted files of a repository before publishing it.

    Returns an empty string when the tree is clean after the decision, or the
    reason the release must stop. The same completion finalizer that decides
    a task's files is used, with the release as its context.
    """

    from .coding_agent import CodingAgent

    if client is None:
        client = build_model_client(settings.home, log=log)
    if client is None:
        return (
            "no model is configured to decide the uncommitted files: "
            + ", ".join(dirty[:10])
        )
    own_ledger = ledger is None
    ledger = ledger or Ledger(settings.db_path)
    context_task = {
        "id": f"release-{release.get('id') or 'finalize'}",
        "title": f"Release {release.get('id') or ''}".strip(),
        "summary": str(
            release.get("title")
            or release.get("request")
            or release.get("id")
            or ""
        ),
        "repo_id": repo_id,
        "result": {"files_changed": list(dirty)},
    }
    note = (
        "This is release finalization after the audit. Decide every "
        "uncommitted file, including project control records, with one of "
        "commit, revert or ignore: commit a runtime record that belongs to "
        "the audited release, commit a product file that belongs to the "
        "change set or is required for its tests, revert a foreign or invalid "
        "edit, and ignore an artifact. No file may be left uncommitted; "
        "escalate is not a permitted outcome."
    )
    try:
        CodingAgent(settings, ledger, client).finalize(
            dict(project),
            context_task,
            log,
            note=note,
            allow_escalate=False,
            allow_control=True,
        )
    except Exception as exc:  # noqa: BLE001 - the release records the stop
        return f"the finalizer failed: {exc}"
    finally:
        if own_ledger:
            ledger.close()
    remaining = _publish_dirty_paths(repo, release, allowed)
    if remaining:
        return (
            "uncommitted files remain after the finalizer: "
            + ", ".join(remaining[:10])
        )
    return ""


def _finalize_repo(
    settings: Settings,
    layout: ProjectLayout,
    project: Mapping[str, Any],
    release: dict[str, Any],
    repo_id: str,
    entry: Mapping[str, Any],
    items: list[dict[str, Any]],
    client: ModelClient | None = None,
    ledger: Ledger | None = None,
    log: Callable[[str], None] = print,
) -> dict[str, Any]:
    repo = layout.repo_path(repo_id)
    result = dict((release.get("repos") or {}).get(repo_id) or {})
    if str(result.get("status") or "") == "released":
        return result
    if not (repo / ".git").exists():
        result.update(
            {"status": "failed", "detail": "repository has no git history"}
        )
        return result
    remote = str(entry.get("url") or "").strip() or git_ops.origin_url(repo)
    if remote and isinstance(get_provider(remote), GithubProvider):
        try:
            GithubAuth(settings.home).resolve("auto")
        except GithubCredentialMissingError as exc:
            result.update({"status": "failed", "detail": str(exc)})
            return result
        except GithubAuthError:
            pass
    base_version, source = discover_base(repo)
    try:
        preset_list = load_presets(settings.registry_path)
    except PresetError as exc:
        result.update(
            {"status": "failed", "detail": f"preset: {exc}"}
        )
        return result
    version = str(result.get("version") or "")
    if not version:
        planned = discover_planned(repo)
        version = _version_after(
            base_version,
            planned,
            str(release.get("release_class") or "minor"),
        )
        result["version"] = version
        result["planned_version"] = version
        result["base_version"] = base_version or ""
        result["base_source"] = source
    try:
        preset_paths = write_paths(
            preset_list, repo, entry, version
        )
        tag_paths = tag_ref_paths(
            preset_list, repo, entry, base_version or "", version
        )
    except PresetError as exc:
        result.update(
            {"status": "failed", "detail": f"preset: {exc}"}
        )
        return result
    tag = f"v{version}"
    allowed = {
        CHANGELOG,
        f"{REPO_RELEASES_DIR}/{version}/plan.md",
        f"{REPO_RELEASES_DIR}/{version}/release.md",
        *preset_paths,
        *tag_paths,
    }
    dirty = _publish_dirty_paths(repo, release, allowed)
    if dirty:
        problem = _dispose_dirty_files(
            settings,
            ledger,
            layout,
            project,
            release,
            repo_id,
            repo,
            dirty,
            allowed,
            client,
            log,
        )
        if problem:
            result.update(
                {
                    "status": "failed",
                    "detail": problem,
                }
            )
            return result
        log(
            f"[release] {release.get('id')}: {repo_id}: uncommitted "
            "files were decided before publishing"
        )
    try:
        preset_id, version_files = write_version(
            preset_list, repo, entry, version
        )
        _, release_refs = update_tag_refs(
            preset_list,
            repo,
            entry,
            base_version or "",
            version,
        )
    except PresetError as exc:
        result.update(
            {"status": "failed", "detail": f"preset: {exc}"}
        )
        return result
    result["preset"] = preset_id
    result["version_files"] = version_files
    result["release_refs"] = release_refs
    section, entries, subsection = _changelog_parts(
        release, version, items
    )
    _prepend_changelog(
        repo, version, section, entries, subsection
    )
    write_text(
        repo / REPO_RELEASES_DIR / version / "plan.md",
        _repo_plan(
            release,
            repo_id,
            version,
            items,
            preset_id,
            version_files,
        ),
    )
    write_text(
        repo / REPO_RELEASES_DIR / version / "release.md",
        _repo_record(
            release,
            version,
            items,
            "",
            preset_id,
            version_files,
        ),
    )
    sha = git_ops.commit_all(repo, f"Release v{version}")
    result["sha"] = sha
    result["tag"] = tag
    existing = git_ops.tag_sha(repo, tag)
    replaced = bool(existing and existing != sha)
    if replaced:
        # A tag left at another commit (for example by an earlier attempt
        # that failed before publication) is moved to the commit this
        # release produces: the old tag is deleted and the tag is created
        # again at the release commit.
        previous = existing
        try:
            git_ops.delete_tag(repo, tag)
        except git_ops.GitOperationError as exc:
            result.update(
                {
                    "status": "failed",
                    "detail": f"old tag {tag} not deleted: {exc}",
                }
            )
            return result
        existing = ""
        log(
            f"[release] {release.get('id')}: {repo_id}: tag {tag} "
            f"moved from {previous} to {sha}"
        )
    if not existing:
        try:
            git_ops.create_tag(
                repo,
                tag,
                f"Release {tag} of {project.get('name') or project['id']}",
                sha,
            )
        except git_ops.GitOperationError as exc:
            result.update(
                {"status": "failed", "detail": f"tag not created: {exc}"}
            )
            return result
    remote = git_ops.origin_url(repo)
    if not remote:
        result.update(
            {
                "status": "tagged",
                "release": "",
                "detail": "tag created; the repository has no remote",
            }
        )
        return result
    pushed = _push_repo(settings, repo)
    try:
        git_ops.push_tag(
            repo,
            tag,
            GithubAuth(settings.home).resolve("auto").token
            if git_ops.is_https(remote)
            else None,
            force=replaced,
        )
    except (git_ops.GitOperationError, GithubAuthError) as exc:
        result.update(
            {
                "status": "failed",
                "detail": f"tag created; push failed: {exc}",
            }
        )
        return result
    if pushed.get("status") != "pushed":
        result.update(
            {
                "status": "failed",
                "detail": f"branch push failed: {pushed.get('detail')}",
            }
        )
        return result
    url, detail = _provider_release(
        settings, release, project, entry, repo, tag, sha, section
    )
    if url:
        write_text(
            repo / REPO_RELEASES_DIR / version / "release.md",
            _repo_record(
                release,
                version,
                items,
                url,
                str(result.get("preset") or ""),
                list(result.get("version_files") or []),
            ),
        )
        try:
            git_ops.commit_all(repo, f"Record release v{version}")
            git_ops.push(repo, pushed.get("branch", ""))
        except git_ops.GitOperationError as exc:
            detail = f"release record commit failed: {exc}"
    result.update(
        {
            "status": "released" if url else "tagged",
            "release": url,
            "detail": detail,
        }
    )
    return result


def _unpublished_reason(
    release: Mapping[str, Any], items: list[dict[str, Any]]
) -> str:
    """Why this change set may not be published, or an empty string.

    Publication needs a completed audit verdict for exactly these tasks and
    revisions, with no finding that sends the change set back to work.
    """

    audit = dict(release.get("audit") or {})
    verdict = str(audit.get("verdict") or "").strip().lower()
    current = [str(task["id"]) for task in items]
    revisions = {str(task["id"]): _task_revision(task) for task in items}
    if verdict not in {"pass", "fail"}:
        if verdict:
            return (
                "the release audit is not complete for this change set "
                f"(recorded verdict: {verdict}); run the release audit again "
                "before publishing"
            )
        return (
            "the release audit has no verdict for this change set; "
            "run the release audit before publishing"
        )
    if (
        list(audit.get("task_ids") or []) != current
        or dict(audit.get("revisions") or {}) != revisions
    ):
        return (
            "the release audit verdict covers another change set; "
            "audit this change set again before publishing"
        )
    gate = dict(audit.get("verdict_gate") or {})
    if str(gate.get("decision") or "").strip().lower() != "agree":
        return (
            "the release audit verdict has no audit verdict gate agreement; "
            "the result must be judged on its recorded evidence before "
            "anything is published"
        )
    blocking = [
        finding
        for finding in verdict_gate.effective_findings(gate, audit)
        if str(finding.get("severity") or "").lower()
        in {"critical", "major"}
    ]
    if blocking:
        return (
            f"the release audit has {len(blocking)} critical or major "
            "finding(s); the change set returns to work"
        )
    return ""


def _finalize_control_repo(
    settings: Settings,
    ledger: Ledger | None,
    layout: ProjectLayout,
    project: Mapping[str, Any],
    release: Mapping[str, Any],
    client: ModelClient | None,
    log: Callable[[str], None],
) -> str:
    """Let the model decide the control repository when it is separate.

    In a linked-in-place project the control files are part of a product
    repository and its own finalizer decides them. A separate control
    repository is not a product repository, so it needs the same decision
    before the release is published.
    """

    from .coding_agent import CodingAgent

    control = layout.control
    product = {
        layout.repo_path(repo_id).resolve()
        for repo_id in layout.repo_ids()
    }
    if control.resolve() in product:
        return ""
    dirty = git_ops.status_paths(control)
    if not dirty:
        return ""
    if client is None:
        client = build_model_client(settings.home, log=log)
    if client is None:
        return (
            "no model is configured to decide the uncommitted control "
            "files: " + ", ".join(dirty[:10])
        )
    own_ledger = ledger is None
    ledger = ledger or Ledger(settings.db_path)
    repo_ids = layout.repo_ids()
    context_task = {
        "id": f"release-{release.get('id') or 'finalize'}-control",
        "title": f"Release {release.get('id') or ''} control records",
        "summary": str(release.get("title") or release.get("id") or ""),
        "repo_id": repo_ids[0] if repo_ids else "",
        "result": {"files_changed": list(dirty)},
    }
    try:
        CodingAgent(settings, ledger, client).finalize(
            dict(project),
            context_task,
            log,
            note=(
                "This is release finalization after the audit. Decide every "
                "uncommitted file in the control repository with one of "
                "commit, revert or ignore: commit the runtime records of "
                "this release, revert a foreign or invalid edit, and ignore "
                "an artifact. No file may be left uncommitted."
            ),
            allow_escalate=False,
            allow_control=True,
            repo=control,
        )
    except Exception as exc:  # noqa: BLE001 - the release records the stop
        return f"the control finalizer failed: {exc}"
    finally:
        if own_ledger:
            ledger.close()
    remaining = git_ops.status_paths(control)
    if remaining:
        return (
            "uncommitted control files remain after the finalizer: "
            + ", ".join(remaining[:10])
        )
    return ""


def finalize_release(
    settings: Settings,
    layout: ProjectLayout,
    project: Mapping[str, Any],
    release: dict[str, Any],
    log: Callable[[str], None] = print,
    client: ModelClient | None = None,
    ledger: Ledger | None = None,
) -> dict[str, Any]:
    """Publish the release in every repository it touched."""

    items = release_tasks(layout, str(release["id"]))
    reason = _unpublished_reason(release, items)
    if reason:
        raise ValueError(
            f"release {release['id']} is not published: {reason}"
        )
    if not release.get("versions_finalized"):
        try:
            prerelease.finalize_versions(
                settings,
                layout,
                project,
                release,
                client,
                log,
            )
        except Exception as exc:  # noqa: BLE001 - recorded as a release stop
            release["status"] = "failed"
            release["detail"] = f"version finalization failed: {exc}"
            release["next_at"] = _retry_at()
            save_release(layout, release)
            log(f"[release] {release['id']}: {release['detail']}")
            return release
    remaining = prerelease.scan_alpha_tokens(
        layout, release.get("repos") or {}
    )
    if remaining:
        problem = (
            "internal pre-release versions remain: "
            + ", ".join(
                f"{repo_id}:{relative}: {token}"
                for (repo_id, relative), tokens in sorted(
                    remaining.items()
                )
                for token in sorted(tokens)
            )
        )
        release["status"] = "failed"
        release["detail"] = problem
        release["next_at"] = _retry_at()
        save_release(layout, release)
        log(f"[release] {release['id']}: {problem}")
        return release
    release["status"] = "finalizing"
    save_release(layout, release)
    grouped = _repo_tasks(release, items)
    entries = {str(entry["id"]): entry for entry in manifest_entries(layout)}
    results: dict[str, dict[str, Any]] = {}
    for repo_id, repo_items in grouped.items():
        entry = entries.get(repo_id)
        if entry is None:
            results[repo_id] = {
                "status": "failed",
                "detail": "unknown repository",
            }
            continue
        with activity.action(
            layout,
            actor=activity.ACTOR_RUNTIME,
            stage="release",
            action=f"publish repository {repo_id}",
            target=str(release.get("title") or release.get("id") or ""),
            work="release",
            work_id=str(release.get("id") or ""),
            title=str(release.get("title") or ""),
        ) as publish_repo:
            results[repo_id] = _finalize_repo(
                settings,
                layout,
                project,
                release,
                repo_id,
                entry,
                repo_items,
                client=client,
                ledger=ledger,
                log=log,
            )
            repo_status = str(results[repo_id].get("status") or "")
            if repo_status not in {"released", "tagged"}:
                publish_repo.finish(
                    activity.STATE_FAILED,
                    str(results[repo_id].get("detail") or repo_status),
                )
        save_release(layout, release)
        log(
            f"[release] {release['id']}: {repo_id} "
            f"{results[repo_id].get('status')}"
        )
    release["repos"] = {
        **dict(release.get("repos") or {}),
        **results,
    }
    control_problem = ""
    with activity.action(
        layout,
        actor=activity.ACTOR_RUNTIME,
        stage="release",
        action="publish the release control records",
        target=str(release.get("title") or release.get("id") or ""),
        work="release",
        work_id=str(release.get("id") or ""),
        title=str(release.get("title") or ""),
    ) as control_step:
        control_problem = _finalize_control_repo(
            settings,
            ledger,
            layout,
            project,
            release,
            client,
            log,
        )
        if control_problem:
            control_step.finish(activity.STATE_FAILED, control_problem)
    statuses = {str(item.get("status") or "") for item in results.values()}
    if control_problem:
        status = "failed"
        release["detail"] = control_problem
    elif statuses and statuses <= {"released"}:
        status = "released"
    elif statuses and statuses <= {"released", "tagged"}:
        status = "tagged"
    elif statuses & {"released", "tagged"}:
        status = "partial"
    else:
        status = "failed"
    release["status"] = status
    release["finalized_at"] = _now()
    release["control_push"] = {}
    release["next_at"] = (
        _retry_at() if status in {"partial", "failed"} else ""
    )
    report = f"{RELEASES_DIR}/{release['id']}/release.md"
    write_text(
        release_path(layout, str(release["id"]), "release.md"),
        _render_release_record(release),
    )
    save_release(layout, release)
    tasks.commit_control(
        layout,
        f"Release {release['id']}",
        tasks.release_control_paths(layout, str(release["id"])),
    )
    control = layout.control
    control_push = _push_repo(settings, control)
    problem = ""
    if control_push.get("status") == "failed":
        problem = str(control_push.get("detail") or "control push failed")
    if not problem:
        problem = _control_state_problem(settings, control)
    if problem:
        # Publication is complete only when the control state is clean and
        # fully present in its published copy. Keep the failure in the record
        # so the train retries instead of reporting a finished release.
        release["status"] = (
            "partial"
            if status in {"released", "tagged", "partial"}
            else "failed"
        )
        release["detail"] = problem
        release["next_at"] = _retry_at()
        release["control_push"] = {
            "status": "failed",
            "branch": str(control_push.get("branch") or ""),
            "detail": problem,
            "next_at": _retry_at(),
        }
        write_text(
            release_path(layout, str(release["id"]), "release.md"),
            _render_release_record(release),
        )
        save_release(layout, release)
        try:
            tasks.commit_control(
                layout,
                f"Release {release['id']}: control state incomplete",
                tasks.release_control_paths(
                    layout, str(release["id"])
                ),
            )
        except Exception:  # noqa: BLE001
            pass
        status = str(release["status"])
    if str(release.get("status") or "") in {"released", "tagged"}:
        transcripts.discard(layout, items)
    summary = ", ".join(
        "%s %s" % (key, value.get("version"))
        for key, value in results.items()
    )
    log(
        f"[release] {release['id']}: {status} ({summary})"
    )
    return release


def _render_release_record(release: Mapping[str, Any]) -> str:
    rows = "\n".join(
        f"| `{repo_id}` | {data.get('preset') or '—'} | "
        f"{data.get('base_version') or '—'} | "
        f"{data.get('version') or '—'} | {data.get('tag') or '—'} | "
        f"{data.get('sha') or '—'} | {data.get('release') or '—'} | "
        f"{data.get('detail') or '—'} |"
        for repo_id, data in (release.get("repos") or {}).items()
    )
    audit = dict(release.get("audit") or {})
    findings = [
        item
        for item in (audit.get("findings") or [])
        if isinstance(item, Mapping)
    ]
    finding_lines = "\n".join(
        "- [{severity}] [{kind}] {repo}: {issue}{detail}".format(
            severity=item.get("severity") or "minor",
            kind=item.get("kind") or "requirement_gap",
            repo=item.get("repo_id") or "—",
            issue=item.get("issue") or "—",
            detail=(
                " — " + str(item.get("suggestion"))
                if item.get("suggestion")
                else ""
            ),
        )
        for item in findings
    ) or "- none"
    gate = dict(audit.get("verdict_gate") or {})
    gate_retained_lines = "\n".join(
        f"  - [{entry.get('index')}] {entry.get('text') or '—'} — "
        f"{entry.get('reason') or '—'}"
        for entry in (gate.get("retained_findings") or [])
        if isinstance(entry, Mapping)
    ) or "- none"
    gate_rejected_lines = "\n".join(
        f"  - [{entry.get('index')}] {entry.get('text') or '—'} — "
        f"{entry.get('reason') or '—'}"
        for entry in (gate.get("rejected_findings") or [])
        if isinstance(entry, Mapping)
    ) or "- none"
    returns = [
        entry
        for entry in (audit.get("verdict_gate_history") or [])
        if isinstance(entry, Mapping)
        and str(entry.get("decision") or "") == "return"
    ]
    reask_lines: list[str] = []
    for index, entry in enumerate(returns, 1):
        returned = entry.get("verdict") or "unknown"
        reask_lines.append(
            f"- Return {index} (returned {returned}): "
            f"{entry.get('reason') or '—'}"
        )
        for entry_error in entry.get("errors") or []:
            text = str(entry_error).strip()
            if text:
                reask_lines.append("  - " + text)
    replacements = [
        item
        for item in (release.get("version_replacements") or [])
        if isinstance(item, Mapping)
    ]
    replacement_lines = "\n".join(
        f"- `{item.get('repo')}:{item.get('path')}`: "
        f"{item.get('from')} -> {item.get('to')}"
        for item in replacements
    ) or "- none"
    return f"""# Release {release.get('id')}

- Project: `{release.get('project')}`
- Request: {release.get('title')}
- Class: {release.get('release_class')}
- Status: {release.get('status')}
- Finalized: {release.get('finalized_at') or '—'}

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
{rows or '| — | — | — | — | — | — | — | — |'}

## Release audit

- Verdict: {audit.get('verdict') or '—'}
- Summary: {audit.get('summary') or '—'}
- Findings:
{finding_lines}
- Gate decision: {gate.get('decision') or '—'}
- Gate reason: {gate.get('reason') or '—'}
- Gate retained findings:
{gate_retained_lines}
- Gate rejected findings:
{gate_rejected_lines}
- Gate errors named on a re-ask:
{chr(10).join(reask_lines) or '- none'}

## Final versioning

- Versions finalized: {release.get('versions_finalized') or False}
- Internal alpha versions replaced by the final version:
{replacement_lines}
"""


def _retry_tagged_release(
    settings: Settings,
    layout: ProjectLayout,
    project: Mapping[str, Any],
    release: dict[str, Any],
    log: Callable[[str], None],
) -> bool:
    """Try the provider release again for repositories that are already tagged."""

    changed = False
    items = release_tasks(layout, str(release["id"]))
    entries = {str(entry["id"]): entry for entry in manifest_entries(layout)}
    grouped = _repo_tasks(release, items)
    for repo_id, data in (release.get("repos") or {}).items():
        if str(data.get("status") or "") != "tagged":
            continue
        if data.get("release"):
            continue
        entry = entries.get(repo_id)
        repo_items = grouped.get(repo_id) or []
        if entry is None or not repo_items:
            continue
        repo = layout.repo_path(repo_id)
        version = str(data.get("version") or "")
        tag = str(data.get("tag") or f"v{version}")
        sha = str(data.get("sha") or git_ops.head_sha(repo))
        body = _changelog_section(release, version, repo_items)
        url, detail = _provider_release(
            settings, release, project, entry, repo, tag, sha, body
        )
        if url:
            data["release"] = url
            data["status"] = "released"
            data["detail"] = ""
            try:
                write_text(
                    repo
                    / REPO_RELEASES_DIR
                    / version
                    / "release.md",
                    _repo_record(
                        release,
                        version,
                        repo_items,
                        url,
                        str(data.get("preset") or ""),
                        list(data.get("version_files") or []),
                    ),
                )
                git_ops.commit_all(
                    repo, f"Record release v{version}"
                )
                pushed = _push_repo(settings, repo)
                if pushed.get("status") != "pushed":
                    data["detail"] = (
                        "release record push failed: "
                        f"{pushed.get('detail')}"
                    )
            except git_ops.GitOperationError as exc:
                data["detail"] = f"release record failed: {exc}"
            changed = True
        elif detail:
            data["detail"] = detail
    if changed:
        statuses = {
            str(item.get("status") or "")
            for item in (release.get("repos") or {}).values()
        }
        if statuses and statuses <= {"released"}:
            release["status"] = "released"
            release["detail"] = ""
        elif statuses and statuses <= {"released", "tagged"}:
            release["status"] = "tagged"
        release["control_push"] = {}
        write_text(
            release_path(layout, str(release["id"]), "release.md"),
            _render_release_record(release),
        )
        save_release(layout, release)
        tasks.commit_control(
            layout,
            f"Record release {release['id']}",
            tasks.release_control_paths(layout, str(release["id"])),
        )
        control = layout.control
        control_push = _push_repo(settings, control)
        problem = ""
        if control_push.get("status") == "failed":
            problem = str(
                control_push.get("detail") or "control push failed"
            )
        if not problem:
            problem = _control_state_problem(settings, control)
        if problem:
            release["status"] = "failed"
            release["detail"] = problem
            release["next_at"] = _retry_at()
            release["control_push"] = {
                "status": "failed",
                "branch": str(control_push.get("branch") or ""),
                "detail": problem,
                "next_at": _retry_at(),
            }
            write_text(
                release_path(layout, str(release["id"]), "release.md"),
                _render_release_record(release),
            )
            save_release(layout, release)
            try:
                tasks.commit_control(
                    layout,
                    f"Release {release['id']}: control state incomplete",
                    tasks.release_control_paths(
                        layout, str(release["id"])
                    ),
                )
            except Exception:  # noqa: BLE001
                pass
        if str(release.get("status") or "") in {"released", "tagged"}:
            transcripts.discard(layout, items)
        log(f"[release] {release['id']}: provider release retried")
    return changed


def process_releases(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    layout: ProjectLayout,
    client: ModelClient | None,
    log: Callable[[str], None] = print,
) -> list[str]:
    """Advance release trains: audit ready ones and publish passing ones."""

    actions: list[str] = []
    client = client or build_model_client(settings.home, log=log)
    auditor = client
    waiting: list[set[str]] = []
    releases = list_releases(layout)
    if any(
        str(release.get("status") or "")
        not in {"released", "tagged", "cancelled", STOPPED_RELEASE_STATUS}
        for release in releases
    ):
        # Escalated files are routed before any controller decision:
        # ownership is evidence, not a question, and resolving it later
        # passes the same paths from task to task.
        from . import escalation_routing

        for action in escalation_routing.route_escalated_files(
            settings,
            ledger,
            project,
            layout,
            log,
        ):
            actions.append(f"escalation:{action}")
    for release in releases:
        release_id = str(release["id"])
        status = str(release.get("status") or "")
        if status not in {"released", "tagged"}:
            sync_release_tasks(layout, release)
        if status == "released":
            push = dict(release.get("control_push") or {})
            if push.get("status") == "failed" and _due(
                str(push.get("next_at") or "")
            ):
                _finish_control_push(settings, layout, release)
            continue
        if status == "tagged":
            push = dict(release.get("control_push") or {})
            if push.get("status") == "failed" and _due(
                str(push.get("next_at") or "")
            ):
                _finish_control_push(settings, layout, release)
            if _due(str(release.get("provider_retry_at") or "")):
                if _retry_tagged_release(
                    settings, layout, project, release, log
                ):
                    release["provider_retry_at"] = ""
                    _finish_control_push(settings, layout, release)
                else:
                    release["provider_retry_at"] = _retry_at()
                    save_release(layout, release)
            continue
        if (
            status == "blocked"
            and str(release.get("detail") or "")
            == UNRESOLVED_RELEASE_DETAIL
        ):
            log(
                f"[release] {release_id}: clearing an unresolved "
                "controller block; retrying"
            )
            release["status"] = "failed"
            release["detail"] = ""
            release["next_at"] = ""
            _clear_release_error(release)
            status = "failed"
            save_release(layout, release)
        if status in {"blocked", "cancelled", STOPPED_RELEASE_STATUS}:
            continue
        repos = release_repo_ids(layout, release)
        if any(repos & blocked for blocked in waiting):
            continue
        if status in {"partial", "failed"} and not _due(
            str(release.get("next_at") or "")
        ):
            current = release_tasks(layout, release_id)
            active_now = [
                task
                for task in current
                if str(task.get("status") or "") != "cancelled"
            ]
            # Finished tasks need nothing more: they wait for the release.
            # If every task is done, do not wait out a controller backoff;
            # proceed to the audit and finalization.
            all_finished = bool(active_now) and all(
                _finished(task) for task in active_now
            )
            if not all_finished:
                # A failed task is unfinished work of an unreleased release,
                # not a terminal outcome. Once every ordinary task has
                # finished, take it again; waiting out a controller backoff
                # leaves the release stopped on a failed call. Do not make
                # failed tasks terminal or remove this pickup. This is the
                # rule that an unreleased release is always driven to
                # completion.
                failed_now = [
                    task
                    for task in active_now
                    if str(task.get("status") or "") == "failed"
                ]
                blockers = [
                    task
                    for task in active_now
                    if str(task.get("status") or "")
                    in {"pending", "running", "review"}
                ]
                if failed_now and not blockers:
                    # All the ordinary work is finished; a failed task is
                    # recoverable work and must be taken again now, not left
                    # to a controller backoff.
                    task = failed_now[0]
                    tasks.retry_task(layout, str(task["id"]))
                    release["status"] = "running"
                    release["detail"] = ""
                    release["next_at"] = ""
                    _clear_release_error(release)
                    save_release(layout, release)
                    actions.append(f"retry:{task['id']}")
                    log(
                        f"[release] {release_id}: picked up failed task "
                        f"{task['id']}"
                    )
                    continue
                waiting.append(repos)
                continue
        items = release_tasks(layout, release_id)
        if not items:
            waiting.append(repos)
            continue
        # A cancelled task leaves the release train but keeps its commits:
        # the audit still sees them in the change set and decides.
        active = [
            task
            for task in items
            if str(task.get("status") or "") != "cancelled"
        ]
        if not active:
            # The user cancelled the work; the release is empty bookkeeping.
            # The cancel operation reports it, so the train stays quiet.
            release["status"] = "cancelled"
            release["detail"] = "every task in the release was cancelled"
            save_release(layout, release)
            actions.append(f"blocked:{release_id}")
            continue
        review_errors = [
            task for task in active if _review_error(task)
        ]
        escalated_holds = [
            task for task in active if _escalated_hold(layout, task)
        ]
        live = [
            task
            for task in active
            if str(task.get("status") or "") in {"pending", "running"}
            or (
                str(task.get("status") or "") == "review"
                and not _review_error(task)
                and not _escalated_hold(layout, task)
            )
        ]
        if escalated_holds or (
            not live
            and not all(_finished(task) for task in active)
        ):
            stopped = [
                task
                for task in active
                if str(task.get("status") or "")
                in {"failed", "blocked", "paused"}
            ] + review_errors + [
                task
                for task in escalated_holds
                if task not in review_errors
            ]
            inactive = [
                task
                for task in items
                if str(task.get("status") or "")
                not in {"pending", "running", "review"}
                or _review_error(task)
                or _escalated_hold(layout, task)
            ]
            stopped_ids = {
                str(task.get("id") or "") for task in stopped
            }
            decision = None
            controller_error = ""
            refused = False
            if ledger is not None and client is not None and stopped:
                from . import controller

                log(
                    f"[controller] release {release_id}: deciding for "
                    f"{len(stopped)} stopped task(s)"
                )
                try:
                    decision = controller.decide(
                        settings,
                        ledger,
                        project,
                        layout,
                        "release_failed_task",
                        {
                            "release": {
                                "id": release.get("id"),
                                "title": release.get("title"),
                                "status": release.get("status"),
                                "detail": release.get("detail"),
                                "next_at": release.get("next_at"),
                                "retry_at": release.get("next_at"),
                                "error_retries": release.get(
                                    "error_retries", 0
                                ),
                                "last_error": (
                                    release.get("last_error") or {}
                                ),
                            },
                            "last_error": release.get("last_error") or {},
                            "stopped": [
                                str(task.get("id") or "")
                                for task in stopped
                            ],
                            "tasks": [
                                {
                                    "id": task.get("id"),
                                    "title": task.get("title"),
                                    "status": task.get("status"),
                                    "summary": (
                                        (task.get("result") or {}).get(
                                            "summary"
                                        )
                                        or ""
                                    ),
                                    # A finished task keeps a historical
                                    # failure; only a stopped task carries
                                    # the failure the release acts on.
                                    **(
                                        {
                                            "failure": (
                                                (task.get("result") or {}).get(
                                                    "failure"
                                                )
                                                or (task.get("result") or {}).get(
                                                    "last_failure"
                                                )
                                                or {}
                                            )
                                        }
                                        if str(task.get("id") or "")
                                        in stopped_ids
                                        else {}
                                    ),
                                }
                                for task in inactive
                            ],
                        },
                        client,
                        log,
                    )
                except controller.ControllerOperationRefused as exc:
                    refused = True
                    log(
                        f"[controller] release {release_id}: {exc}"
                    )
                    decision = None
                except Exception as exc:  # noqa: BLE001 - keep the train
                    controller_error = str(exc)
                    log(
                        f"[controller] release failed-task decision "
                        f"failed: {exc}"
                    )
                    decision = None
                else:
                    log(
                        f"[controller] release {release_id}: "
                        f"{decision.operation}: "
                        f"{str(decision.reason or decision.summary)[:300]}"
                    )
            elif stopped:
                controller_error = (
                    "no ledger is available"
                    if ledger is None
                    else "no model is configured"
                )
            if refused:
                actions.append(f"refused:{release_id}")
                continue
            if decision is not None:
                from . import controller

                if decision.operation not in controller.decision_operations(
                    "release_failed_task"
                ):
                    log(
                        f"[controller] release {release_id}: operation "
                        f"{decision.operation!r} is not offered at "
                        "release_failed_task; refused"
                    )
                    actions.append(f"refused:{release_id}")
                    continue
                action = controller.release_action(decision.operation)
                if action == "block":
                    release["status"] = "blocked"
                    release["detail"] = (
                        decision.reason
                        or decision.summary
                        or "the release stopped on a task"
                    )
                    _clear_release_error(release)
                    save_release(layout, release)
                    actions.append(f"blocked:{release_id}")
                    continue
                if action == "ask_user":
                    release["status"] = "blocked"
                    release["detail"] = (
                        decision.question
                        or decision.reason
                        or "the release stopped on a task"
                    )
                    _clear_release_error(release)
                    save_release(layout, release)
                    log(
                        f"[release] {release_id}: needs the owner: "
                        f"{release['detail']}"
                    )
                    actions.append(f"blocked:{release_id}")
                    continue
                if action == "respec":
                    from . import runtime_ops

                    task = stopped[0]
                    task_id = str(task.get("id") or "")
                    result = dict(task.get("result") or {})
                    failure = result.get("failure") or result.get(
                        "last_failure"
                    ) or {}
                    if not isinstance(failure, Mapping):
                        failure = {}
                    changes = str(
                        decision.issue
                        or decision.reason
                        or decision.summary
                        or failure.get("message")
                        or ""
                    ).strip()
                    try:
                        text = runtime_ops.run_operation(
                            settings,
                            ledger,
                            project,
                            "task_respec",
                            {
                                "task_id": task_id,
                                "changes": changes,
                                "replace": False,
                            },
                            client,
                            log,
                        )
                        tasks.retry_task(layout, task_id)
                    except Exception as exc:  # noqa: BLE001
                        _record_release_error(
                            release, "respec", exc, task_id
                        )
                        _hand_back_release(
                            release, layout, actions, release_id, log
                        )
                        continue
                    release["status"] = "running"
                    release["detail"] = ""
                    release["next_at"] = ""
                    _clear_release_error(release)
                    save_release(layout, release)
                    actions.append(f"respec:{task_id}")
                    log(f"[release] {release_id}: {text}; task queued")
                    continue
                if action == "review":
                    from . import runtime_ops

                    task = stopped[0]
                    task_id = str(task.get("id") or "")
                    result = dict(task.get("result") or {})
                    review = dict(result.get("review") or {})
                    before = (
                        str(task.get("status") or ""),
                        str(review.get("status") or ""),
                    )
                    try:
                        if str(review.get("status") or "") == "fail":
                            # A review verdict is a defect in the change:
                            # return it to implementation with the reviewer's
                            # findings instead of asking the same review again.
                            feedback = [
                                str(item).strip()
                                for item in (review.get("blocking") or [])
                                if str(item).strip()
                            ] or [
                                str(review.get("summary") or "task review failed")
                            ]
                            text = runtime_ops.run_operation(
                                settings,
                                ledger,
                                project,
                                "task_rework",
                                {
                                    "task_id": task_id,
                                    "feedback": feedback,
                                },
                                client,
                                log,
                            )
                        else:
                            text = runtime_ops.run_operation(
                                settings,
                                ledger,
                                project,
                                "task_review",
                                {"task_id": task_id},
                                client,
                                log,
                            )
                        current = tasks.get_task(layout, task_id) or task
                        current_result = dict(current.get("result") or {})
                        after = (
                            str(current.get("status") or ""),
                            str(
                                (dict(current_result.get("review") or {}))
                                .get("status")
                                or ""
                            ),
                        )
                        if after == before:
                            raise ValueError(
                                "task_review produced no new task state"
                            )
                    except Exception as exc:  # noqa: BLE001
                        _record_release_error(
                            release, "task_review", exc, task_id
                        )
                        _hand_back_release(
                            release, layout, actions, release_id, log
                        )
                        continue
                    release["status"] = "running"
                    release["detail"] = ""
                    release["next_at"] = ""
                    _clear_release_error(release)
                    save_release(layout, release)
                    actions.append(f"review:{task_id}")
                    log(f"[release] {release_id}: {text}")
                    continue
                if action in {"handover", "finalize"}:
                    from . import runtime_ops

                    task = stopped[0]
                    task_id = str(task.get("id") or "")
                    result = dict(task.get("result") or {})
                    escalated = [
                        str(item.get("path"))
                        for item in (result.get("escalated") or [])
                        if isinstance(item, dict)
                        and str(item.get("path") or "").strip()
                    ]
                    before = (
                        str(task.get("status") or ""),
                        tuple(sorted(escalated)),
                    )
                    args = dict(
                        getattr(decision, "args", None) or {}
                    )
                    try:
                        if action == "handover":
                            title = str(
                                args.get("title")
                                or decision.reason
                                or ""
                            ).strip()
                            request = str(
                                args.get("request")
                                or decision.summary
                                or decision.reason
                                or ""
                            ).strip()
                            paths = args.get("paths") or escalated
                            if isinstance(paths, str):
                                paths = [paths]
                            paths = [
                                str(item).strip()
                                for item in paths
                                if str(item).strip()
                            ]
                            if not title or not request or not paths:
                                raise ValueError(
                                    "task_handover needs a title, a "
                                    "request and the escalated paths"
                                )
                            text = runtime_ops.run_operation(
                                settings,
                                ledger,
                                project,
                                "task_handover",
                                {
                                    "task_id": task_id,
                                    "title": title,
                                    "request": request,
                                    "paths": paths,
                                    "pause": False,
                                },
                                client,
                                log,
                            )
                        else:
                            note = str(
                                decision.reason
                                or decision.summary
                                or ""
                            ).strip()
                            text = runtime_ops.run_operation(
                                settings,
                                ledger,
                                project,
                                "task_finalize",
                                {
                                    "task_id": task_id,
                                    "note": note,
                                },
                                client,
                                log,
                            )
                        current = (
                            tasks.get_task(layout, task_id) or task
                        )
                        current_result = dict(
                            current.get("result") or {}
                        )
                        after = (
                            str(current.get("status") or ""),
                            tuple(
                                sorted(
                                    str(item.get("path"))
                                    for item in (
                                        current_result.get(
                                            "escalated"
                                        )
                                        or []
                                    )
                                    if isinstance(item, dict)
                                    and str(
                                        item.get("path") or ""
                                    ).strip()
                                )
                            ),
                        )
                        if after == before:
                            raise ValueError(
                                f"{action} produced no new task state"
                            )
                    except Exception as exc:  # noqa: BLE001
                        _record_release_error(
                            release, action, exc, task_id
                        )
                        _hand_back_release(
                            release, layout, actions, release_id, log
                        )
                        continue
                    release["status"] = "running"
                    release["detail"] = ""
                    release["next_at"] = ""
                    _clear_release_error(release)
                    save_release(layout, release)
                    actions.append(f"{action}:{task_id}")
                    log(f"[release] {release_id}: {text}")
                    continue
                if decision.operation in {"task_retry", "task_restart"}:
                    from . import runtime_ops

                    try:
                        text = runtime_ops.run_operation(
                            settings,
                            ledger,
                            project,
                            decision.operation,
                            {"task_id": str(stopped[0]["id"])},
                            client,
                            log,
                        )
                    except Exception as exc:  # noqa: BLE001
                        _record_release_error(
                            release,
                            decision.operation,
                            exc,
                            str(stopped[0]["id"]),
                        )
                        _hand_back_release(
                            release, layout, actions, release_id, log
                        )
                        continue
                    release["status"] = "running"
                    release["detail"] = ""
                    release["next_at"] = ""
                    _clear_release_error(release)
                    save_release(layout, release)
                    actions.append(
                        f"{decision.operation}:{stopped[0]['id']}"
                    )
                    log(f"[release] {release_id}: {text}")
                    continue
                if decision.operation not in {
                    "rework",
                    "reject",
                    "task_rework",
                }:
                    log(
                        f"[controller] release {release_id}: operation "
                        f"{decision.operation!r} cannot be applied at "
                        "release_failed_task; refused"
                    )
                    actions.append(f"refused:{release_id}")
                    continue
                task = stopped[0]
                data = dict(task.get("result") or {})
                data["last_failure"] = (
                    data.get("failure")
                    or {"kind": "external", "message": "the release stopped"}
                )
                data.pop("failure", None)
                data["feedback"] = decision.feedback or (
                    [decision.reason] if decision.reason else []
                )
                try:
                    tasks.update_task(
                        layout,
                        str(task["id"]),
                        status="pending",
                        started_at="",
                        finished_at="",
                        result=data,
                    )
                except Exception as exc:  # noqa: BLE001
                    _record_release_error(
                        release, "rework", exc, str(task["id"])
                    )
                    _hand_back_release(
                        release, layout, actions, release_id, log
                    )
                    continue
                release["status"] = "running"
                release["detail"] = ""
                release["next_at"] = ""
                _clear_release_error(release)
                save_release(layout, release)
                actions.append(f"retry:{task['id']}")
                log(
                    f"[release] {release_id}: sent task "
                    f"{task['id']} back to work"
                )
                continue
            if stopped:
                if client is None:
                    release["status"] = "blocked"
                    release["detail"] = (
                        "no model is configured for the controlling "
                        "agent; configure it and resume the release"
                    )
                    save_release(layout, release)
                    actions.append(f"blocked:{release_id}")
                    continue
                if ledger is None:
                    release["status"] = "blocked"
                    release["detail"] = (
                        "no ledger is available for the controlling agent"
                    )
                    save_release(layout, release)
                    actions.append(f"blocked:{release_id}")
                    continue
                _record_release_error(
                    release,
                    "controller",
                    controller_error or "no decision",
                    str(stopped[0]["id"]),
                )
                release["status"] = "failed"
                release["detail"] = (
                    "the controlling agent was unavailable: "
                    + (controller_error or "no decision")
                )
                # The controller being unavailable is a model or network
                # failure, not a product decision: retry it with backoff
                # instead of stopping the release for good.
                retries = int(release.get("error_retries") or 1)
                delay = min(
                    3_600.0,
                    RELEASE_RETRY_SECONDS
                    * (2 ** min(max(retries - 1, 0), 6)),
                )
                release["next_at"] = _retry_at(delay)
                save_release(layout, release)
                actions.append(f"failed:{release_id}")
                log(
                    f"[release] {release_id}: "
                    f"{release['detail']}; retrying at "
                    f"{release['next_at']}"
                )
                continue
            release["status"] = "blocked"
            release["detail"] = (
                "the release has no runnable or stopped task"
            )
            save_release(layout, release)
            actions.append(f"blocked:{release_id}")
            continue
        if not all(_finished(task) for task in active):
            waiting.append(repos)
            continue
        audit = dict(release.get("audit") or {})
        audited = list(audit.get("task_ids") or [])
        current = [str(task["id"]) for task in items]
        revisions = {
            str(task["id"]): _task_revision(task) for task in items
        }
        passed = (
            audit.get("verdict") == "pass"
            and audited == current
            and dict(audit.get("revisions") or {}) == revisions
        )
        if status != "finalizing" and not passed:
            if release.get("controller_retry"):
                outcome = _hand_audit_failure_to_controller(
                    settings,
                    ledger,
                    project,
                    layout,
                    release,
                    items,
                    client,
                    log,
                )
                actions.append(f"{outcome}:{release_id}")
                waiting.append(repos)
                continue
            auditor = auditor or build_model_client(
                settings.home, log=log
            )
            audit_step = activity.begin(
                layout,
                actor=activity.ACTOR_RUNTIME,
                stage="release",
                action="audit the release",
                target=str(release.get("title") or release_id),
                work="release",
                work_id=release_id,
                title=str(release.get("title") or ""),
            )
            try:
                audited_ok = audit_release(
                    settings,
                    layout,
                    project,
                    release,
                    items,
                    auditor,
                    log,
                    ledger=ledger,
                )
            except ReleaseConflict as exc:
                # The release was changed while the audit ran (for example
                # replanned from an owner message taken up at a step
                # boundary). The newer state on disk stands; the next cycle
                # loads it instead of this stale copy.
                audit_step.finish(
                    activity.STATE_COMPLETED,
                    "the release changed while the audit ran",
                )
                log(f"[release] {release_id}: {exc}")
                actions.append(f"changed:{release_id}")
                continue
            except BaseException as exc:  # noqa: BLE001 - the report is the cause
                audit_step.finish(activity.STATE_FAILED, str(exc))
                raise
            audit_step.finish(
                activity.STATE_COMPLETED
                if audited_ok
                else activity.STATE_FAILED,
                "" if audited_ok else "the audit did not pass",
            )
            if audited_ok:
                release["status"] = "ready"
                save_release(layout, release)
            else:
                if release.get("controller_retry"):
                    outcome = _hand_audit_failure_to_controller(
                        settings,
                        ledger,
                        project,
                        layout,
                        release,
                        items,
                        client,
                        log,
                    )
                    actions.append(f"{outcome}:{release_id}")
                    if outcome == "controller":
                        waiting.append(repos)
                    continue
                if str(release.get("status")) == "blocked":
                    actions.append(f"blocked:{release_id}")
                    continue
                actions.append(f"audit:{release_id}")
                waiting.append(repos)
                continue
        if (
            status != "finalizing"
            and not release.get("versions_finalized")
        ):
            versions_step = activity.begin(
                layout,
                actor=activity.ACTOR_RUNTIME,
                stage="release",
                action="finalize the release versions",
                target=str(release.get("title") or release_id),
                work="release",
                work_id=release_id,
                title=str(release.get("title") or ""),
            )
            try:
                prerelease.finalize_versions(
                    settings,
                    layout,
                    project,
                    release,
                    auditor,
                    log,
                )
            except Exception as exc:  # noqa: BLE001
                versions_step.finish(activity.STATE_FAILED, str(exc))
                release["status"] = "failed"
                release["detail"] = (
                    f"version finalization failed: {exc}"
                )
                release["next_at"] = _retry_at()
                save_release(layout, release)
                log(
                    f"[release] {release_id}: {release['detail']}"
                )
                actions.append(f"failed:{release_id}")
                waiting.append(repos)
                continue
            versions_step.finish(activity.STATE_COMPLETED)
            release["versions_finalized"] = True
            release["status"] = "ready"
            save_release(layout, release)
        publish_step = activity.begin(
            layout,
            actor=activity.ACTOR_RUNTIME,
            stage="release",
            action="publish the release",
            target=str(release.get("title") or release_id),
            work="release",
            work_id=release_id,
            title=str(release.get("title") or ""),
        )
        try:
            finalize_release(
                settings,
                layout,
                project,
                release,
                log,
                client=client,
                ledger=ledger,
            )
        except Exception as exc:  # noqa: BLE001 - one release must not stop the daemon
            publish_step.finish(activity.STATE_FAILED, str(exc))
            release["status"] = "failed"
            release["detail"] = f"release failed: {exc}"
            release["next_at"] = _retry_at()
            save_release(layout, release)
            log(f"[release] {release_id}: failed: {exc}")
            actions.append(f"failed:{release_id}")
            waiting.append(repos)
            continue
        final = str(release.get("status") or "failed")
        publish_step.finish(
            activity.STATE_COMPLETED
            if final in {"released", "tagged"}
            else activity.STATE_FAILED,
            "" if final in {"released", "tagged"} else str(release.get("detail") or final),
        )
        final = str(release.get("status") or "failed")
        actions.append(
            f"released:{release_id}"
            if final in {"released", "tagged"}
            else f"failed:{release_id}"
        )
        ledger.append_event(
            str(project["id"]),
            "release",
            status=str(release.get("status") or "failed"),
            idempotency_key=(
                f"{project['id']}:release:{release_id}:final"
            ),
            artifact_refs=[
                f"{RELEASES_DIR}/{release_id}/release.md"
            ],
            payload={
                "release": release_id,
                "class": release.get("release_class"),
                "repos": {
                    repo_id: {
                        "version": data.get("version"),
                        "tag": data.get("tag"),
                        "status": data.get("status"),
                        "release": data.get("release"),
                    }
                    for repo_id, data in (release.get("repos") or {}).items()
                },
            },
            generation=ledger.current_generation(str(project["id"])),
        )
        break
    return actions
