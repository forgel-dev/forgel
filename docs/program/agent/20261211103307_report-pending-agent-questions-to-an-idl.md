# Agent Run: Report pending agent questions to an idle session and hand the owner's recorded answer to the asking agent

- Task: `20261211103307_report-pending-agent-questions-to-an-idl`
- Status: `done`
- Repository: `main`
- Steps: 109
- Finished: 2026-12-11T10:43:03+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A question is settled when an answer is recorded for it; a question the owner simply leaves alone is never settled by itself.
- Questions pending together in one delivery are the unanswered questions of the same asking agent at the moment the owner answers.
- The order of a delivery is the order in which the questions were asked.
- A question's project is the project it was asked in and does not change while it waits.
- The owner's typed words are recorded exactly as typed, and a several-answer decision carries both the chosen options and those words when both are given.
- A single-answer question takes exactly one decision, so a submission offering an option and typed words is refused rather than merged.
- The mechanism begins with the product and planning agents holding the grant, and other agents are granted later without changing the mechanism.
- The reported session state of a session is its live event stream: a question is reported with a `question` event when it starts waiting, and with a `question_settled` event once an answer is recorded for it.
- The delivery set of an answer is the set of the same agent's questions waiting at the moment the answer is taken, recorded with the answer, as the specification's assumptions state.
- The existing `forgel questions` command is left as the per-project read of the open questions; the new reporting for a session that follows every project is carried by the live stream, so no new command surface was added.
- docs/program/commands.md already carries unrelated uncommitted edits from another task, so the live question event contract is documented in docs/engine-behaviour.md and in the live module contract instead of that file.

## Test Removals

- tests/test_questions.py::QuestionTest::test_several_pending_questions_are_one_ordered_list_and_route (the assertion that the first product answer is handed over while the third product question still waits): replaced -> tests/test_questions.py::QuestionTest::test_several_pending_questions_are_one_ordered_list_and_route now asserts the answer is held until the second product question is settled and that both are then handed over in the order asked; tests/test_questions.py::QuestionTest::test_an_answer_is_handed_over_once_its_whole_delivery_is_settled covers the rule directly

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 109
- Estimated input tokens (all calls): 10910383
- Provider input/output tokens: 13713281 / 58546
- Provider cache hit/miss tokens: 13587712 / 125569
- Estimated prompt at the end: 131259 tokens
- State: not needed

## Specification (`docs/program/specs/20261211103307_report-pending-agent-questions-to-an-idl.md`)

# Task Spec: Report pending agent questions to an idle session and hand the owner's recorded answer to the asking agent

## Document Information

| Field | Value |
|-------|-------|
| Feature | Report pending agent questions to an idle session and hand the owner's recorded answer to the asking agent |
| Project | — |
| Task | `20261211103307_report-pending-agent-questions-to-an-idl` |
| Plan | `20261210101435_make-the-forgel-code-terminal-client-red` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-11T10:33:07+00:00 |
| Source | Plan `20261210101435_make-the-forgel-code-terminal-client-red` |
| Author | Forgel requirements writer |

## Research

—

## Overview

An owner sitting at an interactive client prompt learns nothing about the questions agents are waiting on: the engine's reported session state names the running work but not the decision a product or planning agent has put to the owner, so the owner must send a message before a waiting question becomes visible. There is also no guarantee that the owner's decision lands on the question it was given for, or that the asking agent receives it once, after every question posed in the same delivery is settled, and nothing keeps approval and staging gates from being confused with those agent questions.

**Outcome:** The engine's reported session state names every question an agent waits on, with the question's text, each predefined option's label and description, whether it takes one answer or several, and the project it belongs to, so a session that sends nothing still sees a waiting question appear. Answering records exactly that decision against that question — one option, the owner's typed words, several options, or several options with typed words — the question stops waiting and is handed once to the agent that asked, which continues with exactly that decision only after every question of the delivery is settled. No answer reaches another question, an unanswered question keeps waiting, and approval and staging gates never surface as agent questions.

## Product Intent

Make Forgel Code a Claude Code-level interactive client by giving the owner a first-class structured question surface: a granted agent asks the owner for a decision with options plus a free-text answer, several questions are answered as a list, a question can take several answers, and the owner's decision returns to the agent that asked it. The engine carries the questions and the answers; the client only shows them and forwards the owner's choice.

## User Experience

While the owner sits at the prompt and types nothing, a question an agent is waiting on appears with its text, its options with their labels and descriptions, whether it takes one answer or several, and the project it belongs to. The owner picks an option, types words of their own, checks several options, or checks options and adds words; that decision is recorded against that same question, the question disappears from the waiting list, and the agent that asked carries on with exactly that answer. Questions the owner has not answered stay waiting, and the engine's approval and staging gates never look like agent questions.

## Roadmap

—

## Goals

- A waiting question is visible in the reported session state without the owner sending anything.
- Every reported question carries its text, its options with labels and descriptions, its single-or-several nature and its project.
- Answering records exactly the owner's decision against the question it was given for.
- The asking agent receives that decision once, after its whole delivery is settled, and continues with it.
- No answer crosses to another question and no unanswered question loses its waiting state.
- Approval and staging gates stay separate from agent questions.

## Non-Goals

- Drawing questions in the client's terminal interface, their keyboard handling, checkboxes and layout
- Command entry and the client's other input behaviour
- Changing how approval gates, staging gates, release audit or release publication work
- Adding question kinds beyond one-of-many, several-of-many and the owner's own typed words
- Letting the client reach the model, read project files or run checks itself
- Redesigning the engine's command surface

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A universal agent question mechanism: options plus a free-text answer, several questions as a list, access granted only to agents that need it. | D-044, owner message item 3 |
| — | Forgel Code renders questions as options with choose-or-type-your-own. | D-045, owner message item 3 |
| — | A separate multi-select variant with a checkbox UI and a free-text form is required. | D-046, owner message item 3 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051, from D-019, D-020, D-041 and the new message |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | D-019, D-020, owner message 2026-12-02 |
| — | The client is a thin UI over the engine's parameterized commands; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, D-012 |
| — | Changing the engine itself is permitted when it is required to reach the agreed experience. | D-017, D-022, D-026 |

## Functional Requirements

- **FR-1**: While a client session follows the engine and the owner sends nothing, the reported session state names every question an agent is waiting on for that session's scope, in the order the questions were asked.
- **FR-2**: Each reported question states the question's text, the project it belongs to, and whether it takes a single answer or several.
- **FR-3**: Each reported question states every predefined option with its label and its description, in the order the agent offered them.
- **FR-4**: Every question offers the owner's own typed answer in addition to its predefined options.
- **FR-5**: A question raised while a session is open appears in that session's reported state without the owner sending anything of their own, and remains reported for as long as it waits.
- **FR-6**: A session following one project reports that project's waiting questions only; a session following everything reports each waiting question with the project it belongs to and never attributes a question to another project.
- **FR-7**: Answering a question that takes a single answer with one predefined option records exactly that option, with the label and description the agent offered, against that question.
- **FR-8**: Answering a question with the owner's own typed words records exactly those words against that question, unchanged.
- **FR-9**: Answering a question that takes several answers with a chosen set of options records exactly that set against that question, in the order the options were offered.
- **FR-10**: Answering a question that takes several answers with a chosen set of options together with the owner's typed words records both against that question.
- **FR-11**: An answer is recorded only against the question it was given for and is never applied to another question.
- **FR-12**: An answer that does not fit its question is not recorded and leaves the question waiting: a single-answer question records exactly one decision, either one predefined option or the owner's typed words and never both, and a several-answer submission with nothing chosen and no typed words records nothing.
- **FR-13**: A question with no recorded answer keeps waiting and stays in the reported session state; a question that received an answer no longer waits and no longer appears as pending.
- **FR-14**: A recorded answer is handed to the agent that asked the question, naming the question it answers and the decision taken, with the option labels, their descriptions and the owner's typed words as recorded.
- **FR-15**: The answer of a question is handed over once and only after every question pending with it in the same delivery is settled; a question still waiting holds the delivery of that whole set.
- **FR-16**: A handed-over answer is never handed to the asking agent again: a further read of the session state, and a session reopened after the answer was recorded, do not deliver it a second time.
- **FR-17**: A question raised before the owner next follows the session, and the answer recorded for it, survive both events: the waiting question is reported and the recorded decision is delivered once.
- **FR-18**: Only an agent granted the ability to ask the owner can raise such a question or receive an answer through this mechanism; an agent without the grant neither raises a question nor receives an answer.
- **FR-19**: Reporting a question and recording an answer never present an approval gate or a staging gate of the engine as a question, never record an answer given for a question as a decision on such a gate, and never report a decision on such a gate as the answer to a question.

## User Stories

- As the owner, I want a question an agent is waiting on to appear while I sit at the prompt and type nothing, so that I do not have to send a message to discover it.
- As the owner, I want to see each option's label and description and to know whether the question takes one answer or several, so that I can decide without guessing.
- As the owner, I want to answer with an option, with my own words, with several options, or with several options and my words, so that the decision I meant is the decision recorded.
- As the owner, I want an approval or staging gate to stay out of my agent questions, so that I never confuse the two decisions.
- As an agent that asked a question, I want the owner's decision handed to me once after the whole set is settled, so that I can continue with exactly that decision and never act twice on it.

## Acceptance Criteria

- **AC-1**: With a granted agent waiting on one question and the owner having sent nothing, the session state reported for a session following that project names the question with its text and the project it belongs to.
- **AC-2**: That same reported state presents each predefined option with its label and its description in the order offered, and states whether the question takes a single answer or several.
- **AC-3**: A question raised while a session is already open becomes part of that session's reported state without the owner sending anything of their own, and stays there for as long as it waits.
- **AC-4**: Every reported question offers the owner's own typed answer alongside its predefined options.
- **AC-5**: A session following exactly one project reports that project's waiting questions and none of another project's.
- **AC-6**: A session following every project reports each waiting question together with the project it belongs to, and no question is attributed to a project it was not asked in.
- **AC-7**: Picking one predefined option on a question that takes a single answer records exactly that option, with its label and description, against that question.
- **AC-8**: Answering a question with the owner's own typed words records exactly those words against that question, unchanged.
- **AC-9**: Answering a question that takes several answers records exactly the chosen options in the order they were offered, and when the owner adds typed words the recorded decision carries those words as well.
- **AC-10**: An answer that does not fit its question — a predefined option together with typed words on a single-answer question, or neither an option nor typed words on a several-answer question — records nothing and leaves that question waiting.
- **AC-11**: An answer given for one question is recorded against that question alone and never appears as the decision of another waiting question.
- **AC-12**: A question with no recorded answer keeps waiting and stays in the reported session state, while a question that received one no longer waits and no longer appears as pending.
- **AC-13**: The agent that asked a question receives, with that question named, the decision recorded for it: the chosen option labels with their descriptions and the owner's typed words as recorded.
- **AC-14**: An answer reaches the asking agent once every question pending with it in the same delivery is settled; while any of them waits, none of them is handed over.
- **AC-15**: An answer handed to the asking agent is never handed over again: neither a further read of the session state nor reopening the session after the answer was recorded delivers it a second time.
- **AC-16**: A question raised before the owner next follows the session and the answer recorded for it are durable: the next time the owner follows that project the waiting question is reported and the recorded decision is delivered once.
- **AC-17**: An agent that has not been granted the ability to ask the owner neither raises such a question nor receives an answer through this mechanism.
- **AC-18**: An approval gate or a staging gate of the engine never appears as an agent question and never receives an answer given for a question, and a decision on such a gate never appears as the decision of a question.

## Work Packages

### 1. A waiting question appears without the owner sending anything
- While a client session follows the engine and the owner sends nothing, the reported session state names every question an agent is waiting on for that session's scope, in the order the questions were asked.
- A question raised while a session is open appears in that session's reported state without the owner sending anything of their own, and remains reported for as long as it waits.
- With a granted agent waiting on one question and the owner having sent nothing, the session state reported for a session following that project names the question with its text and the project it belongs to.
- A question raised while a session is already open becomes part of that session's reported state without the owner sending anything of their own, and stays there for as long as it waits.

### 2. What a reported question carries
- Each reported question states the question's text, the project it belongs to, and whether it takes a single answer or several.
- Each reported question states every predefined option with its label and its description, in the order the agent offered them.
- Every question offers the owner's own typed answer in addition to its predefined options.
- That same reported state presents each predefined option with its label and its description in the order offered, and states whether the question takes a single answer or several.
- Every reported question offers the owner's own typed answer alongside its predefined options.

### 3. Which project a reported question belongs to
- A session following one project reports that project's waiting questions only; a session following everything reports each waiting question with the project it belongs to and never attributes a question to another project.
- A session following exactly one project reports that project's waiting questions and none of another project's.
- A session following every project reports each waiting question together with the project it belongs to, and no question is attributed to a project it was not asked in.

### 4. Recording the owner's decision in each of its forms
- Answering a question that takes a single answer with one predefined option records exactly that option, with the label and description the agent offered, against that question.
- Answering a question with the owner's own typed words records exactly those words against that question, unchanged.
- Answering a question that takes several answers with a chosen set of options records exactly that set against that question, in the order the options were offered.
- Answering a question that takes several answers with a chosen set of options together with the owner's typed words records both against that question.
- Picking one predefined option on a question that takes a single answer records exactly that option, with its label and description, against that question.
- Answering a question with the owner's own typed words records exactly those words against that question, unchanged.
- Answering a question that takes several answers records exactly the chosen options in the order they were offered, and when the owner adds typed words the recorded decision carries those words as well.

### 5. An answer stays with its own question and an unanswered question keeps waiting
- An answer is recorded only against the question it was given for and is never applied to another question.
- An answer that does not fit its question is not recorded and leaves the question waiting: a single-answer question records exactly one decision, either one predefined option or the owner's typed words and never both, and a several-answer submission with nothing chosen and no typed words records nothing.
- A question with no recorded answer keeps waiting and stays in the reported session state; a question that received an answer no longer waits and no longer appears as pending.
- An answer that does not fit its question — a predefined option together with typed words on a single-answer question, or neither an option nor typed words on a several-answer question — records nothing and leaves that question waiting.
- An answer given for one question is recorded against that question alone and never appears as the decision of another waiting question.
- A question with no recorded answer keeps waiting and stays in the reported session state, while a question that received one no longer waits and no longer appears as pending.

### 6. Handing the decision to the asking agent once, after the whole set is settled
- A recorded answer is handed to the agent that asked the question, naming the question it answers and the decision taken, with the option labels, their descriptions and the owner's typed words as recorded.
- The answer of a question is handed over once and only after every question pending with it in the same delivery is settled; a question still waiting holds the delivery of that whole set.
- A handed-over answer is never handed to the asking agent again: a further read of the session state, and a session reopened after the answer was recorded, do not deliver it a second time.
- A question raised before the owner next follows the session, and the answer recorded for it, survive both events: the waiting question is reported and the recorded decision is delivered once.
- The agent that asked a question receives, with that question named, the decision recorded for it: the chosen option labels with their descriptions and the owner's typed words as recorded.
- An answer reaches the asking agent once every question pending with it in the same delivery is settled; while any of them waits, none of them is handed over.
- An answer handed to the asking agent is never handed over again: neither a further read of the session state nor reopening the session after the answer was recorded delivers it a second time.
- A question raised before the owner next follows the session and the answer recorded for it are durable: the next time the owner follows that project the waiting question is reported and the recorded decision is delivered once.

### 7. Who may ask, and staying apart from approval and staging gates
- Only an agent granted the ability to ask the owner can raise such a question or receive an answer through this mechanism; an agent without the grant neither raises a question nor receives an answer.
- Reporting a question and recording an answer never present an approval gate or a staging gate of the engine as a question, never record an answer given for a question as a decision on such a gate, and never report a decision on such a gate as the answer to a question.
- An agent that has not been granted the ability to ask the owner neither raises such a question nor receives an answer through this mechanism.
- An approval gate or a staging gate of the engine never appears as an agent question and never receives an answer given for a question, and a decision on such a gate never appears as the decision of a question.

## End-to-end Scope

—

## Scope Boundaries

- The engine's reported session state carries every waiting agent question without the owner sending anything
- Each reported question carries its text, its options with labels and descriptions, its single-or-several nature and its project
- The owner's decision is recorded against exactly the question it was given for, in the four forms the owner uses
- A recorded answer settles its question and is handed once to the asking agent after every question of the delivery is settled
- Unanswered questions keep waiting; answers never cross to another question
- Approval gates and staging gates stay separate from agent questions
- Drawing questions in the client's terminal interface, their keyboard handling, checkboxes and layout
- Command entry and the client's other input behaviour
- Changing how approval gates, staging gates, release audit or release publication work
- Adding question kinds beyond one-of-many, several-of-many and the owner's own typed words
- Letting the client reach the model, read project files or run checks itself
- Redesigning the engine's command surface

## Risks

- Delivery may be lost or repeated if the record of which answers were already handed over is not durable; reopening a session after an answer is the case that exposes it.
- Reading the delivery set too broadly would stall an agent behind an unrelated later question; reading it too narrowly would hand an answer over before its companions are settled.
- Question reporting shares the reported session state with approval and staging gates, so a gate may leak into the owner's question list and an owner's answer may be mistaken for a gate decision.
- Reporting a question only after the owner sends something would recreate the gap this task closes; a session that sits idle must still see it appear.
- A long typed answer or a question with many options may be truncated, hiding part of the decision.
- A question the owner never answers holds its whole delivery open, so the agent that asked keeps waiting; this is accepted because only the owner can make that decision.
- The owner-visible question surface belongs to the client work of the same release, so if that work is not in place the terminal question scenarios are red for a reason outside this task.

## Open Questions

- None.

## Assumptions

- A question is settled when an answer is recorded for it; a question the owner simply leaves alone is never settled by itself.
- Questions pending together in one delivery are the unanswered questions of the same asking agent at the moment the owner answers.
- The order of a delivery is the order in which the questions were asked.
- A question's project is the project it was asked in and does not change while it waits.
- The owner's typed words are recorded exactly as typed, and a several-answer decision carries both the chosen options and those words when both are given.
- A single-answer question takes exactly one decision, so a submission offering an option and typed words is refused rather than merged.
- The mechanism begins with the product and planning agents holding the grant, and other agents are granted later without changing the mechanism.

## Related Documents

- PLAN.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification of reporting pending agent questions to an idle session and handing the owner's recorded answer to the asking agent.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each.
- 1.2.0 — gave every work package its own title so none is unnamed.


## Summary

Implemented the engine side of the agent question surface: a session that sends nothing reports the questions agents wait on, and the owner's recorded answer reaches the asking agent once, after every question of its delivery is settled.

What changed:
- src/forgel/questions.py
  - A question record now carries the set of questions its agent was waiting on when the answer was taken. `deliveries` hands an answer over only once every question of that set is settled, so a question still waiting holds the whole delivery; an answer already handed over is never returned again, however often or however late it is read.
  - Only an agent that holds the question grant can receive an answer through this mechanism.
  - A `Reader` re-reads a question record only when its file changed, so a session that follows a project for a long time does not re-parse every question on every poll; `all_questions` now goes through it.
- src/forgel/live.py
  - Every live session reports the questions of its scope on its own stream: a `question` event when a question starts waiting (when the session starts following, and when one is raised while the session is open) carrying the question's text, its project, whether it takes one answer or several, every option's label and description in the order offered and that the owner's own typed answer is available; and a `question_settled` event naming the question and the state it reached once an answer is recorded.
  - A session opened for one project reports only that project's questions; a session opened for every project reports each question with the project it was asked in, in the order the questions were asked.
  - Questions are emitted as separate events after the work reports, so they never displace the task and release progress already reported for the same project and session; reporting reads the question records only and changes nothing.
- tests/test_questions.py: new `QuestionReportingTest` (idle reporting with text/project/options/descriptions/single-or-several/free text, a question raised while the session is open, an answered question stopping to wait, one-project and all-projects scope, durability across following again, and coexistence with the reported work) and `GateQuestionTest` (an approval gate is never a question and never takes or gives a question's answer), plus tests for the delivery rule (hold until the whole set is settled, once only, declines, grant, exact typed words, no answer crossing to another question).
- docs/engine-behaviour.md: states the reporting and one-delivery behaviour and its acceptance points.

Verification: `python3 -m unittest tests.test_questions` (31 tests) plus the neighbouring modules tests.test_progress, tests.test_product and tests.test_planner — 98 tests, all passing. The project's compile lint target also passes.

The existing ordered-list test asserted the old behaviour (an answer handed over while a sibling question of the same agent still waited); that assertion is superseded by the delivery rule and replaced by an assertion that both answers arrive together once the second is settled.; escalated unrelated changes for the planner: CHANGELOG.md, environment.yaml, tests/e2e/README.md, tests/e2e/run_client_terminal_e2e.py, tests/e2e/terminal_driver.py, tests/test_client_terminal_behaviours.py

## Files Changed

- `docs/engine-behaviour.md`
- `src/forgel/live.py`
- `src/forgel/questions.py`
- `tests/test_questions.py`

## Commands

- `["git", "status", "--short"]` → exit 0
- `["ls", "src/forgel", "tests"]` → exit 0
- `["git", "log", "--oneline", "-8"]` → exit 0
- `["ls", "/Users/okalistratov/Documents/sites"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "-v"]` → exit 0
- `["git", "diff", "docs/program/commands.md"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'src'); import forgel.live, forgel.questions; print('ok')"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_questions", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_questions", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_progress", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_progress", "-q"]` → exit 0
- `["git", "diff", "src/forgel/questions.py", "src/forgel/live.py"]` → exit 0
- `["grep", "-n", "line-length\\|\\[tool.ruff\\]\\|flake8", "pyproject.toml"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_product", "tests.test_planner", "-q"]` → exit 0
- `["grep", "-n", "ruff\\|lint\\|mypy", "Makefile", "pyproject.toml"]` → exit 0
- `["cat", "Makefile"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/questions.py", "src/forgel/live.py", "tests/test_questions.py"]` → exit 1
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["grep", "-n", "list_tasks\\|task_store\\|time\\.\\|approvals\\.", "tests/test_questions.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_progress", "tests.test_client", "-q"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-25"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "-q"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["git", "diff", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-rn", "client_question_multi\\|client_question_free_text", "src/forgel/locales/en.json"]` → exit 0
- `["ls", "src/forgel/locales"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_progress", "tests.test_product", "tests.test_planner", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions"]` → exit 0

## Final Test Output

```
...............................
----------------------------------------------------------------------
Ran 31 tests in 3.744s

OK

```

## Actions

- run: ['git', 'status', '--short'] — Check working tree state before starting
- search_files: question @ src — Find existing question mechanism code
- list_files — Find module names related to questions and session state
- read_file: src/forgel/questions.py — Read the existing question store implementation
- search_files: question_store|from \.questions|import questions @ src/forgel — Find every consumer of the question store
- run: ['ls', 'src/forgel', 'tests'] — List module and test file names
- read_file: tests/test_questions.py — Read existing question tests
- read_file: src/forgel/client_cli.py — Read the client questions and answer commands
- run: ['git', 'log', '--oneline', '-8'] — See recent commits to understand what is already delivered
- search_files: def (state|watch|status|session|snapshot) @ src/forgel/client_cli.py — Find the session state reporting command
- read_file: src/forgel/client_cli.py — Read the session command that reports session state
- read_file: src/forgel/client_cli.py — Read the status command
- read_file: src/forgel/client.py — Read the client-facing command surface
- search_files: def (progress|live|watch|snapshot|overview) @ src/forgel — Find live progress reporting used by the client
- read_file: src/forgel/client_cli.py — Read the live event stream used by an idle session
- read_file: src/forgel/live.py — Read the live session event stream implementation
- read_file: src/forgel/progress.py — Read progress watches that report the session state while idle
- search_files: question @ tests tests/e2e/*.py — Check e2e expectations around questions
- bash: ls /Users/okalistratov/Documents/sites/metaharness; ls /Users/okalistratov/Documents/sites — Check whether the sibling client repository is available
- run: ['ls', '/Users/okalistratov/Documents/sites'] — Check sibling repositories on disk
- search_files: question @ tests/test_client_terminal_behaviours.py — See whether the terminal behaviour tests exercise questions
- bash: git diff --stat — See the size of uncommitted changes to understand what prior work exists
- run: ['git', 'diff', '--stat'] — See the size of uncommitted changes
- read_file: docs/program/plans/20261210101435_make-the-forgel-code-terminal-client-red.md — Read the plan to see the task ordering and this task's place
- read_file: docs/program/tasks/20261211103307_report-pending-agent-questions-to-an-idl.json — Read this task's record
- search_files: question @ tests/e2e — Check e2e script for question scenarios
- search_files: live|question @ docs/program/commands.md — Read the documented engine command contract for live and questions
- bash: grep -rn "forgel live\|live --progress\|questions" docs/program/commands.md docs/engine-behaviour.md | head -50 — Find which docs describe the live command and questions
- search_files: question @ docs/program/commands.md — Find question command documentation
- search_files: live @ docs/program/commands.md — Find live command documentation
- search_files: questions @ docs — Find question documentation under docs
- read_file: docs/engine-behaviour.md — Read the documented agent question contract
- search_files: progress event @ docs — Find the documented live event contract
- search_files: idle @ docs — Find the documented idle event contract
- read_file: docs/program/commands.md — Read the commands documentation
- read_file: docs/program/commands.md — Read the live session event contract
- read_file: src/forgel/product.py — Read how the product agent receives answers
- search_files: deliveries @ src/forgel — Find every delivery caller
- read_file: src/forgel/planner.py — Read how the planner receives answers
- read_file: tests/test_progress.py — Read the progress tests to follow conventions
- search_files: ProgressWatch @ tests/test_progress.py — See how progress watch is instantiated in tests
- search_files: ProgressWatch @ tests — Find tests using the progress watch directly
- search_files: def  @ src/forgel/approvals.py — Inspect the approval gate API
- search_files: staging_gate|approval_gate|gate( @ src/forgel — Find gate records
- read_file: src/forgel/approvals.py — Read the approval recording API
- read_file: tests/test_approvals.py — See how approval gate scenarios are set up in tests
- run: ['python3', '-m', 'unittest', 'tests.test_questions', '-v'] — Baseline the existing question tests
- read_file: tests/e2e/run_client_terminal_e2e.py — Check how the e2e checks answer delivery, to keep the contract compatible
- read_file: tests/e2e/run_client_terminal_e2e.py — Check the multi-question e2e scenario against the delivery rule
- run: ['git', 'diff', 'docs/program/commands.md'] — See the uncommitted documentation changes before editing that file
- edit_file: src/forgel/questions.py
- edit_file: src/forgel/questions.py
- read_file: src/forgel/questions.py — Read the answer and decline functions after the delivery edits
- edit_file: src/forgel/questions.py
- edit_file: src/forgel/live.py
- edit_file: src/forgel/live.py
- edit_file: src/forgel/live.py
- edit_file: src/forgel/live.py
- edit_file: src/forgel/live.py
- read_file: src/forgel/live.py — Read the session start and constructor region to wire the watch
- edit_file: src/forgel/live.py
- edit_file: src/forgel/live.py
- edit_file: src/forgel/live.py
- run: ['python3', '-c', "import sys; sys.path.insert(0,'src'); import forgel.live, forgel.questions; print('ok')"] — Check the modules import cleanly
- run: ['python3', '-m', 'unittest', 'tests.test_questions', '-v'] — Run the question tests after the delivery-rule change
- read_file: tests/test_questions.py — Read the ordered-list test to update it for the delivery rule
- edit_file: tests/test_questions.py
- edit_file: tests/test_questions.py
- edit_file: tests/test_questions.py
- edit_file: tests/test_questions.py
- edit_file: tests/test_questions.py
- run: ['python3', '-m', 'unittest', 'tests.test_questions', '-v'] — Run the extended question tests
- edit_file: tests/test_questions.py
- run: ['python3', '-m', 'unittest', 'tests.test_questions', '-v'] — Rerun the question tests after the assertion fix
- edit_file: tests/test_questions.py
- run: ['python3', '-m', 'unittest', 'tests.test_questions', '-q'] — Rerun the question tests to confirm the worker noise is gone
- run: ['python3', '-m', 'unittest', 'tests.test_progress', '-q'] — Check the live stream tests still pass with question reporting
- run: ['python3', '-m', 'unittest', 'tests.test_client', '-q'] — Check the client command tests still pass
- search_files: ACTIVE_TASK_STATES = @ src/forgel — Find the task states that count as running work
- edit_file: tests/test_questions.py
- edit_file: tests/test_questions.py
- edit_file: tests/test_questions.py
- run: ['python3', '-m', 'unittest', 'tests.test_questions', '-q'] — Run the tests including the work-progress coexistence case
- edit_file: tests/test_questions.py
- run: ['python3', '-m', 'unittest', 'tests.test_questions', '-q'] — Confirm the suite runtime and green state
- edit_file: docs/engine-behaviour.md
- edit_file: docs/engine-behaviour.md
- read_file: src/forgel/questions.py — Update the module docstring with the delivery rule
- edit_file: src/forgel/questions.py
- read_file: src/forgel/questions.py — Read all_questions to add a caching reader
- edit_file: src/forgel/questions.py
- edit_file: src/forgel/live.py
- edit_file: src/forgel/live.py
- edit_file: src/forgel/live.py
- run: ['python3', '-m', 'unittest', 'tests.test_questions', '-q'] — Run the question tests after the caching reader
- run: ['python3', '-m', 'unittest', 'tests.test_progress', '-q'] — Check live stream behaviour is unaffected
- run: ['git', 'diff', 'src/forgel/questions.py', 'src/forgel/live.py'] — Review the implementation diff
- run: ['grep', '-n', 'line-length\\|\\[tool.ruff\\]\\|flake8', 'pyproject.toml'] — Check the configured line length
- edit_file: src/forgel/questions.py
- edit_file: src/forgel/questions.py
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_product', 'tests.test_planner', '-q'] — Check the agents that receive answers still work
- run: ['grep', '-n', 'ruff\\|lint\\|mypy', 'Makefile', 'pyproject.toml'] — Check the project's lint commands
- run: ['cat', 'Makefile'] — Read the lint target
- run: ['python3', '-m', 'ruff', 'check', 'src/forgel/questions.py', 'src/forgel/live.py', 'tests/test_questions.py'] — Lint the changed files
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the project's lint target equivalent
- run: ['grep', '-n', 'list_tasks\\|task_store\\|time\\.\\|approvals\\.', 'tests/test_questions.py'] — Check the test imports are all used
- read_file: tests/test_questions.py — Review the added delivery tests
- edit_file: tests/test_questions.py
- edit_file: tests/test_questions.py
- edit_file: src/forgel/questions.py
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_progress', 'tests.test_client', '-q'] — Run the related test modules after the reader refinement
- run: ['git', 'status', '--short'] — Confirm only intended files carry my edits
- run: ['git', 'log', '--oneline', '-25'] — Check whether the project-scope task already committed its docs
- search_files: approval @ src/forgel/client_cli.py — Check gate decisions are separate from question answers
- edit_file: src/forgel/live.py
- run: ['python3', '-m', 'unittest', 'tests.test_questions', '-q'] — Final run of the question tests
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Compile check for the changed modules
- run: ['git', 'diff', 'docs/engine-behaviour.md'] — Review the documentation change
- edit_file: docs/engine-behaviour.md
- read_file: docs/engine-behaviour.md — Read the closing paragraph to state the newly decided behaviour
- edit_file: docs/engine-behaviour.md
- run: ['grep', '-rn', 'client_question_multi\\|client_question_free_text', 'src/forgel/locales/en.json'] — Confirm the question texts state single-or-several and free text
- run: ['ls', 'src/forgel/locales'] — List locale files
- search_files: client_question_multi @ src/forgel/locales/ru.json — Check the Russian counterpart key
- read_file: src/forgel/live.py — Review the session start wiring once more
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_progress', 'tests.test_product', 'tests.test_planner', '-q'] — Final verification of the changed behaviour and its neighbours
