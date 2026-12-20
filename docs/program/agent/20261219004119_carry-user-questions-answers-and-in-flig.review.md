# Task Review: Carry user questions, answers and in-flight interruption over the daemon API

- Task: `20261219004119_carry-user-questions-answers-and-in-flig`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-20T06:30:56+00:00

## Summary

The question listing, answer delivery and in-flight interruption requirements are documented and implemented coherently: the standalone daemon API contract now describes the pending-question listing with its project scoping, the accepted and refused answer forms including declining, the interruption operation with its reasons and interrupted outcome, and the version-1 contract that carries them; QA and the task test command are green and no test was removed. However, the change also adds unrequested client-facing contract surface in docs/daemon-api.md (the new `question` and `question_settled` live work-event stream events and their scoping/subscription rules, implemented in src/forgel/event_stream.py and src/forgel/live.py), which the task's requirements never ask for and which touches another part of the contract reserved by the non-goals; and that new event's documented field list omits the `project` field that the very same section says an unconfined subscription receives, leaving the contract text internally inconsistent for a client author.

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
- `docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.md`
- `docs/program/tasks/20261219004119_carry-user-questions-answers-and-in-flig.json`

## Requirements

- FR-1 / AC-1: a running daemon reports each pending question with prompt, options, single/multi-select and asked-at time, oldest first; with nothing pending a successful outcome saying there are none.: pass — docs/daemon-api.md `questions` now documents an oldest-first ordered list of pending questions with id, agent, session, prompt, options, multi_select, free_text and asked_at, and the shipped operation was exercised by the green task test command.
- FR-2 / AC-2: project scope of the listing; no-project returns all projects' questions each naming its project; the daemon's active project is never substituted.: pass — The `questions` section states the explicit parameter/session scope, the no-scope all-project list with a `project` field per entry, and that the daemon's active project is never used; the corresponding CLI text in docs/engine-behaviour.md was updated to match.
- FR-3 / AC-2: approval or staging gates never appear as questions; listing is read-only; empty listing is a success.: pass — The documentation states gates are never presented as agent questions and that listing never answers, declines, withdraws or advances a question; QA and the task test command pass.
- FR-4 / AC-3: an accepted answer delivered to a named pending question lets the waiting agent resume and removes it from the pending list.: pass — The `answer` section documents that a settled question leaves the pending list, reaches the asking agent exactly once and lets the waiting agent continue while the daemon keeps running.
- FR-5 / AC-4: accepted answer forms (single choice one option or own text alone, never both; multi-select several options optionally with own text; own text alone; declining is separate).: pass — The `answer` section states each accepted form and that `decline` records a settled decline distinct from an answer, matching the recorded client-visible question semantics.
- FR-6 / AC-5: refusal with a stated reason for empty, unknown option, several options for single choice, or option plus own text for single choice, leaving the question pending.: pass — The documentation lists each refused case with error `operation_failed` and a reason message, and states the question keeps its state; the task test command passes.
- FR-7 / AC-6: an answer to an unknown or no-longer pending question is refused with a stated reason and nothing further is recorded.: pass — The `answer` section explicitly refuses an unknown question id or an already settled question with a stated reason.
- FR-8 / AC-7: a named in-flight request stops on interruption, ends as interrupted keeping the answer text already delivered, and the daemon keeps serving.: pass — The contract adds `request_id`, the `interrupted` error code and the interrupted outcome carrying the delivered answer text, plus the `say` progress text events needed to deliver that text; QT and the task test command are green.
- FR-9 / AC-8: interruption outcome reports whether anything stopped and distinguishes unknown, finished, not_interruptible and already_interrupted.: pass — The `interrupt` result documents `interrupted` and `reason` with exactly those four values, success on both outcomes and no further effect on repetition.
- FR-10 / AC-9: with a project set only that project's requests can be interrupted and another project reads as unknown; with no project set any in-flight request may be stopped.: pass — The `interrupt` section documents the project-confined scope, the unknown-request reading for another project's request and the unconfined behaviour.
- FR-11 / AC-10: the standalone daemon API documentation covers listing, accepted and refused answer forms including declining, interruption with reasons and interrupted outcome, and the protocol version; correct by reading.: pass — All the required content is present and stated as the version-1 contract. As a defect of the unrequested stream additions, the new `question` event's documented field list omits the `project` field that the same section says an unconfined subscription receives, so that added text is not fully self-consistent; the required listing, answer and interrupt text itself is accurate.
- FR-12 / AC-11: the engine's established client-visible question behaviour is unchanged and the terminal client's real-terminal experience fails on a regression.: pass — The answer semantics (single choice, multi-select, decline, refusals) are unchanged. The task spec declares no end-to-end scope, the terminal client belongs to later releases (non-goal), and unit tests plus QA pass.
- Task rule: do not add interfaces the requirements do not name; non-goal: do not change any other part of the contract owned by other tasks of the release.: fail — docs/daemon-api.md adds `question` and `question_settled` live work-event stream events with their subscription and scoping rules, implemented through src/forgel/event_stream.py and src/forgel/live.py (both attributed to this task). No requirement in the task asks for question delivery over the event stream, and the live work-event stream is another part of the contract.
- Quality: the contract text added by the change must be internally consistent and usable by a client author.: fail — The `question` event row in docs/daemon-api.md enumerates id, agent, session, prompt, options, multi_select, free_text, asked_at, status, answer and pending, but a later paragraph in the same change says an unconfined subscription receives each question with its `project` field naming the project; the field list and the paragraph disagree.

## Blocking

- docs/daemon-api.md (with src/forgel/event_stream.py and src/forgel/live.py) adds unrequested question delivery over the live work-event stream (`question` and `question_settled` events with subscription and scoping rules); the task's requirements never ask for it and the non-goals reserve other parts of the contract.
- docs/daemon-api.md: the `question` event field list omits the `project` field that the same added section states an unconfined subscription receives, leaving the new contract text inconsistent for a client author.

## Test Removals

- none


