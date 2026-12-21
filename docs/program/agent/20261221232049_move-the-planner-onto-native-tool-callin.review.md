# Task Review: Move the planner onto native tool calling

- Task: `20261221232049_move-the-planner-onto-native-tool-callin`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T23:56:34+00:00

## Summary

The single attributed commit changes only src/forgel/planner.py plus two new check modules, tests/test_planner_native.py and tests/test_question_native.py. The planner now builds its declaration through planner_declaration(), which composes the read-only research actions it already performs, a produce_plan action carrying notes, repositories and tasks, and the unchanged shared ask_owner question action, and exposes no action belonging to another role. When the configured service reports tool support, the planning loop declares that set, appends the native instruction, dispatches returned structured calls to research execution, to the shared owner-question mechanism and to plan parsing, rejects unknown or not-allowed actions and malformed arguments with tool feedback rather than executing them, and feeds results back without introducing any retry counter or hard limit; the existing text path remains for services without tool support, the shared question module and the other already-native roles are untouched. The new checks exercise the declaration contents and the refusal of foreign actions, outcome parity with the text path, research execution, the multi-question pause and resume path with options, free text and multi-select, and a tool-capable client that fails if the text path is taken during native planning, so a regression to reading markup out of model text while tools are available fails them. Repository unit tests, the environment gate and the task test command pass; the only residual weakness is a block of research-action schemas duplicated with the product agent's declaration, which changes no behaviour.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/planner.py`
- `tests/test_planner_native.py`
- `tests/test_question_native.py`

## Requirements

- **AC-1**: Against a model service that supports native tool calling, the planner declares its stage-allowed actions through that capability, declares no action belonging to another stage, and includes producing the ordered backlog and asking the owner a clarifying question among the declared actions.: pass — planner_declaration() returns the planner's research actions, produce_plan and the shared ask_owner action; test_the_planner_declares_only_its_stage_actions_natively asserts the exact declared name set, asserts product, spec, review and coding actions are absent, and asserts the declared tool specs and the native instruction reach the model.
- **AC-2**: A structured call returned by the model for producing the plan or for asking the owner a question is executed as the corresponding planner action without reading markup or guessed structure from the model's text, and a returned call naming an action not allowed at the planner's stage is not executed as a planner action.: pass — The planning loop dispatches on the returned call name and its parsed arguments; names outside the declaration are answered with a failed-call tool message listing the declared actions, and test_structured_research_runs_and_unknown_actions_are_rejected confirms a product update call is refused and leaves product state unchanged.
- **AC-3**: A planner run given a structured call yields the same observable planning outcome as the text path yields for the same request, and the recorded plan cites the decision the model actually took.: pass — test_a_structured_plan_call_yields_the_text_path_outcome compares tasks, repositories and notes between the native and text runs on the same payload and checks the created task list; the parsed call arguments are the plan that is written and queued, so the artifact reflects the model's structured decision.
- **AC-4**: A planner clarifying question raised through native tool calling is recorded for the owner, pauses planning, and after the owner's recorded answer the plan continues from that answer instead of ending as a planning error; the question supports several questions at once, choice among offered options, free text and multi-select.: pass — The ask_owner branch reuses questions.record, read_call, repeated_request and action_result and the existing pause and resume flow; the native multi-question test asserts the recorded questions with their options, multi_select flags and free-text availability, and the continued plan after the answer is recorded.
- **AC-5**: With a model service that does not support native tool calling, the planner reaches the same planning outcomes — the ordered backlog and the owner question — through the existing text path, and the rest of the process behaves as before.: pass — The text branch and its instructions are preserved; the declaration and native instruction are applied only when tool support is reported, and the text-run half of the parity test exercises that path.
- **AC-6**: No hard limit or retry counter interrupts the planner when the model keeps answering without a usable result, and planning does not terminate on a newly introduced counter for that situation.: pass — The diff adds no attempt, turn or repetition counter; the loop keeps feeding the failure back to the model until a usable result arrives, matching the shared foundation's documented no-counter invariant.
- **AC-7**: The roles that already declare their actions natively keep their existing behaviour and nothing they already do is weakened, while the planner's own checks fail when the planner regresses to reading markup or guessed structure out of the model's text while native tool calling is available.: pass — No shared native-tool module or other role's module is modified. tests/test_planner_native.py drives planning only through complete_with_tools with no plan text supplied, and tests/test_question_native.py's tool client raises when complete() is called, so a planner that reverted to interpreting model text while tools are available fails these checks.
- Review-only: no test, guard or automated check that reads documentation text is added (D-106, D-123).: pass — The two added check modules drive the planner and question files only; none opens or asserts on a documentation file.
- Review-only: the attributed change contains no unrelated, temporary, debug or generated file, and the shared owner-question mechanism and its terminal presentation are unchanged.: pass — The commit touches exactly src/forgel/planner.py, tests/test_planner_native.py and tests/test_question_native.py; src/forgel/questions.py and the terminal question presentation are untouched.
- Review-only: code quality of the diff (no logical errors or architectural problems).: pass — Dispatch order is sound (declaration membership check, then ask_owner, then the research set, then produce_plan), argument parsing handles mappings, strings and non-objects, and tool observations are capped. The research-action schema block duplicates the one already in product.py and the final dispatch relies on the earlier membership check, which is redundant but not defective.

## Blocking

- none

## Test Removals

- none


