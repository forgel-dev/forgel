# Release plan 0.4.0

- Repository: `main`
- Project: `forgel-1d2bf685`
- Release train: `20261205174207213401_rework-the-forgel-code-terminal-client-s-screen-`
- Request: Rework the Forgel Code terminal client's screen so that it opens with an ASCII logo together with the engine version and the Forgel Code version, shows a compact working-state section of at most two rows for the selected project — the task in progress, the last completed task with a count of completed tasks and the next queued task with a count of tasks still queued, or a plain statement that no project is selected — instead of printing the entire completed-task history, and gives the current project, the task list, the current work and the input window visually distinct colours with a border around the input window; all of it proven by the client's real-terminal end-to-end verification, which must still fail on repeated status output, a vanishing selection or a delayed keystroke.
- Class: minor
- Preset: python
- Version files: none
- Created: 2026-12-05T19:08:06+00:00

## What is included

- Identitätsblock und Bereichsfarben im echten Terminal prüfen (`20261205175634_identit-tsblock-und-bereichsfarben-im-ec`, cancelled)
- Kompakte Arbeitszustands-Sektion im echten Terminal prüfen (`20261205175634_kompakte-arbeitszustands-sektion-im-echt`, cancelled)
- Assert the compact work state in the real-terminal end-to-end run (`20261205190805_assert-the-compact-work-state-in-the-rea`, done)
- Assert the startup identity block and region colours in the real-terminal end-to-end run (`20261205190805_assert-the-startup-identity-block-and-re`, done)
- Release audit: The engine's task-store, watchdog, release-train, task-review, controller and mo (`20261206133321_release-audit-the-engine-s-task-store-wa`, done)
- Release audit: After the owner selects a project through the client's own interface, asking to (`20261206192954_release-audit-after-the-owner-selects-a-`, done)

## Artifacts

- Changelog: `CHANGELOG.md`
- Release record: `releases/0.4.0/release.md`
