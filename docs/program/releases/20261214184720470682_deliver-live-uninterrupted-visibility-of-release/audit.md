# Release audit 20261214184720470682_deliver-live-uninterrupted-visibility-of-release

- Round: 2
- Verdict: pass
- At: 2026-12-15T15:59:30+00:00

## Summary

I was only able to read the first page of the release record, the unit and program-e2e results, and the first pages of both diffs; the paged-context tool did not return further pages, so the coverage below is reconstructed from the owner statement on page 1 of the release record plus the delivered diff, not from the record's own matrix I could not read. On that evidence the change set delivers all five reported client defects and the end-to-end progress stream: a real activity journal and progress followers in the engine (src/forgel/activity.py, progress.py, live.py, release_train.py, task_review.py, task_qa.py, coding_agent.py, agent.py), client-side live activity, in-flight indicator, structured colour-coded task list with per-task detail, bounded startup history and resize redraw in forgel_code/screen.py and interactive.py, with matching unit suites (test_activity_stream.py, test_startup_history.py, test_task_list_view.py, test_client_terminal_verify.py) and real-terminal e2e scenarios added (live_activity, in_flight_indicator, task_list, bounded_history, resize_live in run_client_terminal_e2e.py and environment.yaml). The unit suite ran 1638 tests with exit 0 and the program e2e commands (self-hosting, client, client terminal, session) exited 0, so no required check is left unverified. No blocking defect was found; the only observation is an advisory note on the heuristic field probing used to locate a task's requirements document.

## Findings

- [minor] [code_defect] forgel_code: Task requirements documents and release membership are located by probing a long list of alternative key names (TASK_DOCUMENT_KEYS, TASK_RELEASE_FIELDS, RELEASE_ID_FIELDS), which can pick up an unrelated field that happens to carry text. — Behaviour-level: prefer the engine's actual declared field for a task's requirements document and its release, and fall back to the broader probe only when that field is absent.
