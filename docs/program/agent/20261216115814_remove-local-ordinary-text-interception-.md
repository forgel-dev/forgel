# Agent Run: Remove local ordinary-text interception in Forgel Code

- Task: `20261216115814_remove-local-ordinary-text-interception-`
- Status: `failed`
- Repository: `code`
- Steps: 81
- Finished: 2026-12-16T13:58:13+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 80
- Estimated input tokens (all calls): 12711748
- Provider input/output tokens: 11902003 / 74567
- Provider cache hit/miss tokens: 11736320 / 165683
- Estimated prompt at the end: 263106 tokens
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

model call failed: model request failed after 6 attempts: <urlopen error [Errno 8] nodename nor servname provided, or not known>

## Files Changed

This task's own work only; work another task recorded is not part of it.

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

## Final Test Output

```
not run
```

## Actions

- search_files: names a task|no action|without an action|action", |task identifier @ forgel_code — Locate the local ordinary-text interception branch in the client.
- list_files — See the client module list.
- search_files: def .*(intent|plan_input|interpret|classify|handle_input|submit|send_message)|clarify_action|clarify_several|kind.*action|session-ending|ending word|EXIT_WORDS|QUIT_WORDS @ forgel_code/interactive.py — Find the input interpretation functions and session-ending words.
- read_file: forgel_code/interactive.py — Read the local intercept message helpers.
- read_file: forgel_code/interactive.py — Read the local intent classification functions.
- search_files: resolve\(|CLEAR_PHRASES|SWITCH_PREFIXES|PLAN_EXACT|PLAN_PREFIXES|^ACTIONS|REMARK_LEADERS|REMARK_CONNECTORS|LEAVE_WORDS|"say"|_task_id|_remarks|_strip_leaders|_switch_key|_is_identifier @ forgel_code/interactive.py — Find all uses of resolve and the text parsing constants.
- read_file: forgel_code/interactive.py — Read the submit and work handling of intents.
- read_file: forgel_code/interactive.py — Read the intent work dispatch.
- search_files: accept\(|composer|slash|command\(|def dispatch|def forward_command|def perform|def switch_project|def clear_project|def ask_plan|def composed @ forgel_code/interactive.py — Trace how submitted text reaches accept and slash commands.
- read_file: forgel_code/interactive.py — Read submit/slash keyboard handling.
- read_file: forgel_code/interactive.py — Read action/project/plan handlers.
- search_files: resolve|clarify_|kind.*switch|kind.*plan|kind.*action|kind.*clear|kind.*say|kind.*command @ tests — Find tests covering the local resolution behaviour.
- search_files: SLASH|slash\. @ forgel_code/interactive.py — Find how typed slash messages are parsed and forwarded.
- read_file: tests/test_interactive.py — Read the existing resolve tests.
- read_file: forgel_code/slash.py — Read slash module to see the slash handling contract.
- search_files: "/|SLASH|slash|typed\(|forward_command|command.*name @ tests/test_slash.py — Understand expected typed slash path.
- read_file: forgel_code/commands.py — Read commands module for forwarding.
- read_file: tests/test_slash.py — Read slash session tests to understand typed slash forwarding.
- search_files: clarify_|CLEAR_PHRASES|SWITCH_PREFIXES|PLAN_PREFIXES|PLAN_EXACT|\bACTIONS\b|REMARK_|_task_id|_remarks|_strip_leaders|_switch_key|_is_identifier|ID_STOPWORDS|ID_ALPHABET|ID_SEPARATORS|ID_SEPARATORS|switch_project|clear_project|ask_plan|\bperform\(|forward_command @ . — Find all references to local parsing symbols across the repository.
- search_files: interactive\.resolve|"kind": "(switch|clear|plan|action)"|kind.*==.*"(switch|clear|plan|action)"|resolve\( @ tests — Find tests that depend on local intent kinds.
- search_files: CLEAR_PHRASES|SWITCH_PREFIXES|PLAN_PREFIXES|PLAN_EXACT|REMARK_CONNECTORS|REMARK_LEADERS|ID_STOPWORDS|ID_ALPHABET|ID_SEPARATORS|_switch_key|_strip_leaders|_remarks|_task_id|_is_identifier|clarify_several|clarify_action|clarify_task|clarify_remarks|clarify_project|sensitive @ forgel_code/interactive.py — Find definitions and uses of the text parsing helpers and constants.
- search_files: CLEAR_PHRASES|SWITCH_PREFIXES|PLAN_PREFIXES|PLAN_EXACT|REMARK_|ID_STOPWORDS|ID_ALPHABET|ID_SEPARATORS|_switch_key|_strip_leaders|_remarks|_task_id|_is_identifier|clarify_|switch_project|clear_project|ask_plan|\bperform\b|kind.*switch|kind.*clear|kind.*plan|kind.*action @ tests — Find test references to the removed parsing helpers and behaviours.
- search_files: switch_project|clear_project|ask_plan|\bperform\b|forward_command|"action"|"switch"|"clear"|"plan" @ forgel_code — Find client code using intent kinds and action methods.
- search_files: CLEAR_PHRASES|SWITCH_PREFIXES|PLAN_PREFIXES|PLAN_EXACT|REMARK_|ID_STOPWORDS|ID_ALPHABET|ID_SEPARATORS @ forgel_code/interactive.py — Locate constant definitions and uses.
- search_files: _switch_key|_strip_leaders|_remarks|_task_id|_is_identifier @ tests — Find tests using parsing helpers.
- search_files: switch_project|clear_project|ask_plan|perform\(|forward_command @ tests — Find tests using the client action methods.
- search_files: clarify_|"clarify" @ tests — Find tests expecting clarification responses.
- search_files: switch to|use no project|accept t-|rework t-|retry t-|pause|resume|plan |спланируй|составь план|для задачи|принять|переключ @ tests — Find tests exercising ordinary text actions and project switch.
- search_files: task_calls|task_calls\( @ tests — Trace tests that assert engine task action calls.
- read_file: forgel_code/interactive.py — Read constants and parsing tables to determine what belongs to local ordinary-text handling.
- search_files: CREATE_STEMS|CREATE_FORMS|SET_STEMS|SET_FORMS|CHANGE_STEMS|CHANGE_FORMS|PROJECT_NOUNS|CREDENTIAL_NOUNS|CONFIG_NOUNS|CREATE_VERB_FORMS|CREATE_VERB_STEMS|CHANGE_VERB_FORMS|CHANGE_VERB_STEMS|KEY_NOUNS|KEY_NOUN_STEMS|CONFIGURATION_NOUNS|CONFIGURATION_NOUN_STEMS|SCAFFOLD_NOUNS|SCAFFOLD_NOUN_STEMS|DIGITS @ forgel_code/interactive.py — Identify the sensitive-request detection tables that are part of text parsing.
- search_files: sensitive|CREATE_STEMS|CREATE_VERB|CHANGE_VERB|SCAFFOLD_NOUN|SECRET_WORDS|secret_request|sensitive_request @ forgel_code/interactive.py — Find the sensitive text detection function and its call sites.
- search_files: _sensitive|sensitive @ forgel_code/interactive.py — Find sensitive function references.
- read_file: forgel_code/interactive.py — Read the sensitive request detection section.
- search_files: SENSITIVE|Mentions|sensitive_words|_mentions|secret_label|SECRET_STEMS|SECRET_WORDS @ forgel_code/interactive.py — Find all code tied to sensitive text detection.
- search_files: _normalise\(|def _normalise|def _plain @ forgel_code/interactive.py — Check shared normalisation helpers used by redaction and parsing.
- bash: grep -rn "CREATE_STEMS\|CREATE_VERB_FORMS\|SCAFFOLD_NOUNS\|FRENCH_WORDS\|SPANISH_WORDS\|EXPLICIT_COMMAND" forgel_code tests | head -50 — Check whether dead sensitive-detection tables are referenced anywhere.
- bash: grep -n "def resolve\|resolve(" tests/*.py — List all test uses of interactive.resolve.
- bash: grep -rn "clarify\|more than one action\|names a task\|no action\|names no task\|carries no remarks" tests/*.py — Find tests asserting local clarification branches.
- search_files: CREATE_STEMS|CREATE_VERB_FORMS|SCAFFOLD_NOUNS|EXPLICIT_COMMAND @ . — Check references to sensitive-detection tables.
- search_files: interactive\.resolve @ tests — List all test uses of resolve.
- search_files: more than one action|names a task|names no task|carries no remarks|no action @ tests — Find tests asserting clarification messages.
- search_files: "sensitive"|clarify_several|clarify_task|clarify_action|clarify_remarks|clarify_project @ tests — Find tests referencing clarification or sensitive message keys.
- search_files: sensitive|EXPLICIT_COMMAND|FRENCH_WORDS|SPANISH_WORDS @ forgel_code — Check usage of sensitive detection constants in client code.
- search_files: sensitive|adopt the repository|set the secret|change the configuration|create a project @ tests — Find tests around sensitive phrases and language detection.
- read_file: tests/test_localization.py — Read localization tests around sensitive phrases and language words.
- read_file: tests/test_localization.py — Read localization resolve test.
- read_file: tests/test_interactive.py — Read the interactive test harness and action-related tests.
- read_file: tests/test_localization.py — Read language tests to see if sensitive-added words are relied upon.
- search_files: show_plan|ask_plan|clear_project|perform\(|resolve_active_project|save_project|origin = @ forgel_code — Find client methods tied to intent kinds.
- search_files: show_plan|ask_plan|clear_project|perform\(|session\.work|work\(\{ @ tests — Find tests directly exercising plan/clear/action methods or work intents.
- search_files: interactive\.MESSAGES|MESSAGES\[|clarify_several|sensitive @ tests — Find tests referencing message keys.
- read_file: tests/test_project.py — Read project tests relying on switch/action text.
- search_files: "switch|"accept |"rework |"retry |"plan |"pause"|"resume"|"clear the|"use no|"no project"|"without a project" @ tests — Find tests passing ordinary text that used local actions.
- search_files: clear_project|clear project|clear-project|without a project|no project|switch_project|save_project @ forgel_code — Check client CLI/session support for project clearing and switching.
- read_file: forgel_code/cli.py — Read CLI surface for project operations.
- read_file: forgel_code/session.py — Read session store clear/switch semantics.
- read_file: tests/test_project.py — Read tests for clearing project and further switch behaviour.
- search_files: def use|"use"|--use|use\b @ docs/engine-contract.md — Check the engine contract for the use operation and project clearing.
- read_file: tests/test_work_as_it_moves.py — See how a test uses switch_project directly.
- read_file: tests/test_work_section.py — See how a test uses switch_project directly.
- read_file: docs/engine-contract.md — Read engine use and session contract details.
- read_file: tests/test_interactive.py — Read end of interactive tests.
- read_file: tests/test_project.py — Read PlaceCase session harness.
- read_file: tests/test_interactive.py — Check ThinClient source checks and imports tests.
- read_file: tests/test_localization.py — Read localization stub engine to understand session behavior.
- read_file: tests/test_localization.py — Read remaining localization tests.
- search_files: "plan:"|plan_title|show_plan|plan_item @ tests — Check tests around plan display.
- search_files: MESSAGES\[|_message\("plan"|_message\("clarify|plan_entries|def plan_entries @ forgel_code/interactive.py — Check plan message/rendering references in interactive.py.
- search_files: \bDIGITS\b|ID_SEPARATORS|ID_ALPHABET @ forgel_code/interactive.py — Confirm identifier helpers are only used by the local parser.
- search_files: \bACTIONS\b|SWITCH_PREFIXES|CLEAR_PHRASES|PLAN_PREFIXES|PLAN_EXACT|REMARK_|ID_STOPWORDS @ forgel_code — Confirm parser tables have no other users.
- edit_file: forgel_code/interactive.py — Remove identifier character tables used only by local ordinary-text parsing.
- edit_file: forgel_code/interactive.py — Remove local action-word matching table.
- edit_file: forgel_code/interactive.py — Remove local project-switch, clear, plan and task-action text tables.
- edit_file: forgel_code/interactive.py — Reduce resolve to the session-ending word and the model request paths only.
- search_files: "clarify_|"sensitive"|"left" @ forgel_code/interactive.py — Locate the removed clarification message entries.
- read_file: forgel_code/interactive.py — Read clarify message block for removal.
- edit_file: forgel_code/interactive.py — Remove clarification messages that only served the removed local interpreter.
- edit_file: forgel_code/interactive.py — Remove the local clarification reply branch from input acceptance.
- edit_file: forgel_code/interactive.py — Remove the local action, project-switch, clear and plan dispatch branches.
- run: ['python3', '-m', 'unittest', 'tests.test_interactive', 'tests.test_project', 'tests.test_localization', 'tests.test_slash'] — See which existing client tests asserted the removed local handling.
- read_file: tests/test_actions.py — Check whether action tests rely on ordinary text or direct methods.
- search_files: type_line\(|type\(|run_session\(\[|handle\(|submit\(|accept\( @ tests — Survey how tests feed input to sessions.
- search_files: "use [^"]*\\n"|"resume\\n"|"pause\\n"|"accept |"rework |"retry |"plan |"switch |"switch the project|"clear the project|"clear project @ tests — Find remaining tests that feed ordinary action-like text.
- search_files: type_line\(|\.type\("use|\.type\("resume|\.type\("pause @ tests/test_idle_session.py — Read idle session tests using action-like text.
- search_files: type_line\("resume"\)|type_line\("pause"\)|type_line\("use @ tests/test_release_audit_session.py — Read release audit session tests using resume text.
- read_file: tests/test_release_audit_session.py — Read release audit session resume/project tests.
- search_files: def type_line|class .*Session|def open\( @ tests/test_release_audit_session.py — Read the test harness for typing lines in a real terminal session.
- read_file: tests/test_idle_session.py — Read idle session tests with use/resume input.
- read_file: tests/test_release_audit_session.py — Read TerminalSession typing and interaction details.
- search_files: command == "use"|"use" @ tests/delivery_engine.py — Check how the delivery engine handles the use command.
- search_files: type_line\("use|type_line\("resume|type_line\("pause|type_line\("accept|type_line\("rework|type_line\("retry|type_line\("plan|type_line\("switch|type_line\("clear @ tests/test_release_audit_session.py — Find all action-like typed lines in release audit session tests.
- read_file: tests/delivery_engine.py — Read delivery engine use and resume handling.
- read_file: tests/test_release_audit_session.py — Read the other selected-project release audit test.
- search_files: your own selection @ tests — Find tests asserting the owner-selected project origin.
- search_files: test_*selected_project|selected through|selects the project|type_line\("use @ tests/test_release_audit_session.py — Find release audit tests tied to interactive project switch.
- search_files: DELIVERY_FOLDER_PROJECT|terminal_env|def start_session|def fresh\( @ tests/test_release_audit_session.py — See how tests configure folder project and session environment.
- read_file: tests/test_release_audit_session.py — Read module docstring and setup for release audit session tests.
- read_file: tests/test_idle_session.py — Read idle session test harness to see how session is built and input fed.
- read_file: tests/test_idle_session.py — Read idle session stub engine and state.
- search_files: is_tty|class .*Terminal|def read\(|Key\("newline"|decode_line|splitlines @ forgel_code — Understand non-tty line decoding and key dispatch for slash input tests.
- read_file: forgel_code/terminal.py — Read terminal input handling.
- read_file: forgel_code/interactive.py — Read session init and project resolution to see how switch_project interacts with run start.
- search_files: def __init__|def resolve_active_project|def project_line|self.project =|self.origin = @ forgel_code/interactive.py — Inspect project state fields and origin handling.
- search_files: InteractiveSession\(|session\.|\.handle\( @ tests/test_project.py — See how project tests create and access sessions.
- search_files: InteractiveSession\( @ tests/test_interactive.py — See how interactive tests access sessions directly.
- search_files: def refresh|def read_state|def sync_work|def call\(|def engine_read @ forgel_code/interactive.py — See session methods that read state after a project switch.
- read_file: forgel_code/interactive.py — Read refresh and state read helpers for test setup.
- read_file: forgel_code/interactive.py — Read sync_work and call helpers.
- read_file: forgel_code/interactive.py — Read InteractiveSession constructor fields.
- read_file: forgel_code/interactive.py — Read remaining session constructor fields including engine readiness.
- search_files: \["task", "accept"|\["task", "reject"|\["task", "retry"|\["plan", "--goal"|\["use", |\["pause", "--json"\]|\["resume", "--json"\] @ tests — Find all tests expecting former local action commands in the engine argv.
- search_files: switch the project|switch to |clear the project|clear project|plan ship|accept t-|rework t-|retry t-|"use acme|"resume\\n|"pause\\n @ tests — Find all test inputs that relied on local ordinary-text actions.
- edit_file: tests/test_interactive.py — Align the former local plan test with the model-request path.
- edit_file: tests/test_interactive.py — Rewrite action and project-switch tests for the new input paths.
- edit_file: tests/test_interactive.py — Use the logged text argument directly in the rewritten test.
- edit_file: tests/test_interactive.py — Drive the failure-framing tests through the slash operation path.
- edit_file: tests/test_interactive.py — Rewrite the clarification tests to assert forwarding instead of local replies.
- edit_file: tests/test_interactive.py — Rewrite resolve tests to assert only session-ending words and free text.
- edit_file: tests/test_interactive.py — Keep the sensitive-phrase test aligned with unaltered model forwarding.
- edit_file: tests/test_localization.py — Keep the localization sensitive-request check aligned with unaltered forwarding.
- read_file: tests/test_project.py — Check test_project imports.
- read_file: tests/test_project.py — Read PlaceCase run_session helper for adding direct session helper.
- edit_file: tests/test_project.py — Add a direct session helper for tests that drive the remaining project operations.
- edit_file: tests/test_project.py — Exercise pause and resume through the slash operation path.
- edit_file: tests/test_project.py — Drive project-switch behaviour through the remaining switch operation instead of ordinary text.
- search_files: def show_daemon_messages|def state_snapshot|def remember_daemon_messages|messages @ forgel_code/interactive.py — Understand how daemon messages are read and shown for direct-session tests.
- read_file: forgel_code/interactive.py — Read state_snapshot and message filtering logic.
- read_file: forgel_code/interactive.py — Read state_snapshot details.
- read_file: tests/test_project.py — Read project stub engine behaviour for messages and state.
- edit_file: tests/test_project.py — Drive project clearing and selection tests through the remaining session operations.
- edit_file: tests/test_project.py — Keep message-mode clearing coverage through direct session operations.
- edit_file: tests/test_project.py — Keep the no-project message attribution coverage through direct clearing.
- edit_file: tests/test_idle_session.py — Use the remaining project operation and slash resume in the leaving test.
- edit_file: tests/test_idle_session.py — Use the slash resume operation in the refused-command leaving test.
- read_file: tests/test_release_audit_session.py — Read the message-mode section of the whole-session proof.
- read_file: tests/test_release_audit_session.py — Read the end of the whole-session proof.
- read_file: tests/test_release_audit_session.py — Read InstalledCase terminal_environment and start_session.
- read_file: tests/delivery_engine.py — Read delivery engine say behavior and logs.
- search_files: def say|command == "say"|DELIVERY_SAY_LOG|Understood @ tests/delivery_engine.py — Locate the say handler in the delivery engine stub.
- search_files: def starts\(|say_log|def flat\( @ tests/test_release_audit_session.py — See how the proof reads logged say requests.
- read_file: tests/test_release_audit_session.py — Read live-progress test fully to adapt its session setup.
- read_file: tests/test_release_audit_session.py — Read helper methods starts/records for whole-session assertions.
- edit_file: tests/test_release_audit_session.py — Update the session proof description to the remaining project-selection path.
- edit_file: tests/test_release_audit_session.py — Keep the project-mode description accurate under the new input rules.
- edit_file: tests/test_release_audit_session.py — Use the folder project and explicit slash resume in the session proof.
- edit_file: tests/test_release_audit_session.py — Use the folder project and slash resume for the refused-resume proof.
- edit_file: tests/test_release_audit_session.py — Use the folder project and slash resume for the leaving proof.
- edit_file: tests/test_release_audit_session.py — Use the slash resume operation in the no-project session.
- edit_file: tests/test_release_audit_session.py — Start the live-progress session in its project without local ordinary-text switching.
- edit_file: tests/test_release_audit_session.py — Verify on the real terminal that project-like ordinary text is a model request.
- run: ['python3', '-m', 'unittest', 'tests.test_interactive', 'tests.test_localization', 'tests.test_slash'] — Verify rewritten client tests and unchanged slash behaviour.
- run: ['python3', '-m', 'unittest', 'tests.test_project'] — Verify project-mode tests after adapting them to the remaining project operations.
- run: ['python3', '-m', 'unittest', 'tests.test_idle_session'] — Verify idle and leaving session tests with slash resume and direct project selection.
- search_files: ^class |def test_a_session_in_a_selected_project|def test_the_running_work|def test_the_project_modes @ tests/test_release_audit_session.py — Find class names to run the changed long-session tests individually.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project'] — Verify the adapted real-terminal resume proof.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live'] — Verify the adapted live-progress real-terminal proof.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message'] — Verify the adapted project-mode real-terminal proof.
- search_files: submit\("[^"]*(accept|rework|retry|pause|resume|plan|switch|clear|use ) @ tests — Check remaining direct submissions for action-like text expectations.
- search_files: type_line\("(accept|rework|retry|pause|resume|plan|switch|clear|use )|\.type\("(accept|rework|retry|pause|resume|plan|switch|clear|use ) @ tests — Check remaining typed action-like inputs in tests.
- search_files: run_session\(\[[^\]]*(accept|rework|retry|pause|resume|plan|switch|clear|use ) @ tests — Check remaining run_session calls with action-like text.
- search_files: clarify_several|clarify_task|clarify_action|clarify_remarks|clarify_project|SWITCH_PREFIXES|CLEAR_PHRASES|PLAN_PREFIXES|PLAN_EXACT|REMARK_CONNECTORS|REMARK_LEADERS|ID_STOPWORDS|ID_ALPHABET|ID_SEPARATORS|_task_id|_remarks|_switch_key|_strip_leaders @ . — Confirm no references to removed interpreter symbols remain.
- search_files: kind.*(switch|clear|plan|action|clarify)|"(switch|clear|plan|action|clarify)" @ forgel_code — Check client for remaining local intent kinds.
- read_file: forgel_code/interactive.py — Review final resolve implementation and surrounding helpers.
- search_files: def resolve\(|def accept\(|kind == "|def _work|def show_plan|def ask_plan|def clear_project|def perform @ forgel_code/interactive.py — Review remaining intent handling in the client.
- search_files: more than one action|names a task|no action|names no task|carries no remarks|clarify_|\["task", "accept"|\["plan", "--goal" @ tests — Confirm no check still asserts the removed local handling.
- search_files: switch the project|clear the project|plan ship|accept t-|rework t-|retry t-|"use acme"|"resume"|"pause" @ tests — Review remaining ordinary-text action mentions in tests.
- run: ['python3', '-m', 'unittest', 'tests.test_conversation', 'tests.test_enter_send', 'tests.test_harness_isolation', 'tests.test_paste'] — Check adjacent interactive-session tests that could depend on input paths.
- search_files: plan_entries|PLAN_KEYS|"plan"|plan_item|show_plan|ask_plan|perform\(|clear_project @ forgel_code/interactive.py — Assess whether plan rendering and action helpers are still referenced.
- search_files: plan_entries|PLAN_KEYS|show_plan|ask_plan|perform\(|clear_project @ tests — Check test references to those helpers before deciding on removal.
- read_file: forgel_code/interactive.py — Review final resolve implementation.
- read_file: forgel_code/interactive.py — Review accept input path logic after removing clarify branch.
- read_file: forgel_code/interactive.py — Review work dispatch after removing local action branches.
- search_files: names a task|no action|clarify|switch to|switch the project|clear the project|plan ship|accept t-|rework t-|retry t-|ordinary text|free text|typing a sentence|action from a sentence|vary sentence @ . — Check client documentation for statements about the removed local text handling.
- search_files: sentence|phrase|action|switch|clear|plan @ README.md — Review README client behaviour statements for local text handling.
- search_files: sentence|phrase|ordinary|clarify|switch|use  @ docs/engine-contract.md — Review client/engine contract documentation for local text handling.
- read_file: README.md — Read README section describing session input handling.
- read_file: README.md — Read README project-mode section mentioning switch and clear.
- read_file: CHANGELOG.md — Read CHANGELOG top to see unreleased section format.
