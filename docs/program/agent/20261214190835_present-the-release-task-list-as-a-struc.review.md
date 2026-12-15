# Task Review: Present the release task list as a structured colour-coded view with a structured detail view

- Task: `20261214190835_present-the-release-task-list-as-a-struc`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-15T04:21:25+00:00

## Summary

The change replaces the raw task listing with a structured, colour-coded task list and an on-demand detail view, adds status wording and a non-colour active marker, supports list and document scrolling, scopes tasks to the current release and project without inventing restrictions, and handles empty states explicitly. It is internally consistent, adds focused tests, removes no tests, and the QA environment end-to-end check passed.

## Requirements

- FR-1: Opening the task list shows a compact structured list of the current release's tasks, without requirements-document content or raw task records.: pass — The task-list command now opens the structured view, and list entries expose only name, status and active state for presentation.
- FR-2: Every status is shown with a consistent colour and its wording so meaning does not depend on colour alone.: pass — Status colours are centrally defined and status text is rendered alongside them.
- FR-3: The active task has a visible non-colour marker, and no active marker appears when no task is active.: pass — The view derives active state from the task's working state and uses a separate marker character.
- FR-4: Long task lists remain navigable, scroll with the current entry visible, and keep compact entries.: pass — The list view tracks a selected index and scroll position, with compact single-line entries.
- FR-5: Detail is never expanded in the list and is opened only for the selected task, one at a time.: pass — The view is modeled as either list mode or a single selected-task detail mode.
- FR-6: The detail view has labelled name, status and requirements-document sections, wraps the document, and states explicitly when none exists.: pass — Separate labels and wrapped document rendering are provided, including an explicit no-document message.
- FR-7: Long detail documents can be scrolled to the end, closing returns to the list, and reopening does not restore stale detail.: pass — Detail scrolling is tracked independently and opening the task list always starts in list mode.
- FR-8: The list is limited to the current release and the selected project where set, with explicit empty states and no added restriction when no project is set.: pass — Release scoping and optional project filtering are applied only from engine data or the session's explicit project.
- AC-7: Real interactive terminal verification exercises the structured list and task detail on the full stack.: pass — QA reports the environment end-to-end check passed; no skipped or substituted end-to-end evidence is recorded.
- Scope and repository rules: no unrelated files, no weakened or removed tests, and no changes outside the task's requested surface.: pass — The attributed changes are limited to the client task-view implementation and its tests, and no test removals were detected.

## Blocking

- none

## Test Removals

- none


