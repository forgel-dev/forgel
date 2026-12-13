# Task Review: Handle an owner message during a running release without interrupting the iteration

- Task: `20261213105736_handle-an-owner-message-during-a-running`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T20:34:21+00:00

## Summary

Re-examined the attributed commits against the specification. The three attributed commits deliver the required behaviour: pending.py turns the peak-hour queue into a per-project waiting queue that records text, project, session, sender and arrival moment, orders messages by an arrival-stamped name, lists only still-waiting records, and claims a message by an atomic move into the taken area before it is acted on; daemon.run_once takes the waiting messages up at the top of each project iteration (after the previous cycle's result is recorded and before new work starts), routes each one through CommandRouter and settles it once; chat.py and client_cli.py keep a message instead of handling it when a cycle is running, and CommandRouter exposes a keep_when_running guard so the take-up router acts on the message rather than re-queueing it, giving exactly-once take-up. The running cycle is not touched by the keep path, the release continues afterwards, and the new engine-behaviour.md passage describes the same behaviour as a stable, user-observable contract with an acceptance bullet. The previous scope finding was derived from a cross-task range diff: the release_stop/roadmap chat actions, the 'carried out these actions itself' narration and the two extra documentation sections named in the task's non-goals belong to other commits (193b298, 9252cff) that landed in main inside the attributed range, and are not part of this task's own commits; failing the task for them would fail it for other tasks' commits. The two uncommitted files (watchdog.py, test_progress.py) are correctly escalated and not committed. No tests were removed, and the locale strings and documentation needed by the change are included.

## Requirements

- FR-1: A message sent while a working cycle runs is accepted at once and kept with its text, sender, project and arrival moment.: pass — chat.py _message and client_cli.say queue the message through pending.queue_message when cycle_running is true, and pending.queue_message writes project, session, actor, text and queued_at the moment it arrives, returning immediately.
- FR-2: A kept message survives the engine stopping and starting again before it is taken up.: pass — Waiting messages are JSON records under the project's artifact tree and are re-read from disk by pending.waiting/list_messages on every iteration, so a restart between arrival and take-up leaves them waiting.
- FR-3: A waiting message is taken up when the next working cycle begins, not at the end of the release, of the task or of other work.: pass — run_once takes the waiting messages up at the start of each project iteration, before the next work step, and does not defer them to the end of a task or of the release.
- FR-4: Waiting messages are taken up in arrival order and a later message never overtakes an earlier one.: pass — The record name carries an arrival timestamp plus a unique tail and pending.waiting returns them sorted by name, and the daemon loops over them in that order.
- FR-5: A message is taken up exactly once and never produces a second action.: pass — pending.take_up claims the message by atomically moving it into the taken area before it is acted on, and daemon._take_up_message passes keep_when_running=False so the take-up router acts instead of re-queueing; the added exactly-once assertions in tests/test_pending_messages.py were run green.
- FR-6: A message arriving during a cycle neither stops, restarts, shortens nor aborts it; the cycle reaches the same outcome.: pass — The keep path only writes a pending record and returns a held reply; it does not raise RequestInterrupted or touch the running cycle, and the existing interrupt path is unchanged.
- FR-7: Steps, verification result, record and changes already produced stay in force and are not rolled back or repeated.: pass — Take-up is placed after the previous cycle's work and before new work and does not re-run or revert anything; the message is routed through the same CommandRouter as any other surface.
- FR-8: The action is decided only after the running cycle's result is recorded.: pass — Take-up happens at the boundary of run_once, which runs after the previous cycle has completed and its outcome written, so the routed action is decided against the recorded result.
- FR-9: After take-up the release continues with the remaining work it holds.: pass — Take-up continues into the normal project iteration instead of stopping or abandoning the release; the previous early-continue is gone and processing resumes with new work.
- AC-1 through AC-9 acceptance: the waiting record content, restart survival, next-cycle take-up, arrival order, exactly-once, unchanged cycle outcome, no repeated or undone step, action decided against the recorded result, and continued release work.: pass — Each acceptance point maps to pending.queue_message/waiting/take_up and daemon._take_up_message plus the keep path in chat.py and client_cli.py; QA passed local and environment and the task test command exited 0.
- Documentation is text and judged by reading; it must describe the behaviour without volatile implementation details and must not be guarded by a test.: pass — The new 'A message during a running cycle' passage and its acceptance bullet state observer-visible behaviour with no file, timing or internal-structure detail, and no test reads the documentation.
- Include every needed file and exclude unrelated, temporary, debug or generated files.: pass — The change ships pending.py, the daemon take-up path, the chat and client keep path, the cycle_running helper, both locale strings, the documentation and the tests it needs; the unrelated watchdog.py and test_progress.py changes are left uncommitted and escalated. The release_stop, roadmap and narration doc/code sections come from other commits (193b298, 9252cff) inside the attributed range, not from this task's commits.
- No weakened or deleted tests, and no unrequested feature in the attributed change.: pass — No test removals were detected and tests/test_pending_messages.py gained assertions; the attributed commits add only the mid-cycle keep and take-up behaviour required by the specification.

## Blocking

- none

## Test Removals

- none


