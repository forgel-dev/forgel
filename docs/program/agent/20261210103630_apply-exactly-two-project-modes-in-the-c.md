# Agent Run: Apply exactly two project modes in the client

- Task: `20261210103630_apply-exactly-two-project-modes-in-the-c`
- Status: `done`
- Repository: `code`
- Steps: 24
- Finished: 2026-12-10T11:43:06+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A daemon message that names no project is shown in both modes, because filtering can only place a message that carries a project; this is the risk mitigation recorded in the spec assumptions.
- The owner's set/clear requests are the existing session phrases `switch to <key>`, `clear the project` and `no project`; the switch still asks the engine to select the project in its session but is never recorded for the working place, so a later session is decided by its folder alone.
- Clearing the project affects only the running session's mode; the engine-side selection made by an earlier switch is left as it was, as the spec's assumptions state.
- The undetermined state is presented as its own statement (`the active project could not be determined`, with the cause) and never as `project: none`, so the two are distinguishable on screen.

## Test Removals

- tests/test_project.py::ResolutionTest::test_the_resolution_asks_the_folder_and_the_engine_project: replaced -> tests/test_project.py::ResolutionTest::test_the_engine_project_is_never_asked_about
- tests/test_project.py::ResolutionTest::test_a_project_selected_earlier_does_not_hide_the_engine_project: replaced -> tests/test_project.py::ResolutionTest::test_a_project_selected_earlier_does_not_fill_an_empty_folder
- tests/test_project.py::ResolutionTest::test_the_engine_project_is_used_when_no_folder_names_one: replaced -> tests/test_project.py::ResolutionTest::test_the_engine_project_never_becomes_the_sessions_project
- tests/test_project.py::ResolutionTest::test_no_project_is_named_when_neither_source_has_one: replaced -> tests/test_project.py::ResolutionTest::test_no_project_is_the_outcome_when_no_attached_repository_contains_it
- tests/test_project.py::ResolutionTest::test_a_source_that_cannot_be_asked_is_reported: replaced -> tests/test_project.py::ResolutionTest::test_a_source_that_cannot_be_asked_is_reported_as_undetermined
- tests/test_project.py::ResolutionTest::test_a_folder_that_cannot_be_consulted_is_reported: replaced -> tests/test_project.py::ResolutionTest::test_a_folder_that_cannot_be_consulted_leaves_the_project_undetermined
- tests/test_project.py::ResolutionTest::test_the_folder_wins_over_the_engine: replaced -> tests/test_project.py::ResolutionTest::test_the_folder_decides_although_the_engine_works_on_another_project
- tests/test_project.py::ResolutionTest::test_the_folder_is_asked_about_before_the_engine: replaced -> tests/test_project.py::ResolutionTest::test_only_the_folder_is_asked_about
- tests/test_project.py::ScreenTest::test_an_engine_project_reads_as_inherited: replaced -> tests/test_project.py::ScreenTest::test_an_engine_project_is_never_shown_as_active
- tests/test_project.py::ScreenTest::test_a_folder_below_an_attached_place_inherits_that_place: replaced -> tests/test_project.py::ScreenTest::test_a_folder_below_an_attached_place_belongs_to_that_place
- tests/test_project.py::EngineFailureTest::test_an_engine_that_cannot_be_asked_leaves_no_project_active: replaced -> tests/test_project.py::EngineFailureTest::test_an_engine_that_cannot_be_asked_leaves_the_project_undetermined

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 24
- Estimated input tokens (all calls): 1002639
- Provider input/output tokens: 1139906 / 10091
- Provider cache hit/miss tokens: 1087104 / 52802
- Estimated prompt at the end: 60250 tokens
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

Applied exactly the two project modes to the client. The active project now comes from one place only, the startup folder: `forgel_code/project.py` asks the engine which project owns that folder, and returns one of three distinct outcomes — the folder's project (`FOLDER`), no project at all (`NONE`) when no attached repository contains the folder, or undetermined (`UNKNOWN`) when the folder could not be consulted. The engine's own current project is never asked about and never becomes the session's project, and a project selected earlier never decides the folder.

The session (`forgel_code/interactive.py`) resolves the project once, before the first screen, and never again, so a later switch or clear stays in force. The header names the active project together with its origin (`from the startup folder` or `your own selection`) or states plainly `project: none (no project is set)`; a folder that could not be consulted reads as `the active project could not be determined` with the cause stated, kept distinct from the no-project mode. `switch to <key>` sets the owner's project immediately and re-reads the state for it; `clear the project` returns the session to exactly the no-project mode (project, origin, remembered state, work section all reset) and nothing sent afterwards carries a project. The working-state section shows only the active project's tasks and, with no project or an undetermined one, states that instead of showing another project's tasks.

`forgel_code/stream.py` now carries the project (or every name of it) a daemon event gives, and the session shows a message only when it names no project or names the active one; with no project active nothing is filtered. A message naming a project never changes the mode.

Documentation states the same behaviour: the README's "Active project" section, the engine contract's event `project` field and the changelog entry. `tests/test_project.py` was reworked to cover the two modes: folder resolution at the root and below it, no inheritance from the engine, an earlier selection never deciding, the undetermined state, filtering in both modes, clearing showing previously hidden messages, the owner's switch, attribution of what is sent, and the screen/working-state statements. `python3 -m unittest tests.test_project` passes 47 tests.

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

## Final Test Output

```
...............................................
----------------------------------------------------------------------
Ran 47 tests in 20.739s

OK

```

## Actions

- recall — Recover the exact edits and test results from the previous session before finishing.
- read_file: forgel_code/project.py — Review the project-mode module as it now stands.
- read_file: tests/test_project.py — Check the updated project tests for leftovers.
- run: ['python3', '-m', 'unittest', 'tests.test_project', '-v'] — Confirm the project tests still pass after the final edit.
- bash: grep -n "project\|Project\|daemon\|clear" forgel_code/interactive.py | head -120 — Review the project-mode paths in the session implementation.
- search_files: project\.(SELECTION|FOLDER|NONE|UNKNOWN)|resolution\.|_resolve_project|folder_failure|section_project|active_project @ forgel_code — Inspect how the resolution is used in the session and the screen.
- search_files: inherit|inherited|engine's current project|engine project @ forgel_code — Ensure no inheritance path remains in the client.
- read_file: forgel_code/interactive.py — Review the resolution entry point.
- read_file: forgel_code/interactive.py — Review switching and clearing the project.
- search_files: selected\(\)|save_project|def selected|def save_project @ . — Determine whether the stored project selection is still read anywhere.
- search_files: project_names|project_key|daemon_messages|def use_project|filter @ forgel_code — Review the daemon message filtering implementation.
- read_file: forgel_code/interactive.py — Review the daemon message filtering in the session.
- read_file: forgel_code/stream.py — Review how an event records the project it names.
- search_files: project_from_folder|project_selected|project_none|project_unknown|project_folder_unreadable|no_project|section_no_project @ forgel_code — Verify every project-mode message key exists in both languages.
- read_file: forgel_code/interactive.py — Read the undetermined/folder-failure messages in every language.
- read_file: forgel_code/interactive.py — Review the working-state section in the no-project mode.
- search_files: project-for|project_for|inherit|active project|no project @ docs/engine-contract.md — Verify the engine contract documents the folder-only resolution.
- search_files: startup folder|no project is set|inherit @ README.md — Verify the README states the two modes.
- read_file: docs/engine-contract.md — Read the contract sections changed for the project modes.
- read_file: README.md — Read the README project-mode section.
- search_files: clear the project|no project|clear_project|switch to|switch_project @ forgel_code — Verify the owner's set and clear requests are recognised.
- search_files: from \.project import|resolve_project|import project @ forgel_code — Confirm the session imports the resolution without leftovers.
- read_file: forgel_code/interactive.py — Review the first-screen resolution and the failure statement.
- run: ['git', 'status', '--porcelain'] — List the files this task changed so done.files is accurate.
- run: ['git', 'diff', '--stat'] — See the size of each changed file.
- run: ['git', 'diff', '-U0', 'tests/test_project.py'] — Enumerate removed test methods to justify them.
- bash: git diff -U0 tests/test_project.py | grep '^-    def test_' — Enumerate the removed test methods precisely.
- run: ['git', 'diff', '-U0', '--', 'tests/test_project.py'] — Inspect the middle of the test diff that was truncated.
- run: ['python3', '-c', "import subprocess,re\nold=subprocess.run(['git','show','HEAD:tests/test_project.py'],capture_output=True,text=True).stdout\nnew=open('tests/test_project.py').read()\not=set(re.findall(r'def (test_\\w+)',old)); nt=set(re.findall(r'def (test_\\w+)',new))\nprint('removed:',sorted(ot-nt)); print('added:',sorted(nt-ot))"] — Compare old and new test method names to report removals precisely.
- search_files: engine_failure|project\.ENGINE|ENGINE\b|inherited from the engine @ . — Confirm no code or test still references the removed inheritance.
- read_file: forgel_code/interactive.py — Check the project imports in the session module.
- run: ['git', 'diff', '--', 'forgel_code/stream.py', 'forgel_code/project.py', 'forgel_code/interactive.py', 'docs/engine-contract.md', 'CHANGELOG.md'] — Review the product diff for coherence before finishing.
- search_files: ^class .*Event|\.projects @ forgel_code — Check event subclasses for compatibility with the new field.
- search_files: ^from \.|^import  @ forgel_code/engine.py — Check for a circular import through the engine module.
