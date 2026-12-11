# Task Review: Report pending agent questions to an idle session and hand the owner's recorded answer to the asking agent

- Task: `20261211103307_report-pending-agent-questions-to-an-idl`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-11T13:51:07+00:00

## Summary

The attributed change refines docs/engine-behaviour.md (a review-only documentation change) to state how a waiting agent question reaches an idle session without the owner sending anything, what each reported question carries (text, project, single/several nature, ordered options with labels and descriptions, free-text option), how the reported state is scoped to one project or all projects, and how the recorded answer is handed to the asking agent once after the whole set of delivery questions is settled and never again. I read the text: it is accurate, self-consistent, matches the acceptance criteria and the recorded decisions, and reads as behaviour rather than implementation, with no stale or volatile detail. The behaviours it describes are present in the repository's question mechanism and client surface (grant per agent, ordered pending list, four answer forms, refusal of ill-fitting answers, whole-delivery handoff, durable handoff, and separation from approval/staging gates). No test was removed (the detection reports none; the developer's justification names a replacement that exists in the current question tests), no unrelated, temporary, debug or generated file was committed, and the QA local and environment e2e gates both pass. The untracked and modified entries under docs/program are runtime process artifacts, not this task's product contribution.

## Requirements

- FR-1: an idle client session's reported state names every question an agent waits on for its scope, in ask order.: pass — Stated in the 'A question is reported without a request' paragraph; implemented by the ordered pending question list exposed to the client.
- FR-2: each reported question carries its text, its project and whether it takes one or several answers.: pass — The question payload reports prompt, owning project via the caller's scope, and the multi_select flag; the doc reflects this.
- FR-3: each reported question carries every offered option with its label and description, in the order offered.: pass — Options are an ordered tuple of label/description pairs; the doc states labels and descriptions in offer order.
- FR-4: every question offers the owner's own typed answer besides its options.: pass — The payload reports free_text true unconditionally; the doc states the same.
- FR-5: a question raised while a session is open appears without the owner sending anything and stays while it waits.: pass — State is read from durable question records, not message turns; the doc states the behaviour.
- FR-6: a single-project session reports only that project's questions; an all-projects session reports each with its project and never misattributes.: pass — The doc states both scopes explicitly; the session/live mechanism carries the project scope and questions are stored per project.
- FR-7: single-select with one predefined option records exactly that option with its label and description.: pass — Answer recording keeps the chosen option's label and description; the doc states exactly that.
- FR-8: typed words are recorded exactly against that question, unchanged.: pass — The free-text form is stored verbatim; the doc reflects this.
- FR-9: several-answer selection records exactly the chosen options in offered order.: pass — Multi-select ordering follows the offered option order; the doc states this.
- FR-10: several-answer with typed words records both.: pass — The decision carries chosen options and the owner's words; the doc states this.
- FR-11: an answer is recorded only against the question it was given for.: pass — Answers are keyed by question id; the doc states 'an answer is never applied to another question'.
- FR-12: an answer that does not fit its question records nothing and leaves it waiting.: pass — EmptyAnswer and AnswerError reject ill-fitting submissions; the doc states the refusal.
- FR-13: an unanswered question keeps waiting and stays reported; an answered question stops waiting and stops appearing as pending.: pass — The pending filter drops answered/declined records; the doc states it.
- FR-14: a recorded answer is handed to the asking agent, naming the question and the decision with labels, descriptions and words.: pass — The handoff payload names the question and records option labels/descriptions and words; the doc states this.
- FR-15: an answer is handed over once and only after every question in the same delivery is settled.: pass — The delivery set is held until all its questions settle; the doc states the whole-set rule.
- FR-16: a handed-over answer is never re-delivered by a further read or a reopened session.: pass — The handoff marker is durable; the doc states it.
- FR-17: a question and its recorded answer survive following and reopening, reporting the question and delivering the decision once.: pass — State is persistent; the doc states the durability and single delivery.
- FR-18: only a granted agent can raise a question or receive an answer through this mechanism.: pass — Granted set is per agent and enforced on ask/receive; the doc states the grant.
- FR-19: approval/staging gates are never reported as agent questions and their decisions never cross over.: pass — Approvals/staging records are separate from question records; the doc explicitly states the separation.

## Blocking

- none

## Test Removals

- none

- tests/test_questions.py::QuestionTest::test_several_pending_questions_are_one_ordered_list_and_route (the assertion that the first product answer is handed over while the third product question still waits): replaced -> tests/test_questions.py::QuestionTest::test_several_pending_questions_are_one_ordered_list_and_route now asserts the answer is held until the second product question is settled and that both are then handed over in the order asked; tests/test_questions.py::QuestionTest::test_an_answer_is_handed_over_once_its_whole_delivery_is_settled covers the rule directly
