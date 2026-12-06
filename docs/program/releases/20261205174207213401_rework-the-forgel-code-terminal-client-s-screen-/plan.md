# Release plan 20261205174207213401_rework-the-forgel-code-terminal-client-s-screen-

- Project: `forgel-1d2bf685`
- Request: Rework the Forgel Code terminal client's screen so that it opens with an ASCII logo together with the engine version and the Forgel Code version, shows a compact working-state section of at most two rows for the selected project — the task in progress, the last completed task with a count of completed tasks and the next queued task with a count of tasks still queued, or a plain statement that no project is selected — instead of printing the entire completed-task history, and gives the current project, the task list, the current work and the input window visually distinct colours with a border around the input window; all of it proven by the client's real-terminal end-to-end verification, which must still fail on repeated status output, a vanishing selection or a delayed keystroke.
- Class: minor
- Status: running
- Created: 2026-12-05T19:08:06+00:00
- Plan: `20261205185120_rework-the-forgel-code-terminal-client-s`

## Request

Rework the Forgel Code terminal client's screen so that it opens with an ASCII logo together with the engine version and the Forgel Code version, shows a compact working-state section of at most two rows for the selected project — the task in progress, the last completed task with a count of completed tasks and the next queued task with a count of tasks still queued, or a plain statement that no project is selected — instead of printing the entire completed-task history, and gives the current project, the task list, the current work and the input window visually distinct colours with a border around the input window; all of it proven by the client's real-terminal end-to-end verification, which must still fail on repeated status output, a vanishing selection or a delayed keystroke.

## Repositories

- `main` — pending, preset python, base 0.3.0, planned 0.4.0
- `code` — pending, preset python, base 0.5.0, planned 0.6.0

## Tasks

- `20261205175634_identit-tsblock-und-bereichsfarben-im-ec` — Identitätsblock und Bereichsfarben im echten Terminal prüfen (main, cancelled)
- `20261205175634_jedem-bildschirmbereich-eine-eigene-farb` — Jedem Bildschirmbereich eine eigene Farbe geben und das Eingabefenster umranden (code, cancelled)
- `20261205175634_kompakte-arbeitszustands-sektion-im-echt` — Kompakte Arbeitszustands-Sektion im echten Terminal prüfen (main, cancelled)
- `20261205175634_kompakte-arbeitszustands-sektion-statt-a` — Kompakte Arbeitszustands-Sektion statt Aufgabenhistorie anzeigen (code, cancelled)
- `20261205175634_sitzung-mit-logo-und-beiden-versionen-er` — Sitzung mit Logo und beiden Versionen eröffnen (code, cancelled)
- `20261205190805_assert-the-compact-work-state-in-the-rea` — Assert the compact work state in the real-terminal end-to-end run (main, done)
- `20261205190805_assert-the-startup-identity-block-and-re` — Assert the startup identity block and region colours in the real-terminal end-to-end run (main, done)
- `20261205190805_give-each-screen-region-its-own-colour-a` — Give each screen region its own colour and border the input window (code, done)
- `20261205190805_open-the-session-with-an-ascii-logo-and-` — Open the session with an ASCII logo and both product versions (code, done)
- `20261205190805_show-a-compact-project-scoped-work-state` — Show a compact project-scoped work state instead of the task history (code, done)
- `20261206133321_release-audit-after-the-owner-selects-a-` — Release audit: After the owner selects a project, the client's resume command reports 'invalid (code, done)
- `20261206133321_release-audit-the-engine-s-task-store-wa` — Release audit: The engine's task-store, watchdog, release-train, task-review, controller and mo (main, pending)
- `20261206192954_release-audit-after-the-owner-selects-a-` — Release audit: After the owner selects a project through the client's own interface, asking to (main, pending)

## Audit

- Rounds: 2
- Verdict: fail
- Report: `docs/program/releases/20261205174207213401_rework-the-forgel-code-terminal-client-s-screen-/audit.md`
