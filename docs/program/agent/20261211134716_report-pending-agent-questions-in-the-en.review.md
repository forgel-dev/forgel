# Task Review: Report pending agent questions in the engine session state

- Task: `20261211134716_report-pending-agent-questions-in-the-en`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-11T14:21:41+00:00

## Summary

The attributed change updates the user-facing behaviour documentation that covers the session state and strengthens the engine's own client-command tests; the session reporting itself already existed in the repository and is exercised through the real `forgel session --json` command path rather than a stub. The new tests cover the identifier and asker of a waiting question, the three answer forms (free text only, one option or free text, several options), option labels with descriptions in the offered order, persistence across repeated and idle looks, removal once an answer is recorded while the other question remains, isolation from another project's questions, the no-project case, and that recorded approvals never surface as agent questions. The documentation now states identifiers, asking agent, question text, answer form and offered options, that waiting questions stay reported including while the session is idle, that an answered question stops being reported, and that no selected project means no questions, which matches the fields the engine returns. Only the two relevant files are in the commit, no test was deleted or weakened, and no automated check reads documentation. QA reported the repository and environment gates green, and the diff contains no implementation or client rendering change that would contradict the non-goals.

## Requirements

- FR-1: Each waiting question of the session's project appears in the reported state with an identifier unique within the project and stable while it waits, the asking agent, the question text and its answer form.: pass — test_session_json_reports_each_question_with_its_identifier_and_asker reads the state twice through the real session command and finds the same id, the asking agent, the prompt and the form fields; the reporting path already existed and is unchanged in behaviour.
- FR-2: The reported answer form tells free-text-only, one-option-or-free-text and several-options apart, and a multi-answer question is never reported as single-answer.: pass — test_session_json_tells_the_answer_forms_apart asserts empty options with free text, one offered option with free text and multi_select false, and several options with multi_select true; a free-text-only record is constructed from the store's own record shape (see note in summary context), and the reported payload distinguishes it by its empty options.
- FR-3: Offered options are reported with label and, where supplied, description, in the offered order, and a free-text-only question reports no options.: pass — test_session_json_reports_options_in_order_with_their_descriptions checks label order, supplied descriptions and the absent case (empty description), plus empty options for the free-text-only question.
- FR-4: A waiting question stays reported on every later look, including while the session sits idle.: pass — test_session_json_keeps_reporting_a_waiting_question_on_every_look takes four consecutive looks without any work between them and always sees the same question with the same identifier, and confirms the record is still pending.
- FR-5: After the owner's answer is recorded, that question is no longer reported while the project's other waiting questions remain.: pass — test_session_json_drops_an_answered_question_and_keeps_the_others answers first one question then the other through the question store and checks the reported set shrinks accordingly.
- FR-6: A question waiting in another project is never reported in this session's state.: pass — test_session_json_reports_only_the_selected_projects_questions creates a second project with its own question and checks each session reports only its own project's question.
- FR-7: With no project selected, the reported state carries no questions even while questions wait in projects.: pass — The reworked no-project test asks a real question in a project, reads the state without a project (project is null) and gets an empty list on repeated looks while the question is confirmed still pending.
- FR-8 / AC-8 (review-only): The user-facing documentation covering the session state states identifiers, asking agent, question text, answer form and offered options, persistence including while idle, removal once answered, and no questions without a selected project, and agrees with what the engine reports.: pass — Read at docs/engine-behaviour.md (session section and its acceptance list): the text names the ordered questions list, the id stable while waiting, the agent, the prompt, the options with label and optional description in offer order, the three answer forms, persistence on every read including idle, removal after the recorded answer with the others remaining, project isolation and no questions without a project. These match the fields the session payload carries and the behaviour the tests exercise; no automated check reads this text.
- Constraint: reporting never requires the session to be active, running or making progress.: pass — The idle-look test performs no work between reads and still sees the question; the reading path only resolves the session's project and its waiting question records.
- Constraint: deployment, staging and compliance approvals are never presented as agent questions.: pass — test_session_json_never_reports_an_approval_as_a_question records a staging approval and confirms the reported question list stays empty.
- Constraint: no automated check of any kind may read documentation text.: pass — The added tests import engine modules and read JSON state only; none reads a documentation file.
- Constraint: the work stays in the engine and leaves the interactive client's behaviour untouched.: pass — The commit touches only the engine behaviour documentation and the engine's client-command tests; no client code or rendering is modified.
- Rules: include every needed file, exclude unrelated, temporary, debug or generated files, and do not delete tests without justification.: pass — The attributed commit contains exactly the documentation change and the test additions; no test was removed and no unrelated or generated file is attributed to the task.

## Blocking

- none

## Test Removals

- none


