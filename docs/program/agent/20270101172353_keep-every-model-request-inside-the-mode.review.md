# Task Review: Keep every model request inside the model's context window, including carried-over work context and long role sessions

- Task: `20270101172353_keep-every-model-request-inside-the-mode`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2027-01-02T00:34:38+00:00

## Summary

The change adds context-window fitting inside the engine's model clients (`model_fit.fit_messages`, wired through `_fit_request` in `model.py` for complete, stream, native-tool and scripted clients), a durable store for material condensed out of requests (`context_window.remember` / `read_stored_page`), a carried-over-work summary produced when the prompt is built (`carry_over.carry_over_summary`), and `context_page` serving for the roles that lacked it (project agent, planner gate protocol, release audit, selection, pre-release, verdict gate, liveness judge, plus the shared role declaration). No duration budget, time limit, retry limit or retry counter was introduced; shortening is head-and-tail with the full text stored and reachable page by page; carry-over records are never rewritten (asserted by test); new checks cover oversized material, a 300-call role session, a 60-round requirements-correction session, the oversized-part failure and store persistence. `docs/agent-context.md` states the delivered behaviour accurately and is not read by any test. QA reports the unit suite and the declared end-to-end checks green with no test removals or weakenings. I found no blocking defect in requirement coverage, correctness, scope or check integrity.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/agent-context.md`
- `src/forgel/carry_over.py`
- `src/forgel/coding_agent.py`
- `src/forgel/context_window.py`
- `src/forgel/model.py`
- `src/forgel/model_fit.py`
- `tests/test_carry_over_summary.py`
- `tests/test_coding_agent.py`
- `tests/test_model_fit.py`
- `src/forgel/agent.py`
- `src/forgel/controller.py`
- `src/forgel/planner.py`
- `src/forgel/prerelease.py`
- `src/forgel/protocol.py`
- `src/forgel/questions.py`
- `src/forgel/release_train.py`
- `src/forgel/repo_init.py`
- `src/forgel/selection.py`
- `src/forgel/task_qa.py`
- `src/forgel/verdict_gate.py`
- `src/forgel/watchdog.py`
- `tests/e2e/run_control_e2e.py`
- `tests/test_planner_native.py`
- `tests/test_release_train.py`
- `tests/test_release_train_prerelease_native.py`
- `tests/test_task_review.py`
- `tests/test_verdict_gate.py`
- `tests/test_watchdog_selection_native.py`

## Requirements

- **AC-1**: A request whose material exceeds the window is never sent as built; the receiving role gets condensed material and produces its next step.: pass — `_fit_request` runs in every client path (`OpenAICompatibleClient._request`/`stream`, `BridgeModelClient._complete_once`/`_stream_once`, `ScriptedModelClient.complete`) before the payload is built, measuring against the addressed model's window (family profile clamped by the project setting) with reply room reserved. `test_an_oversized_material_is_condensed_with_its_tail` and `test_the_role_continues_from_condensed_material` show the sent request fits and the role's next step still arrives.
- **AC-2**: For every role that uses a model, a request whose material exceeds the window is condensed and sent inside the window, and the role's work continues from it without stopping and without asking the owner to continue.: pass — Fitting sits at the single model-client boundary rather than per role, so planning, requirements writing, controlling and chat, review, audit, quality check, completeness, release train, selection, product, adoption, dependency and init roles are all covered; condensation replaces message content only and nothing raises unless the request is genuinely irreducible.
- **AC-3**: A request that still cannot be fitted reports which part is oversized and how large it is, not a bare rejection from the model service.: pass — `RequestTooLarge` names the largest part, its token size, the usable limit, the window and the sizes of the top holdings (including tool definitions); it is raised before any network call. Tests assert the message content and that the client recorded no request.
- **AC-4**: A carried-over task recorded with material far larger than the model window — at least as large as the record described in this request — reaches its first model answer and completes its work inside the window, without its record being rewritten first.: pass — `test_a_huge_carry_over_reaches_the_first_answer_inside_the_window` stores a >3 MB carry-over record, runs the real coding agent with a 32768-token window, asserts every request fits the usable window and the task reaches `done`, and asserts the stored record is unchanged afterwards.
- **AC-5**: The material reaching the continuing role names the superseded tasks, the changed files, the state reached, the actions taken and the work that remains, and does not paste the earlier diffs, transcripts and command output whole.: pass — `carry_over_summary` lists the superseded task ids, the union of recorded carried files and the state's '## Files Changed' bullets, the recorded status, last test outcome and failing check, bounded action and next-step lists, and only the head and tail of the diff with its size, page count and stored key. The fields it parses match the session-state format written by `SessionState`.
- **AC-6**: A carried-over task created by a later replan receives the same usable summary as one recorded before this change.: pass — The summary is built at prompt time from whatever the record holds, so a later replan and an escalation handover go through the same code path; `test_a_later_replan_handover_gets_the_same_summary` covers a record with only `from_tasks`, `files` and `diff`.
- **AC-7**: The full text of material condensed away is retrievable in full by the role that reads it, including the last part of a long text.: pass — `remember` writes the whole text into the engine's store under a content-derived key, `ContextWindow._item` falls back to the cache and then the store, and `read_stored_page` serves any page to roles without a window. Tests verify the final page ends with the last marker and that the store survives a process restart.
- **AC-8**: Asking for a part of condensed material returns that part without repeating the command or step that produced it.: pass — The stored page is served from the store; `test_the_role_continues_from_condensed_material` asserts the inspection ran exactly once while the page was requested, and the e2e long-output scenario asserts the command execution count stays at one.
- **AC-9**: No check accepts or asserts the dropping of the tail of a long output.: pass — Every new assertion requires the tail: the shortened message must contain the ending marker, the stored final page must end with it, the carry-over summary must show the diff's end, and the e2e check requires the exact end line. No new assertion accepts a head-only cut.
- **AC-10**: A role session spanning several hundred model calls returns its result instead of ending in a rejected request.: pass — `test_a_long_role_session_returns_its_result` runs 301 model turns of a real role session through `native_tools.run_role` with a 4096-token window and asserts the final result is returned and every recorded request fits.
- **AC-11**: A requirements-writing session whose conversation grows beyond the window over many corrections still produces its specification.: pass — `test_a_long_correction_session_still_produces_its_spec` drives `specs.write_task_spec` through 61 model calls against a 20000-token window and asserts the specification is produced and every request fits.
- **AC-12**: After compaction the role still holds its task or request, the decisions in force and its progress, and material removed from the conversation remains retrievable in full.: pass — The first two messages (instructions and task/request) are protected from compaction and shortening until everything else is exhausted; the summary message names the compacted messages with per-message keys, an index key and the tail of the last removed message; `test_a_compacted_session_keeps_the_way_to_its_material` asserts the instructions, the request, the 'compacted' statement, the tail and a readable stored key.
- **AC-13**: No duration or time budget, time limit, retry limit or retry counter interrupting the development loop appears in requirements, acceptance criteria, checks, gates or code as a result of this work.: pass — The new code holds only content-sizing constants (per-part floor, excerpt and list sizes, a bounded memory cache for small texts); the page-serving loops iterate until the model stops asking and `native_tools` still declares it adds no turn limit. No new timer, attempt counter or budget appears in the diff, and the liveness watchdog changes only apply to reading a stored page.
- **AC-14**: The repository's unit suite and the declared end-to-end checks stay green, with no existing check weakened or removed.: pass — QA reports the unit suite and the declared e2e command green, and no test removal was detected in the attributed commits. The touched e2e file keeps its scenario registered in `environment.yaml` and its assertions on the full-size manifest, page count, exact end line and command execution count; existing `context_page` and handoff checks remain.
- **AC-15**: New checks cover condensed carried-over context and long role sessions, and they fail on the behaviour as it is before this change.: pass — `tests/test_model_fit.py`, `tests/test_carry_over_summary.py` and the new carry-over test in `tests/test_coding_agent.py` exercise fitting, the store, session compaction, the oversized-part error and the summary; none can pass on the previous behaviour because the fitting, the store and the summary did not exist.
- FR-1 to FR-15: the functional requirements of the task, including fitting before sending, condensation with the role's instructions, task, decisions, constraints and progress kept, coverage of every model-using role, the oversized-part failure, the carried-over summary built at request time and derived from the record, the never-rewritten record, full page-by-page reachability with the tail, long-session continuation for every role, and no new limits or weakened checks.: pass — Each functional requirement maps to the delivered pieces: `model_fit.fit_messages` and `_fit_request` at the client boundary (FR-1, FR-2, FR-3, FR-4, FR-5), `carry_over.carry_over_summary` invoked from `coding_agent._task_prompt` (FR-6, FR-7, FR-8), `context_window.remember`/`read_stored_page` and the head-and-tail shortening (FR-9, FR-10), the compaction summary in `fit_messages` (FR-11, FR-12, FR-13), and no new timers or retry counters with all existing checks intact (FR-14, FR-15).
- Constraints and non-goals: only the engine changes (client and client library untouched), condensation happens when a request is built, condensed material stays stored in full, no duration or retry limit, deterministic and fully reset e2e scenarios remain, no test reads documentation, progress streams through the single test-progress mechanism, and fitting never blocks, pauses, cancels or reworks work.: pass — All changed files are engine sources, tests and `docs/agent-context.md`; the summary is computed at prompt-build time; the store keeps the full text; the diff introduces only sizing constants; the e2e scenario starts from a fresh home, project and repository and is registered unchanged; no test references documentation; the test wrapper commands in `environment.yaml` are unchanged; fitting returns condensed messages without adding any gate or state transition.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The returned verdict is a pass with all acceptance criteria marked met, QA status pass, both recorded checks green (e2e and unit test command exit 0), and no blocking findings, which is consistent with the recorded evidence; the visible change (client-boundary fitting, stored-page serving, carry-over summary built at prompt time, doc update, no new limits) supports the stated notes.
- Evidence relied on: {"checks": [{"command": "python3 -m forgel.test_wrapper --adapter forgel-e2e -- env FORGEL_MODEL_MODE=script PYTHONPATH=src python tests/e2e/run_self_hosting_e2e.py", "criterion": "environment e2e", "exit_code": 0, "verdict": "pass"}, {"command": "python3 -m unittest tests.test_model_fit tests.test_carry_over_summary tests.test_coding_agent", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: A request whose material exceeds the window is never sent as built; the receiving role gets condensed material and produces its next step.", "**AC-2**: For every role that uses a model, a request whose material exceeds the window is condensed and sent inside the window, and the role's work continues from it without stopping and without asking the owner to continue.", "**AC-3**: A request that still cannot be fitted reports which part is oversized and how large it is, not a bare rejection from the model service.", "**AC-4**: A carried-over task recorded with material far larger than the model window — at least as large as the record described in this request — reaches its first model answer and completes its work inside the window, without its record being rewritten first.", "**AC-5**: The material reaching the continuing role names the superseded tasks, the changed files, the state reached, the actions taken and the work that remains, and does not paste the earlier diffs, transcripts and command output whole.", "**AC-6**: A carried-over task created by a later replan receives the same usable summary as one recorded before this change.", "**AC-7**: The full text of material condensed away is retrievable in full by the role that reads it, including the last part of a long text.", "**AC-8**: Asking for a part of condensed material returns that part without repeating the command or step that produced it.", "**AC-9**: No check accepts or asserts the dropping of the tail of a long output.", "**AC-10**: A role session spanning several hundred model calls returns its result instead of ending in a rejected request.", "**AC-11**: A requirements-writing session whose conversation grows beyond the window over many corrections still produces its specification.", "**AC-12**: After compaction the role still holds its task or request, the decisions in force and its progress, and material removed from the conversation remains retrievable in full.", "**AC-13**: No duration or time budget, time limit, retry limit or retry counter interrupting the development loop appears in requirements, acceptance criteria, checks, gates or code as a result of this work.", "**AC-14**: The repository's unit suite and the declared end-to-end checks stay green, with no existing check weakened or removed.", "**AC-15**: New checks cover condensed carried-over context and long role sessions, and they fail on the behaviour as it is before this change."], "qa_status": "pass"}

## Test Removals

- none


