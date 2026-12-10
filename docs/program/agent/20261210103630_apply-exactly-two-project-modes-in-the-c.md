# Agent Run: Apply exactly two project modes in the client

- Task: `20261210103630_apply-exactly-two-project-modes-in-the-c`
- Status: `done`
- Repository: `code`
- Steps: 47
- Finished: 2026-12-10T12:06:05+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The retry carried no reviewer or audit defect, so the committed change set was verified as a whole and no product code was changed in this attempt.
- A message that names no project is shown in both modes, because it cannot be placed and hiding it could hide work the owner needs.
- A startup folder that cannot be consulted (including an engine that cannot answer the folder question) is reported as undetermined, distinct from no project being set.
- An engine whose own confirmation fails is asked nothing at all; the session reports that startup failure and names no project.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 47
- Estimated input tokens (all calls): 1980078
- Provider input/output tokens: 2239506 / 17746
- Provider cache hit/miss tokens: 2131072 / 108434
- Estimated prompt at the end: 60983 tokens
- State: not needed

## Specification (`docs/program/specs/20261210103630_apply-exactly-two-project-modes-in-the-c.md`)

# Task Spec: Apply exactly two project modes in the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Apply exactly two project modes in the client |
| Project | — |
| Task | `20261210103630_apply-exactly-two-project-modes-in-the-c` |
| Plan | `20261210101435_make-the-forgel-code-terminal-client-red` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-10T10:36:30+00:00 |
| Source | Plan `20261210101435_make-the-forgel-code-terminal-client-red` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code decides its project in two steps: it derives the project of the start folder and, when that folder belongs to no attached repository, falls back to the project the engine is currently working on. As a result the owner sees and acts on a project they never set, messages of several projects mix on one screen, and an engine-internal selection silently decides what the client shows and where what the owner sends ends up. The client needs exactly two honest modes instead: one explicitly set project, or nothing at all with everything unfiltered.

**Outcome:** Forgel Code applies exactly two project modes and nothing else. A project is active when the start folder lies inside an attached repository or when the owner sets it during the session; in that mode only that project's daemon messages appear, everything the owner sends belongs to it, and the screen names it together with whether the owner chose it or the folder did. With no project active — because the start folder belongs to no attached repository, or because the owner cleared it — every daemon message appears unfiltered, nothing is hidden, and the client names no project of its own, so nothing is ever attributed to a project the owner did not set. Inheritance from the engine is gone: the project the engine is working on never becomes the client's project, neither at start nor later, an incoming message never changes the mode, and the screen plainly states that no project is set instead of showing another project's tasks.

## Product Intent

Make Forgel Code a dependable interactive terminal client whose project scope is unambiguous: exactly one explicit project, chosen by the owner or by the working folder, with everything attributed to it, or no project with every daemon message shown unfiltered, and nothing ever attributed to a project the owner did not choose.

## User Experience

Starting inside a folder of a repository attached to a project makes that project active and the screen says it came from the folder; setting a project during the session does the same and says the owner chose it. Only that project's daemon messages appear on screen, and everything typed belongs to it. Starting outside any attached repository, or clearing the project, leaves nothing set: every daemon message appears whatever project it belongs to, nothing is filtered, and the client states plainly that no project is set instead of showing another project's tasks. The project the engine happens to be working on never appears as the client's own project.

## Roadmap

—

## Goals

- Exactly one notion of the active project at any moment: chosen by the owner or derived from the start folder, and otherwise nothing.
- Only the active project's messages on screen when a project is active, and every daemon message when none is.
- Everything the owner sends belonging to the active project and to nothing else.
- No project ever inherited from the engine, at start or later.
- The screen always stating which mode is in force and where the active project came from.

## Non-Goals

- Redesigning the client's look, colours, logo or two-row working-state section
- Carrying out the engine's operations inside the client instead of handing them to the engine
- Reworking the escalated unrelated changes
- Changing how releases are audited or published
- Building the command suggestion list, the paste handling, the resize redraw or the agent question surface

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Exactly two project modes: an explicitly set project, chosen by the owner or from the folder, where only its messages are shown and everything is attributed to it, or no project where every daemon message is shown unfiltered. | D-047, owner's message item 4 |
| — | Inheriting the project from the engine's current project is removed. | D-048, owner's message item 4 |
| — | Inheritance of the project from the engine is dropped and replaces the earlier inheritance rule: when the project is set neither by the folder nor by the owner, Forgel Code shows every daemon message unfiltered. | D-052, owner's message choosing the first option and superseding D-038 |
| — | The active project is determined automatically from the current folder: when the folder lies inside a repository that is attached to a project, that project is set active at start. | D-037 |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | D-029 and D-033 |
| — | The previously delivered screen, colour and real-terminal requirements stay in force. | D-041 |
| — | The client is a thin user interface over the engine and takes nothing from inside the engine. | D-002 and D-004 |

## Functional Requirements

- **FR-1**: Starting in a folder that lies inside a repository attached to a project, at the repository root or anywhere below it, makes that project the active project, and the screen presents it as derived from the folder.
- **FR-2**: The owner can set the active project during the session; the chosen project becomes active immediately and stays active until the owner changes or clears it.
- **FR-3**: The owner can clear the active project in a running session, after which the client is in its no-project mode and everything behaves exactly as if no project had ever been set.
- **FR-4**: The project the engine is working on never becomes the client's active project, neither at start nor later; nothing observed outside the owner's own choice decides it.
- **FR-5**: A project chosen earlier in this session or left over from an earlier session never decides the active project of a start folder; only whether an attached repository contains that folder decides it.
- **FR-6**: When the start folder cannot be related to any attached repository because the engine could not answer, the client states that the project could not be determined, and that state is distinguishable from the no-project mode.
- **FR-7**: With a project active, only daemon messages belonging to that project appear, and a message belonging to any other project never appears.
- **FR-8**: With a project active, everything the owner sends belongs to that project explicitly, so the work it produces lands in that project and nowhere else.
- **FR-9**: With no project active, every daemon message appears whatever project it belongs to, and nothing is filtered or hidden.
- **FR-10**: With no project active, the client attaches no project of its own to what the owner sends, so nothing is attributed to a project the owner did not set.
- **FR-11**: A daemon message that names a project never makes that project active and never changes what is shown or how what the owner sends is attributed.
- **FR-12**: The client always states its mode: it names the active project together with whether the owner chose it or it came from the start folder, or it plainly states that no project is set.
- **FR-13**: The working-state section shows tasks of the active project only, and with no project active it states plainly that no project is set instead of showing tasks of any project.

## User Stories

- As the owner, I want the project of the folder I start in to become active automatically so that I do not set it by hand every time.
- As the owner, I want to set and clear the project during the session so that I decide which project I am working on.
- As the owner, I want to see only the chosen project's messages so that what I read is unambiguous.
- As the owner, I want everything I type to belong to the project I chose so that no work lands in another project.
- As the owner, I want everything unfiltered when I chose no project so that I see the whole daemon.
- As the owner, I want the engine's own project never to become mine without my decision so that nothing is attributed behind my back.
- As the owner, I want the screen to tell me which mode is in force so that I know what I am looking at.

## Acceptance Criteria

- **AC-1**: Starting inside a folder of an attached repository, at its root or a folder below it, makes that project active and the screen presents it as derived from the folder.
- **AC-2**: Starting where no attached repository contains the folder leaves no project active even when the engine is working on a project, and that engine project is not shown as active.
- **AC-3**: A project left over from an earlier session does not decide the active project of a start folder inside a different attached repository.
- **AC-4**: When the start folder cannot be related to any project because the engine could not answer, the client says the project could not be determined and does not present that as no project being set.
- **AC-5**: With a project active, a message from another project never appears, while a message from the active project does appear.
- **AC-6**: With a project active, a message the owner sends is reported as belonging to that project.
- **AC-7**: With no project active, messages coming from more than one project all appear in the same session.
- **AC-8**: After the owner clears the active project, a message from a previously hidden project appears, and a message the owner sends afterwards is not attributed to the cleared project.
- **AC-9**: A daemon message naming another project never changes the displayed active project or what the screen shows.
- **AC-10**: The screen names the active project and says whether the owner chose it or the folder did, and with no project active it states that no project is set.
- **AC-11**: With no project active the working-state section shows no tasks and states that no project is set.

## Work Packages

### 1. Choosing the project: start folder, the owner's choice and clearing
- Starting in a folder that lies inside a repository attached to a project, at the repository root or anywhere below it, makes that project the active project, and the screen presents it as derived from the folder.
- The owner can set the active project during the session; the chosen project becomes active immediately and stays active until the owner changes or clears it.
- The owner can clear the active project in a running session, after which the client is in its no-project mode and everything behaves exactly as if no project had ever been set.
- The project the engine is working on never becomes the client's active project, neither at start nor later; nothing observed outside the owner's own choice decides it.
- A project chosen earlier in this session or left over from an earlier session never decides the active project of a start folder; only whether an attached repository contains that folder decides it.
- When the start folder cannot be related to any attached repository because the engine could not answer, the client states that the project could not be determined, and that state is distinguishable from the no-project mode.
- Starting inside a folder of an attached repository, at its root or a folder below it, makes that project active and the screen presents it as derived from the folder.
- Starting where no attached repository contains the folder leaves no project active even when the engine is working on a project, and that engine project is not shown as active.
- A project left over from an earlier session does not decide the active project of a start folder inside a different attached repository.
- When the start folder cannot be related to any project because the engine could not answer, the client says the project could not be determined and does not present that as no project being set.

### 2. The two project modes in effect
- With a project active, only daemon messages belonging to that project appear, and a message belonging to any other project never appears.
- With a project active, everything the owner sends belongs to that project explicitly, so the work it produces lands in that project and nowhere else.
- With no project active, every daemon message appears whatever project it belongs to, and nothing is filtered or hidden.
- With no project active, the client attaches no project of its own to what the owner sends, so nothing is attributed to a project the owner did not set.
- A daemon message that names a project never makes that project active and never changes what is shown or how what the owner sends is attributed.
- With a project active, a message from another project never appears, while a message from the active project does appear.
- With a project active, a message the owner sends is reported as belonging to that project.
- With no project active, messages coming from more than one project all appear in the same session.
- After the owner clears the active project, a message from a previously hidden project appears, and a message the owner sends afterwards is not attributed to the cleared project.

### 3. The screen and the working state state the mode
- The client always states its mode: it names the active project together with whether the owner chose it or it came from the start folder, or it plainly states that no project is set.
- The working-state section shows tasks of the active project only, and with no project active it states plainly that no project is set instead of showing tasks of any project.
- A daemon message naming another project never changes the displayed active project or what the screen shows.
- The screen names the active project and says whether the owner chose it or the folder did, and with no project active it states that no project is set.
- With no project active the working-state section shows no tasks and states that no project is set.

## End-to-end Scope

—

## Scope Boundaries

- Determining the active project at start from the start folder alone
- Setting and clearing the active project during the session
- Removal of every path by which a project other than the owner's choice becomes active
- Showing only the active project's daemon messages when a project is active
- Attributing everything the owner sends to the active project
- Showing every daemon message unfiltered when no project is active
- Stating on screen which mode is in force and where the active project came from
- Keeping the working-state section consistent with the two modes
- Redesigning the client's look, colours, logo or two-row working-state section
- Carrying out the engine's operations inside the client instead of handing them to the engine
- Reworking the escalated unrelated changes
- Changing how releases are audited or published
- Building the command suggestion list, the paste handling, the resize redraw or the agent question surface

## Risks

- Filtering relies on daemon messages carrying project identity; a message that names no project cannot be placed by filtering, which is why such messages are kept rather than hidden.
- The full real-terminal verification of all client behaviours is a separate work item; until it is rewritten, a terminal scenario written for the removed inheritance still encodes it, and the release audit may report that scenario against this change.
- Removing the inheritance fallback can leave the owner with nothing active when the folder cannot be related to a project, so the undeterminable state must be stated plainly enough for the owner to set a project instead.
- Clearing the wrong project makes the owner act on an unintended project while the screen shows no filtering, so the mode statement must be unambiguous at all times.
- An owner who expected the engine's project to appear may read its absence as a defect; the mode statement has to make the absence explicit rather than silent.

## Open Questions

- None.

## Assumptions

- The unfiltered mode is reached only by starting where no attached repository contains the folder or by clearing the project; nothing else selects it.
- A daemon message that names no project is never hidden by filtering; only a message naming a project other than the active one is hidden, so an unidentified message cannot make the client hide work the owner needs.
- Everything the owner sends means the requests the client makes on the owner's behalf; with a project active those requests carry it, and with none active they carry no project.
- A project derived from the folder counts as an explicitly set project, because the owner's request names the folder as one of the two ways a project is set.
- Clearing the project affects only the running session and does not change any project the engine remembers for other channels.
- A project the client had shown before this change and that nothing sets any more stops being shown, which is the intended outcome.

## Related Documents

- docs/engine-contract.md

## Revision History

- 1.0.0 — initial specification of the two project modes.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages and removed implementation detail from every behavioural field.
- 1.2.0 — gave every work package an explicit title.


## Summary

The task's change set was already committed by the previous attempt and is complete against the specification; this attempt found no remaining failure, re-verified the whole change against the requirements and left the code unchanged.

What the delivered change does:
- The session's project comes from exactly one source, the startup folder: `forgel_code/project.py` asks the engine which project owns that folder (the engine's `project-for` report) and yields three distinct outcomes — the folder's project, no project at all when no attached repository contains the folder, and undetermined when that question could not be answered. The engine's own current project is never asked about, so it can never become the session's project, and a project selected earlier never decides a folder.
- The session resolves the project once, before the first screen, and never again, so an owner switch or clear stays in force. The header names the project with its origin (`from the startup folder` / `your own selection`), or says `project: none (no project is set)`, or states that the active project could not be determined with the cause, kept apart from no-project.
- Two modes in effect: with a project active only that project's daemon messages appear (a message naming no project is still shown because it cannot be placed) and every request the owner makes carries that project; with no project active every message appears unfiltered and no request carries a project. A message that names a project only decides whether it is shown, never the mode.
- `clear the project` (and its recorded phrasings) returns the session to exactly the no-project mode, resetting the section and the work it names; `switch to <key>` sets the project for the rest of the session and is never written to a working place.
- The working-state section shows tasks of the active project only and states plainly that no project is set (or that the project is undetermined) otherwise.
- README, CHANGELOG and the engine-contract record were updated to state the two modes and the message project field, and the inheritance wording was removed everywhere.

Verification: `tests/test_project.py` (47 tests, run with unittest and with pytest) covers resolution from the folder at the root and below it, closest attached repository, no-project despite an engine project, earlier selections, undetermined folder and unanswerable engine, headers and origins, project scoping of every request, message filtering in both modes, clearing, switching, and message-named projects never changing the mode. All pass. The neighbouring client suites (interactive, regions, localization, screen, session stream, work section, live work, actions, conversation — 205 tests) also pass. No documentation-reading test was added. The specification declares no end-to-end scope for this task, so none was run.

## Files Changed

- `CHANGELOG.md`
- `README.md`
- `docs/engine-contract.md`
- `forgel_code/interactive.py`
- `forgel_code/project.py`
- `forgel_code/stream.py`
- `tests/test_project.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_project", "-v"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "-U0", "tests/test_project.py"]` → exit 0
- `["git", "diff", "-U0", "--", "tests/test_project.py"]` → exit 0
- `["git", "diff", "--", "forgel_code/stream.py", "forgel_code/project.py", "forgel_code/interactive.py", "docs/engine-contract.md", "CHANGELOG.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project"]` → exit 0
- `["git", "log", "--oneline", "-12"]` → exit 0
- `["git", "show", "--stat", "HEAD"]` → exit 0
- `["git", "show", "HEAD", "--", "docs/engine-contract.md", "CHANGELOG.md"]` → exit 0
- `["git", "show", "HEAD", "--", "README.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_regions", "tests.test_localization", "tests.test_screen", "tests.test_session_stream", "tests.test_work_section", "tests.test_live_work", "tests.test_actions", "tests.test_conversation"]` → exit 0
- `["git", "show", "HEAD", "--", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-m", "pytest", "-q", "tests/test_project.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project"]` → exit 0

## Final Test Output

```
...............................................
----------------------------------------------------------------------
Ran 47 tests in 22.461s

OK

```

## Actions

- run: ['git', 'status', '--porcelain'] — See which files the previous attempt changed.
- run: ['python3', '-m', 'unittest', 'tests.test_project'] — Run the task test command to see the current failure.
- run: ['git', 'log', '--oneline', '-12'] — Inspect the commits made by the previous attempt.
- run: ['git', 'show', '--stat', 'HEAD'] — See what the last commit contains.
- read_file: forgel_code/project.py
- read_file: forgel_code/stream.py
- read_file: docs/engine-contract.md
- run: ['git', 'show', 'HEAD', '--', 'docs/engine-contract.md', 'CHANGELOG.md'] — See the previous attempt's documentation changes.
- bash: grep -n "project\|Project\|daemon\|filter\|selection\|Selection" forgel_code/interactive.py | head -160 — Locate the project mode logic in the session.
- bash: grep -n "def test_" tests/test_project.py — List the tests the previous attempt wrote.
- search_files: project\.(SELECTION|FOLDER|NONE|UNKNOWN)|resolution|_project|section_project|switch to|clear the project @ forgel_code/interactive.py
- search_files: def test_ @ tests/test_project.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: \.projects|visible|filtered|belongs to the project|project_active @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: def command @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: def build @ forgel_code/commands.py
- read_file: forgel_code/commands.py
- search_files: ensure_daemon|daemon @ forgel_code/interactive.py
- read_file: tests/test_project.py
- read_file: tests/test_project.py
- read_file: tests/test_project.py
- search_files: inherited from the engine|inherit the engine|engine's current project|engine project becomes @ .
- run: ['git', 'show', 'HEAD', '--', 'README.md'] — Check the README change of the previous attempt.
- search_files: self\.origin =|self\.project =|self\.folder_failure = @ forgel_code/interactive.py
- run: ['python3', '-m', 'unittest', 'tests.test_interactive', 'tests.test_regions', 'tests.test_localization', 'tests.test_screen', 'tests.test_session_stream', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_actions', 'tests.test_conversation'] — Confirm the related client suites are green in the committed state.
- run: ['git', 'show', 'HEAD', '--', 'forgel_code/interactive.py'] — Review the session change as a whole for correctness.
- read_file: pyproject.toml
- search_files: project\.ENGINE|ENGINE =|\bENGINE\b @ forgel_code
- run: ['python3', '-m', 'pytest', '-q', 'tests/test_project.py'] — Confirm the task tests also pass under the project's pytest runner.
