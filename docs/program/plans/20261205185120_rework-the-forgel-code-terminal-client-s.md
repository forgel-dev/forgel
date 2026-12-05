# Plan: Rework the Forgel Code terminal client's screen so that it opens with an ASCII logo together with the engine version and the Forgel Code version, shows a compact working-state section of at most two rows for the selected project — the task in progress, the last completed task with a count of completed tasks and the next queued task with a count of tasks still queued, or a plain statement that no project is selected — instead of printing the entire completed-task history, and gives the current project, the task list, the current work and the input window visually distinct colours with a border around the input window; all of it proven by the client's real-terminal end-to-end verification, which must still fail on repeated status output, a vanishing selection or a delayed keystroke.

- Plan: `20261205185120_rework-the-forgel-code-terminal-client-s`
- Project: `forgel-1d2bf685`
- Created: 2026-12-05T19:08:05+00:00
- Tasks: 5

## Notes

The request is a self-contained screen rework of the Forgel Code client, so no reference product or external interface needs researching; the behaviour is fully stated by the owner. Both repositories already exist in the project graph (engine `main`, client `code`), so none is added or created. I kept the split the release requirements gate already accepted: the screen behaviour belongs to `code`, and the real-terminal end-to-end proof belongs to `main`, whose environment contract already carries the client's real-terminal run, so each task stays a single change in a single repository. Ordering: the compact work-state section comes first because the colour task must colour that region and the terminal proof must assert it; the identity block is independent and sits second so the later verification can assert it; colouring and the input border close the client side once both new regions exist; the two verification tasks come last, one for the work-state section and one for the identity block and region colours, each in `main` where the terminal harness lives, and both keep the existing failure conditions (repeated status output, vanishing selection, delayed keystroke). Assumptions: no engine behaviour change is planned, since the engine already reports its own version and the client already receives the selected project's task list from which the in-progress, last completed and next queued entries and their counts are derived; if the real-terminal run shows the client cannot obtain that state, that stays client work. The harness is assumed to exercise the client from the sibling working tree rather than a published release, so it sees the screen work of the earlier tasks. The five tasks of the previous plan for this release were cancelled, so no committed screen work is carried over; each client task states the full outcome so any residue of the cancelled attempts is finished rather than repeated.

## Release review findings

task 3 [coverage]: The recorded requirement FR-7 and the goal demand that the compact work-state section keep showing the correct in-progress, last-completed and next-queued facts while the session stays open and work moves, updating in place without appending a line per change and without reprinting history — and that 'all of it' is proven by the client's real-terminal end-to-end verification. Task 0 states this behaviour, but its only check is 'judged by review of that session' (a manual observation of an open session), and task 3 (and task 4) exercise only the first screen: task 3's requirements list a single first-screen assertion ('in that session the verification asserts that the working-state area occupies at most two rows of the first screen...'), the second-project isolation case, the no-project case, the history-dump regression and the preserved typing/scroll/selection/diff checks, but never a session in which the current task finishes and the next one starts. Consequently task 3 can pass while the section reprints history or fails to follow the work, and the goal stays unmet. Correction: add to task 3 a real-terminal step that, within one open session, lets the in-progress task complete and the next queued task start, and asserts that the same two-row area moves to the new in-progress / last completed / next queued task with its counts and that no new completed-task history block is printed — with its recorded screen as evidence and a missing exercise reported as a failure, never a skip.

## Release review

The release review found the set sufficient. Covered requirements: 9.

## Repositories

- none

## Backlog

1. `20261205190805_show-a-compact-project-scoped-work-state` Show a compact project-scoped work state instead of the task history
   - repo: code
   - spec: `docs/program/specs/20261205190805_show-a-compact-project-scoped-work-state.md`
   - summary: The screen must stop printing the whole list of completed tasks and instead carry a working-state section of at most two rows describing only the selected project: the task currently in progress, the last completed task with the number of completed tasks, and the next queued task with the number of tasks still queued, or a plain statement that no project is selected when there is none. The section reflects the project's work as it changes while the session stays open, and displaying or refreshing it never prints the history, never duplicates status output and never disturbs typing, scrolling, selection or copying.

2. `20261205190805_open-the-session-with-an-ascii-logo-and-` Open the session with an ASCII logo and both product versions
   - repo: code
   - spec: `docs/program/specs/20261205190805_open-the-session-with-an-ascii-logo-and-.md`
   - summary: Starting the client must show an identity block: an ASCII logo together with the version of Forgel Code and the version of the engine the client is talking to, taken from the engine's own version report. The block is shown once at session start, stays readable on a terminal without colour, and is never reprinted by typing, scrolling, resizing or refreshing other regions; a missing or unreadable engine version is reported plainly instead of being invented.

3. `20261205190805_give-each-screen-region-its-own-colour-a` Give each screen region its own colour and border the input window
   - repo: code
   - spec: `docs/program/specs/20261205190805_give-each-screen-region-its-own-colour-a.md`
   - summary: The current project, the task list, the current work and the input window must be visually distinguishable by colour, and the input window must be enclosed in a border, so the regions are told apart at a glance. When colour is unsupported or disabled the layout stays readable and the regions stay separable, and adding this styling must not reintroduce repeated status output, a selection that disappears or delayed echo of typed characters.

4. `20261205190805_assert-the-compact-work-state-in-the-rea` Assert the compact work state in the real-terminal end-to-end run
   - repo: main
   - spec: `docs/program/specs/20261205190805_assert-the-compact-work-state-in-the-rea.md`
   - summary: The client's real-terminal end-to-end run must exercise a real interactive terminal session of the installed client over the engine and assert the new working-state section: at most two rows scoped to the selected project, showing the in-progress task, the last completed task with its completed count and the next queued task with its queued count, and the plain no-project statement when no project is selected. The run fails when the client prints the completed-task history again, and it keeps failing on repeated status output, a vanishing selection and a delayed keystroke.

5. `20261205190805_assert-the-startup-identity-block-and-re` Assert the startup identity block and region colours in the real-terminal end-to-end run
   - repo: main
   - spec: `docs/program/specs/20261205190805_assert-the-startup-identity-block-and-re.md`
   - summary: The same real-terminal end-to-end run must assert that opening the client shows an ASCII logo with the engine version and the Forgel Code version, and that the current project, the task list, the current work and the bordered input window are visually distinct. The run fails when the logo, either version, the region colours or the input border is missing, and it still fails on repeated status output, a vanishing selection and a delayed keystroke.

