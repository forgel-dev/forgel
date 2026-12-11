# Agent Run: Report pending agent questions in the engine session state

- Task: `20261211134716_report-pending-agent-questions-in-the-en`
- Status: `done`
- Repository: `main`
- Steps: 46
- Finished: 2026-12-11T14:19:30+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The engine already keeps a record of the questions its agents pose and of the owner's answers; this task reports that record rather than creating it.
- A question that offers one choice also accepts the owner's own typed answer, so its reported form is 'one option or free text', not 'one option only'.
- A question that accepts several choices also accepts the owner's own typed answer alongside the selected options.
- A free-text-only question offers no options at all.
- The order in which waiting questions are listed is not prescribed; only their presence and content are.
- The session already knows whether a project is selected; this task adds the questions, not the project selection.
- An answer counts as recorded when the engine records it, whichever surface the owner used to give it.
- Question text is reported as the asking agent wrote it, without translation or rewriting.
- The full-stack proof of the product's user experience is produced once for the whole change set; this task's own proof is the repository checks plus a reading of the documentation text.
- The answer form is reported through the existing question payload fields (offered options, multi_select, free_text); no new field was introduced, and a question with no options is the free-text-only form.
- The free-text-only check stores such a question record directly, because the engine's ask path requires at least one option and changing how agents pose questions is out of scope; the check exercises the real question store reader and the real session command.
- Repeated 'looks' at the session state are repeated `forgel session --json` calls, which do no work; question order follows the order they were asked, which the requirements leave open.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 46
- Estimated input tokens (all calls): 3441087
- Provider input/output tokens: 4251737 / 34005
- Provider cache hit/miss tokens: 4172288 / 79449
- Estimated prompt at the end: 98573 tokens
- State: not needed

## Specification (`docs/program/specs/20261211134716_report-pending-agent-questions-in-the-en.md`)

# Task Spec: Report pending agent questions in the engine session state

## Document Information

| Field | Value |
|-------|-------|
| Feature | Report pending agent questions in the engine session state |
| Project | — |
| Task | `20261211134716_report-pending-agent-questions-in-the-en` |
| Plan | `20261210101435_make-the-forgel-code-terminal-client-red` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-11T13:47:16+00:00 |
| Source | Plan `20261210101435_make-the-forgel-code-terminal-client-red` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine records the questions a project's agents are waiting on, but the state a client reads for a session does not carry them. A client therefore cannot show the owner who is asking what, which choices exist, or that a decision is outstanding, and a session that is doing nothing gives no sign that agents are blocked on the owner. The user-facing documentation describing the session state also does not say what it reports about waiting questions, so the text and the engine cannot be checked against each other.

**Outcome:** The state reported for a session carries every question waiting for the owner's decision in that session's project, each with its identifier, the asking agent, the question text and its answer form, together with the offered choices where the form offers them. Waiting questions stay reported on every look for as long as no answer is recorded, including while the session sits idle, and a question stops being reported once the owner's answer is recorded. With no project selected the reported state carries no questions. The user-facing documentation describing the session state states exactly this behaviour and matches what the engine really reports.

## Product Intent

A client reading the session state can show the owner the questions a project's agents are waiting on and carry the owner's answer back, so agent decisions reach the owner through the same surface the client already reads.

## User Experience

The owner opens the client on a project in which an agent needs a decision and sees the waiting questions with who is asking, what is asked, and the choices or the free-text form available. The owner answers, and on the next look that question is gone while the others remain. With no project selected no questions appear, and a session that is doing nothing still shows what is outstanding.

## Roadmap

—

## Goals

- A client reading the session state has enough to show who asks what, with which choices, without asking the engine anything else.
- Outstanding agent decisions stay visible to the owner even when the session does nothing.
- An answered question leaves the reported set, so a client never presents a settled decision as outstanding.
- No selected project means no questions, so one project's decisions are never attributed to another.
- The documentation covering the session state and the engine's real reporting say the same thing.

## Non-Goals

- Building, restyling or changing the interactive client's rendering, keyboard handling, question layout or answer entry.
- Designing or changing how an agent poses a question, how access to the question mechanism is granted, or how the owner's answer is recorded, beyond reading them.
- Presenting deployment, staging or compliance approvals as agent questions.
- Pushing, notifying or streaming questions by any route other than the reported session state.
- Changing the other content the session state already reports.
- Any automated check of any kind that reads documentation text; documentation correctness is judged by review.
- Any publishing or release step.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A universal agent question mechanism exists: predefined options plus a free-text answer, several questions presented as a list, and access granted only to agents that need it. | docs/program/decisions.md, D-044 (owner message, item 3) |
| — | The client renders questions as options with a choose-or-type-your-own answer, like Claude Code. | docs/program/decisions.md, D-045 (owner message, item 3) |
| — | A separate multi-select variant with a checkbox interface and a free-text form is required. | docs/program/decisions.md, D-046 (owner message, item 3) |
| — | The client is a thin UI over the engine; model access, the sandbox, checks, review and approval stay in the engine. | docs/program/decisions.md, D-002 (owner, 2026-11-16 18:31) |
| — | Every client-facing operation returns a single answer in one stable form, and the active project is held as an engine-side session with a default key. | docs/program/decisions.md, D-007 (owner accepted the proposal, 2026-11-16 18:34) |
| — | Tests that read documentation text are forbidden, because such tests were written before those rules and make the process loop; correctness of documentation is judged by reading it. | docs/program/decisions.md, D-023 (owner message about the documentation test) |

## Functional Requirements

- **FR-1**: Every question of the session's project that is waiting for the owner's decision appears in the state reported for that session, each with an identifier unique within the project and stable for as long as the question waits, the agent that asked it, the question text and its answer form.
- **FR-2**: The reported answer form tells three cases apart: free text only; exactly one of the offered options or a free-text answer; and any number of the offered options together with a free-text answer.
- **FR-3**: When the answer form offers options, the reported question carries them, each with its label and, where the asking agent supplied one, its description, in the order the asking agent offered them.
- **FR-4**: A waiting question stays reported on every later look for as long as no answer is recorded for it, including looks taken while the session sits idle and makes no progress.
- **FR-5**: Once the owner's answer for a question is recorded, that question is no longer reported, while other waiting questions of the same project continue to be reported.
- **FR-6**: A question waiting in another project is never reported in the state of this session's project, whatever its identifier, its text or its asking agent.
- **FR-7**: When no project is selected for the session, the reported state carries no questions at all, even while questions wait in projects.
- **FR-8**: The user-facing documentation that covers the session state says that the state reports the session project's waiting questions with their identifier, asking agent, question text, answer form and offered options; that they are reported while they wait, including while the session is idle; that a question stops being reported once the owner's answer is recorded; and that no selected project means no questions; and the text agrees with what the engine really reports.

## User Stories

- As the owner, I want the state reported for my project's session to list the questions its agents are waiting on so that a client can show them without any other channel.
- As the owner, I want each waiting question to tell me who is asking and which choices exist so that I can decide without asking back.
- As the owner, I want a question to disappear once I have answered it so that I never wonder whether my decision arrived.
- As the owner, I want outstanding questions to stay visible while the session does nothing so that a quiet session does not look like progress.
- As the owner, I want no questions reported when I have selected no project so that one project's decisions are never shown as another's.
- As a reader of the project's documentation, I want the description of what the session state reports about questions to match reality.

## Acceptance Criteria

- **AC-1**: With one question waiting in the session's project, a look at the reported state shows that question with an identifier, the asking agent, the question text and its answer form, and the identifier is unchanged on a later look while the question still waits. Judged by the repository checks.
- **AC-2**: A free-text-only question, a question offering one option or free text, and a question offering several options are reported distinguishably, and a question accepting several answers is never reported as accepting one. Judged by the repository checks.
- **AC-3**: A question offering options reports each of them with its label in the offered order, shows a description only where one was supplied, and a free-text-only question reports no options. Judged by the repository checks.
- **AC-4**: Repeated looks at the reported state, including looks taken while the session sits idle and progresses nothing, keep reporting the same waiting question until an answer is recorded. Judged by the repository checks.
- **AC-5**: After the owner's answer for one of two waiting questions is recorded, the next look reports the second question and no longer reports the answered one. Judged by the repository checks.
- **AC-6**: While questions wait in two different projects, a look at the session of one of them reports only that project's questions. Judged by the repository checks.
- **AC-7**: With no project selected, the reported state carries no questions while questions wait in projects. Judged by the repository checks.
- **AC-8**: The documentation covering the session state sets out the reported questions, their answer forms and offered options, that they persist while waiting, that they disappear once answered, and that no selected project means none; a reader comparing the text with a real look at the reported state finds them consistent. Judged by review.

## Work Packages

### 1. A waiting question and its content become visible to a client
- Every question of the session's project that is waiting for the owner's decision appears in the state reported for that session, each with an identifier unique within the project and stable for as long as the question waits, the agent that asked it, the question text and its answer form.
- The reported answer form tells three cases apart: free text only; exactly one of the offered options or a free-text answer; and any number of the offered options together with a free-text answer.
- When the answer form offers options, the reported question carries them, each with its label and, where the asking agent supplied one, its description, in the order the asking agent offered them.
- With one question waiting in the session's project, a look at the reported state shows that question with an identifier, the asking agent, the question text and its answer form, and the identifier is unchanged on a later look while the question still waits. Judged by the repository checks.
- A free-text-only question, a question offering one option or free text, and a question offering several options are reported distinguishably, and a question accepting several answers is never reported as accepting one. Judged by the repository checks.
- A question offering options reports each of them with its label in the offered order, shows a description only where one was supplied, and a free-text-only question reports no options. Judged by the repository checks.

### 2. Questions persist while waiting and disappear once answered
- A waiting question stays reported on every later look for as long as no answer is recorded for it, including looks taken while the session sits idle and makes no progress.
- Once the owner's answer for a question is recorded, that question is no longer reported, while other waiting questions of the same project continue to be reported.
- Repeated looks at the reported state, including looks taken while the session sits idle and progresses nothing, keep reporting the same waiting question until an answer is recorded. Judged by the repository checks.
- After the owner's answer for one of two waiting questions is recorded, the next look reports the second question and no longer reports the answered one. Judged by the repository checks.

### 3. Questions belong to one project or to none
- A question waiting in another project is never reported in the state of this session's project, whatever its identifier, its text or its asking agent.
- When no project is selected for the session, the reported state carries no questions at all, even while questions wait in projects.
- While questions wait in two different projects, a look at the session of one of them reports only that project's questions. Judged by the repository checks.
- With no project selected, the reported state carries no questions while questions wait in projects. Judged by the repository checks.

### 4. Documentation states what the engine really reports
- The user-facing documentation that covers the session state says that the state reports the session project's waiting questions with their identifier, asking agent, question text, answer form and offered options; that they are reported while they wait, including while the session is idle; that a question stops being reported once the owner's answer is recorded; and that no selected project means no questions; and the text agrees with what the engine really reports.
- The documentation covering the session state sets out the reported questions, their answer forms and offered options, that they persist while waiting, that they disappear once answered, and that no selected project means none; a reader comparing the text with a real look at the reported state finds them consistent. Judged by review.

## End-to-end Scope

—

## Scope Boundaries

- Reporting the waiting questions of the session's project in the state a session reports.
- Each reported question carrying a stable identifier, the asking agent, the question text and the answer form.
- Reporting the offered choices with their labels, and their descriptions where the asking agent supplied them.
- Distinguishing free-text-only, one-option-or-free-text, and several-options answer forms.
- Keeping waiting questions reported on every look while no answer is recorded, including while the session is idle.
- Dropping a question once the owner's answer for it is recorded.
- Reporting no questions when no project is selected.
- Describing this behaviour in the user-facing documentation that covers the session state, consistent with what the engine reports.
- Building, restyling or changing the interactive client's rendering, keyboard handling, question layout or answer entry.
- Designing or changing how an agent poses a question, how access to the question mechanism is granted, or how the owner's answer is recorded, beyond reading them.
- Presenting deployment, staging or compliance approvals as agent questions.
- Pushing, notifying or streaming questions by any route other than the reported session state.
- Changing the other content the session state already reports.
- Any automated check of any kind that reads documentation text; documentation correctness is judged by review.
- Any publishing or release step.

## Risks

- If the engine does not yet keep a record of agent questions and the owner's answers, the reported behaviour cannot be exercised at all, and producing a look-alike record instead would not prove it.
- A question posed before the session's project changed may be attributed to the wrong project, so it either vanishes or leaks into another project's reported state.
- Deployment, staging or compliance approvals could be mistaken for agent questions and reported as such, mixing a product decision with a release approval.
- The owner-visible result in the terminal depends on the client's own work; this task alone does not put a question on the client's screen.
- Documentation written before the reported content settles can drift from the engine, and only reading can catch that.
- A look taken while an answer is being recorded could report a question that is about to disappear, or hide one that is still waiting; the reported set has to settle on the look taken after the answer is recorded.
- The client's own behaviours for picking an option, typing an answer, choosing several answers and showing a list of questions are proven on the client side; a regression here would surface there, not in this task's own proof.

## Open Questions

- None.

## Assumptions

- The engine already keeps a record of the questions its agents pose and of the owner's answers; this task reports that record rather than creating it.
- A question that offers one choice also accepts the owner's own typed answer, so its reported form is 'one option or free text', not 'one option only'.
- A question that accepts several choices also accepts the owner's own typed answer alongside the selected options.
- A free-text-only question offers no options at all.
- The order in which waiting questions are listed is not prescribed; only their presence and content are.
- The session already knows whether a project is selected; this task adds the questions, not the project selection.
- An answer counts as recorded when the engine records it, whichever surface the owner used to give it.
- Question text is reported as the asking agent wrote it, without translation or rewriting.
- The full-stack proof of the product's user experience is produced once for the whole change set; this task's own proof is the repository checks plus a reading of the documentation text.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification: waiting agent questions reported in the session state, with answer forms, persistence while waiting, removal after the recorded answer, no questions without a project, and documentation kept consistent by review.
- 1.1.0 — Grouped requirements and acceptance into four cohesive work packages with integer indices; removed commands, file paths and other implementation detail from requirements, acceptance, constraints, goals, risks, assumptions and user stories, leaving observable behaviour only; documentation criteria remain review-only with no automated check that reads documentation text; no test command declared for this task.
- 1.2.0 — Gave every work package an explicit title; restated recorded decisions without interface wording; removed the remaining process and runtime references from assumptions and risks; declared no end-to-end run for this task.


## Summary

The engine's session state now reports the session project's waiting agent questions, and the session-state documentation says exactly that.

Implementation (continuing the carried-over change): `forgel session` looks up the project selected for the session, reads that project's pending questions, and adds them to the reported state as a `questions` list. Each entry is the question store's own payload: stable `id`, asking `agent`, `prompt`, offered `options` in the order asked (label plus description where supplied), and the answer form via `options`/`multi_select`/`free_text` — so free-text-only, one-option-or-free-text and multi-select are distinguishable and a multi-select question is never reported as single. The read is stateless: a waiting question stays reported on every look for as long as no answer is recorded, an answered one disappears while the project's other waiting questions remain, another project's questions are never reported, and no selected project yields no questions. The same read never presents an approval as a question. No client behaviour and no question-asking or answer-recording path was changed.

Documentation: the `forgel session` section of `docs/engine-behaviour.md` now states the reported identifier, asking agent, question text, answer form and offered options with their order, the three answer forms, persistence while waiting including an idle session, removal once the owner's answer is recorded, no questions without a selected project, and that one project's questions are never reported for another. The section's acceptance list states the same.

Tests: `tests/test_client.py` gained checks for each acceptance criterion — identifier and asker with a stable id on a later look, the three answer forms told apart, option order and descriptions (empty where not supplied, no options for free-text-only), repeated idle looks keeping the same question, answering one of two dropping only the answered one, two-project isolation, no selected project while questions wait, and approvals staying out of the reported questions. All changed and directly related modules pass: `python3 -m unittest tests.test_client tests.test_questions` (65 tests), and the changed module alone (34 tests).

## Files Changed

- `docs/engine-behaviour.md`
- `tests/test_client.py`

## Commands

- `["grep", "-n", "def session", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-n", "questions", "src/forgel/client_cli.py"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["grep", "-rn", "free-text only\\|free text only\\|free-text-only\\|free_text_only", "docs/program/specs", "src", "tests"]` → exit 0
- `["grep", "-rn", "answer form\\|answer_form\\|\"form\"\\|'form'", "docs/program/specs/20261210193348_show-and-answer-agent-questions-and-show.md", "docs/program/specs/20261210193515_deliver-the-agent-question-surface-and-t.md", "docs/program/specs/20261210103630_render-agent-questions-and-return-the-ow.md"]` → exit 1
- `["grep", "-rn", "report-pending-agent-questions\\|free-text\\|free text", "docs/program/plans"]` → exit 0
- `["ls", "docs/program/plans"]` → exit 0
- `["grep", "-rn", "question_store\\.ask\\|questions\\.ask\\|from .questions import\\|ask(", "src/forgel", "--include=*.py"]` → exit 0
- `["grep", "-n", "def get_project", "src/forgel/ledger.py"]` → exit 0
- `["grep", "-rn", "questions_dir\\|question_store\\._save\\|questions\\._save\\|write_json", "tests/test_questions.py"]` → exit 1
- `["grep", "-rn", "free_text", "src/forgel", "--include=*.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on", "tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project", "tests.test_questions.QuestionReportingTest", "tests.test_questions.ClientQuestionCommandTest"]` → exit 0
- `["grep", "-n", "session\\|question", "docs/engine-behaviour-audit.md"]` → exit 0
- `["grep", "-rn", "forgel session\\|session state\\|reported session state", "docs", "README.md", "PLAN.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client.ClientCommandsTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "tests.test_questions"]` → exit 0
- `["grep", "-n", "def record_approval", "-A", "40", "src/forgel/approvals.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client.ClientCommandsTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "tests.test_questions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client"]` → exit 0
- `["grep", "-n", "ruff\\|flake8\\|black\\|line-length\\|line_length", "pyproject.toml", "Makefile", "setup.cfg", "tox.ini"]` → exit 2
- `["awk", "length > 88 {print FILENAME\":\"FNR\": \"length}", "tests/test_client.py"]` → exit 0
- `["python3", "-m", "ruff", "check", "tests/test_client.py", "src/forgel/client_cli.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker", "tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart", "tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions", "tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look", "tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others", "tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions", "tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project", "tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client"]` → exit 0

## Final Test Output

```
error: The session could not be continued: unknown project 'missing-project'
.error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmprf8iew1z/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmprf8iew1z/model-script.json does not exist
.......[spec] task 1/1: writing
[plan] client-6cf7495f: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
....................
----------------------------------------------------------------------
Ran 34 tests in 3.103s

OK

```

## Actions

- bash: cd /Users/okalistratov/Documents/sites/metaharness && git status --porcelain — See the current uncommitted state before continuing the partial work.
- read_file: src/forgel/questions.py — Recall the question store contract for pending questions.
- bash: cd /Users/okalistratov/Documents/sites/metaharness && grep -n "def session\|def questions\|questions\b" src/forgel/client_cli.py | head -60 — Locate the session and questions command implementations in the CLI.
- bash: cd /Users/okalistratov/Documents/sites/metaharness && ls docs/program/tasks | tail -20 && grep -rln "answer form\|free_text\|multi_select" docs/program/tasks | tail -20 — Find related tasks that define the reported question form.
- run: ['grep', '-n', 'def session', 'src/forgel/client_cli.py'] — Locate the session command implementation.
- run: ['grep', '-n', 'questions', 'src/forgel/client_cli.py'] — Find the questions command and its payload handling.
- read_file: src/forgel/client_cli.py — Read the session command to see current question reporting.
- read_file: src/forgel/client_cli.py — Read the questions command to mirror its payload.
- run: ['ls', 'docs/program/specs'] — List specs to find sibling tasks defining answer forms.
- run: ['ls', 'docs/program/tasks'] — List task documents for the current plan.
- read_file: docs/program/specs/20261211103307_report-pending-agent-questions-to-an-idl.md — Check the sibling task's contract for question reporting.
- read_file: docs/program/specs/20261210103630_add-a-structured-agent-question-mechanis.md — Check the engine question mechanism contract for answer forms.
- run: ['grep', '-rn', 'free-text only\\|free text only\\|free-text-only\\|free_text_only', 'docs/program/specs', 'src', 'tests'] — Find whether a free-text-only question form exists anywhere.
- run: ['grep', '-rn', 'answer form\\|answer_form\\|"form"\\|\'form\'', 'docs/program/specs/20261210193348_show-and-answer-agent-questions-and-show.md', 'docs/program/specs/20261210193515_deliver-the-agent-question-surface-and-t.md', 'docs/program/specs/20261210103630_render-agent-questions-and-return-the-ow.md'] — Check client-side specs for the reported answer-form contract.
- run: ['grep', '-rn', 'report-pending-agent-questions\\|free-text\\|free text', 'docs/program/plans'] — Look for the plan that scopes this task and its siblings.
- run: ['ls', 'docs/program/plans'] — Find the current plan document.
- read_file: docs/program/plans/20261210101435_make-the-forgel-code-terminal-client-red.md — Read the plan's task list around this task.
- run: ['grep', '-rn', 'question_store\\.ask\\|questions\\.ask\\|from .questions import\\|ask(', 'src/forgel', '--include=*.py'] — Find every path that creates a question.
- run: ['grep', '-n', 'def get_project', 'src/forgel/ledger.py'] — Confirm the ledger lookup used by the session command.
- read_file: src/forgel/product.py — See how the product agent asks a question.
- read_file: src/forgel/planner.py — See how the planner asks a question.
- read_file: tests/test_questions.py — Read the existing question tests and helpers.
- run: ['grep', '-rn', 'questions_dir\\|question_store\\._save\\|questions\\._save\\|write_json', 'tests/test_questions.py'] — See whether tests already write question records directly.
- run: ['grep', '-rn', 'free_text', 'src/forgel', '--include=*.py'] — Find every place the free_text flag is produced or consumed.
- read_file: docs/engine-behaviour.md — Read the documented session and question command surface.
- read_file: docs/engine-behaviour.md — Read the start of the question section for the answer form wording.
- read_file: src/forgel/client_cli.py — Read CLI imports and target helper for project resolution.
- read_file: src/forgel/session.py — Confirm session_view returns project and how the project record is resolved.
- read_file: tests/test_client.py — Read the client test harness and current session tests.
- run: ['python3', '-m', 'unittest', 'tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on', 'tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project', 'tests.test_questions.QuestionReportingTest', 'tests.test_questions.ClientQuestionCommandTest'] — Check the partial work and existing question tests pass.
- read_file: src/forgel/artifacts.py — Check the JSON helpers for writing a test fixture record.
- run: ['grep', '-n', 'session\\|question', 'docs/engine-behaviour-audit.md'] — Check whether the audit document also covers the session state.
- run: ['grep', '-rn', 'forgel session\\|session state\\|reported session state', 'docs', 'README.md', 'PLAN.md'] — Find all user-facing documentation about the session state.
- edit_file: tests/test_client.py — Import the record helpers used to store a free-text-only question fixture.
- edit_file: tests/test_client.py — Add helpers for session question reads, a second project and a free-text-only question record.
- read_file: tests/test_client.py — Read the current session question tests before replacing them.
- edit_file: tests/test_client.py — Cover all remaining acceptance criteria of the session question report.
- run: ['python3', '-m', 'unittest', 'tests.test_client.ClientCommandsTest'] — Run the client command tests including the new session question checks.
- edit_file: docs/engine-behaviour.md — Document the full behavior of the reported questions in the session state.
- read_file: docs/engine-behaviour.md — Read the section 8 acceptance bullets to add the session-state criterion.
- edit_file: docs/engine-behaviour.md — Make the section's acceptance state the session-state reporting criteria too.
- run: ['python3', '-m', 'unittest', 'tests.test_client', 'tests.test_questions'] — Verify the changed and directly related test modules pass.
- run: ['grep', '-n', 'def record_approval', '-A', '40', 'src/forgel/approvals.py'] — Check how an approval is recorded for a separation test.
- edit_file: tests/test_client.py — Check that release approvals stay out of the reported agent questions.
- edit_file: tests/test_client.py — Import approvals for the separation check.
- run: ['python3', '-m', 'unittest', 'tests.test_client.ClientCommandsTest'] — Run the updated client command tests.
- read_file: docs/engine-behaviour.md — Review the documented session command text.
- run: ['python3', '-m', 'unittest', 'tests.test_client', 'tests.test_questions'] — Final run of the changed and directly related test modules.
- run: ['python3', '-m', 'unittest', 'tests.test_client'] — Run exactly the changed test module as the task test command.
- read_file: tests/test_client.py — Review the new test helpers.
- read_file: tests/test_client.py — Review the new session question tests.
- run: ['grep', '-n', 'ruff\\|flake8\\|black\\|line-length\\|line_length', 'pyproject.toml', 'Makefile', 'setup.cfg', 'tox.ini'] — Check whether the repository enforces a line-length linter.
- run: ['awk', 'length > 88 {print FILENAME":"FNR": "length}', 'tests/test_client.py'] — Find overlong lines in the changed test file.
- edit_file: docs/engine-behaviour.md — State the three answer forms in the report clearly and consistently.
- read_file: docs/engine-behaviour.md — Confirm the revised session documentation reads correctly.
- edit_file: docs/engine-behaviour.md — Reflow the paragraph so the documented behavior reads as one piece.
- read_file: docs/engine-behaviour.md — Confirm the revised section acceptance bullet.
- run: ['python3', '-m', 'ruff', 'check', 'tests/test_client.py', 'src/forgel/client_cli.py'] — Check the changed Python files against the repository lint configuration.
- read_file: src/forgel/client_cli.py — Confirm emit writes the JSON state only with --json.
- run: ['python3', '-m', 'unittest', 'tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker', 'tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart', 'tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions', 'tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look', 'tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others', 'tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions', 'tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project', 'tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question'] — Run exactly the new session question checks for final evidence.
