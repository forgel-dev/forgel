# Agent Run: Release audit: The release-train and console behaviour of the engine changed without a task tha

- Task: `20261202010146_release-audit-the-release-train-and-cons`
- Status: `done`
- Repository: `main`
- Steps: 240
- Finished: 2026-12-02T11:17:48+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The console in scope is the engine's own interactive local console the reviewer's evidence names, not the separate client application.
- The console takes one message at a time, so keys pressed while it works are not taken as the next message; this is stated as behaviour rather than changed, because the console never reads input while it works.
- The shared routing used by the machine-readable surface and the live session keeps its failure wording, so a script's non-interactive result is unchanged by the console correction.
- The release policy and version assignment already recorded in the project remain the authority, and no version or release is assigned, promised or published by this task.
- Documentation is judged by review only; no automated check reads a documentation file.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 240
- Estimated input tokens (all calls): 25253157
- Provider input/output tokens: 34044178 / 147319
- Provider cache hit/miss tokens: 33758976 / 285202
- Estimated prompt at the end: 119981 tokens
- State: not needed

## Specification (`docs/program/specs/20261202010146_release-audit-the-release-train-and-cons.md`)

# Task Spec: Release audit: The release-train and console behaviour of the engine changed without a task tha

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The release-train and console behaviour of the engine changed without a task tha |
| Project | — |
| Task | `20261202010146_release-audit-the-release-train-and-cons` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-02T05:13:30+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine's release-advancement behaviour and its interactive console behaviour were changed as part of delivering the interactive agent environment, but no task specified, checked or reviewed those changes. The audit therefore faces an engine change set whose effect on how releases advance and how a console session behaves was never stated as requirements, never exercised by verification and never given an independent verdict. Without this task the same gap reappears at every audit.

**Outcome:** Every engine behaviour that alters how releases advance or how an interactive console session behaves is named by an observable requirement, is exercised by verification and receives its own pass or fail verdict from an independent review. Behaviour that contradicts a stated requirement is either corrected or reported as a blocking finding, so the change set no longer contains behaviour that nobody specified, checked or reviewed.

## Product Intent

Forgel only ships engine behaviour that has been stated and reviewed. The owner must be able to trust that how a release advances and how a console session behaves are described, verified and independently judged rather than discovered after the fact. The recorded split stands: the engine owns model access, the sandbox, independent QA, review and release control, and the non-interactive command surface stays available for scripts.

## User Experience

The owner opens an interactive console session and sees the dialog history, the answer being produced, the current work state and the input line coexist without overwriting one another, scrolls while the engine works, pastes long multiline text without loss, watches each action appear with its target, result and state, and is not thrown out of the session when the engine fails. Scripts that use the non-interactive command surface keep producing exactly the results they produced before, even while such a session is open. At audit time the reviewer can point at a stated requirement and a verdict instead of an unreviewed change.

## Roadmap

—

## Goals

- Give the changed release-advancement behaviour explicit observable requirements that verification exercises and review judges.
- Give the changed console session behaviour explicit observable requirements that verification exercises and review judges.
- Confirm the non-interactive script-facing command surface still behaves as before while a console session is open.
- Remove the audit finding that engine behaviour changed without being specified, checked and reviewed, either by correcting the behaviour or by recording a verdict against each requirement.

## Non-Goals

- Adding console or release capabilities that the change set does not already contain.
- The separate interactive client's own environment — its streaming dialog, terminal line editing, action display, diff confirmation, mark-up rendering and session persistence — which is delivered in the client repository and is not this engine task.
- Moving model access, sandbox execution, independent QA, review or release control out of the engine.
- Changing or removing the non-interactive command surface used by scripts.
- Assigning, promising, rewriting or publishing any version or release.
- Pixel parity with any reference product.
- Adding, requiring or accepting an automated check that reads a documentation file.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, user 2026-11-16 |
| — | The base parameterized command line stays in the engine; only the interactive chat mode is replaced. | D-003, user 2026-11-16 |
| — | The work proceeds in order: engine command surface first, then the client repository, then removal of the replaced chat mode from the engine. | D-006, user 2026-11-16 |
| — | Forgel Code is a thin UI client over the engine harness while the parameterized engine command surface remains in place. | D-012, user |
| — | The blocked Forgel Code release must be replanned into ordered, independently verifiable tasks rather than one oversized task. | D-016, user |
| — | The engine may be changed in this release if that is required for the client environment. | D-017, user |

## Functional Requirements

- **FR-1**: R1: A release is published only after an audit has completed with a verdict for that same change set; when no audit verdict exists, publication is refused and the refusal identifies the missing audit.
- **FR-2**: R2: An audit verdict with no critical or major finding allows publication and its findings appear in the audit outcome; a verdict with a critical or major finding leaves the release unpublished and returns the change set to work.
- **FR-3**: R3: A published version is immutable — its number and content never change afterwards — and a later change receives a strictly higher version, with the first stable version starting at 1.0.0.
- **FR-4**: R4: The version of a release is derived from what the project already records about its releases and changes and is never chosen by a person or an agent; the reported release outcome states the assigned version and whether the release was published.
- **FR-5**: R5: An interactive console session presents the dialog history, the current answer, the work state and the input line as separate regions that do not overwrite one another, and the history stays scrollable while work is in progress.
- **FR-6**: R6: The console accepts multiline input and pasted blocks without truncation and without a request-length limit, and delivers the entered text to the engine unaltered.
- **FR-7**: R7: While the engine works, the console shows every action with its target, its result and its state in the order the actions occurred.
- **FR-8**: R8: When the engine is unreachable, refuses, times out, or answers with content that cannot be read, the console session stays open and states what happened and what to do next.
- **FR-9**: R9: The non-interactive command surface keeps its documented behaviour while an interactive console session is running; a script obtains the same result it obtains when no console session is open.
- **FR-10**: R10: An open interactive console session neither blocks, consumes nor alters the outcome of a script's non-interactive invocation.
- **FR-11**: R11: Every behaviour of the change set that alters how a release advances or how a console session behaves is named by a requirement of this specification; a changed behaviour with no corresponding requirement is reported as a blocking finding rather than passed.
- **FR-12**: R12: For every requirement of this specification the actual behaviour of the change set is compared and a pass or fail verdict is recorded; a contradiction is either corrected in the behaviour or reported as a blocking finding.

## User Stories

- As the owner, I want every engine behaviour that changes how releases advance to be stated, verified and independently judged, so that no release policy change ships unreviewed.
- As the owner, I want the interactive console session to keep history, answer, work state and input usable at once and to survive engine failures, so that I can work without losing context.
- As a script author, I want the non-interactive command surface to behave exactly as before while a console session is open, so that automation is not disturbed by interactive use.

## Acceptance Criteria

- **AC-1**: A1: With no audit verdict recorded for the change set, publication is refused and the refusal names the missing audit.
- **AC-2**: A2: An audit whose findings are all non-blocking yields a published release whose audit outcome lists those findings, while an audit with a blocking finding yields an unpublished release and a change set returned to work.
- **AC-3**: A3: An attempt to reuse or alter an already published version is refused, and the published version remains exactly as published.
- **AC-4**: A4: The reported release outcome states the assigned version and the publication state, and that statement matches the actual publication state and the version actually in use.
- **AC-5**: B1: During an answer the console shows history, current answer, work state and input line at the same time, and scrolling the history neither loses the input line nor overwrites the running answer.
- **AC-6**: B2: A request spanning several lines and a pasted block of several thousand characters reach the engine complete and unchanged.
- **AC-7**: B3: The actions belonging to one answer appear in chronological order, each with its target, result and state.
- **AC-8**: B4: Each of the four failure kinds — unreachable, refused, timed out, unreadable answer — leaves the session open with an explanation of what happened and a stated next step.
- **AC-9**: C1: For every documented non-interactive operation the observable result is identical whether or not a console session is open.
- **AC-10**: C2: While a console session is open, non-interactive invocations complete with their normal outcome instead of hanging indefinitely or being rejected.
- **AC-11**: D1: The review records a pass or fail verdict for each requirement of this specification against the actual behaviour of the change set.
- **AC-12**: D2: The review states that no behaviour of the change set altering release advancement or console behaviour is left without a requirement, and reports any uncovered behaviour as a blocking finding.

## Work Packages

### 1. Release advancement rules
- R1: A release is published only after an audit has completed with a verdict for that same change set; when no audit verdict exists, publication is refused and the refusal identifies the missing audit.
- R2: An audit verdict with no critical or major finding allows publication and its findings appear in the audit outcome; a verdict with a critical or major finding leaves the release unpublished and returns the change set to work.
- R3: A published version is immutable — its number and content never change afterwards — and a later change receives a strictly higher version, with the first stable version starting at 1.0.0.
- R4: The version of a release is derived from what the project already records about its releases and changes and is never chosen by a person or an agent; the reported release outcome states the assigned version and whether the release was published.
- A1: With no audit verdict recorded for the change set, publication is refused and the refusal names the missing audit.
- A2: An audit whose findings are all non-blocking yields a published release whose audit outcome lists those findings, while an audit with a blocking finding yields an unpublished release and a change set returned to work.
- A3: An attempt to reuse or alter an already published version is refused, and the published version remains exactly as published.
- A4: The reported release outcome states the assigned version and the publication state, and that statement matches the actual publication state and the version actually in use.

### 2. Interactive console session
- R5: An interactive console session presents the dialog history, the current answer, the work state and the input line as separate regions that do not overwrite one another, and the history stays scrollable while work is in progress.
- R6: The console accepts multiline input and pasted blocks without truncation and without a request-length limit, and delivers the entered text to the engine unaltered.
- R7: While the engine works, the console shows every action with its target, its result and its state in the order the actions occurred.
- R8: When the engine is unreachable, refuses, times out, or answers with content that cannot be read, the console session stays open and states what happened and what to do next.
- B1: During an answer the console shows history, current answer, work state and input line at the same time, and scrolling the history neither loses the input line nor overwrites the running answer.
- B2: A request spanning several lines and a pasted block of several thousand characters reach the engine complete and unchanged.
- B3: The actions belonging to one answer appear in chronological order, each with its target, result and state.
- B4: Each of the four failure kinds — unreachable, refused, timed out, unreadable answer — leaves the session open with an explanation of what happened and a stated next step.

### 3. Script surface compatibility and review coverage
- R9: The non-interactive command surface keeps its documented behaviour while an interactive console session is running; a script obtains the same result it obtains when no console session is open.
- R10: An open interactive console session neither blocks, consumes nor alters the outcome of a script's non-interactive invocation.
- R11: Every behaviour of the change set that alters how a release advances or how a console session behaves is named by a requirement of this specification; a changed behaviour with no corresponding requirement is reported as a blocking finding rather than passed.
- R12: For every requirement of this specification the actual behaviour of the change set is compared and a pass or fail verdict is recorded; a contradiction is either corrected in the behaviour or reported as a blocking finding.
- C1: For every documented non-interactive operation the observable result is identical whether or not a console session is open.
- C2: While a console session is open, non-interactive invocations complete with their normal outcome instead of hanging indefinitely or being rejected.
- D1: The review records a pass or fail verdict for each requirement of this specification against the actual behaviour of the change set.
- D2: The review states that no behaviour of the change set altering release advancement or console behaviour is left without a requirement, and reports any uncovered behaviour as a blocking finding.

## Scope Boundaries

- Specification and verification coverage of how releases advance: audit before publication, blocking versus non-blocking findings, immutability of a published version, and where the assigned version comes from.
- Specification and verification coverage of the engine's interactive console session: coexisting regions, scrolling while work runs, multiline and pasted input, visibility of actions with target, result and state, and session survival on engine failure.
- Compatibility of the non-interactive script-facing command surface with the changed behaviours while a console session is open.
- Correction of any behaviour in the change set that contradicts a requirement of this specification.
- Adding console or release capabilities that the change set does not already contain.
- The separate interactive client's own environment — its streaming dialog, terminal line editing, action display, diff confirmation, mark-up rendering and session persistence — which is delivered in the client repository and is not this engine task.
- Moving model access, sandbox execution, independent QA, review or release control out of the engine.
- Changing or removing the non-interactive command surface used by scripts.
- Assigning, promising, rewriting or publishing any version or release.
- Pixel parity with any reference product.
- Adding, requiring or accepting an automated check that reads a documentation file.

## Risks

- The unreviewed engine behaviour may already be part of a published engine version, so this task can only cover, verify and correct it in a later change; it cannot retroactively review what shipped.
- The running engine release may hit the same unreviewed-change finding again while this task is unresolved, adding another audit cycle.
- Console behaviour is hard to judge without observing a live session, and a review-only path has previously ended without a verdict when the reviewer ran out of inspection allowance; unresolved evidence stays a real failure mode.
- Scope drift towards building new console capabilities would duplicate client work and exceed one task.
- If the engine cannot expose the action stream the console displays, the console requirements cannot be met without interface work belonging to a different change.
- A reviewer may judge the separate interactive client instead of the engine console and return a verdict about the wrong surface.
- Treating this as documentation work would invite automated checks over documentation files, which the project rules forbid.

## Open Questions

- None.

## Assumptions

- The console in question is the engine's own interactive local session, not the separate client application.
- The change set under coverage is the engine-side portion of the work that delivered the interactive environment for the current release.
- Versions already published stay published; this task covers, verifies and corrects behaviour going forward and never unpublishes anything.
- The release policy already recorded in the project is the authority for what a completed audit, a blocking finding and version assignment mean.
- Evidence for console behaviour is a recorded session of the described scenario, bounded to that scenario.
- Where current behaviour contradicts a requirement, correcting the behaviour is inside this task; where behaviour merely lacks a stated requirement, stating and verifying it is enough.

## Related Documents

- PLAN.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification covering the previously unspecified release-advancement and console behaviour of the engine change set.
- 1.1.0 — grouped requirements and acceptance into three cohesive work packages; removed remaining technical wording from requirements, acceptance, constraints, assumptions and risks.
- 1.2.0 — gave every work package an explicit title.


## Summary

Continued the audit task from the previous attempt and closed its remaining failure: the engine's console module changed in the release range without a task naming, verifying or reviewing that console behaviour. The release-advancement work of the previous attempt (audit-before-publication, immutability of a published version, release outcome checked against the record) is kept unchanged; this attempt attributes and covers the console.

Product correction (console session):
- `src/forgel/console.py`: a message now reaches the engine exactly as it was entered. Only the command word is recognised from the trimmed form, the entered text is what the work receives, and a continued entry keeps every character of every line instead of losing the spacing before its continuation mark.
- `src/forgel/console.py`: a request whose answer cannot be obtained (engine unreachable, refused, timed out, or an unreadable answer) now ends with the cause and the next step, with the session open, instead of printing the cause and returning to the prompt without telling the person what to do. The shared routing, the machine-readable surface and the separate live session keep their behaviour, so scripts are unaffected.

Verification added (repository gate `python3 -m unittest discover -s tests`, 996 tests, OK):
- `tests/test_console.py`: a continued entry keeps every character; the entered text reaches the work unaltered including outer spacing; a pasted block of more than seven thousand characters arrives whole; each of the four failure kinds leaves the console open with the cause and the next step and the next message answered; the work steps are reported in the order they happened, each as its own line with its target and state; and a script's documented non-interactive commands return the same outcome and content while a console session stands open at its prompt, and complete on their own. The check restores the process environment so the session does not leak state into later checks.

Specification and audit (review evidence):
- `docs/engine-behaviour.md`: section 6 now states the engine's own console session as required behaviour (separate regions and scrollback, input as entered with no length limit, one message at a time, steps in order with target and state, a failure keeping the session open with the cause and the next step), names its observations K1 to K4 and gives its acceptance; the script-surface area now covers the console session too.
- `docs/engine-behaviour-audit.md`: the console session is in scope, its checks are described, its K1 to K4 observations are recorded with verdicts, the two differences found are recorded as closed, the script-surface rows and the closing statement cover the console, and the audit states that no behaviour of this change set that alters release advancement or console behaviour is left without a requirement and a verdict.

## Files Changed

- `docs/engine-behaviour-audit.md`
- `docs/engine-behaviour.md`
- `src/forgel/console.py`
- `tests/test_console.py`

## Commands

- `["ls", "src/forgel", "tests"]` → exit 0
- `["wc", "-l", "src/forgel/live.py", "src/forgel/session.py", "src/forgel/release_train.py", "src/forgel/release.py", "src/forgel/console.py", "src/forgel/cli.py", "src/forgel/file_changes.py", "src/forgel/protocol.py"]` → exit 0
- `["ls", "tests/e2e"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["grep", "-rln", "scroll", "src/forgel"]` → exit 0
- `["grep", "-rn", "class \\|^def ", "src/forgel/console.py"]` → exit 0
- `["ls", "docs/program/releases"]` → exit 0
- `["ls", "docs/program/releases/20261130193855901074_forgel-code-interactive-agent-environment-with-c"]` → exit 0
- `["grep", "-n", "console", "docs/program/releases/20261130193855901074_forgel-code-interactive-agent-environment-with-c/audit.md"]` → exit 0
- `["wc", "-l", "tests/test_console.py", "tests/test_release_train.py", "tests/test_live.py"]` → exit 0
- `["grep", "-n", "^def \\|^    def ", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-n", "finalize", "src/forgel/runtime_ops.py"]` → exit 0
- `["grep", "-rn", "finalize_release\\|release_finalize", "tests", "src/forgel"]` → exit 0
- `["grep", "-n", "failure_default\\|chat_error_word", "src/forgel/locales/en.json"]` → exit 0
- `["grep", "-n", "live", "src/forgel/cli.py"]` → exit 0
- `["grep", "-rn", "live", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-rn", "live", "src/forgel/entry.py"]` → exit 1
- `["grep", "-n", "classify\\|preview\\|_cap\\|truncat\\|max_chars\\|MAX_PROMPT", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "add_parser\\|def main", "src/forgel/entry.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train", "-v"]` → exit 0
- `["grep", "-n", "on_step(", "src/forgel/agent.py"]` → exit 1
- `["grep", "-rn", "on_step", "src/forgel"]` → exit 0
- `["grep", "-n", "_step(\\|self._step", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "def _step_target", "-A", "30", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "def append_history", "-A", "40", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "New message:", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "def load_history", "-A", "25", "src/forgel/agent.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live", "-v"]` → exit 0
- `["grep", "-n", "add_argument", "src/forgel/client.py"]` → exit 0
- `["grep", "-n", "\"task\", \"add\"\\|task add", "tests/test_client.py"]` → exit 1
- `["grep", "-rn", "task\", \"add\\|\"add\", \"--title", "tests"]` → exit 1
- `["grep", "-rn", "task\",", "tests/test_client.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live.ScriptSurfaceTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live", "-v"]` → exit 0
- `["awk", "length($0)>100 {print FILENAME\": \"NR\": \"length($0)}", "src/forgel/release_train.py", "tests/test_live.py", "tests/test_release_train.py"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/release_train.py", "tests/test_live.py", "tests/test_release_train.py"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "def run_operation", "-A", "20", "src/forgel/runtime_ops.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train", "tests.test_live"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "-i", "console", "CHANGELOG.md"]` → exit 1
- `["grep", "-n", "def handle", "-A", "40", "src/forgel/chat.py"]` → exit 0
- `["grep", "-rn", "def append_history", "-A", "45", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "operation_failed\\|console_stopped\\|daemon_error", "src/forgel/locales/en.json"]` → exit 0
- `["grep", "-n", "def _message", "-A", "45", "src/forgel/chat.py"]` → exit 0
- `["grep", "-rn", "max_chars\\|MAX_.*LEN\\|too long\\|truncat", "src/forgel/chat.py", "src/forgel/agent.py", "src/forgel/console.py"]` → exit 0
- `["grep", "-n", "def run_once", "-A", "30", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-rn", "log(", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-n", "\"chat_error\"\\|\"chat_agent_error\"\\|\"chat_agent_missing\"\\|\"console_not_configured\"", "src/forgel/locales/en.json"]` → exit 0
- `["grep", "-n", "failure_default\\|next step\\|retry\\|unreachable\\|timed out\\|could not be read", "src/forgel/locales/en.json"]` → exit 0
- `["grep", "-rn", "def explain_failure", "-A", "30", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "def _error", "-A", "20", "src/forgel/chat.py"]` → exit 0
- `["grep", "-rn", "class ScriptedModelClient", "-A", "40", "src/forgel/model.py"]` → exit 0
- `["grep", "-n", "    def handle(", "-A", "60", "src/forgel/agent.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_console"]` → exit 0
- `["grep", "-n", "failed=\\|kind == \\\"error\\\"\\|result.kind", "src/forgel/chat.py"]` → exit 0
- `["grep", "-n", "handle(\\|failed\\|kind == \\\"error\\\"", "src/forgel/live.py"]` → exit 0
- `["grep", "-rn", "Model call failed after 3 attempts", "tests", "src/forgel"]` → exit 0
- `["grep", "-n", "agent.handle\\|agent\\.explain\\|router\\|CommandRouter", "src/forgel/live.py"]` → exit 0
- `["grep", "-n", "def handle_outcome", "-A", "60", "src/forgel/chat.py"]` → exit 1
- `["grep", "-rn", "def handle_outcome", "-A", "50", "src/forgel"]` → exit 0
- `["grep", "-n", "_message_outcome", "-A", "45", "src/forgel/outcome.py"]` → exit 0
- `["grep", "-n", "def _fail", "-A", "35", "src/forgel/live.py"]` → exit 0
- `["grep", "-rn", "could not be obtained\\|failure_default\\|Fix the cause\\|answer_failed\\|_fail(", "tests/test_live.py"]` → exit 1
- `["grep", "-n", "fail", "tests/test_live.py"]` → exit 0
- `["grep", "-n", "drain=", "src/forgel/chat.py"]` → exit 0
- `["grep", "-n", "class Reply", "-A", "20", "src/forgel/chat.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "class ScriptSurfaceTest", "-A", "120", "tests/test_live.py"]` → exit 0
- `["grep", "-n", "import entry\\|from forgel import entry\\|redirect_stdout\\|import threading", "tests/test_live.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "-v"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/console.py", "tests/test_console.py"]` → exit 1
- `["awk", "length($0)>79 {print FILENAME\": \"NR\": \"length($0)}", "src/forgel/console.py", "tests/test_console.py"]` → exit 0
- `["awk", "length($0)>79 {print FILENAME\": \"FNR\": \"length($0)}", "src/forgel/console.py", "tests/test_console.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_telegram.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "tests.test_github_flow.GithubFlowTest.test_merge_without_api_credentials_is_explained", "tests.test_github_flow.GithubFlowTest.test_publish_without_api_credentials_pushes_only", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_github_flow", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console", "tests.test_github_flow"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "tests.test_github_flow"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_console", "tests.test_github_flow"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "self\\.agent\\.[a-z_]* *=", "src/forgel/chat.py"]` → exit 1
- `["grep", "-n", "^#\\|^### \\|^#### ", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-n", "^#\\|^### \\|^#### ", "docs/engine-behaviour-audit.md"]` → exit 0
- `["python3", "-m", "py_compile", "src/forgel/console.py", "tests/test_console.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console", "tests.test_live", "tests.test_release_train"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
[agent] 20261202111346_inspect-and-finish: context handoff to session 2 (~8263/3072 tokens)
[agent] 20261202111352_record-the-handoff: context handoff to session 2 (~4504/3072 tokens)
[agent] 20261202111352_record-the-handoff: context handoff to session 3 (~8779/3072 tokens)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[github] GitHub API is unreachable; the branch is pushed without pull-request checks
[github] demo-434d9215: no API credentials (no usable GitHub credentials; GitHub App is not configured; no PAT; no GitHub CLI session); pushing the branch without a pull request
..................................................................................error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpz4eabdlp/model-script.json does not exist
.....error: say needs text: --text "..." or a trailing argument
........................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 996 tests in 288.061s

OK

```

## Actions

- bash: git -C . log --oneline -5 2>/dev/null | head -20; echo ----; git diff --stat HEAD~8 -- src/forgel/console.py 2>/dev/null — Inspect the release range change to console.py before deciding the correction.
- read_file: src/forgel/console.py
- read_file: docs/engine-behaviour.md
- read_file: docs/engine-behaviour-audit.md
- bash: grep -n -i "console" CHANGELOG.md | head -60 — Find what the changelog records about console changes in the release range.
- search_files: def test_ @ tests/test_console.py
- run: ['grep', '-n', '-i', 'console', 'CHANGELOG.md'] — Find what the changelog records about console changes.
- read_file: tests/test_console.py
- run: ['grep', '-n', 'def handle', '-A', '40', 'src/forgel/chat.py'] — Check how the console passes free text to the engine.
- run: ['grep', '-rn', 'def append_history', '-A', '45', 'src/forgel/agent.py'] — Check whether the console's conversation record truncates the entered text.
- read_file: tests/test_console.py
- run: ['grep', '-n', 'operation_failed\\|console_stopped\\|daemon_error', 'src/forgel/locales/en.json'] — Check the console's failure messages state what happened and what to do next.
- run: ['grep', '-n', 'def _message', '-A', '45', 'src/forgel/chat.py'] — Check whether a free-text console message is truncated before the work sees it.
- run: ['grep', '-rn', 'max_chars\\|MAX_.*LEN\\|too long\\|truncat', 'src/forgel/chat.py', 'src/forgel/agent.py', 'src/forgel/console.py'] — Look for any request-length limit on the console path.
- run: ['grep', '-n', 'def run_once', '-A', '30', 'src/forgel/daemon.py'] — See what the console prints while the engine works.
- run: ['grep', '-rn', 'log(', 'src/forgel/daemon.py'] — Check the console's work output lines.
- run: ['grep', '-n', '"chat_error"\\|"chat_agent_error"\\|"chat_agent_missing"\\|"console_not_configured"', 'src/forgel/locales/en.json'] — Check the console's failure messages state what to do next.
- run: ['grep', '-n', 'failure_default\\|next step\\|retry\\|unreachable\\|timed out\\|could not be read', 'src/forgel/locales/en.json'] — Find the engine's user-visible failure wording with a next step.
- run: ['grep', '-rn', 'def explain_failure', '-A', '30', 'src/forgel/agent.py'] — Check how a console model failure is reported to the user.
- run: ['grep', '-n', 'def _error', '-A', '20', 'src/forgel/chat.py'] — Check whether a console model failure states the next step.
- run: ['grep', '-rn', 'class ScriptedModelClient', '-A', '40', 'src/forgel/model.py'] — See what a scripted model records so a test can assert the delivered text.
- run: ['grep', '-n', '    def handle(', '-A', '60', 'src/forgel/agent.py'] — Find where the console's message text is recorded so a test can verify it unaltered.
- edit_file: src/forgel/console.py — Keep every character of a continued line so multiline input is not altered.
- read_file: src/forgel/console.py
- edit_file: src/forgel/console.py — Keep the entered text for delivery while commands stay recognisable.
- edit_file: src/forgel/console.py — Deliver the entered text to the engine unaltered instead of its trimmed form.
- edit_file: src/forgel/console.py — The explanation sees the message as the user sent it.
- edit_file: tests/test_console.py — Import what the new console checks read: the conversation record and a reply.
- edit_file: tests/test_console.py — Add console checks for multiline, pasted, failure and ordered work output.
- run: ['python3', '-m', 'unittest', 'tests.test_console', '-v'] — Run the console suite with the new checks.
- edit_file: tests/test_console.py — Split the check into the continuation rule and the end-to-end unaltered delivery.
- edit_file: tests/test_console.py — Import the input reader the continuation check exercises.
- run: ['python3', '-m', 'unittest', 'tests.test_console'] — Confirm the console checks pass.
- read_file: src/forgel/agent.py
- run: ['grep', '-n', 'failed=\\|kind == \\"error\\"\\|result.kind', 'src/forgel/chat.py'] — Check that a console model failure reaches the user marked failed with a next step.
- read_file: src/forgel/chat.py
- read_file: src/forgel/chat.py
- run: ['grep', '-n', 'handle(\\|failed\\|kind == \\"error\\"', 'src/forgel/live.py'] — Check whether the live session shares the chat failure path.
- run: ['grep', '-rn', 'Model call failed after 3 attempts', 'tests', 'src/forgel'] — See who depends on the current failure wording.
- run: ['grep', '-n', 'agent.handle\\|agent\\.explain\\|router\\|CommandRouter', 'src/forgel/live.py'] — Confirm the live session does not use the chat error reply path.
- read_file: src/forgel/live.py
- run: ['grep', '-n', 'def handle_outcome', '-A', '60', 'src/forgel/chat.py'] — See how the live session already reports a failed answer with its next step.
- run: ['grep', '-rn', 'def handle_outcome', '-A', '50', 'src/forgel'] — Locate the live session's outcome helper.
- run: ['grep', '-n', '_message_outcome', '-A', '45', 'src/forgel/outcome.py'] — Check the live path's failure wording for a model that answers nothing readable.
- run: ['grep', '-n', 'def _fail', '-A', '35', 'src/forgel/live.py'] — See whether the live session adds its own next step to a failed answer.
- read_file: src/forgel/chat.py
- run: ['grep', '-rn', 'could not be obtained\\|failure_default\\|Fix the cause\\|answer_failed\\|_fail(', 'tests/test_live.py'] — Check what the live tests assert about a failed answer's text.
- run: ['grep', '-n', 'fail', 'tests/test_live.py'] — Check the live tests' failure assertions.
- read_file: src/forgel/outcome.py
- run: ['grep', '-n', 'drain=', 'src/forgel/chat.py'] — Know which routed replies ask the console to drain work.
- read_file: src/forgel/console.py
- edit_file: src/forgel/console.py — The console reports a failed answer with its own cause and next step.
- edit_file: src/forgel/console.py — Observe the agent result of one routed message, as the machine-readable surface does.
- run: ['grep', '-n', 'class Reply', '-A', '20', 'src/forgel/chat.py'] — Confirm the reply's fields before constructing a failed one.
- edit_file: src/forgel/console.py — Add the seam the console needs to recognise an answer that could not be obtained.
- edit_file: src/forgel/console.py — Report a failed answer with its cause and next step instead of continuing without an outcome.
- read_file: tests/test_console.py
- edit_file: tests/test_console.py — Let a check drive the console with the model it needs.
- edit_file: tests/test_console.py — Use the real routing path with a model that refuses, as the console meets it.
- edit_file: tests/test_console.py — Model the engine being unreachable exactly as the console meets it.
- edit_file: tests/test_console.py — Model the engine being unreachable exactly as the console meets it.
- edit_file: tests/test_console.py — Drop the import the reworked check no longer needs.
- edit_file: tests/test_console.py — Import the model error the refusing client raises.
- edit_file: tests/test_console.py — Import the model error the refusing client raises.
- edit_file: tests/test_console.py — Use the agent the helper built for the session under test.
- run: ['python3', '-m', 'unittest', 'tests.test_console', '-v'] — Check the console suite with the real failing-model path.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository gate after the console correction.
- run: ['grep', '-n', 'class ScriptSurfaceTest', '-A', '120', 'tests/test_live.py'] — Reuse the script-surface check approach for the console session.
- run: ['grep', '-n', 'import entry\\|from forgel import entry\\|redirect_stdout\\|import threading', 'tests/test_live.py'] — Reuse the established script-invocation helper shape.
- edit_file: tests/test_console.py — Import what the script-beside-the-console check needs.
- read_file: tests/test_console.py
- edit_file: tests/test_console.py — Prove a script's non-interactive result while a console session is open.
- run: ['python3', '-m', 'unittest', 'tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open', '-v'] — Run the console/script compatibility check.
- edit_file: tests/test_console.py — Close the console's own ledger connection when the session ends.
- run: ['python3', '-m', 'ruff', 'check', 'src/forgel/console.py', 'tests/test_console.py'] — Keep the change consistent with the project's lint.
- run: ['awk', 'length($0)>79 {print FILENAME": "NR": "length($0)}', 'src/forgel/console.py', 'tests/test_console.py'] — Check the project's line-length convention in the edited files.
- run: ['awk', 'length($0)>79 {print FILENAME": "FNR": "length($0)}', 'src/forgel/console.py', 'tests/test_console.py'] — Find long lines per file with the correct counter.
- read_file: src/forgel/console.py
- edit_file: tests/test_console.py — Keep the new check within the project's line length.
- read_file: tests/test_live.py
- read_file: tests/test_console.py
- edit_file: tests/test_console.py — Cover all four failure kinds the console must survive.
- edit_file: tests/test_console.py — Let each failure kind carry its own cause.
- run: ['python3', '-m', 'unittest', 'tests.test_console', '-v'] — Check every console behaviour and the four failure kinds.
- edit_file: docs/engine-behaviour.md — noop
- edit_file: docs/engine-behaviour.md — Name the engine's own console session in the document's own scope.
- edit_file: docs/engine-behaviour.md — State that the console session is covered by the session and script-surface areas.
- edit_file: docs/engine-behaviour.md — State the console session's behaviour, observation and acceptance in the specification.
- edit_file: docs/engine-behaviour.md — Include the console session in the script-surface requirement.
- edit_file: docs/engine-behaviour.md — Make the script-surface acceptance cover the console session too.
- edit_file: docs/engine-behaviour-audit.md — Name the console session in the audit's own scope.
- edit_file: docs/engine-behaviour-audit.md — State that the console session is part of the audit's coverage.
- edit_file: docs/engine-behaviour-audit.md — State how the console session's behaviour was checked.
- edit_file: docs/engine-behaviour-audit.md — Record the console session's result and the differences closed.
- read_file: docs/engine-behaviour-audit.md
- edit_file: docs/engine-behaviour-audit.md — Record the console session's observations and the differences closed.
- read_file: docs/engine-behaviour-audit.md
- read_file: docs/engine-behaviour-audit.md
- edit_file: docs/engine-behaviour-audit.md — Cover the console session in the script-surface rows and the closing statement.
- edit_file: docs/engine-behaviour.md — Describe the console's answer region as the console actually presents it.
- edit_file: docs/engine-behaviour.md — State the console's one-message-at-a-time input behaviour as a requirement.
- edit_file: docs/engine-behaviour.md — Judge the one-message-at-a-time behaviour in the console acceptance.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository gate with the console correction and its checks.
- run: ['python3', '-m', 'unittest', 'tests.test_telegram.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories', 'tests.test_github_flow.GithubFlowTest.test_merge_without_api_credentials_is_explained', 'tests.test_github_flow.GithubFlowTest.test_publish_without_api_credentials_pushes_only', '-v'] — Check whether the three failures are unrelated flakes.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Re-run the gate to confirm the earlier failures were environmental flakes.
- run: ['python3', '-m', 'unittest', 'tests.test_github_flow', '-v'] — Check the GitHub flow module on its own.
- run: ['python3', '-m', 'unittest', 'tests.test_console', 'tests.test_github_flow'] — Check whether the console checks leak state into the GitHub flow checks.
- run: ['python3', '-m', 'unittest', 'tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open', 'tests.test_github_flow'] — Bisect which console check leaks into the GitHub flow checks.
- edit_file: tests/test_console.py — Restore the process environment after the console session and the script run.
- edit_file: tests/test_console.py — Import os for the environment restore.
- run: ['python3', '-m', 'unittest', 'tests.test_console', 'tests.test_github_flow'] — Confirm the console checks no longer leak environment into later checks.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository gate after fixing the environment leak.
- read_file: src/forgel/console.py
- read_file: src/forgel/console.py
- read_file: src/forgel/console.py
- read_file: src/forgel/console.py
- run: ['grep', '-n', 'self\\.agent\\.[a-z_]* *=', 'src/forgel/chat.py'] — Confirm routing never writes to the agent while it is wrapped.
- run: ['grep', '-n', '^#\\|^### \\|^#### ', 'docs/engine-behaviour.md'] — Check the document's heading structure after the addition.
- run: ['grep', '-n', '^#\\|^### \\|^#### ', 'docs/engine-behaviour-audit.md'] — Check the audit's heading structure after the addition.
- read_file: docs/engine-behaviour.md
- edit_file: docs/engine-behaviour.md — Name the console's four regions consistently with what it presents.
- read_file: docs/engine-behaviour-audit.md
- read_file: docs/engine-behaviour-audit.md
- edit_file: docs/engine-behaviour-audit.md — Describe the closed console difference precisely.
- edit_file: docs/engine-behaviour-audit.md — State explicitly that no console behaviour of the change set is left unreviewed.
- run: ['python3', '-m', 'py_compile', 'src/forgel/console.py', 'tests/test_console.py'] — Check both edited Python files compile.
- run: ['python3', '-m', 'unittest', 'tests.test_console', 'tests.test_live', 'tests.test_release_train'] — Re-run the suites this task touches.
- read_file: tests/test_console.py
- edit_file: tests/test_console.py — Keep the case table compact.
- run: ['python3', '-m', 'unittest', 'tests.test_console'] — Confirm the console suite still passes after the tidy-up.
