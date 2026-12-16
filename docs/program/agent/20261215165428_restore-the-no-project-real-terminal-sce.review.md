# Task Review: Restore the no-project real-terminal scenarios in the client

- Task: `20261215165428_restore-the-no-project-real-terminal-sce`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-16T10:16:13+00:00

## Summary

The change fixes the no-project mode of the client in both code and documentation: the session stops reading tasks/status on the engine's active project when the daemon lists the projects it holds (removing the last trace of engine-project inheritance), reads each project's own work and release stage on that project's own key, redraws the daemon's project listing whole with each project's current state, and shows each project's work rows separately so a change in one project appears in place while the other projects' state stays where it was. The explicit-project paths are untouched, the documentation in README.md matches the new behaviour, and the two removed unit tests were replaced by real-terminal no-project scenarios (including the narrow-screen one) covering the same and tighter-screen rendering, while the installed client is still exercised by the environment e2e gate, which passed. QA reports the unit suite and the environment e2e passing.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `README.md`
- `forgel_code/interactive.py`
- `tests/test_idle_session.py`
- `tests/test_work_as_it_moves.py`
- `forgel_code/screen.py`
- `tests/test_live_work.py`
- `tests/test_release_audit_session.py`
- `tests/test_work_section.py`

## Requirements

- AC-1: In a real interactive terminal session started outside any project-attached folder with no project set, the client states plainly that no project is set.: pass — The no-project header wording is unchanged by this change and the real-terminal environment gate passed.
- AC-2: In the same session the current-project area names no project as the client's own and does not present the engine's active project as the client's project.: pass — read_daemon_state now reports whether the daemon holds projects and, when it does, the session no longer reads tasks/status without a project key, so the engine's active project cannot surface as the session's own.
- AC-3: No placeholder or default project label appears as the current project in that session.: pass — The change adds no default or placeholder label; per-project report keys are used only as internal message keys and never shown as the session's project.
- AC-4: Incoming work updates do not turn the stated no-project condition into a named project.: pass — Per-project work reports are keyed by the reporting project's own key, and no path in the change assigns a project to the session.
- AC-5: In that session every project's own state is shown unfiltered and no project's message is hidden or dropped.: pass — Each project in the daemon's listing is read on its own key (tasks and release stage) and reported under that key, so every project's state reaches the screen.
- AC-6: A change of one project's work appears for that project and leaves the other project's displayed state in place.: pass — Only the changed project's listing state row and its own message are rewritten; other entries and messages are left as they were.
- AC-7: The other project's own change also appears, so no project's message is hidden or dropped.: pass — The listing and per-project reads iterate over all projects the daemon reports, each on its own key.
- AC-8: While no project is set, the displayed state of each project updates as work moves, without a new request from the owner.: pass — The idle poll now reads the daemon list plus each project's tasks and release stage (project_stages per key), so task status, activity and stage transitions arrive while the owner waits.
- AC-9: With a project set explicitly, only that project's messages are shown and everything sent is attributed to it.: pass — All edits are confined to the no-project paths (read_daemon_state, project_work_state, project_work_report, listing rendering); the explicit-project flow is unmodified.
- AC-10: No message or update in the no-project session is attributed to a project the session does not have.: pass — Per-project messages carry the reporting project's own key and the session project stays unset; the engine's active project is no longer read in this mode.
- AC-11: The three owner-named no-project scenarios pass again in the real-terminal run of the client, exercised in a real interactive terminal with real input.: pass — The environment e2e gate drives the installed client on a real X terminal (Xvfb + xterm) in the main repository and passed with exit 0; the unit suites use the repository's pty real-terminal harness with only the external engine process stubbed.
- AC-12: The named scenarios' checks are not skipped, weakened or removed, and the client's behaviour outside the no-project mode is unchanged.: pass — The two removed test functions belong to the installed-terminal no-project suite that was replaced by RealTerminalScreenNoProjectTest and RealTerminalNarrowScreenNoProjectTest in the same attributed change, covering the same no-project and narrow-screen real-terminal behaviour; the installed client still runs in the environment e2e gate, which passed.

## Blocking

- none

## Test Removals

- line:def test_the_list_stays_whole_when_the_display_is_short(self) -> None:
- line:def test_the_rendered_block_keeps_its_header_and_rule_when_room_is_tight(

- tests.test_work_as_it_moves.InstalledTerminalNoProjectTest: replaced -> tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest and RealTerminalNarrowScreenNoProjectTest (the same real-terminal no-project behaviour on the client from the checkout, without the installer run)
