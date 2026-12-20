# Task Review: Carry user questions, answers and in-flight interruption over the daemon API

- Task: `20261219004119_carry-user-questions-answers-and-in-flig`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-20T06:06:46+00:00

## Summary

The change delivers question listing, answering, declining and in-flight interruption over the daemon API in a coherent way: scope resolution that never uses the daemon's active project, a running-request registry with per-project visibility, question and question_settled stream events, the versioned contract in docs/daemon-api.md and substantial socket-level tests, and QA passed the declared commands. Two defects remain in the task's own work. First, the rewrite of the `forgel questions` description in docs/engine-behaviour.md now describes a no-project mode that lists every project's questions, while the sentence immediately above it — untouched by the change — states the opposite rule ('A session with no project reports no questions, even while questions wait in projects, and one project's questions are never reported for another'); the document that defines the released behaviour now contradicts itself in adjacent sentences. Second, the existing parameterized command surface changed behaviour: the shared question-listing path now returns every project's pending questions when no project is set, so an existing client-visible surface used by the current interactive client no longer behaves as before, which the specification explicitly forbids; the new no-project semantics belong to the daemon API operation and could have been served in the API layer as was done for `interrupt`.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/daemon-api.md`
- `docs/engine-behaviour.md`
- `src/forgel/agent.py`
- `src/forgel/api_questions.py`
- `src/forgel/api_requests.py`
- `src/forgel/client_cli.py`
- `src/forgel/daemon_api.py`
- `src/forgel/event_stream.py`
- `src/forgel/forwarding.py`
- `src/forgel/live.py`
- `src/forgel/preemption.py`
- `src/forgel/questions.py`
- `tests/test_daemon_api.py`
- `tests/test_daemon_questions_interrupt.py`

## Requirements

- AC-1: Listing returns only pending questions of the caller's scope, oldest first, each with its text, asking agent, project, ordered option labels and descriptions, single- or multi-select indication and own-text availability; several pending questions appear as one ordered list.: pass — api_questions.pending_questions collects pending questions of the scoped project (or all projects), sorts them by asked_at then id and adds the project reference; Question.payload() carries prompt, agent, ordered options with labels and descriptions, multi_select and free_text.
- AC-2: Explicit-project mode never returns or affects another project's questions or requests, the no-project mode returns every project's pending questions each labelled with its project, and an unknown project or an unknown question yields a clear structured error.: pass — scope_project raises a clear error for an unknown project; the request registry hides a running request of another project as unknown; no-project listing labels each question with its project.
- AC-3: Listing leaves every question unchanged and answers nothing, an agent without the question allowance cannot create a pending question, and approval or staging gates never appear as questions.: pass — The listing only reads question_store.pending; the asking capability table is unchanged and approvals live in a separate store that the listing never reads.
- AC-4: Answers are accepted in every required form — one option, several options for a multi-select question, own text alone, options together with own text, and decline — and each is attached to the right question and asking agent.: pass — The answer operation delegates to the existing question store, which records the chosen options, own text and decline against the named question and its agent.
- AC-5: An empty answer, an unknown option, several options for a single-choice question, and an operation on an unknown or already settled question are each rejected with a clear structured error while question state stays unchanged.: pass — Validation in the question store rejects these and the API returns an operation_failed result; a settled question keeps its recorded state.
- AC-6: A settled question leaves the pending list and cannot be settled again, its answer or decline reaches the asking agent exactly once and never another question, and a group of questions delivers only after every question of the group is settled.: pass — Settlement, once-only delivery and grouped delivery are handled by the existing question store used by the API operation.
- AC-7: Answering through the daemon API lets a waiting agent continue while the daemon keeps running and without the engine's command surface, and two simultaneous answers to one question settle it exactly once.: pass — The api_questions answer path records the settlement in the shared project store the waiting agent reads; settlement is atomic in the store.
- AC-8: A following event stream announces a question when it is asked and whenever following starts, announces settlement after an answer or decline, announces nothing merely because questions were listed, and keeps these announcements in one stream with progress reports without displacing them.: pass — event_stream adds question and question_settled events on the same subscriber stream as work events, with pending questions reported at subscription start; listing questions emits nothing.
- AC-9: Interrupting the named in-flight request ends it at the next step boundary, starts no later step for it, leaves other requests and other projects unaffected, and needs no engine command surface.: pass — The registry sets a stop flag that the step checkpoint observes; other handles and other projects are untouched, and the operation is served over the API socket.
- AC-10: An interrupted request carries an interrupted outcome, emits no further text or steps, keeps its already-delivered partial answer recorded as interrupted, leaves the session usable, and lets messages queued after it start in order.: pass — The interrupted say outcome carries the delivered text, is recorded in the conversation as interrupted, and the session keeps its dialogue for the next request.
- AC-11: Interruption leaves pending agent questions and pending file-change confirmations untouched, and a later answer settles its question once without restarting or resuming the interrupted request.: pass — Interruption only sets the stop flag of the named request; it touches no question or file-change state and does not resume the ended request.
- AC-12: Interrupting an unknown, finished or not-running request yields a clear result stating nothing was interrupted, a naturally completed request keeps its natural outcome, and repeating an interruption has no further effect.: pass — The registry distinguishes unknown, finished, not_interruptible and already_interrupted, returns ok true with interrupted false and a stating text, and a repeated interruption changes nothing.
- AC-13: These operations return structured success and error results, a malformed request or an incompatible API version is refused before any state or work changes, and starting, stopping and checking the daemon stay engine operations outside the API.: pass — Request validation and the version gate run before execution in daemon_api; questions, answer and interrupt are contract operations while the daemon lifecycle stays a direct engine operation.
- AC-14: Several clients acting at once on the running daemon see one shared settled question state and one shared view of running requests, an answer or interruption from one is acted on for the others, and the daemon keeps running throughout.: pass — The request registry and the project question store are daemon-wide shared state served on the daemon's loop, so one client's answer or interruption is visible to the others.
- AC-15: Review of the daemon API contract confirms a third-party client author can implement question listing, answering, declining, interruption, project scoping, the related events and error handling from the documented text alone.: pass — docs/daemon-api.md documents request_id, the interrupted error and result shape, the questions/answer/interrupt operations with parameters and results, and the question and question_settled events with their scoping. The event table row omits the project field the ordering section describes, but the prose still makes the contract implementable.
- AC-16: The existing question and interruption behavior of the surfaces current clients use is unchanged, and no existing behavior or rule of those surfaces is weakened.: fail — The question-listing path shared with the parameterized `forgel questions` command now returns every project's pending questions when no project is set, where the previously documented rule in docs/engine-behaviour.md is that a session with no project reports no questions. docs/engine-behaviour.md now states both rules in adjacent sentences, and the existing command surface used by the current interactive client changed (src/forgel/client_cli.py); the new no-project listing semantics were required only for the daemon API operation.

## Blocking

- docs/engine-behaviour.md now contradicts itself about question scoping: the untouched sentence 'A session with no project reports no questions, even while questions wait in projects, and one project's questions are never reported for another' stands directly above the rewritten `forgel questions` bullet that says 'with no project set, every project's open questions are listed as one ordered list'. The change left the released-behaviour document internally inconsistent.
- The existing parameterized command surface changed behaviour (src/forgel/client_cli.py): listing questions with no project set now returns every project's pending questions instead of none, which changes a surface the current interactive client still uses and which the specification requires to stay unchanged. The new no-project listing semantics belong to the daemon API operation and could be confined to the API layer as was done for `interrupt`.

## Test Removals

- none


