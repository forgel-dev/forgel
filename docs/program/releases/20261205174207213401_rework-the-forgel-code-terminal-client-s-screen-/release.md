# Release 20261205174207213401_rework-the-forgel-code-terminal-client-s-screen-

- Project: `forgel-1d2bf685`
- Request: Rework the Forgel Code terminal client's screen so that it opens with an ASCII logo together with the engine version and the Forgel Code version, shows a compact working-state section of at most two rows for the selected project — the task in progress, the last completed task with a count of completed tasks and the next queued task with a count of tasks still queued, or a plain statement that no project is selected — instead of printing the entire completed-task history, and gives the current project, the task list, the current work and the input window visually distinct colours with a border around the input window; all of it proven by the client's real-terminal end-to-end verification, which must still fail on repeated status output, a vanishing selection or a delayed keystroke.
- Class: minor
- Status: released
- Finalized: 2026-12-07T10:22:06+00:00

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
| `code` | python | 0.5.0 | 0.6.0 | v0.6.0 | 25ae33827d3540abb7a75c89996aafb0758eb0de | https://github.com/forgel-dev/code/releases/tag/v0.6.0 | — |
| `main` | python | 0.3.0 | 0.4.0 | v0.4.0 | 2dde284645a0989cf3574f51ad67bcf75d7d51fc | https://github.com/forgel-dev/forgel/releases/tag/v0.4.0 | — |
