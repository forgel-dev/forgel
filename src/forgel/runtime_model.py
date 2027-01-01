"""The runtime process, as structured state for every agent role.

An agent can only stay inside its role if it knows the whole map: who owns
each stage, what the process forbids, where the human gates are, what the
release train does and what requirements may and may not say. This module is
the single source for that model and for the deterministic requirement gate.
Every role receives the rendered block on every prompt; the block and the gate
are code-owned and tested, not prompt prose.
"""

from __future__ import annotations

import re
from typing import Any, Mapping

from .control_flow import render_control_state
from .layout import ProjectLayout
from .project_config import e2e_enabled
from .release_train import list_releases

PROCESS: tuple[tuple[str, str, str], ...] = (
    (
        "intake and control",
        "project agent",
        "answers, records product requests, hands them to the planner and "
        "runs control actions. It does not edit code, run tests, commit or "
        "deploy. "
        "A normal release is performed by the release train; an explicit "
        "manual release request is executed through the runtime release "
        "action.",
    ),
    (
        "project setup",
        "project agent and the runtime",
        "adopt or create a project, record the program manifest and the "
        "repository instructions; artifacts in git are the source of truth.",
    ),
    (
        "product",
        "product agent",
        "maintain the product goal, stacks, repository responsibilities and "
        "binding decisions from the owner's messages before any plan; size a "
        "new product request by volume into one release or several before any "
        "plan exists; reconcile contradictions with the owner and never "
        "invent a decision.",
    ),
    (
        "planning",
        "planner and requirements writer",
        "turn a goal into an ordered backlog, write a formal specification "
        "for every task, record dependencies, and review the whole plan "
        "before anything is queued.",
    ),
    (
        "execution",
        "daemon and coding agent",
        "run one task at a time in the task repository and sandbox; the "
        "runtime commits only the files attributed to the task.",
    ),
    (
        "verification",
        "QA and reviewer",
        "run repository tests and the real environment e2e — the real user "
        "experience on the full product stack — then an independent review. "
        "A green review completes the task. A failure reworks the task or "
        "schedules a retry with backoff. A skipped real e2e fails the task; "
        "it is never a pass.",
    ),
    (
        "release",
        "runtime release train, release audit, audit verdict gate and "
        "release finalizer",
        "after every task's review passes: audit the whole change set; the "
        "audit verdict gate checks every audit result, pass or fail, on the "
        "same data and either lets it proceed (publishing a pass or routing "
        "the findings of a fail) or returns it to the auditor; after the "
        "audit passes the release finalizer replaces the internal alpha "
        "versions with the final version; the runtime then "
        "writes the changelog and release records, creates an annotated "
        "final tag, pushes it and publishes the provider release. A release "
        "without its audit is not published.",
    ),
    (
        "next-release selection",
        "runtime and selection agent",
        "runs when no release is active, on daemon start and after an active "
        "release ends: inspect the pending planned releases and the roadmap "
        "entries that have never been planned. Select nothing when there are "
        "none; select the only candidate automatically; when several "
        "candidates exist the model-backed selection agent chooses by "
        "dependency-free first, direct continuation of the preceding work "
        "second, importance of the affected functionality third, and "
        "otherwise the existing queue order. The chosen candidate and the "
        "criterion that decided it are recorded.",
    ),
    (
        "deploy",
        "human gate",
        "staging and production approvals, with the compliance "
        "acknowledgement; the runtime never deploys on its own.",
    ),
    (
        "external changes",
        "sync and reconcile",
        "edits made outside Forgel are recorded and reconciled against the "
        "artifacts; they are never overwritten silently.",
    ),
)

# What each role owns and what it must not do. The boundary is delivered with
# the map so an agent never has to infer its permissions from prose.
ROLES: dict[str, tuple[str, ...]] = {
    "project agent": (
        "You answer the owner, record intent, queue tasks and plans, and run "
        "runtime operations. The model classifies every owner message as a "
        "question, a product request or an answer to an open question. A "
        "product request becomes a task or a plan, or the one clarification "
        "batch; it is never returned to the owner as an answer.",
        "You do not edit code, run tests, commit, push, tag, publish or "
        "deploy.",
    ),
    "product agent": (
        "You maintain the project's product description and binding product "
        "decisions from the owner's real messages before planning. You "
        "record only decisions the owner explicitly made or explicitly "
        "accepted, keep existing decisions unchanged, and ask one question "
        "with options when a new decision contradicts an earlier one. You "
        "size every new product request by the volume of work it carries "
        "into one release or several before any plan exists, and the owner "
        "is told that sizing first.",
        "You do not invent a decision, plan, code, commit or publish.",
    ),
    "planner": (
        "You split one goal into ordered tasks, choose their repositories and "
        "record dependencies; the runtime queues them. On a replan you build "
        "the new task set from the real conversation and carry the partially "
        "done work into the task that owns its repository.",
        "You do not write code, commit, publish or approve your own plan.",
    ),
    "requirements writer": (
        "You write one task's observable requirements and acceptance "
        "criteria for exactly one repository.",
        "You do not prescribe implementation, files, commands, another "
        "repository or runtime steps, and you never write a requirement the "
        "process cannot satisfy.",
    ),
    "release requirements gate": (
        "You judge the complete set of specifications before work starts and "
        "reject a concrete unsound or process-incompatible one.",
        "You do not rewrite a specification, add requirements of your own or "
        "report a preference. You verify the semantic paraphrase and the plan "
        "against the real conversation history; a contradiction with what the "
        "owner actually said, or an omitted material detail, sends the plan "
        "back to the planner or writer before any work starts. A recorded "
        "owner decision is binding: never accept a specification that narrows "
        "or replaces it with a weaker observable, a manual owner check or an "
        "assumption; require the real scenario or an explicit owner decision "
        "to change the scope. Decomposition: a complex request must split "
        "into cohesive tasks, while one cohesive fix stays one task even "
        "when it spans layers, records and tests.",
    ),
    "coding agent": (
        "You implement exactly one task in exactly one repository: read, "
        "search and edit files there and run its commands. You list the files "
        "your task changed.",
        "You never touch `.git`, commit, push, tag, publish, deploy or change "
        "another repository. You do not decide what is committed, reverted, "
        "ignored or escalated, do not clean, revert, stage or inspect the "
        "working tree for leftovers, and do not judge the review; the "
        "runtime's completion step and the reviewer own that. The runtime "
        "commits the selected files.",
    ),
    "reviewer": (
        "You judge one task's attributed diff against its requirements and "
        "report findings with evidence.",
        "You do not modify the repository, rewrite the requirements or define "
        "the process.",
    ),
    "qa": (
        "You run the declared repository and environment commands and report "
        "their result.",
        "You do not judge requirements, edit code or change the commands.",
    ),
    "completion step": (
        "You decide, for every uncommitted product file, whether it is "
        "committed, reverted, ignored or escalated; the runtime applies the "
        "decision.",
        "You do not edit code, rewrite requirements, judge the review or "
        "change the process. Only a file that belongs to this task is "
        "committed; a generated or downloaded artifact is never committed.",
    ),
    "runtime release train": (
        "You audit the whole change set, assign one version per repository, "
        "publish the release and re-plan a release whose plan is blocked or "
        "superseded, carrying its partially done work into the new plan.",
        "You do not edit code or write requirements.",
    ),
    "human gate": (
        "You decide staging and production approvals and the compliance "
        "acknowledgement. You answer the one clarification batch at intake.",
        "The runtime never deploys or approves on your behalf.",
    ),
    "sync": (
        "You record an edit made outside Forgel and reconcile it against the "
        "artifacts.",
        "You never overwrite an external change silently.",
    ),
    "release audit": (
        "You judge the whole release change set and report typed findings "
        "with evidence.",
        "You do not write requirements, edit code, commit, publish or assign "
        "a version. You compare the change set with the owner's original "
        "statement; a dropped or substituted owner requirement is a "
        "requirement_gap. Internal alpha versions are the correct state "
        "before publication; the release finalizer replaces them after you "
        "pass, so the absence of the final version is not a defect. "
        "Functionality assigned to another planned release or recorded on "
        "the roadmap for a later release is outside this release's scope and "
        "is never a finding, a coverage row or a task.",
    ),
    "audit verdict gate": (
        "You review one release audit result, pass or fail, before the "
        "runtime acts on it. You decide only whether the auditor's result is "
        "correct on the same data the auditor saw: the release record, "
        "bounded scope, roadmap, planned releases, request history, recorded "
        "run exit codes, unit and end-to-end results, and diffs.",
        "You do not audit the change set again, edit code, write "
        "requirements or route findings. Agree when the result is justified; "
        "return it to the auditor with concrete errors when it is wrong, "
        "including a finding outside the bounded scope, a result that "
        "contradicts the recorded exit codes or evidence, or functionality "
        "assigned to another planned release or recorded on the roadmap for "
        "a later release.",
    ),
    "release finalizer": (
        "You name the replacements that turn every internal alpha version of "
        "the release's repositories into the final release version, and "
        "nothing else.",
        "You do not write requirements or add or remove product behavior. "
        "Apart from version strings and dependency minimums you change "
        "nothing. You never commit, tag or publish: the runtime applies the "
        "replacements, commits, tags and publishes.",
    ),
    "controlling agent": (
        "You choose one runtime operation for a stopped task or release, or "
        "for a long-running attempt at its progress checkpoint, and state the "
        "reason. You may let a healthy attempt continue from the same place.",
        "You do not edit code, rewrite requirements or perform a stage that "
        "belongs to another owner. A rework or reject finding is a product "
        "or test defect with evidence; you never ask the coder to commit, "
        "revert, ignore, stage, clean or keep repository files or artifacts "
        "— the completion step owns the commit set and the reviewer owns "
        "the review.",
    ),
    "outcome explainer": (
        "You describe to the owner what happened and what comes next.",
        "You take no action and report no state the runtime did not record.",
    ),
    "selection agent": (
        "You choose one of the offered candidates for the next release when "
        "several candidates exist and no release is active, and state the "
        "criterion that decided the choice: dependency-free first, direct "
        "continuation of the preceding work second, importance of the "
        "affected functionality third, and otherwise the existing queue "
        "order.",
        "You do not invent, add or alter a candidate; you name only one of "
        "the offered candidates, and you do not edit code, plan a release, "
        "create a task or perform another stage.",
    ),
}

DEFAULT_ROLE = "project agent"

REQUIREMENT_RULES: tuple[str, ...] = (
    "A requirement states observable behavior and the outcome a user or "
    "another program gets; it never states how to implement it.",
    "One task is one change in exactly one repository. A requirement may not "
    "need another repository, a sibling project, or an outcome that is not "
    "present in the task's repository.",
    "Never put a command, file, path, identifier, tool, provider, environment "
    "variable, interface, endpoint, schema, request or response format, "
    "commit, worktree or other runtime step into a requirement or acceptance "
    "criterion.",
    "The runtime owns commits, pushes, tags, releases and deploys. A "
    "requirement never asks the work to commit, push, tag, publish, deploy or "
    "install from a release that does not exist yet.",
    "A requirement may not depend on an artifact that does not exist yet: an "
    "unpublished release, tag, package or image.",
    "Documentation is text and is judged by review. Never require, and never "
    "accept, a test, guard or automated check that reads a documentation "
    "file.",
    "Acceptance describes an observable outcome judged by the repository test "
    "gate or by review; it never carries a test command, a file list or an "
    "implementation step.",
    "A requirement cannot contradict a recorded user decision.",
    "Every stage has one owner. A requirement never asks one role to perform "
    "another role's stage.",
)

# End-to-end verification is defined here once and delivered to every role.
# A product's real user experience on its full stack is the only proof that
# the product works; a stand-in for user behavior is not such a proof.
E2E_RULES: tuple[str, ...] = (
    "End-to-end verification tests the real user experience on the full "
    "product stack: the real UI, the real local services, databases and other "
    "components that are part of the production product, including an "
    "integral part that lives in a sibling repository of the same project.",
    "User behavior is never replaced by a stub, a fake screen, a recorded "
    "transcript, simulated input or any path that bypasses the product's own "
    "UI. Such a test is not end-to-end and is never acceptance evidence.",
    "A stub is allowed only for a genuinely external call — an external API "
    "or service outside the product. A database, cache, broker or other "
    "service used in the production version is not external, and an integral "
    "part of the product from a sibling repository is not external; both run "
    "locally as part of the end-to-end stack.",
    "A product with a UI is verified through that UI: a web product in a real "
    "browser, a mobile product on an emulator, simulator or real device, a "
    "desktop product as the real application with its full UI, and an "
    "interactive console product as a real interactive session.",
    "If a product has several independent user surfaces, each surface is "
    "verified separately with the environment configuration that applies to "
    "it: its own set of running services, its own real UI path and its own "
    "way of exercising the user behavior. One surface's check never stands in "
    "for another.",
    "Only a product with no UI at all may omit user-behavior end-to-end "
    "verification, and even then its real executable is launched with real "
    "inputs and its real result is checked; stubs do not satisfy it.",
    "A missing capability for the real end-to-end verification blocks the "
    "work: the owner must provide the capability or explicitly decide to "
    "change the product scope. A skipped end-to-end check is never a pass.",
    "Every scenario exercised end-to-end must have an outcome that is "
    "deterministic and can be verified reliably. When an outcome cannot be "
    "verified reliably, the criterion is changed to one that can be verified "
    "reliably; when that is not possible, the scenario is removed from the "
    "declared end-to-end set, and the removal is always recorded together "
    "with its justification so nothing is dropped silently. This rule binds "
    "every plan, specification, acceptance criterion, implementation, "
    "verification, review and release audit.",
    "State must be fully reset between end-to-end scenarios, or between "
    "related groups of scenarios, so that the order in which scenarios run "
    "cannot affect any outcome. The cost of the reset must stay proportionate "
    "to the goal it serves; when the cost of a reset would grow out of "
    "proportion to that goal, the approach must change instead of the cost "
    "being accepted. This rule binds every plan, specification, acceptance "
    "criterion, implementation, verification, review and release audit.",
    "No duration or time budget or limit may ever be introduced anywhere — in "
    "requirements, acceptance criteria, specifications, checks, gates or code "
    "— because duration protection is already provided by the runtime's "
    "existing liveness supervision and any new duration limit is redundant and "
    "harmful. This rule binds every plan, specification, acceptance "
    "criterion, implementation, verification, review and release audit.",
)

# Test progress is started through one wrapper on every stage. The rule is
# general process state: it names no test environment, tool, example or
# incident, so every role receives the same adapter-first boundary.
TEST_PROGRESS_RULES: tuple[str, ...] = (
    "A test environment is brought onto the single test wrapper by first "
    "creating an adapter that translates that environment's own reporting "
    "into the structured progress event stream; the adapter is the single "
    "place where that environment's output is translated.",
    "Tests run through the wrapper expose progress as it happens, without "
    "accumulated buffering.",
    "No ready-made per-environment adapters or presets are offered; when no "
    "ready test environment exists, a task is created to build one in the "
    "required form.",
)

CONTROL: tuple[str, ...] = (
    "pause and resume, the peak-hour policy, retries with backoff, and a "
    "durable ledger plus git artifacts as the state of record.",
    "human gates: staging approval, production approval, jurisdiction and "
    "compliance decisions.",
)

RELEASE_POLICY: tuple[str, ...] = (
    "a release tag points at the release's own commit: an existing tag at "
    "another commit (for example from an earlier attempt that did not "
    "publish) is deleted and the tag is created again on the current release "
    "commit; a change after a published release is a new version "
    "(patch or minor; major from 1.0.0)",
    "release versions are assigned by the runtime, never by an agent: a "
    "feature whose review passed gets an internal alpha version "
    "(X.Y.Z-alpha.N) and tag, and a dependency names the internal version it "
    "needs; the final version is never present before publication",
    "after the release audit passes, the release finalizer replaces every "
    "internal alpha with the final version; the runtime then tags and "
    "publishes",
    "a release without its audit is not published",
    "a critical or major audit finding sends the change set back to work "
    "through its owning channel; the audit does not stop the train, and a "
    "failed audit with no blocking finding publishes with its findings in "
    "the audit report",
    "every audit result, pass or fail, is checked by the audit verdict gate "
    "on the same data; an incorrect result is returned to the auditor with "
    "the concrete errors, and a correct result proceeds to publication on a "
    "pass or to the current findings routing on a fail",
)

# Every control handoff the process performs: (from, outcome, to). This is
# the complete map from all scenarios. A new handoff in the code adds its row
# here in the same change, so every agent gets the new edge immediately.
# Instructions travel one edge only: an agent tells the next owner what it
# needs and does not describe the rest of the chain, because the next owner
# receives the same map.
HANDOFFS: tuple[tuple[str, str, str], ...] = (
    (
        "project agent",
        "the request needs one batch of material clarifications",
        "human gate",
    ),
    (
        "human gate",
        "the owner answered the clarification batch",
        "project agent",
    ),
    (
        "project agent",
        "the owner asks for a goal that needs a plan",
        "product agent",
    ),
    (
        "project agent",
        "the owner asks for one concrete change",
        "product agent",
    ),
    (
        "product agent",
        "the request is sized, and the product description and decisions are "
        "reconciled",
        "planner",
    ),
    (
        "product agent",
        "the product description and decisions are reconciled",
        "coding agent",
    ),
    (
        "product agent",
        "a new decision contradicts an earlier decision",
        "human gate",
    ),
    (
        "audit verdict gate",
        "the audit result is correct and a recorded product decision does "
        "not match the real conversation",
        "product agent",
    ),
    (
        "product agent",
        "the owner answered the product question",
        "release audit",
    ),
    (
        "project agent",
        "the owner asks to release now",
        "runtime release train",
    ),
    (
        "project agent",
        "the owner asks to re-plan a release",
        "runtime release train",
    ),
    (
        "project agent",
        "the owner asks to stop a release",
        "runtime release train",
    ),
    (
        "project agent",
        "the owner asks to cancel a task or change its requirements",
        "runtime release train",
    ),
    (
        "runtime release train",
        "a release is re-planned, carrying a partially done task",
        "planner",
    ),
    (
        "project agent",
        "the owner asks to deploy",
        "human gate",
    ),
    (
        "planner",
        "a backlog item needs a specification",
        "requirements writer",
    ),
    (
        "requirements writer",
        "a task specification is written",
        "release requirements gate",
    ),
    (
        "release requirements gate",
        "a specification is unsound and must be rewritten",
        "planner",
    ),
    (
        "release requirements gate",
        "the whole set is sound and the task is queued",
        "coding agent",
    ),
    ("coding agent", "the work is finished", "completion step"),
    (
        "completion step",
        "the change set is decided and committed",
        "qa",
    ),
    (
        "coding agent",
        "the task cannot be completed, or the attempt reaches its progress "
        "checkpoint",
        "controlling agent",
    ),
    (
        "controlling agent",
        "the attempt is healthy; continue from the same place",
        "coding agent",
    ),
    ("qa", "every declared command passes", "reviewer"),
    ("qa", "a declared command fails", "controlling agent"),
    (
        "reviewer",
        "the diff meets the requirements",
        "runtime release train",
    ),
    (
        "reviewer",
        "a concrete defect is found; rework with feedback and the same "
        "specification",
        "coding agent",
    ),
    (
        "runtime release train",
        "the release change set is ready for audit",
        "release audit",
    ),
    (
        "release audit",
        "the audit returns its result",
        "audit verdict gate",
    ),
    (
        "audit verdict gate",
        "the audit result is incorrect; correct the findings and audit "
        "again",
        "release audit",
    ),
    (
        "audit verdict gate",
        "the audit result is correct and is a pass or has no blocking "
        "finding; publish with its findings in the audit report",
        "release finalizer",
    ),
    (
        "release finalizer",
        "every internal alpha version is replaced by the release version",
        "runtime release train",
    ),
    (
        "audit verdict gate",
        "the audit result is correct and names a behaviour gap; the writer "
        "produces a new specification",
        "requirements writer",
    ),
    (
        "audit verdict gate",
        "the audit result is correct and names a concrete code defect; "
        "rework the owning task with evidence and the same specification",
        "coding agent",
    ),
    (
        "audit verdict gate",
        "the audit result is correct and names a process violation in an "
        "existing task; return that task to implementation",
        "coding agent",
    ),
    (
        "audit verdict gate",
        "the audit result is correct and names a process violation with no "
        "owning task; write a task that covers and reviews the work",
        "requirements writer",
    ),
    (
        "runtime release train",
        "the release is published; report it",
        "project agent",
    ),
    (
        "runtime",
        "any stage stops with a failure, a block or an internal error",
        "controlling agent",
    ),
    (
        "runtime",
        "an edit made outside Forgel is detected",
        "sync",
    ),
    (
        "runtime",
        "no release is active and several candidates exist for the next "
        "release",
        "selection agent",
    ),
    (
        "selection agent",
        "an offered candidate is chosen, or no offered candidate was named",
        "runtime",
    ),
    (
        "runtime",
        "a run finished and the owner needs its outcome",
        "outcome explainer",
    ),
    (
        "outcome explainer",
        "the owner has the answer",
        "project agent",
    ),
    (
        "controlling agent",
        "the cause is a wrong requirement",
        "requirements writer",
    ),
    (
        "controlling agent",
        "the cause is a code defect, or the same task runs again",
        "coding agent",
    ),
    (
        "runtime",
        "a task is paused and its project or release cannot advance",
        "controlling agent",
    ),
    (
        "controlling agent",
        "the hold is lifted, or the paused work moves to another task",
        "runtime",
    ),
    (
        "controlling agent",
        "the work cannot proceed without the owner",
        "project agent",
    ),
    (
        "human gate",
        "the deploy decision is recorded",
        "project agent",
    ),
    (
        "sync",
        "an external edit is reconciled",
        "project agent",
    ),
)

HANDOFF_ACTORS: frozenset[str] = frozenset(ROLES) | {"runtime"}

HANDOFF_RULE = (
    "Pass only the instruction for the next owner; do not describe the rest "
    "of the chain — every agent receives this same map and decides its own "
    "next handoff from it."
)

# When a waiting owner message is taken up. It binds every agent at every
# stage, so every role receives it with the map instead of inferring it.
OWNER_MESSAGE_RULE = (
    "A waiting owner message is taken up between the individual steps of "
    "whichever agent is working — after one model call, one tool call or one "
    "command and before that agent's next step — at every stage of the work, "
    "not only at a handover between agents. The step in progress always "
    "completes and keeps its effect, the interrupted work resumes from the "
    "step it reached without repeating a completed step, and the message "
    "never fails, pauses, cancels, reworks or stops that work."
)


def process_model(
    layout: ProjectLayout,
    project: Mapping[str, Any],
    role: str = DEFAULT_ROLE,
) -> str:
    """The runtime map, the role boundary and the current releases."""

    boundary = ROLES.get(role) or ROLES[DEFAULT_ROLE]
    lines = [
        f"You are the {role}.",
        "Your role boundary:",
    ]
    for item in boundary:
        lines.append(f"- {item}")
    owned = [
        (stage, detail)
        for stage, owner, detail in PROCESS
        if role.lower() in owner.lower()
    ]
    lines.append("Where you are:")
    if owned:
        for stage, detail in owned:
            lines.append(f"- {stage} — {detail}")
    else:
        lines.append(
            "- across stages, at the point the runtime hands control to you"
        )
    lines.append("Control handoffs:")
    outgoing = [
        (outcome, target)
        for source, outcome, target in HANDOFFS
        if source == role
    ]
    incoming = [
        (outcome, source)
        for source, outcome, target in HANDOFFS
        if target == role
    ]
    if outgoing:
        for outcome, target in outgoing:
            lines.append(f"- you hand control to {target} when {outcome}")
    else:
        lines.append("- you hand no control onward")
    if incoming:
        for outcome, source in incoming:
            lines.append(
                f"- control comes to you from {source} when {outcome}"
            )
    else:
        lines.append("- no stage hands control to you")
    lines.append(f"- {HANDOFF_RULE}")
    lines.append("Pipeline:")
    for stage, owner, detail in PROCESS:
        lines.append(f"- {stage}: {owner} — {detail}")
    lines.append("Owner messages:")
    lines.append(f"- {OWNER_MESSAGE_RULE}")
    lines.append("Requirement rules (binding on every requirement and "
                 "acceptance criterion):")
    for item in REQUIREMENT_RULES:
        lines.append(f"- {item}")
    if not e2e_enabled(layout.control):
        lines.append(
            "End-to-end verification: disabled for this project by the "
            "owner's explicit project setting. The e2e step is skipped and "
            "the process works without it; do not require, plan or add e2e "
            "work. The rules below describe what the step requires when it "
            "is enabled."
        )
    else:
        from .e2e_layout import e2e_location

        lines.append("E2E location: " + e2e_location(layout) + ".")
    from .product import context as product_context

    lines.append("Product layer (binding):")
    lines.append(product_context(layout))
    lines.append(
        "A requirement, code change or task that contradicts a product "
        "decision is rejected at review, audit or any earlier gate. New "
        "decisions come only from the owner; a contradiction between "
        "decisions is a question for the owner, never a model choice. The "
        "planning gate verifies that the decision list matches the owner's "
        "real conversation before it accepts a plan."
    )
    lines.append(
        "End-to-end verification rules (binding on every plan, specification, "
        "acceptance criterion, implementation, verification, review and "
        "release audit):"
    )
    for item in E2E_RULES:
        lines.append(f"- {item}")
    lines.append(
        "Test progress rules (binding on every role that plans, writes "
        "requirements, implements, verifies, reviews or audits work):"
    )
    for item in TEST_PROGRESS_RULES:
        lines.append(f"- {item}")
    lines.append("Control ownership and visibility:")
    lines.append(render_control_state(layout))
    lines.append("Control and gates:")
    for item in CONTROL:
        lines.append(f"- {item}")
    lines.append("Release policy:")
    for item in RELEASE_POLICY:
        lines.append(f"- {item}")
    releases = list_releases(layout)
    if releases:
        lines.append("Current releases:")
        for release in releases[-3:]:
            repos = ", ".join(
                f"{repo_id} "
                f"{data.get('version') or data.get('planned_version') or '—'}"
                for repo_id, data in (
                    release.get("repos") or {}
                ).items()
            )
            lines.append(
                f"- {release.get('title') or release['id']}: "
                f"{release.get('status') or 'unknown'}"
                + (f" ({repos})" if repos else "")
            )
    return "\n".join(lines)


IMPLEMENTATION_PATTERNS = (
    re.compile(r"\bgit\b", re.IGNORECASE),
    re.compile(r"\b(?:curl|wget)\b", re.IGNORECASE),
    re.compile(
        r"\b(?:pip|npm|yarn|pnpm|docker|ssh|scp|rsync)\b",
        re.IGNORECASE,
    ),
    re.compile(r"\bpython\s+-m\b", re.IGNORECASE),
    re.compile(r"\b(?:sh|bash|zsh)\s+-c\b", re.IGNORECASE),
    re.compile(r"```"),
    re.compile(r"(?:https?://|git@)\S+", re.IGNORECASE),
    re.compile(
        r"\b[\w.-]+(?:/[\w.-]+)+\.(?:md|py|sh|json|ya?ml|toml|txt|mjs|js|ts|cfg|ini)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b[\w-]+\.(?:md|py|sh|json|ya?ml|toml|txt|mjs|js|ts|cfg|ini)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:commit|commits|committed|worktree|done report|push|pushes|"
        r"pushed|pull request|merge request)\b",
        re.IGNORECASE,
    ),
    # A task runs in one repository; another repository is not reachable.
    re.compile(
        r"\b(?:cross[- ]?repositor\w*|sibling repositor\w*|other repositor\w*|"
        r"another repositor\w*|second repositor\w*|both repositor\w*)\b",
        re.IGNORECASE,
    ),
    re.compile(r"\bREADMEs?\b"),
    # "Add a test" is an implementation step; acceptance states an outcome.
    re.compile(
        r"\b(?:add|write|create|introduce|include)\s+(?:a\s+|an\s+)?"
        r"(?:new\s+|unit\s+|integration\s+|end[- ]to[- ]end\s+|e2e\s+)?tests?\b",
        re.IGNORECASE,
    ),
)

IMPLEMENTATION_FIELDS = (
    "problem",
    "outcome",
    "requirements",
    "acceptance",
    "constraints",
    "goals",
    "user_stories",
    "scope",
    "non_goals",
    "risks",
    "open_questions",
    "assumptions",
)


def requirement_problems(spec: Mapping[str, Any]) -> list[str]:
    """Functional text must not carry implementation or process violations.

    The same rules the requirements writer receives are enforced here, so a
    prompt defect cannot become a binding requirement: a specification that
    asks another repository, a command, a file or a runtime step to be
    performed is rejected by the runtime, not just discouraged in prose.
    """

    problems: list[str] = []
    for field in IMPLEMENTATION_FIELDS:
        value = spec.get(field)
        values = [value] if isinstance(value, str) else value or []
        for item in values:
            text = str(item).strip()
            if not text:
                continue
            for pattern in IMPLEMENTATION_PATTERNS:
                match = pattern.search(text)
                if match:
                    problems.append(
                        f"{field}: implementation detail "
                        f"{match.group(0)!r} in {text[:160]!r}"
                    )
                    break
    return problems
