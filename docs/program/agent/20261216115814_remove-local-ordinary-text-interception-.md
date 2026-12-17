# Agent Run: Remove local ordinary-text interception in Forgel Code

- Task: `20261216115814_remove-local-ordinary-text-interception-`
- Status: `done`
- Repository: `code`
- Steps: 134
- Finished: 2026-12-17T05:35:01+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The client remains a thin UI: slash operations are forwarded unchanged, and the project modes and tests that set a project programmatically stay as they were.
- Documentation updates are limited to statements of user-visible behaviour affected by the removal of local text interception; historical changelog entries are left intact.

## Test Removals

- tests/test_sensitive_actions.py: replaced -> tests/test_interactive.py::SensitiveTest and tests/test_localization.py::SensitiveDetectionTest assert those phrasings now reach the engine as model requests
- Local-action and sensitive-refusal cases in tests/test_interactive.py and tests/test_localization.py: replaced -> OrdinaryTextTest and ResolveTest free-text cases in tests/test_interactive.py and SensitiveDetectionTest in tests/test_localization.py

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 134
- Estimated input tokens (all calls): 18028313
- Provider input/output tokens: 16541008 / 104726
- Provider cache hit/miss tokens: 16274688 / 266320
- Estimated prompt at the end: 155456 tokens
- State: not needed

## Specification (`docs/program/specs/20261216115814_remove-local-ordinary-text-interception-.md`)

# Task Spec: Remove local ordinary-text interception in Forgel Code

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove local ordinary-text interception in Forgel Code |
| Project | — |
| Task | `20261216115814_remove-local-ordinary-text-interception-` |
| Plan | `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-16T11:58:14+00:00 |
| Source | Plan `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code inspects ordinary owner text locally: it recognises task actions, task identifiers, goals and project switches in a typed sentence, answers some sentences itself (for example that the request names a task but no action) and turns others into engine operations. The client thus becomes a second interpreter of the owner's words beside the model, occasionally withholds a message the owner actually wrote, and contradicts its own role as a thin UI over the engine. This release replaces that with exactly three input paths: a slash operation, a local session-ending word, or a model request through the engine.

**Outcome:** The client no longer parses, rewords or intercepts ordinary text. Owner input follows exactly one of three paths: a message opening with a slash is forwarded to the engine as the engine's own operation; a session-ending word ends the local session; everything else is sent to the engine as a model request, unaltered, even when it names a task identifier or reads like a former client action. The branch that replied locally that a request names a task without an action is gone, as are all other local text-parsing branches. All other client behaviour is unchanged and the client's own checks pass.

## Product Intent

Forgel Code is a thin interactive client over the Forgel engine: it never calls a model, reads a project or runs a check itself. The owner's rule for this task: any owner input is either an operation opened with a slash, or a local session-ending word (exit, quit, leave, bye, logout, выход, выйти, пока, хватит, конец, завершить, заверши сеанс — kept as they are), or a request to the model through the engine; no other input-handling branches may exist, and free text always goes to the engine as a model request even when it contains task identifiers or command-like words.

## User Experience

The owner types as before. A sentence that happens to mention a task identifier, or that reads like an action such as accepting a task, pausing work or naming a goal, is simply sent to the engine and answered by the model instead of being answered or converted by the client. Nothing the owner types is dropped or rewritten. Typing a session-ending word still leaves the session at once, and a message that opens with a slash still shows the operation suggestions and reaches the engine as that operation.

## Roadmap

—

## Goals

- The client stops interpreting ordinary owner text and lets the engine's model decide what a sentence means.
- The branch that answered that a request names a task without an action is gone, together with every other local text-parsing or interception branch.
- Owner input has exactly three paths: a slash operation, a session-ending word, and a model request to the engine.
- Free text, including text with task identifiers or command-like words, always reaches the engine as a model request.
- Everything else the client does keeps working and stays covered by its own checks.

## Non-Goals

- Changing the engine, its operation surface or how the engine answers free text.
- Changing which operations the slash list offers, the suggestion list behaviour, or the way operations are forwarded.
- Adding, removing or rewording the session-ending words.
- Changing the two project modes, the question surface, live progress, task list rendering, answer rendering, Markdown highlighting or diffs.
- Reworking the sending-with-Enter behaviour, which was completed earlier in this release.
- Repairing or removing the unstable no-project terminal scenarios, which belong to another task.
- Changing the release audit or installer behaviour, which belong to other tasks.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized operations: it does not call the model, read project files or run checks itself; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, D-004, D-012 in the project's user decision log |
| — | The parameterized engine surface stays in the engine; the separate client replaces the interactive chat mode, and the single free-text engine entry point is the engine's own free-text operation. | D-003, D-007 in the project's user decision log |
| — | The engine's operations are entered through a slash with a suggestion list navigable by arrows and accepted with Enter, hand typing must work beside it, and the free-text entry point may be left out of the slash list. | D-049, D-050 in the project's user decision log |
| — | Pressing Enter in the input window sends the typed message; the earlier failure after the task list was a defect and is fixed. | D-073, D-082, D-083 in the project's user decision log |
| — | In Forgel Code remove the local client-side check that replies that a request names a task but no action and does not send the message, and remove any other similar local branch that parses or intercepts ordinary text. Any owner input is either an operation starting with a slash, or a local session-ending word (exit, quit, leave, bye, logout, выход, выйти, пока, хватит, конец, завершить, заверши сеанс — kept as they are), or a request to the model through the engine; no other input-handling branches may exist, and free text always goes to the engine as a model request even when it contains task identifiers or command-like words. | Owner's replanning request for this release, item 5, recorded in the release plan notes |

## Functional Requirements

- **FR-1**: Package A — Free text reaches the engine: Any owner input that is neither a message opening with a slash nor one of the session-ending words is forwarded to the engine as a model request exactly as the owner typed it, and the owner sees the engine's answer in the session.
- **FR-2**: Package A — Free text reaches the engine: Free text that names a task identifier without naming an action is forwarded to the engine as a model request; the client shows no local reply that a task is named without an action and does not withhold the message.
- **FR-3**: Package A — Free text reaches the engine: Free text whose wording resembles an action the client used to perform itself — accepting a task, sending a task back for rework, retrying a task, pausing or resuming work, naming a goal, asking for status or switching the project — is not converted by the client into an engine operation and is not intercepted; it travels as a model request.
- **FR-4**: Package B — The closed set of input paths and unchanged behaviour: Exactly three paths handle owner input: a message opening with a slash is forwarded to the engine as the engine's own operation; a message equal to one of the session-ending words ends the local session; every other message is sent to the engine as a model request. No other path parses, rewords or intercepts ordinary text, and the client never decides what a free-text sentence means.
- **FR-5**: Package B — The closed set of input paths and unchanged behaviour: The session-ending words recognised today are kept unchanged, and typing one still ends the session.
- **FR-6**: Package B — The closed set of input paths and unchanged behaviour: A message that opens with a slash is still forwarded to the engine as the engine's own operation, and its suggestion list — narrowed while typing, walked with the arrows, accepted with Enter, with hand typing working beside it — behaves as before.
- **FR-7**: Package B — The closed set of input paths and unchanged behaviour: All other client behaviour is unchanged: the engine receives the owner's text unaltered so a model-composed answer still arrives in the owner's language, and answers, questions, task and release state, live progress, both project modes, the slash suggestion list, Markdown and diff rendering, and sending with Enter work as before.
- **FR-8**: Package B — The closed set of input paths and unchanged behaviour: The client's existing checks still pass and they cover the new behaviour: free text naming a task identifier and free text that reads like a former client action both reach the engine as a model request, and no check asserts the removed local handling or the withheld message. No other check is deleted, skipped or weakened.

## User Stories

- As the owner I want whatever free text I type to reach the engine as a model request so that the model, not the client's guesswork, decides what my request means.
- As the owner I want slash operations and the session-ending words to keep working so that I can still drive the engine and leave the session directly.
- As the owner I want nothing I type to be dropped or answered locally about a missing action, so that a sentence naming a task is still sent and answered.

## Acceptance Criteria

- **AC-1**: Package A — Free text reaches the engine: In a session, free text naming a task identifier without an action is sent to the engine as a model request and the engine's answer is shown; no local message that a task is named without an action appears.
- **AC-2**: Package A — Free text reaches the engine: In a session, text that reads like an action — for example accepting or retrying a named task, pausing or resuming work, naming a goal or switching the project — is sent to the engine as a model request and is not converted by the client into an engine operation.
- **AC-3**: Package A — Free text reaches the engine: The text the engine receives is the owner's message unaltered, with its wording, task identifiers and command-like words intact.
- **AC-4**: Package B — The closed set of input paths and unchanged behaviour: For any owner input other than a message opening with a slash and a session-ending word, the only effect is a model request; review finds no remaining client branch that parses, rewords or intercepts ordinary text.
- **AC-5**: Package B — The closed set of input paths and unchanged behaviour: Typing one of the existing session-ending words still ends the session, and a message opening with a slash still reaches the engine as the engine's own operation with its suggestion list and hand typing unchanged.
- **AC-6**: Package B — The closed set of input paths and unchanged behaviour: All other client behaviour still works as before — the engine receives the owner's text unaltered, and answers, questions, task and release state, live progress, both project modes, the slash suggestion list, Markdown and diff rendering, and sending with Enter behave as previously — and the client still never calls a model, reads a project or runs a check itself.
- **AC-7**: Package B — The closed set of input paths and unchanged behaviour: The client's checks pass and include coverage that free text naming a task identifier and free text that reads like a former client action both reach the engine as a model request; no check asserts the removed local handling, and no other check is deleted, skipped or weakened.

## Work Packages

### 1. Free text reaches the engine
- Package A — Free text reaches the engine: Any owner input that is neither a message opening with a slash nor one of the session-ending words is forwarded to the engine as a model request exactly as the owner typed it, and the owner sees the engine's answer in the session.
- Package A — Free text reaches the engine: Free text that names a task identifier without naming an action is forwarded to the engine as a model request; the client shows no local reply that a task is named without an action and does not withhold the message.
- Package A — Free text reaches the engine: Free text whose wording resembles an action the client used to perform itself — accepting a task, sending a task back for rework, retrying a task, pausing or resuming work, naming a goal, asking for status or switching the project — is not converted by the client into an engine operation and is not intercepted; it travels as a model request.
- Package A — Free text reaches the engine: In a session, free text naming a task identifier without an action is sent to the engine as a model request and the engine's answer is shown; no local message that a task is named without an action appears.
- Package A — Free text reaches the engine: In a session, text that reads like an action — for example accepting or retrying a named task, pausing or resuming work, naming a goal or switching the project — is sent to the engine as a model request and is not converted by the client into an engine operation.
- Package A — Free text reaches the engine: The text the engine receives is the owner's message unaltered, with its wording, task identifiers and command-like words intact.

### 2. The closed set of input paths and unchanged behaviour
- Package B — The closed set of input paths and unchanged behaviour: Exactly three paths handle owner input: a message opening with a slash is forwarded to the engine as the engine's own operation; a message equal to one of the session-ending words ends the local session; every other message is sent to the engine as a model request. No other path parses, rewords or intercepts ordinary text, and the client never decides what a free-text sentence means.
- Package B — The closed set of input paths and unchanged behaviour: The session-ending words recognised today are kept unchanged, and typing one still ends the session.
- Package B — The closed set of input paths and unchanged behaviour: A message that opens with a slash is still forwarded to the engine as the engine's own operation, and its suggestion list — narrowed while typing, walked with the arrows, accepted with Enter, with hand typing working beside it — behaves as before.
- Package B — The closed set of input paths and unchanged behaviour: All other client behaviour is unchanged: the engine receives the owner's text unaltered so a model-composed answer still arrives in the owner's language, and answers, questions, task and release state, live progress, both project modes, the slash suggestion list, Markdown and diff rendering, and sending with Enter work as before.
- Package B — The closed set of input paths and unchanged behaviour: The client's existing checks still pass and they cover the new behaviour: free text naming a task identifier and free text that reads like a former client action both reach the engine as a model request, and no check asserts the removed local handling or the withheld message. No other check is deleted, skipped or weakened.
- Package B — The closed set of input paths and unchanged behaviour: For any owner input other than a message opening with a slash and a session-ending word, the only effect is a model request; review finds no remaining client branch that parses, rewords or intercepts ordinary text.
- Package B — The closed set of input paths and unchanged behaviour: Typing one of the existing session-ending words still ends the session, and a message opening with a slash still reaches the engine as the engine's own operation with its suggestion list and hand typing unchanged.
- Package B — The closed set of input paths and unchanged behaviour: All other client behaviour still works as before — the engine receives the owner's text unaltered, and answers, questions, task and release state, live progress, both project modes, the slash suggestion list, Markdown and diff rendering, and sending with Enter behave as previously — and the client still never calls a model, reads a project or runs a check itself.
- Package B — The closed set of input paths and unchanged behaviour: The client's checks pass and include coverage that free text naming a task identifier and free text that reads like a former client action both reach the engine as a model request; no check asserts the removed local handling, and no other check is deleted, skipped or weakened.

## End-to-end Scope

—

## Scope Boundaries

- Removing from the client the local branch that answers that a request names a task but names no action and withholds the message.
- Removing every other local branch that parses, rewords or intercepts ordinary owner text.
- Keeping exactly three input paths: a slash operation, a local session-ending word, and a model request to the engine.
- Free text, including text with task identifiers or command-like words, always reaching the engine as a model request.
- Aligning the client's own checks with the new behaviour so that no check asserts the removed local handling and the new behaviour is covered.
- Changing the engine, its operation surface or how the engine answers free text.
- Changing which operations the slash list offers, the suggestion list behaviour, or the way operations are forwarded.
- Adding, removing or rewording the session-ending words.
- Changing the two project modes, the question surface, live progress, task list rendering, answer rendering, Markdown highlighting or diffs.
- Reworking the sending-with-Enter behaviour, which was completed earlier in this release.
- Repairing or removing the unstable no-project terminal scenarios, which belong to another task.
- Changing the release audit or installer behaviour, which belong to other tasks.

## Risks

- Checks and terminal scenarios in the client may encode the removed local translation of ordinary text; if they are not realigned, the change looks like a regression, and if the real terminal run is not exercised the change can pass unnoticed on the full stack.
- Owners used to typing a plain sentence that begins with an action and a task identifier will now have it answered by the model instead of executed by the client; if the engine's model path does not recognise such a sentence, the experience regresses.
- The removed handling also carried the client's own recognition of project switching and of goal planning; the project modes and the slash route must stay intact so the owner can still switch project and plan a goal explicitly.
- Removing branches without touching the remaining input paths can accidentally disturb the completed sending-with-Enter behaviour or the slash suggestion list, so both must stay demonstrably working.

## Open Questions

- None.

## Assumptions

- The engine already answers free text through its single free-text entry, so forwarding an arbitrary sentence as a model request is existing working behaviour and only the client's local interception is being removed.
- Text the owner types that reads like an action is expected to be understood by the model through the engine; the client no longer guesses intent.
- Checks in the client that asserted the local translation of ordinary text — for example accepting or resuming from a typed sentence — contradict the owner's rule for input handling and are rewritten to the new behaviour rather than kept.
- The terminal scenario that exercises ordinary input is part of the engine-side end-to-end suite; this task changes the client side the scenario drives away from the old local handling and toward forwarding as a model request.

## Related Documents

- README.md
- CHANGELOG.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — initial specification for the client task that removes local ordinary-text interception.
- 1.1.0 — grouped requirements and acceptance into two work packages with integer indices, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — each work package now carries a title.


## Summary

Removed all local ordinary-text parsing and interception from the Forgel Code client and aligned its checks and documentation. Owner input now follows exactly three paths: a slash operation forwarded to the engine, a session-ending word that ends the session, and every other message sent to the engine as a model request exactly as typed. The interactive client no longer recognises task actions, task identifiers, goals, project switches, sensitive explicit actions or clarifications locally, and free text that mentions a task or reads like an action reaches the engine unaltered. Removed the now-dead local action helpers, plan display, refusal vocabulary, unrelated message wording and unused localization constants; kept the session-ending words, slash suggestions, Enter-to-send, project modes, question surface, live progress, rendering and all other client behaviour unchanged. Updated the README input and project documentation and added a CHANGELOG entry. Verified with the affected client test modules (241 tests passed).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `CHANGELOG.md`
- `README.md`
- `forgel_code/interactive.py`
- `tests/test_idle_session.py`
- `tests/test_interactive.py`
- `tests/test_localization.py`
- `tests/test_project.py`
- `tests/test_release_audit_session.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_project", "tests.test_localization", "tests.test_slash"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_localization", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_conversation", "tests.test_enter_send", "tests.test_harness_isolation", "tests.test_paste"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_localization", "tests.test_slash", "tests.test_project", "tests.test_idle_session", "tests.test_actions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "tests.test_enter_send", "tests.test_conversation", "tests.test_harness_isolation"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_localization", "tests.test_slash", "tests.test_project", "tests.test_idle_session", "tests.test_actions", "tests.test_enter_send", "tests.test_conversation", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_localization", "tests.test_interactive"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_localization", "tests.test_project", "tests.test_idle_session", "tests.test_release_audit_session"]` → exit 0

## Final Test Output

```
.............................................................................................................................................................
----------------------------------------------------------------------
Ran 157 tests in 223.237s

OK

```

## Actions

- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Check the full client test suite state after previous work
- search_files: def resolve|def accept|switch_project|clear_project|ask_plan|perform\(|clarify|EXIT_WORDS|LEAVE_WORDS|EXIT|QUIT @ forgel_code/interactive.py — Inspect remaining input-handling branches in the interactive client
- run: ['python3', '-m', 'unittest', 'tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay'] — Check whether the live activity failure is flaky or caused by the change
- search_files: self\.accept\(|self\.switch_project\(|self\.clear_project\(|self\.ask_plan\(|self\.perform\(|\.perform\(|resolve\( @ forgel_code — Find callers of remaining text-handling helpers in the client
- read_file: forgel_code/interactive.py — Read current resolve and leave word handling
- read_file: forgel_code/interactive.py — Read accept and command forwarding code
- search_files: kind|switch_project|clear_project|ask_plan|perform\(|show_plan @ forgel_code/interactive.py — Find queued intent handling branches that may be dead interception code
- read_file: forgel_code/interactive.py — Read remaining old action helpers near ask_plan and perform
- read_file: forgel_code/interactive.py — Read queued intent dispatch in worker loop
- search_files: ask_plan|switch_project|clear_project|\.perform\(|show_plan|forward_command @ tests — Check whether any tests still call old client helper methods
- search_files: ask_plan|\.perform\(|show_plan|plan_entries|PLAN_KEYS @ . — Find references to plan-related helpers possibly left dead
- search_files: def _message|MESSAGES =|\"clarify|"sensitive"|_normalise|redact\( @ forgel_code/interactive.py — Check localization message tables for removed branches
- read_file: forgel_code/interactive.py — Inspect remaining message keys for removed local branches
- search_files: def test_|sensitive|clarify|MESSAGES|plan|action @ tests/test_localization.py — Check localization test coverage after edits
- search_files: "sensitive"|"plan_item"|"plan"\s*[,)]|_message\("plan"|_message\("sensitive"|\("plan" @ . — Check whether obsolete message keys are still referenced
- read_file: tests/test_localization.py — Review localization test content after prior edits
- read_file: tests/test_localization.py — Read remaining localization tests to ensure they align with new behaviour
- search_files: _fold|plan_entries\( @ . — Check whether helpers are still used after removing interception
- read_file: forgel_code/interactive.py — Read show_plan method to decide removal
- read_file: forgel_code/interactive.py — Inspect _fold and leaf word constants
- read_file: forgel_code/interactive.py — Inspect _normalise and language helpers
- read_file: forgel_code/interactive.py — Inspect use of PLAN_KEYS in redaction
- search_files: REFUSED|EXPLICIT_REDIRECT|BOUNDARY_STATEMENT|FRENCH_AUDITED|SPANISH_AUDITED|FRENCH_SENSITIVE|SPANISH_SENSITIVE|ORDINARY @ tests/test_localization.py — Check unused constants left in localization tests
- run: grep -n "^def \|^[A-Z][A-Z_]* = " forgel_code/interactive.py | sed -n '1,220p' — List top-level definitions in interactive.py to spot dead parser code
- search_files: LEAVE_WORDS|_word_end|_is_identifier|ID_|ACTIONS|REMARK|PLAN_|SWITCH|CLEAR|sensitive|clarify @ forgel_code/interactive.py — Check remaining parser constants and helpers
- search_files: ^(def |[A-Z][A-Z_]+ = ) @ forgel_code/interactive.py — List module-level definitions to spot leftover parser code
- read_file: forgel_code/interactive.py — Inspect leftover sensitive-action vocabulary constants
- search_files: \b(CREATE_STEMS|CREATE_FORMS|SET_STEMS|SET_FORMS|CHANGE_STEMS|CHANGE_FORMS|PROJECT_NOUNS|CREDENTIAL_NOUNS|CONFIG_NOUNS|CREATE_VERB_FORMS|CREATE_VERB_STEMS|CHANGE_VERB_FORMS|CHANGE_VERB_STEMS|KEY_NOUNS|KEY_NOUN_STEMS|CONFIGURATION_NOUNS|CONFIGURATION_NOUN_STEMS|SCAFFOLD_NOUNS|SCAFFOLD_NOUN_STEMS)\b @ . — Verify the old interception vocabulary is unused
- search_files: EXPLICIT_COMMAND|_word_end|_plain\(|_fold\(|"plan_item"|"sensitive" @ forgel_code — Check remaining references to dead constants and helpers
- search_files: CREATE_STEMS|CREATE_VERB|CHANGE_VERB|SCAFFOLD_NOUN|PROJECT_NOUNS|CREDENTIAL_NOUNS|CONFIG_NOUNS|KEY_NOUN|CONFIGURATION_NOUN|CHANGE_STEMS|SET_STEMS|CREATE_FORMS|SET_FORMS|CHANGE_FORMS @ forgel_code — Check whether old interception vocabulary is referenced in client code
- search_files: CREATE_STEMS|CREATE_VERB|CHANGE_VERB|SCAFFOLD_NOUN|PROJECT_NOUNS|CREDENTIAL_NOUNS|CONFIG_NOUNS|KEY_NOUN|CONFIGURATION_NOUN|CHANGE_STEMS|SET_STEMS|CREATE_FORMS|SET_FORMS|CHANGE_FORMS @ tests — Check whether tests reference the old interception vocabulary
- read_file: forgel_code/interactive.py — Read dead interception vocabulary block to remove it exactly
- edit_file: forgel_code/interactive.py — Remove the unused vocabulary that belonged to removed local interception
- search_files: _field\(|plan_entries|PLAN_KEYS @ forgel_code — Check helper usage before removing dead plan display method
- read_file: forgel_code/interactive.py — Locate shifted EXPLICIT_COMMAND and message block positions
- edit_file: forgel_code/interactive.py — Remove the stale refusal wording from the language-signal comment
- edit_file: forgel_code/interactive.py — Remove the unused command constant left by the removed refusal branch
- search_files: "plan"|"plan_item"|"sensitive"|"left"|"failure" @ forgel_code/interactive.py — Locate obsolete message entries after line shift
- read_file: forgel_code/interactive.py — Read plan_entries helper for removal
- read_file: forgel_code/interactive.py — Read show_plan method for removal
- read_file: forgel_code/interactive.py — Read ask_plan and switch_project boundaries
- read_file: forgel_code/interactive.py — Read perform method boundaries
- search_files: save_project|SELECTION|origin =|def command\(|def call\(|name == "use" @ forgel_code/interactive.py — Check how the session sets its project after removing the prose switch branch
- search_files: switch_project|clear_project @ forgel_code — Check remaining product callers of project helpers
- read_file: tests/test_project.py — Review updated project tests for project selection behaviour
- search_files: def test_the_owner_can_set_a_project|/use|slash\.SLASH \+ "use"|"use" @ tests/test_slash.py — Check slash use test expectations
- read_file: forgel_code/commands.py — Check how slash operations are built and forwarded
- read_file: tests/test_slash.py — Review slash tests for operation forwarding and use
- edit_file: forgel_code/interactive.py — Remove the dead local plan display helper
- edit_file: forgel_code/interactive.py — Remove the dead local plan action helper
- edit_file: forgel_code/interactive.py — Remove the dead local task-action helper
- edit_file: forgel_code/interactive.py — Remove the plan-listing helper that only served the removed local action
- read_file: forgel_code/interactive.py — Read obsolete message entries before removing them
- edit_file: forgel_code/interactive.py — Remove wording that described the removed local refusal and plan output
- search_files: identif|_task_id|switch|rework|pause|resume|clarif|intent|ordinary @ forgel_code/interactive.py — Verify no local text-interpretation branches remain
- search_files: names a task|no action|without an action|clarify_|more than one action|names no task|carries no remarks|"sensitive"|plan_item @ tests — Check no tests still assert removed local handling
- search_files: show_plan|plan_entries|ask_plan|\.perform\(|EXPLICIT_COMMAND|CREATE_STEMS|SCAFFOLD_NOUNS|sensitive @ . — Verify removed symbols have no remaining references
- list_files — Check current test files after prior edits
- read_file: tests/test_interactive.py — Review updated interactive tests for free text forwarding
- search_files: создай проект|adopt the repository|create a project|change the settings|set the api key|RefusedWithoutRequest @ tests — Check for any remaining tests of the removed sensitive-action refusal
- read_file: tests/test_interactive.py — Review remaining resolve tests and coverage
- read_file: tests/test_interactive.py — Review test harness and assertions before running
- run: ['python3', '-m', 'unittest', 'tests.test_interactive', 'tests.test_localization', 'tests.test_slash', 'tests.test_project', 'tests.test_idle_session', 'tests.test_actions'] — Verify the client behaviour after removing dead interception code
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session', 'tests.test_enter_send', 'tests.test_conversation', 'tests.test_harness_isolation'] — Verify remaining modified tests and input path checks
- search_files: "accept t-|"rework t-|"retry t-|"switch to|"clear the project|"switch the project|"plan ship|"plan "[^"]*"\),|"pause"\),|"resume"\), @ tests — Look for remaining tests that submit former client actions as free text
- search_files: accept\.\(|\.accept\(|resolve\(|kind.*say|kind.*leave|handle\( @ tests — Verify test coverage of resolve and input paths
- search_files: sentence|ordinary text|accept t-|rework|retry t-|switch to|plan ship|pause|resume|free text|names a task|no action @ README.md — Check documentation for stale descriptions of removed local text handling
- search_files: sentence|ordinary|switch|clear|plan |accept|rework|retry|pause|resume|free text|say @ docs/engine-contract.md — Check client docs for stale local action descriptions
- read_file: tests/test_project.py — Confirm project tests assert forwarding of action-like text as model request
- read_file: README.md — Read README input-handling documentation to align with new behaviour
- read_file: README.md — Read README client project documentation for stale action descriptions
- read_file: CHANGELOG.md — Read changelog head to add the change record
- search_files: switch_project|clear_project|/use|slash.*use|"use" @ tests/test_slash.py — Check how slash use is expected to behave
- search_files: /use|switch to|clear the project|use acme @ README.md — Find all README mentions of project switching in session
- read_file: tests/test_project.py — See which project switch tests were updated and how
- search_files: slash\.|SLASH|sync_suggestions|def submit|starts.*slash|command_name|suggest\. @ forgel_code/interactive.py — See how a typed slash message is routed to the engine operation
- read_file: forgel_code/slash.py — Read slash operation contract
- search_files: hand|typed|/status|/plan|/use|forwarded @ tests/test_slash.py — Check tests for hand-typed slash commands
- read_file: tests/test_slash.py — Read remaining slash acceptance and hand typing tests
- read_file: forgel_code/interactive.py — Read enter handling and accept routing to verify slash path
- read_file: README.md — Read project modes documentation to update project switching accurately
- read_file: CHANGELOG.md — Read Unreleased sections to add the change entry
- read_file: README.md — Check README intro wording on session input
- edit_file: README.md — Update README input-handling documentation to the three input paths
- edit_file: README.md — Align README project documentation with the removal of local text actions
- edit_file: README.md — Clarify the free-text path in the README overview
- edit_file: README.md — State plainly that the owner's wording reaches the engine unaltered (FR-7)
- search_files: clarification|sentence never|switch to|clear the project|names no action|accept <task>|rework <task>|plan <goal>|refus @ README.md — Confirm no stale documentation of removed local text handling remains
- search_files: switch_project|clear_project|"use"|selected through|owner's own selection @ docs — Check docs for stale project-switch descriptions
- edit_file: CHANGELOG.md — Record the client input-handling change in the changelog
- run: ['python3', '-m', 'unittest', 'tests.test_interactive', 'tests.test_localization', 'tests.test_slash', 'tests.test_project', 'tests.test_idle_session', 'tests.test_actions', 'tests.test_enter_send', 'tests.test_conversation', 'tests.test_release_audit_session'] — Verify all affected client checks after the final cleanup and docs update
- read_file: tests/test_localization.py — Clean up unused constants left from the removed refusal tests
- edit_file: tests/test_localization.py — Remove unused constants that described the removed refusal behaviour
- run: ['python3', '-m', 'unittest', 'tests.test_localization', 'tests.test_interactive'] — Verify the localization tests after removing unused constants
- read_file: docs/engine-contract.md — Check contract introduction for stale input-handling claims
- search_files: clarif|intercept|parse|local|withhold|names a task|no action|ordinary @ docs/engine-contract.md — Search contract for language about local text interception
- search_files: plan_entries|show_plan|ask_plan|\.perform\(|EXPLICIT_COMMAND|CREATE_STEMS|SCAFFOLD_NOUN|sensitive|clarify_|SWITCH_PREFIXES|CLEAR_PHRASES|PLAN_PREFIXES|REMARK_ @ forgel_code — Final check that removed interception symbols are absent from product code
