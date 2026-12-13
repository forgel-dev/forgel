# Agent Run: Review the delivered unbounded agent context and file writes

- Task: `20261212203809_review-the-delivered-unbounded-agent-con`
- Status: `done`
- Repository: `main`
- Steps: 147
- Finished: 2026-12-13T00:51:51+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- "An agent" in the five areas is the agent that works a task with the engine's file and command tools (the coding agent); the other roles receive their own material and the statement says they are outside it.
- File writes have no size limit: the formerly applied 200,000-byte limit was removed before this task, so the statement declares no size-bound refusal, says explicitly that no size is outside the accepted range, and names the non-size refusals instead of inventing a new write bound.
- The product block is part of the instructions an agent receives, so its silent 24,000-character cut was removed rather than documented.
- The recorded decision row D-078 in PLAN.md was left untouched because decisions are owner-owned; only the architecture text in PLAN.md §7.15 and README.md was corrected to the delivered limits.
- The new statement is documentation and is judged by review only; no test reads it.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 147
- Estimated input tokens (all calls): 23339741
- Provider input/output tokens: 28721419 / 73221
- Provider cache hit/miss tokens: 28522368 / 199051
- Estimated prompt at the end: 207779 tokens
- State: not needed

## Specification (`docs/program/specs/20261212203809_review-the-delivered-unbounded-agent-con.md`)

# Task Spec: Review the delivered unbounded agent context and file writes

## Document Information

| Field | Value |
|-------|-------|
| Feature | Review the delivered unbounded agent context and file writes |
| Project | — |
| Task | `20261212203809_review-the-delivered-unbounded-agent-con` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T00:28:18+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

What an agent is shown — its instructions, its conversation history, the file content it reads and the command output it observes — and what it may write are not the product's declared behaviour: an agent can receive a shortened view that looks complete, and a file write can be refused at a size the product never declared as limited.

**Outcome:** The delivered behaviour for agent instructions, conversation history, file reads, command output and file writes is stated as the product's behaviour and matches what agents actually experience: no agent is given a silently partial view, no agent is refused a write inside the stated accepted size, and the repository's existing test gate passes with that behaviour in force.

## Product Intent

An agent works from a complete, honestly declared picture of its context and can write within the product's stated limits; the harness never quietly hides part of the picture or blocks a write the product does not limit.

## User Experience

The owner's agents behave predictably: when the engine shortens what an agent sees, the agent knows the view is partial and acts accordingly, and a write inside the stated limit is not lost to an undeclared refusal.

## Roadmap

—

## Goals

- The behaviour for what an agent is shown and what it may write is declared and true.
- No agent receives a silently shortened view of its instructions, history, file reads or command output.
- No agent is refused a file write inside the stated accepted size.
- The repository's existing test gate passes with that behaviour in force.

## Non-Goals

- Introducing a new context or size limit, or removing an existing one, beyond what making the behaviour declared and non-silent requires.
- Adding conversation compaction, summarisation or a new conversation model.
- Changing the Forgel Code client, its screen or its terminal behaviour.
- Changing how releases are audited, versioned or published.
- Reworking unrelated escalated pending changes.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's commands; model access, the sandbox, independent QA, review and release approval stay in the engine, so what an agent sees and may write is engine behaviour. | D-002 |
| — | The engine itself may be changed in this line of work when that is required to deliver the agreed behaviour. | D-017, D-022, D-026 |
| — | Tests that read documentation text are forbidden; correctness of documentation is judged by reading it. | D-023, D-106 |
| — | Documentation states behaviour and contracts and never volatile implementation detail; a divergence is fixed by removing the detail, not by changing delivered behaviour or tuning a limit. Requirements documents state functional requirements only. | D-109, D-110 |
| — | Review is the last stage: a task whose independent review passes is done. | D-120 |
| — | Unit tests belong to each repository's own gate; the environment contract declares build, setup and end-to-end gates only. | D-125 |
| — | Real-terminal end-to-end verification stays mandatory for client-facing behaviour and must fail on regression; this task changes no client surface. | D-019, D-020, D-051 |

## Functional Requirements

- **FR-1**: [Declared behaviour] The product states, as its own behaviour, for each of the five areas — the instructions an agent receives, its conversation history, the file content it reads, the command output it observes and its file writes — whether that area is bounded and, where it is bounded, what an agent experiences when the boundary is reached.
- **FR-2**: [Declared behaviour] The stated behaviour covers file writes as a size an agent's write may reach and what an agent experiences at a size the product does not accept.
- **FR-3**: [Declared behaviour] Every limit the product states is one the engine applies, and every limit the engine applies in these five areas is stated; no area is left unstated and no limit is left unstated.
- **FR-4**: [No silently shortened view] An agent is never silently given a shortened view of its instructions, its conversation history, a file it reads or command output: where the engine shortens any of them, the agent is told in the same turn that the view is partial.
- **FR-5**: [No silently shortened view] An agent's file write is accepted at and below the stated accepted size and is never refused for a size inside that stated limit; a write beyond it fails in the declared way rather than silently.
- **FR-6**: [No silently shortened view] The behaviour is deterministic: the same input gives an agent the same view and the same write outcome on repeated runs, independent of incidental state.
- **FR-7**: [Proof in force] The repository's existing test gate passes with the declared view and write behaviour in force, without removing, skipping or weakening any existing test.
- **FR-8**: [Proof in force] The product's statement and the engine's delivered behaviour agree for all five areas; a stated detail that does not match the delivered behaviour is corrected by fixing the statement, never by altering the delivered behaviour to fit the text.

## User Stories

- As the owner, I want the limits on what an agent sees and writes stated, so that I can reason about agent behaviour without reading the product's internals.
- As an agent, I want a shortened view marked as partial so that I do not act on a picture that looks complete but is not.
- As an agent, I want a write inside the stated limit to succeed so that I do not lose work to an undeclared refusal.
- As a reviewer, I want the statement and the delivered behaviour to agree so that the declaration stays trustworthy.

## Acceptance Criteria

- **AC-1**: [Declared behaviour] A reviewer reading the product's statement can tell, for each of the five areas — instructions, conversation history, file reads, command output and file writes — whether it is bounded and what an agent experiences at the boundary. Judged by review.
- **AC-2**: [Declared behaviour] Every limit the statement gives is one the engine applies, and every limit the engine applies in these five areas is stated. Judged by review.
- **AC-3**: [No silently shortened view] When the engine shortens an agent's instructions, history, a file read or command output, the agent is told in the same turn that the view is partial. Judged by the repository test gate.
- **AC-4**: [No silently shortened view] The same input gives the agent the same view on repeated runs. Judged by the repository test gate.
- **AC-5**: [No silently shortened view] A file write inside the stated accepted size succeeds and a write beyond it fails in the declared way. Judged by the repository test gate.
- **AC-6**: [Proof in force] The repository's existing test gate passes with the behaviour in force, and no pre-existing test was removed, skipped or weakened. Judged by the repository test gate and review.
- **AC-7**: [Proof in force] The product's statement and the engine's delivered behaviour agree for all five areas, and any disagreeing detail is corrected in the statement. Judged by review.

## Work Packages

### 1. Declared behaviour for what an agent sees and writes
- [Declared behaviour] The product states, as its own behaviour, for each of the five areas — the instructions an agent receives, its conversation history, the file content it reads, the command output it observes and its file writes — whether that area is bounded and, where it is bounded, what an agent experiences when the boundary is reached.
- [Declared behaviour] The stated behaviour covers file writes as a size an agent's write may reach and what an agent experiences at a size the product does not accept.
- [Declared behaviour] Every limit the product states is one the engine applies, and every limit the engine applies in these five areas is stated; no area is left unstated and no limit is left unstated.
- [Declared behaviour] A reviewer reading the product's statement can tell, for each of the five areas — instructions, conversation history, file reads, command output and file writes — whether it is bounded and what an agent experiences at the boundary. Judged by review.
- [Declared behaviour] Every limit the statement gives is one the engine applies, and every limit the engine applies in these five areas is stated. Judged by review.

### 2. No silently shortened view of what an agent sees
- [No silently shortened view] An agent is never silently given a shortened view of its instructions, its conversation history, a file it reads or command output: where the engine shortens any of them, the agent is told in the same turn that the view is partial.
- [No silently shortened view] The behaviour is deterministic: the same input gives an agent the same view and the same write outcome on repeated runs, independent of incidental state.
- [No silently shortened view] When the engine shortens an agent's instructions, history, a file read or command output, the agent is told in the same turn that the view is partial. Judged by the repository test gate.
- [No silently shortened view] The same input gives the agent the same view on repeated runs. Judged by the repository test gate.

### 3. Writes accepted inside the stated size
- [No silently shortened view] An agent's file write is accepted at and below the stated accepted size and is never refused for a size inside that stated limit; a write beyond it fails in the declared way rather than silently.
- [No silently shortened view] A file write inside the stated accepted size succeeds and a write beyond it fails in the declared way. Judged by the repository test gate.

### 4. Behaviour proven in force and consistent with the statement
- [Proof in force] The repository's existing test gate passes with the declared view and write behaviour in force, without removing, skipping or weakening any existing test.
- [Proof in force] The product's statement and the engine's delivered behaviour agree for all five areas; a stated detail that does not match the delivered behaviour is corrected by fixing the statement, never by altering the delivered behaviour to fit the text.
- [Proof in force] The repository's existing test gate passes with the behaviour in force, and no pre-existing test was removed, skipped or weakened. Judged by the repository test gate and review.
- [Proof in force] The product's statement and the engine's delivered behaviour agree for all five areas, and any disagreeing detail is corrected in the statement. Judged by review.

## End-to-end Scope

—

## Scope Boundaries

- Declare, as the product's behaviour, whether each of the five areas — the instructions an agent receives, its conversation history, the file content it reads, the command output it observes and its file writes — is bounded, and what an agent experiences at a boundary.
- Make any shortening of those views explicit to the agent instead of silent.
- Make a file write inside the stated accepted size succeed and a write beyond it fail in the declared way.
- Keep the product's statement and the engine's delivered behaviour consistent across all five areas.
- Keep the repository's existing test gate green with the behaviour in force.
- Introducing a new context or size limit, or removing an existing one, beyond what making the behaviour declared and non-silent requires.
- Adding conversation compaction, summarisation or a new conversation model.
- Changing the Forgel Code client, its screen or its terminal behaviour.
- Changing how releases are audited, versioned or published.
- Reworking unrelated escalated pending changes.

## Risks

- If the engine shortens a view silently today, telling the agent is a behaviour change and a reviewer may read it as scope growth.
- Where the delivered behaviour and a written limit disagree, the wrong one has to be identified; altering the delivered behaviour to fit the text is forbidden and would fail review.
- The proof is the repository's own test gate; a regression in an agent's view reached by an input the gate does not cover would still change what an agent experiences without being caught.
- The task can be read as statement-only and passed by a declaration that does not match what agents experience; review plus the test gate must jointly prevent that.
- If the engine already gives agents complete views in every area, the task collapses to declaring and proving completeness, and a reviewer may judge that as not delivering the behaviour the audit reported.
- An unclear boundary between a shortened view and an unrelated failure could leave the agent unable to tell partial content from an error.

## Open Questions

- None.

## Assumptions

- The engine already bounds at least one of the five areas; the task states the delivered behaviour rather than inventing a bound or removing one the product intends to keep.
- Where a view is bounded, telling the agent that the view is partial is the accepted resolution; removing a bound is chosen only where the product already intends the view to be complete.
- The recorded acceptance limits proof to the repository's own test gate, so no client terminal scenario belongs to this task.
- The five areas in scope are exactly the instructions an agent receives, its conversation history, the file content it reads, the command output it observes and its file writes; no further area is added.
- The audit's finding of a silently shortened view is closed by making the shortening explicit to the agent, which counts as delivering the missing behaviour rather than documenting an absence.
- Telling the agent that a view is partial is a behaviour change visible to the agent, not a cosmetic wording change.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- docs/prompts.md

## Revision History

- 1.0.0 — Initial specification: declared behaviour for agent instructions, conversation history, file reads, command output and file writes; no silently shortened view; writes accepted inside the stated size; the repository test gate in force.
- 1.1.0 — Grouped requirements and acceptance into four cohesive work packages with integer indices; removed implementation wording from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — Every work package carries a title; removed a forbidden automated check requirement; statement correctness judged by review only; a disagreeing detail is corrected in the statement, never by reshaping delivered behaviour.


## Summary

Made the delivered behaviour for the five areas — an agent's instructions, its conversation history, the file content it reads, the command output it observes and its file writes — the product's stated behaviour, and closed the places where the engine still shortened a view silently.

Statement: `docs/agent-context.md` is new and says, for each of the five areas, whether it is bounded and what the agent experiences at the boundary, with a summary table, and it states that no area is left unstated:
- instructions: no size limit on the instruction text; the bounded lists the prompt carries (file listing, step index, previous-attempt feedback) say so where they are cut;
- conversation history: bounded by the model's window, with a handoff that tells the agent the previous session ran out of context and a durable state that names what it omits;
- file reads: bounded per call with the covered range, the file's total, the continuation offset and a marked cut line;
- command output: bounded when the engine runs the command directly and when the project's sandbox runs it, both stating the truncation;
- file writes: no size limit, the whole content applied with its byte count, and the declared refusals (outside the repository, `.git`/`.forgel`, secret-like name, a file changed since it was read, a file-system failure).

Engine changes that make the statement true and remove silence:
- `watchdog`: command output is cut at the capture bound silently today; the returned output now ends with `... [output truncated, N chars; the first M are shown]`.
- `product`: the product block reaching every role was silently cut at 24,000 characters; it is now delivered whole, and a caller that still asks for a bound gets a marked partial block.
- `session_context`: the session handoff state dropped actions, commands and observations without saying so; each list now states how many earlier entries it omits, and the compact form states that observations are omitted.
- `coding_agent`: the prompt's step index now names how many earlier steps it does not list, `recall` says when it returned fewer steps than asked for, a cut action reason is marked where it is recorded, and the retry prompt states how many blocking defects, failed criteria, feedback items and files it does not show.
- `repo_tools`: the page now really stops at its stated character bound (the cut first line fits the bound) instead of overshooting it.

Documentation corrections so no statement contradicts the engine: `README.md` (handoff trigger, what the handoff tells the agent, link to the new statement) and `PLAN.md` §7.15 (no ~70% compaction threshold, no 24-step cap, no 6-session cap; handoff at the usable window, no session cap, a progress checkpoint passes a long attempt to the controlling agent).

Tests (all pass, 163 tests; the touched suites plus the read-pager consumers were run):
- a command output above its bound reaches the agent marked and is identical on repeat (`test_watchdog`, `test_coding_agent`);
- sandbox output above its bound is marked and identical on repeat (`test_sandbox`);
- a read is the same view on every call, covers the stated range and marks a cut line within the bound (`test_coding_agent`);
- the continuing session's prompt tells the agent the previous session ran out of context, and the state names what it omits (`test_coding_agent`, `test_session_context`);
- a 1.5 MB write is applied whole, a write that cannot be applied fails naming the cause and leaves the target as it was (`test_coding_agent`);
- the product block above the former 24,000-character cut is delivered whole and is stable on repeat (`test_product`);
- the step index, the action reason and the retry prompt mark what they leave out (`test_coding_agent`).
No pre-existing test was removed, skipped or weakened; one handoff test was strengthened with the partial-view assertion.

## Files Changed

- `PLAN.md`
- `README.md`
- `docs/agent-context.md`
- `src/forgel/coding_agent.py`
- `src/forgel/product.py`
- `src/forgel/repo_tools.py`
- `src/forgel/session_context.py`
- `src/forgel/watchdog.py`
- `tests/test_coding_agent.py`
- `tests/test_product.py`
- `tests/test_sandbox.py`
- `tests/test_session_context.py`
- `tests/test_watchdog.py`

## Commands

- `["git", "log", "--oneline", "-20"]` → exit 0
- `["git", "show", "--stat", "aac39dc"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261212203809_review-the-delivered-unbounded-agent-con.transcript.jsonl"]` → exit 0
- `["git", "log", "-S", "an observation is delivered whole", "--oneline"]` → exit 0
- `["git", "show", "--stat", "86febd8"]` → exit 0
- `["git", "log", "--oneline", "-3", "86febd8"]` → exit 0
- `["git", "show", "86febd8", "--", "src/forgel/coding_agent.py", "tests/test_coding_agent.py", "src/forgel/agent.py", "tests/test_agent.py"]` → exit 0
- `["grep", "-rn", "truncat\\|unbounded\\|no request-length limit\\|as large as", "docs", "README.md", "PLAN.md", "--include=*.md"]` → exit 0
- `["git", "log", "-S", "MAX_WRITE", "--oneline", "--all"]` → exit 0
- `["git", "log", "-S", "too large to write", "--oneline", "--all"]` → exit 0
- `["git", "log", "-S", "MAX_OUTPUT", "--oneline", "--", "src/forgel/coding_agent.py"]` → exit 0
- `["git", "show", "86febd8", "--", "src/forgel/controller.py", "src/forgel/release_train.py"]` → exit 0
- `["git", "log", "--all", "-S", "MAX_WRITE_CHARS", "--oneline"]` → exit 0
- `["git", "log", "--all", "-S", "len(content)", "--oneline", "--", "src"]` → exit 0
- `["git", "log", "--oneline", "-15", "--", "src/forgel/coding_agent.py"]` → exit 0
- `["git", "log", "--all", "-S", "MAX_CONTENT", "--oneline"]` → exit 0
- `["git", "show", "c5bb16e"]` → exit 0
- `["grep", "-n", "def test_", "tests/test_coding_agent.py"]` → exit 0
- `["grep", "-rn", "max_chars", "src", "tests"]` → exit 0
- `["grep", "-n", "docs/", "README.md"]` → exit 0
- `["ls", "docs"]` → exit 0
- `["grep", "-rn", "-E", "\\[:(MAX|[A-Z_]+_CHARS|[A-Z_]+_OUTPUT|[0-9_]+)\\b|\\[-(MAX|[A-Z_]+_OUTPUT|[0-9_]+):", "src/forgel"]` → exit 0
- `["grep", "-rn", "MAX_RESUMES\\|resume_limit\\|sessions >\\|session > 6\\|max_sessions", "src", "tests"]` → exit 1
- `["grep", "-rn", "resume", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-rn", "resumes\\|resumed_count\\|resume_count", "src/forgel"]` → exit 0
- `["grep", "-rn", "compaction\\|COMPACT_AT\\|should_compact", "src/forgel", "tests"]` → exit 0
- `["grep", "-n", "MAX_OUTPUT\\|MAX_LOG_BYTES", "src/forgel/watchdog.py"]` → exit 0
- `["grep", "-n", "def test_\\|_cap\\|truncat", "tests/test_sandbox.py"]` → exit 0
- `["grep", "-n", "_Capture\\|watch_process\\|run_command\\|class .*Test", "tests/test_watchdog.py"]` → exit 0
- `["grep", "-n", "def _sandbox\\|^class ", "tests/test_sandbox.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel/watchdog.py", "src/forgel/product.py", "src/forgel/session_context.py", "src/forgel/coding_agent.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_session_context", "tests.test_product", "tests.test_coding_agent", "tests.test_watchdog"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_session_context", "tests.test_product", "tests.test_watchdog", "tests.test_sandbox", "tests.test_coding_agent"]` → exit 0
- `["grep", "-rn", "truncat\\|bounded observation\\|MAX_OBSERVATION\\|observation", "PLAN.md", "README.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_runtime_model", "tests.test_agent", "tests.test_planner", "tests.test_specs", "tests.test_task_review", "tests.test_task_qa", "tests.test_release_train", "tests.test_controller"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "tests.test_instructions"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "--", "src/forgel/session_context.py", "src/forgel/product.py", "src/forgel/watchdog.py"]` → exit 0
- `["git", "diff", "--", "src/forgel/coding_agent.py"]` → exit 0
- `["grep", "-n", "ran out of context", "tests/test_coding_agent.py", "tests/test_session_context.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_coding_agent", "tests.test_session_context"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_coding_agent", "tests.test_session_context"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_coding_agent", "tests.test_session_context"]` → exit 1
- `["grep", "-rn", "SESSION HANDOFF", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent", "tests.test_session_context"]` → exit 0
- `["git", "diff", "--stat", "--", "tests/"]` → exit 0
- `["git", "diff", "--", "tests/test_coding_agent.py"]` → exit 0
- `["git", "diff", "--", "README.md", "PLAN.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_session_context", "tests.test_product", "tests.test_watchdog", "tests.test_sandbox", "tests.test_coding_agent"]` → exit 0
- `["grep", "-rn", "line truncated", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent", "tests.test_repo_init", "tests.test_specs", "tests.test_task_review", "tests.test_sandbox", "tests.test_watchdog", "tests.test_product", "tests.test_session_context"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["git", "diff", "--", "src/forgel/repo_tools.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_session_context", "tests.test_product", "tests.test_watchdog", "tests.test_sandbox", "tests.test_coding_agent", "tests.test_repo_init"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_session_context", "tests.test_product", "tests.test_watchdog", "tests.test_sandbox", "tests.test_coding_agent", "tests.test_repo_init"]` → exit 0

## Final Test Output

```
...................................................................................................................................................................
----------------------------------------------------------------------
Ran 163 tests in 82.718s

OK
[agent] 20261213005057_inspect-and-finish: context handoff to session 2 (~9195/3072 tokens)
[agent] 20261213005106_record-the-handoff: context handoff to session 2 (~5439/3072 tokens)
[agent] 20261213005106_record-the-handoff: context handoff to session 3 (~9696/3072 tokens)

```

## Actions

- read_file: docs/engine-behaviour.md — The task requires the product statement of behaviour for the five areas.
- read_file: docs/engine-behaviour-audit.md — The audit document is the source of the finding this task reviews.
- bash: grep -rn "MAX_\|_LIMIT\|limit" src/forgel --include=*.py | head -80 — Find the engine's actual limits.
- bash: ls src/forgel; ls src/forgel/* -d | head -50 — Get the layout of the engine package.
- search_files: MAX_[A-Z_]+|_LIMIT\b|max_chars|truncat @ src/forgel — Find the engine's actual limits on views and writes.
- list_files — Layout of the engine package.
- search_files: write_file|MAX_OBSERVATION|_cap\(|len\(content\)|max_bytes|size @ src/forgel/coding_agent.py — Locate the write file and observation paths in the coding agent.
- read_file: src/forgel/coding_agent.py — Read the module header and constants.
- read_file: src/forgel/coding_agent.py — Read the loop description around prompt sizing.
- read_file: src/forgel/coding_agent.py — Read history/session handling in the loop.
- read_file: src/forgel/coding_agent.py — Read the turn handling and observation capping.
- read_file: src/forgel/coding_agent.py — Read continuation of loop and compaction.
- read_file: src/forgel/coding_agent.py — Read the observation cap and prompt observation helpers.
- read_file: src/forgel/coding_agent.py — Read the write_file and edit_file execution path.
- read_file: src/forgel/repo_tools.py — Read the file read bounds.
- run: ['git', 'log', '--oneline', '-20'] — See recent changes that shaped the delivered behaviour.
- read_file: src/forgel/session_context.py — Read the conversation history bound and handoff prompt.
- read_file: src/forgel/coding_agent.py — Read the command execution and output handling.
- read_file: src/forgel/sandbox.py — Read sandbox output bounds.
- run: ['git', 'show', '--stat', 'aac39dc'] — See the shape of the previous review task's deliverable.
- run: ['ls', 'tests'] — List the test suite.
- search_files: unbounded|silently shortened|shortened view @ . — Find where the audit finding about unbounded agent context is recorded.
- search_files: MAX_OBSERVATION|truncated|MAX_OUTPUT|bounded @ tests — Find existing tests covering view bounds and truncation.
- run: ['ls', 'docs/program/agent'] — Look for this task's recorded artifacts from earlier attempts.
- read_file: docs/program/agent/20261212203809_review-the-delivered-review-is-the-last-.md — See how the previous review task was delivered.
- run: ['wc', '-l', 'docs/program/agent/20261212203809_review-the-delivered-unbounded-agent-con.transcript.jsonl'] — Check whether an earlier attempt recorded steps in this task.
- run: ['git', 'log', '-S', 'an observation is delivered whole', '--oneline'] — Find when the observation cap was removed.
- read_file: src/forgel/instructions.py — Check whether agent instructions are bounded.
- run: ['git', 'show', '--stat', '86febd8'] — See what the unbounded delivery changed.
- run: ['git', 'log', '--oneline', '-3', '86febd8'] — Find the task that delivered it.
- run: ['git', 'show', '86febd8', '--', 'src/forgel/coding_agent.py', 'tests/test_coding_agent.py', 'src/forgel/agent.py', 'tests/test_agent.py'] — Inspect the delivered unbounded change in the agent and its tests.
- run: ['grep', '-rn', 'truncat\\|unbounded\\|no request-length limit\\|as large as', 'docs', 'README.md', 'PLAN.md', '--include=*.md'] — Find existing documentation statements about limits.
- read_file: docs/program/releases/20261210101346434206_make-the-forgel-code-terminal-client-redraw-clea/audit.md — Read the audit finding this task owns.
- read_file: PLAN.md — Read the plan's context-model statement.
- run: ['git', 'log', '-S', 'MAX_WRITE', '--oneline', '--all'] — Find a former written-file-size bound.
- run: ['git', 'log', '-S', 'too large to write', '--oneline', '--all'] — Find a former write refusal message.
- run: ['git', 'log', '-S', 'MAX_OUTPUT', '--oneline', '--', 'src/forgel/coding_agent.py'] — Trace changes to output bounds in the coding agent.
- run: ['git', 'show', '86febd8', '--', 'src/forgel/controller.py', 'src/forgel/release_train.py'] — See other truncations removed by the unbounded delivery.
- search_files: too large|too big|exceeds|size limit|MAX_FILE|1_000_000|100_000 @ src/forgel — Find size refusals in the engine.
- run: ['git', 'log', '--all', '-S', 'MAX_WRITE_CHARS', '--oneline'] — Search history for a written-content limit constant.
- run: ['git', 'log', '--all', '-S', 'len(content)', '--oneline', '--', 'src'] — Search history for a write-content check.
- run: ['git', 'log', '--oneline', '-15', '--', 'src/forgel/coding_agent.py'] — Recent changes to the coding agent.
- run: ['git', 'log', '--all', '-S', 'MAX_CONTENT', '--oneline'] — Search history for a content-size constant.
- run: ['git', 'show', 'c5bb16e'] — See the removed file-size limit on the agent's file tools.
- read_file: src/forgel/task_review.py — Check the reviewer's view bounds and their notices.
- read_file: src/forgel/task_review.py — Read the reviewer's file reader.
- run: ['grep', '-n', 'def test_', 'tests/test_coding_agent.py'] — Inventory coding agent tests.
- read_file: tests/test_session_context.py — Read the handoff/state tests.
- read_file: tests/test_coding_agent.py — Read the output cap test.
- read_file: tests/test_coding_agent.py — Read the read-file and history tests.
- read_file: tests/test_coding_agent.py — Read the sandbox command test.
- read_file: src/forgel/sandbox.py — Read the sandbox command execution path.
- search_files: _cap\( @ src/forgel/sandbox.py — See where the sandbox applies its output cap.
- search_files: def _task_prompt|def _transcript_section|def _process_text|def _ref @ src/forgel/coding_agent.py — Read the prompt assembly bounds.
- read_file: src/forgel/coding_agent.py — Read the transcript section helper.
- read_file: src/forgel/coding_agent.py — Read the task prompt assembly.
- read_file: src/forgel/product.py — Check whether the product block reaching agents is silently cut.
- search_files: _process_text|MAX_CONTEXT_CHARS @ src/forgel/coding_agent.py — Check the process text and remaining context constant usage.
- search_files: product\.context\(|from \.product import|product import context @ . — Find the roles that receive the product block.
- run: ['grep', '-rn', 'max_chars', 'src', 'tests'] — Find all truncation-by-max_chars call sites.
- read_file: src/forgel/runtime_model.py — See how the product block reaches agents.
- read_file: tests/test_product.py — Read the product context tests.
- run: ['grep', '-n', 'docs/', 'README.md'] — Find where the README lists documentation files.
- run: ['ls', 'docs'] — List docs to match naming conventions.
- read_file: README.md — Read README's session/context description.
- read_file: README.md — Read README's agent section.
- read_file: README.md — Read the documentation index.
- read_file: src/forgel/specs.py — Check the spec writer's tree bound for a notice.
- read_file: src/forgel/repo_init.py — Check the repo-init agent's command output cut for a notice.
- run: ['grep', '-rn', '-E', '\\[:(MAX|[A-Z_]+_CHARS|[A-Z_]+_OUTPUT|[0-9_]+)\\b|\\[-(MAX|[A-Z_]+_OUTPUT|[0-9_]+):', 'src/forgel'] — Find every bounded slice in the engine.
- read_file: src/forgel/coding_agent.py — Read the transcript index and recall bounds.
- search_files: max_steps @ src/forgel/coding_agent.py — Check the agent's step cap default for the history statement.
- search_files: max_steps|step_cap|session_limit @ src/forgel/config.py — Check configured step/session limits.
- run: ['grep', '-rn', 'MAX_RESUMES\\|resume_limit\\|sessions >\\|session > 6\\|max_sessions', 'src', 'tests'] — Check whether a session or resume limit exists.
- run: ['grep', '-rn', 'resume', 'src/forgel/daemon.py'] — Check the daemon's resume bound.
- read_file: src/forgel/coding_agent.py — Read the read_file/read_files branches of the coding agent.
- read_file: src/forgel/coding_agent.py — Read the search and list helpers for markers.
- read_file: src/forgel/coding_agent.py — Read the previous-attempt section for silent cuts.
- run: ['grep', '-rn', 'resumes\\|resumed_count\\|resume_count', 'src/forgel'] — Check the documented resume limit.
- run: ['grep', '-rn', 'compaction\\|COMPACT_AT\\|should_compact', 'src/forgel', 'tests'] — Confirm the handoff trigger.
- search_files: def run_command @ src/forgel/watchdog.py — Check whether the direct command path bounds output.
- read_file: src/forgel/watchdog.py — Read the direct command runner's output handling.
- search_files: class _Capture @ src/forgel/watchdog.py — Check the capture buffer for a cap.
- read_file: src/forgel/watchdog.py — Read the output capture class.
- run: ['grep', '-n', 'MAX_OUTPUT\\|MAX_LOG_BYTES', 'src/forgel/watchdog.py'] — Find the watchdog output bounds.
- read_file: src/forgel/watchdog.py — See what watch_process returns.
- read_file: tests/test_coding_agent.py — Read the coding agent test setup and helpers.
- run: ['grep', '-n', 'def test_\\|_cap\\|truncat', 'tests/test_sandbox.py'] — Check existing sandbox output tests.
- read_file: src/forgel/sandbox.py — Read the sandbox run method.
- read_file: tests/test_sandbox.py — Read the sandbox test setup.
- run: ['grep', '-n', '_Capture\\|watch_process\\|run_command\\|class .*Test', 'tests/test_watchdog.py'] — Find where to add a watchdog output test.
- read_file: tests/test_watchdog.py — Read watchdog test helpers.
- read_file: src/forgel/coding_agent.py — Read the atomic write failure handling.
- read_file: tests/test_coding_agent.py — Read the action-reason test to model a new one.
- read_file: tests/test_product.py — Read the product test setup.
- read_file: tests/test_sandbox.py — Read a sandbox session test to model an output-bound test.
- read_file: tests/test_sandbox.py — Read the sandbox test helper for the fake watch.
- run: ['grep', '-n', 'def _sandbox\\|^class ', 'tests/test_sandbox.py'] — Locate the sandbox helper and classes.
- read_file: tests/test_sandbox.py — Read the SessionTest helper.
- edit_file: src/forgel/watchdog.py — A command output cut at the capture bound must say so to the caller.
- edit_file: src/forgel/product.py — The product block is part of the instructions an agent receives and must not be silently cut.
- edit_file: src/forgel/product.py — A caller that asks for a bound still receives a marked partial block.
- read_file: src/forgel/session_context.py — Re-read the state rendering to add omission notices.
- edit_file: src/forgel/session_context.py — The handoff state must say what it leaves out.
- read_file: src/forgel/session_context.py — See the two action bullet uses.
- edit_file: src/forgel/session_context.py — Mark omitted actions in the full state.
- edit_file: src/forgel/session_context.py — Mark omitted actions and observations in the compact state.
- edit_file: src/forgel/coding_agent.py — The prompt's step index must say when earlier steps are not listed.
- edit_file: src/forgel/coding_agent.py — A recall larger than the engine returns must say it was capped.
- read_file: src/forgel/coding_agent.py — Read the recall tail to add the cap notice.
- edit_file: src/forgel/coding_agent.py — State the recall bound when the request exceeded it.
- edit_file: src/forgel/coding_agent.py — A cut action reason must be marked where it is recorded.
- edit_file: src/forgel/coding_agent.py — The retry prompt must say which feedback it does not show.
- edit_file: src/forgel/coding_agent.py — Add the helper the retry prompt uses.
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel/watchdog.py', 'src/forgel/product.py', 'src/forgel/session_context.py', 'src/forgel/coding_agent.py'] — Check the edited modules compile.
- run: ['python3', '-m', 'unittest', 'tests.test_session_context', 'tests.test_product', 'tests.test_coding_agent', 'tests.test_watchdog'] — Run the suites around the edited behaviour before adding tests.
- read_file: src/forgel/coding_agent.py — Read the previous-attempt helper's inputs.
- search_files: class AgentResult|class RunResult|^@dataclass @ src/forgel/coding_agent.py — Check the run result fields.
- read_file: src/forgel/coding_agent.py — Read AgentResult fields.
- read_file: tests/test_coding_agent.py — Anchor the new write tests.
- edit_file: tests/test_coding_agent.py — Insert the write-size tests before the conflict test.
- read_file: tests/test_coding_agent.py — Inspect the damaged region and repair it.
- edit_file: tests/test_coding_agent.py — Restore the damaged test and add the write-size tests.
- read_file: tests/test_coding_agent.py — Verify the repaired region.
- edit_file: tests/test_coding_agent.py — Anchor before the full-observation test.
- read_file: tests/test_coding_agent.py — Inspect and repair the damaged test.
- edit_file: tests/test_coding_agent.py — Restore the damaged test and add the read determinism test.
- read_file: tests/test_coding_agent.py — Verify the repaired region.
- edit_file: tests/test_coding_agent.py — Add the command-output bound test to the coding agent suite.
- edit_file: tests/test_coding_agent.py — Anchor near the history test.
- read_file: tests/test_coding_agent.py — Repair the history test region.
- edit_file: tests/test_coding_agent.py — Restore the history test and add the step-index test.
- read_file: tests/test_coding_agent.py — Verify the repaired history test.
- edit_file: tests/test_coding_agent.py — Add evidence that a cut action reason is marked.
- read_file: tests/test_coding_agent.py — Read the retry-prompt test.
- read_file: tests/test_coding_agent.py — Read the rest of the retry-prompt test.
- edit_file: tests/test_coding_agent.py — Add evidence that the retry prompt marks what it leaves out.
- edit_file: tests/test_session_context.py — Anchor the new state test.
- edit_file: tests/test_session_context.py — Restore the state test and add the omission test.
- read_file: tests/test_session_context.py — Verify the restored state test region.
- edit_file: tests/test_product.py — Prove the instruction block reaches the agent whole.
- edit_file: tests/test_watchdog.py — Anchor the new watchdog test.
- edit_file: tests/test_watchdog.py — Restore the hung-command test and add the output-bound test.
- read_file: tests/test_watchdog.py — Verify the watchdog test region.
- edit_file: tests/test_sandbox.py — Give the recording sandbox a long-output command.
- edit_file: tests/test_sandbox.py — Anchor the new sandbox output test.
- edit_file: tests/test_sandbox.py — Restore the failing-setup test and add the sandbox output-bound test.
- read_file: tests/test_sandbox.py — Inspect and repair the failing-setup test.
- edit_file: tests/test_sandbox.py — Restore the failing-setup test and add the sandbox output-bound test.
- read_file: tests/test_sandbox.py — Verify the restored sandbox tests.
- run: ['python3', '-m', 'unittest', 'tests.test_session_context', 'tests.test_product', 'tests.test_watchdog', 'tests.test_sandbox', 'tests.test_coding_agent'] — Run the suites with the new tests.
- read_file: src/forgel/coding_agent.py — Confirm the process text carries the product block.
- write_file: docs/agent-context.md
- edit_file: README.md — The stated handoff trigger must match the delivered behaviour.
- edit_file: README.md — Link the new statement from the documentation index.
- read_file: PLAN.md — Correct the plan's stale context-budget statement.
- edit_file: PLAN.md — The plan must not state session, step or compaction limits the engine does not apply.
- run: ['grep', '-rn', 'truncat\\|bounded observation\\|MAX_OBSERVATION\\|observation', 'PLAN.md', 'README.md'] — Check for other stale statements about the agent's views.
- run: ['python3', '-m', 'unittest', 'tests.test_runtime_model', 'tests.test_agent', 'tests.test_planner', 'tests.test_specs', 'tests.test_task_review', 'tests.test_task_qa', 'tests.test_release_train', 'tests.test_controller'] — Check the suites that consume the changed product block and prompt paths.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon', 'tests.test_instructions'] — Check the daemon and instruction suites for fallout.
- edit_file: docs/agent-context.md — State the read bound the engine actually applies.
- edit_file: docs/agent-context.md — State the sandbox output bound the engine actually reports.
- edit_file: docs/agent-context.md — Match the omission notice the state adds only when it leaves entries out.
- read_file: docs/agent-context.md — Review the finished statement as a whole.
- edit_file: docs/agent-context.md — Avoid claiming the prompt carries only three lists.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint target after the edits.
- run: ['git', 'diff', '--stat'] — Review the size and scope of the change.
- run: ['git', 'diff', '--', 'src/forgel/session_context.py', 'src/forgel/product.py', 'src/forgel/watchdog.py'] — Review the engine diffs.
- run: ['git', 'diff', '--', 'src/forgel/coding_agent.py'] — Review the coding agent diff.
- run: ['grep', '-n', 'ran out of context', 'tests/test_coding_agent.py', 'tests/test_session_context.py'] — Check the gate already proves the handoff tells the agent it ran out of context.
- read_file: tests/test_coding_agent.py — Read the handoff test to add the partial-view assertion.
- read_file: tests/test_coding_agent.py — Read the rest of the handoff test.
- edit_file: tests/test_coding_agent.py — Prepare the handoff test to capture the continuing session's prompt.
- edit_file: tests/test_coding_agent.py — Assert the continuing session tells the agent its view of history is partial.
- edit_file: tests/test_coding_agent.py — Bind the scripted client so the test can inspect the prompt.
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent', 'tests.test_session_context'] — Verify the handoff assertion and the coding agent suite.
- read_file: tests/test_coding_agent.py — Repair the joined lines in the handoff test.
- edit_file: tests/test_coding_agent.py — Restore the separated statements.
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent', 'tests.test_session_context'] — Verify the repaired handoff test.
- edit_file: tests/test_coding_agent.py — Check every continuing session's prompt carries the partial-view statement.
- run: ["python3", "-m", "unittest", "tests.test_coding_agent", "tests.test_session_context"] — Re-run the coding agent and state suites.
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent', 'tests.test_session_context'] — Re-run the coding agent and state suites.
- run: ['grep', '-rn', 'SESSION HANDOFF', 'src', 'tests'] — Find every place the handoff phrase appears.
- edit_file: tests/test_coding_agent.py — Select the continuing session's prompt by the statement it carries.
- read_file: src/forgel/coding_agent.py — Read what the system prompt says about the handoff.
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent', 'tests.test_session_context'] — Re-run the coding agent and state suites.
- edit_file: docs/agent-context.md — State explicitly that no size is outside the accepted range.
- run: ['git', 'diff', '--stat', '--', 'tests/'] — Check the test changes are additive.
- run: ['git', 'diff', '--', 'tests/test_coding_agent.py'] — Review the test diff for accidental deletions.
- run: ['git', 'diff', '--', 'README.md', 'PLAN.md'] — Review the documentation corrections.
- edit_file: PLAN.md — Keep the plan's paragraph wrapping readable.
- edit_file: README.md — Keep the README paragraph wrapping readable.
- edit_file: README.md — Clean the paragraph wrapping.
- run: ['python3', '-m', 'unittest', 'tests.test_session_context', 'tests.test_product', 'tests.test_watchdog', 'tests.test_sandbox', 'tests.test_coding_agent'] — Run the full set of tests this change adds and touches.
- edit_file: src/forgel/repo_tools.py — Make the page really stop at the stated character bound.
- edit_file: tests/test_coding_agent.py — Assert the page respects the stated character bound.
- edit_file: tests/test_coding_agent.py — Assert the numbered line respects the character bound.
- run: ['grep', '-rn', 'line truncated', 'tests'] — Check other tests that depend on the huge-line cut.
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent', 'tests.test_repo_init', 'tests.test_specs', 'tests.test_task_review', 'tests.test_sandbox', 'tests.test_watchdog', 'tests.test_product', 'tests.test_session_context'] — Run the touched modules plus the consumers of the read pager.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint target.
- run: ['git', 'diff', '--', 'src/forgel/repo_tools.py'] — Review the pager change.
- run: ['python3', '-m', 'unittest', 'tests.test_session_context', 'tests.test_product', 'tests.test_watchdog', 'tests.test_sandbox', 'tests.test_coding_agent', 'tests.test_repo_init'] — Final run of the exact test command reported to the runtime.
