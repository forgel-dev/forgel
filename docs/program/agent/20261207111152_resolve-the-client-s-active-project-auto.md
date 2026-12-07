# Agent Run: Resolve the client's active project automatically at startup

- Task: `20261207111152_resolve-the-client-s-active-project-auto`
- Status: `done`
- Repository: `code`
- Steps: 313
- Finished: 2026-12-07T15:22:44+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The engine's own project facts are exposed as `forgel project-for <folder>` (folder ownership, independent of any selection) and `forgel active` (the project holding the engine's current work), each answering with a top-level `project` object or null; this is taken from the engine source at its current internal version 0.5.0-alpha.1 and recorded in docs/engine-contract.md.
- Folder containment is asked once for the startup folder because the engine itself walks the attached repositories of every project; the client no longer enumerates enclosing directories.
- The client's declared minimum engine version is left unchanged in this task; an engine that cannot answer these questions is reported as 'could not be determined' rather than being paired with a remembered project, and the version pairing belongs to the release train.
- `use <key>` remains the engine-side session selection made by an explicit switch, shared with the owner's other channels; it is never written as a working place, which is what keeps a later session's startup project decided by its folder.

## Test Removals

- tests.test_project.ResolutionTest.test_the_startup_place_and_every_folder_above_it_are_asked_about: replaced -> The client no longer walks enclosing directories because `project-for` answers containment for the folder itself; the rule is covered by tests.test_project.ResolutionTest.test_an_enclosing_folder_attaches_the_project_it_carries, tests.test_project.ResolutionTest.test_the_closest_attached_folder_decides and tests.test_project.ScreenTest.test_a_folder_below_an_attached_place_inherits_that_place.

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 313
- Estimated input tokens (all calls): 37226682
- Provider input/output tokens: 39006567 / 208477
- Provider cache hit/miss tokens: 38679296 / 327271
- Estimated prompt at the end: 141012 tokens
- State: not needed

## Specification (`docs/program/specs/20261207111152_resolve-the-client-s-active-project-auto.md`)

# Task Spec: Resolve the client's active project automatically at startup

## Document Information

| Field | Value |
|-------|-------|
| Feature | Resolve the client's active project automatically at startup |
| Project | — |
| Task | `20261207111152_resolve-the-client-s-active-project-auto` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-07T12:52:31+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Today the Forgel Code client does not choose its active project from the place it is started in. It opens on whatever an earlier session left recorded, and the folder rule only holds for a place the owner already used the client in, so a folder inside a repository attached to a project that was never used through the client resolves to nothing; the project the engine is currently working on is not inherited either. The owner therefore has to select the project by hand in the common cases, and what the client shows is not necessarily the project the work belongs to.

**Outcome:** Starting the client resolves one active project by itself, in a fixed and stated order: the project owning the startup folder when that folder lies inside a repository attached to a project, then the project the engine is currently working on, and otherwise a plain statement that no project is active. The folder answer holds for any such folder, including one the client was never used in and one where a different project was selected before, because it is never derived from an earlier selection. The resolved project is shown at the top of the screen together with how it was determined, and every operation of the session that acts on a project acts on that same project, so state, task listing, planning, decisions and free text all speak about it without any manual step. An explicit switch overrides the resolved project for the rest of that session only and never decides the project a later session starts with.

## Product Intent

Forgel Code should feel like a normal session in the right project without any manual selection: the folder decides, and when the folder decides nothing the engine's own current project is used, while the owner still sees plainly which project is active, where it came from, and can take over explicitly when the automatic answer is not the one wanted.

## User Experience

The owner opens the client in a folder inside a repository that belongs to a project and the top of the screen already names that project as active, saying it was taken from the folder, with its task list and work state. The owner opens the client somewhere that belongs to no project and the screen names the project the engine is currently working on, saying it was inherited from the engine. The owner opens it in a place with neither and the screen says plainly that no project is active. Whatever the case, everything the owner then asks — the state, the tasks, one task, a plan, an acceptance, a free phrase — is about that one project. When the owner deliberately switches to another project, the screen follows immediately for the rest of that session, and the next session still starts from where it is opened.

## Roadmap

—

## Goals

- Remove manual project selection in the common cases: the folder decides, and the engine's current project is inherited when the folder decides nothing.
- Make the active project and how it was determined plainly visible on the session's screen.
- Keep one project per session for every operation that acts on a project.
- Keep the owner in control: an explicit switch overrides for that session only and never changes what a later session starts on.

## Non-Goals

- Changing the engine's own project selection rules or its notion of the project it is working on
- Having the client establish folder ownership by inspecting repository records or project files itself
- Making a selection survive as the startup project of a later session
- Mouse-driven editing beyond what already works
- Adding a second client, an alternative entry point or a web interface
- Showing live progress of a running task or release — delivered by a sibling task of the same release
- Up/Down navigation across the ends of long wrapped input lines — delivered by a sibling task of the same release

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The active project is determined automatically from the current folder: when the folder lies inside a repository that is attached to a project, that project is set active at start. | docs/program/decisions.md D-037 — owner's remark 1 of the new remarks |
| — | When the client runs outside a repository attached to a project, the project is inherited from the engine's current project and shown as active in the client as well. | docs/program/decisions.md D-038 — owner's remark 2 of the new remarks |
| — | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | docs/program/decisions.md D-041 — the conversation about the client screen, plus the owner's remarks |
| — | The client is a thin view over the engine's operations: it does not call the model, read project files or run checks itself. | docs/program/decisions.md D-002 — owner accepted the proposal, 2026-11-16 |
| — | Every operation the client shows is one the engine already offers, and the active project the owner is on is remembered on the engine's side for that session, shared with the other channels the owner uses. | docs/program/decisions.md D-007 — owner accepted the proposal, 2026-11-16 |

## Functional Requirements

- **FR-1**: When the client starts in a folder that is the root of a repository attached to a project, or any folder below such a root, that project is shown as the active project without any manual step.
- **FR-2**: The folder rule holds for a repository attached to a project whether or not the client has ever been used in that place: the project of a folder is never inferred from a place the owner selected earlier, so a freshly encountered folder of an attached repository resolves the same way as one used before.
- **FR-3**: When the startup folder lies in no repository attached to a project, the project the engine is currently working on is shown as the active project.
- **FR-4**: When neither the folder nor the engine names a project, the client states plainly that no project is active rather than showing a project from another context.
- **FR-5**: A project selected in an earlier session never decides the project of a new session: a session started in a folder of an attached project shows that folder's project even when a different project was selected before.
- **FR-6**: The top of the screen names the active project when the session opens.
- **FR-7**: The same part of the screen makes plain how the active project was determined — taken from the startup folder, inherited from the engine, the owner's own selection, or none active — so the owner tells those cases apart.
- **FR-8**: Every operation of the session that acts on a project acts on the resolved active project, so asking for the state, listing tasks, opening one task, planning, accepting or sending a task back, and a free phrase all concern that one project without a manual selection step.
- **FR-9**: Operations of the session that act on the installation rather than on a project act on no project, so they are never answered about a project the owner did not mean.
- **FR-10**: An explicit project switch made during a session overrides the resolved project for the remainder of that session, and the top of the screen then shows the switched project as the owner's own selection.
- **FR-11**: An explicit switch made during a session does not become the startup project of a later session and does not change the project another session already shows.
- **FR-12**: When the startup folder cannot be read, the project the engine is currently working on is used and the client reports that the folder could not be consulted instead of presenting the result as folder-derived.
- **FR-13**: When it cannot be established which project the engine is currently working on, the client states that the project could not be determined instead of presenting a guessed project.

## User Stories

- As the owner, I want the client to open already on the project my folder belongs to so that I never select it by hand.
- As the owner, I want the client to fall back to the project the engine is working on when my folder belongs to none, so that I see what is actually running.
- As the owner, I want to see whether the active project came from my folder, from the engine, or from my own switch, so that I can trust what the session is about.
- As the owner, I want everything I ask in one session to concern the project the session opened on, so that I do not read or change another project by accident.
- As the owner, I want a project I deliberately switch to during a session to hold for the rest of that session, so that a considered decision of mine is not silently undone.
- As the owner, I want a new session to start from where I open it rather than from what I chose last time, so that opening the client in another project's folder puts me in that project.

## Acceptance Criteria

- **AC-1**: Starting the client in a folder at the root of a repository attached to a project shows that project as active with no manual step.
- **AC-2**: Starting the client in a folder nested below such a root shows the same project as active.
- **AC-3**: A repository attached to a project resolves from its folders although the client has never been used there and no earlier selection mentions that place.
- **AC-4**: Starting the client in a folder that lies in no attached repository shows the project the engine is currently working on as active.
- **AC-5**: Starting the client where neither the folder nor the engine names a project makes the client state plainly that no project is active.
- **AC-6**: With a different project selected by an earlier session, starting the client in a folder of an attached project shows the folder's project.
- **AC-7**: The top of the screen states the active project and whether it was taken from the folder or inherited from the engine.
- **AC-8**: Every operation the session issues that acts on a project acts on the active project, and an operation that acts on the installation acts on none.
- **AC-9**: An explicit switch during a session changes the project of that session's subsequent operations for the rest of the session, and the screen shows it as the owner's own selection.
- **AC-10**: An explicit switch during a session leaves the startup project of a later session decided by the folder, not by the switch.
- **AC-11**: When the folder cannot be read but the project the engine is working on is available, that project is active and the client reports that the folder could not be consulted.
- **AC-12**: When it cannot be established which project the engine is working on, the client states that the project could not be determined.

## Work Packages

### 1. The startup folder decides the active project
- When the client starts in a folder that is the root of a repository attached to a project, or any folder below such a root, that project is shown as the active project without any manual step.
- The folder rule holds for a repository attached to a project whether or not the client has ever been used in that place: the project of a folder is never inferred from a place the owner selected earlier, so a freshly encountered folder of an attached repository resolves the same way as one used before.
- A project selected in an earlier session never decides the project of a new session: a session started in a folder of an attached project shows that folder's project even when a different project was selected before.
- Starting the client in a folder at the root of a repository attached to a project shows that project as active with no manual step.
- Starting the client in a folder nested below such a root shows the same project as active.
- A repository attached to a project resolves from its folders although the client has never been used there and no earlier selection mentions that place.
- With a different project selected by an earlier session, starting the client in a folder of an attached project shows the folder's project.

### 2. Inheritance from the engine, and an honest 'no project'
- When the startup folder lies in no repository attached to a project, the project the engine is currently working on is shown as the active project.
- When neither the folder nor the engine names a project, the client states plainly that no project is active rather than showing a project from another context.
- Starting the client in a folder that lies in no attached repository shows the project the engine is currently working on as active.
- Starting the client where neither the folder nor the engine names a project makes the client state plainly that no project is active.

### 3. The active project and its origin on screen
- The top of the screen names the active project when the session opens.
- The same part of the screen makes plain how the active project was determined — taken from the startup folder, inherited from the engine, the owner's own selection, or none active — so the owner tells those cases apart.
- The top of the screen states the active project and whether it was taken from the folder or inherited from the engine.

### 4. One project per session across its operations
- Every operation of the session that acts on a project acts on the resolved active project, so asking for the state, listing tasks, opening one task, planning, accepting or sending a task back, and a free phrase all concern that one project without a manual selection step.
- Operations of the session that act on the installation rather than on a project act on no project, so they are never answered about a project the owner did not mean.
- Every operation the session issues that acts on a project acts on the active project, and an operation that acts on the installation acts on none.

### 5. An explicit switch overrides for its own session only
- An explicit project switch made during a session overrides the resolved project for the remainder of that session, and the top of the screen then shows the switched project as the owner's own selection.
- An explicit switch made during a session does not become the startup project of a later session and does not change the project another session already shows.
- An explicit switch during a session changes the project of that session's subsequent operations for the rest of the session, and the screen shows it as the owner's own selection.
- An explicit switch during a session leaves the startup project of a later session decided by the folder, not by the switch.

### 6. Reporting a source that cannot be consulted
- When the startup folder cannot be read, the project the engine is currently working on is used and the client reports that the folder could not be consulted instead of presenting the result as folder-derived.
- When it cannot be established which project the engine is currently working on, the client states that the project could not be determined instead of presenting a guessed project.
- When the folder cannot be read but the project the engine is working on is available, that project is active and the client reports that the folder could not be consulted.
- When it cannot be established which project the engine is working on, the client states that the project could not be determined.

## End-to-end Scope

—

## Scope Boundaries

- Resolving the session's active project at start from the project owning the startup folder
- Resolving the session's active project at start from the engine's current project when the folder owns none
- Resolving honestly to 'no project' when neither source names one
- Stating at the top of the screen which project is active and whether it came from the folder, from the engine, from the owner's own switch, or is absent
- Acting on the resolved project in every operation of the session that acts on a project, and on no project in operations that act on the installation
- Letting an explicit switch override the resolved project for the rest of that session
- Reporting a folder that cannot be consulted, and reporting a project that cannot be established, instead of guessing
- Changing the engine's own project selection rules or its notion of the project it is working on
- Having the client establish folder ownership by inspecting repository records or project files itself
- Making a selection survive as the startup project of a later session
- Mouse-driven editing beyond what already works
- Adding a second client, an alternative entry point or a web interface
- Showing live progress of a running task or release — delivered by a sibling task of the same release
- Up/Down navigation across the ends of long wrapped input lines — delivered by a sibling task of the same release

## Risks

- If which project owns a folder cannot be known independently of an earlier selection, the folder rule cannot be made true from the client alone; the client must then state that the project could not be determined rather than fall back to a remembered place, and the remaining gap belongs to the engine side.
- Folder-first precedence changes the project an existing session may show where a previous release relied on a remembered selection, so the same place may now open on a different project than before.
- Resolving from the folder takes the working place at face value, so a shared or unusual place can point the session at a project the owner did not intend; the explicit switch is the remedy and must stay visible and effective.
- Showing how the project was determined adds content beside the area that states the project's work, which can make that area larger than its allowed size and cost the owner the compact view.
- Reporting a folder that cannot be consulted while still using the engine's project can be mistaken for a folder-derived answer unless the report distinguishes the two.

## Open Questions

- None.

## Assumptions

- Which project owns a given folder is knowable independently of any earlier selection and independently of the project currently being worked on; the client asks for that answer rather than deriving it.
- 'The project the engine is currently working on' means the project holding the engine's active work as the engine itself reports it, not a project the client infers from its own state.
- Precedence at start is fixed: the folder's project first, the engine's current project second, none third; an explicit switch made during a session overrides the result for the remainder of that session only.
- How the four origins are worded is free, as long as the owner can tell a folder-derived project, an inherited project, the owner's own switch and no project apart on the screen.
- The operations that act on a project are the ones the product offers for acting on one project; everything else belongs to the installation.
- The client keeps the behaviour it already shows for its screen, colours and real-terminal use, and this change adds the project's origin to that screen without replacing it.

## Related Documents

- docs/engine-contract.md
- releases/0.6.0/plan.md

## Revision History

- 1.0.0 — initial specification of automatic active-project resolution together with live progress and long-line navigation from the owner's four remarks.
- 1.1.0 — narrowed to the active-project task; decided precedence explicitly (the startup folder decides at start, an explicit switch overrides only for the rest of its own session, a selection from an earlier session never decides a later start); removed the user story that told the coder an earlier selection must survive.
- 1.2.0 — restated the folder rule as an observable outcome that holds for any attached repository whether or not the client was used there, removed mechanism wording from requirements, acceptance, constraints and risks, and grouped requirements and acceptance into six titled work packages.
- 1.3.0 — gave every work package an explicit title and removed the remaining verification and measurement wording from constraints, risks and assumptions.
- 1.4.0 — reworded the risk about the work-state area so it states only the observable effect on the owner's view and carries no mechanism wording.


## Summary

Resolved the review's blocking defects by making the client ask the engine's real project interfaces.

`forgel_code/project.py` now resolves the startup folder with `forgel project-for <absolute folder>` — the project whose attached repository contains that folder, at its root or anywhere below it — instead of `session --session <path>`, and the engine fallback with `forgel active` — the project holding the engine's current work — instead of the default session's selection. The client no longer walks enclosing directories and never treats a session selection as folder ownership.

The stand-in engine in `tests/test_project.py` now implements `project-for` with repository containment (innermost repository wins, selections ignored) and `active` from its own state; an earlier session selection for the same place no longer decides anything, and the tests assert the exact questions asked. The stand-ins in `tests/test_interactive.py` and `tests/test_work_section.py` were moved from `session` to `project-for`/`active` so their screen tests exercise the same contract.

`docs/engine-contract.md` §7 now records the real engine reports (`project-for`, `active`, and `use` as a session selection that never decides a folder), including their answer envelopes, the failure form for a missing or unreadable folder, and the engine version that provides them. README and CHANGELOG wording was reconciled with that behaviour: a switch is never recorded for the working place and an engine that cannot answer leaves the project undetermined rather than using a remembered project.

Verified with the repository gate: `python3 -m unittest discover -s tests` — 768 tests pass.

## Files Changed

- `README.md`
- `docs/engine-contract.md`
- `forgel_code/project.py`
- `tests/test_interactive.py`
- `tests/test_project.py`
- `tests/test_work_section.py`

## Commands

- `["which", "forgel"]` → exit 0
- `["python3", "-m", "forgel_code", "status", "--json"]` → exit 1
- `["python3", "-m", "forgel_code", "projects", "--json"]` → exit 0
- `["python3", "-m", "forgel_code", "session", "--json"]` → exit 0
- `["python3", "-c", "import os,subprocess;print(os.getcwd());print(subprocess.run(['forgel','session','--json'],capture_output=True,text=True,cwd='/tmp').stdout)"]` → exit 0
- `["python3", "-c", "import subprocess;print(subprocess.run(['forgel','--help','--json'],capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-c", "import subprocess;print(subprocess.run(['forgel','--version'],capture_output=True,text=True))"]` → exit 0
- `["python3", "-c", "import subprocess;print(subprocess.run(['forgel','session','--help'],capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-c", "import subprocess;print(subprocess.run(['forgel','list','--json'],capture_output=True,text=True))"]` → exit 0
- `["python3", "-c", "import subprocess;print(subprocess.run(['forgel','status','--help'],capture_output=True,text=True).stdout);print(subprocess.run(['forgel','repo','--help'],capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-c", "import subprocess;print(subprocess.run(['forgel','repo','list','nonexistent','--json'],capture_output=True,text=True))"]` → exit 0
- `["python3", "-c", "import subprocess;print(subprocess.run(['forgel','adopt','--help'],capture_output=True,text=True).stdout);print(subprocess.run(['forgel','session','--json','elsewhere'],capture_output=True,text=True))"]` → exit 0
- `["python3", "-c", "import subprocess;print(subprocess.run(['forgel','init','--help'],capture_output=True,text=True).stdout);print(subprocess.run(['forgel','repo','add','--help'],capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-c", "import subprocess;print(subprocess.run(['forgel','session','--json','--home','/tmp/fg-home-probe'],capture_output=True,text=True))"]` → exit 0
- `["python3", "-c", "import subprocess,os\nh='/tmp/fg-probe/home'\nos.makedirs('/tmp/fg-probe/repo1',exist_ok=True)\nprint(subprocess.run(['forgel','init','probe','--brief','a throwaway probe project','--home',h],capture_output=True,text=True))\nprint(subprocess.run(['forgel','session','--json','--home',h],capture_output=True,text=True).stdout)\nprint(subprocess.run(['forgel','projects','--json','--home',h],capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-c", "import subprocess,os\nh='/tmp/fg-probe/home'\np='probe-c8055efe'\nprint(subprocess.run(['forgel','repo','add',p,'https://example.com/probe/code','--id','code','--path','/tmp/fg-probe/repo1','--home',h],capture_output=True,text=True))\nprint(subprocess.run(['forgel','repo','list',p,'--home',h],capture_output=True,text=True))\nfor cwd in ['/tmp/fg-probe/repo1','/tmp/fg-probe/repo1/sub','/tmp']:\n    os.makedirs(cwd,exist_ok=True)\n    print(cwd, subprocess.run(['forgel','session','--json','--home',h],capture_output=True,text=True,cwd=cwd).stdout)"]` → exit 0
- `["python3", "-c", "import subprocess\nfor args in (['config','--help'],['task','--help'],['status','--help'],['list','--help'],['doctor','--help']):\n    print(args)\n    print(subprocess.run(['forgel']+args,capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-c", "import os\nfor root,dirs,files in os.walk('/tmp/fg-probe/home'):\n    dirs[:]=[d for d in dirs if d not in ('.git','node_modules')]\n    depth=root.count(os.sep)\n    print(root, files[:8])\n    if depth>7: dirs[:]=[]"]` → exit 0
- `["python3", "-c", "import subprocess\nfor args in (['context','--help'],['run','--help'],['chat','--help']):\n    print(subprocess.run(['forgel']+args,capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-c", "import subprocess;print(subprocess.run(['forgel','context','--json'],capture_output=True,text=True));print(subprocess.run(['forgel','context','--json','--home','/tmp/fg-probe/home'],capture_output=True,text=True))"]` → exit 0
- `["python3", "-c", "import subprocess;print(subprocess.run(['forgel','config','probe-c8055efe','--home','/tmp/fg-probe/home'],capture_output=True,text=True))"]` → exit 0
- `["python3", "-c", "import subprocess,os\nh='/tmp/fg-probe/home'\nfor cwd in ['/tmp/fg-probe/home/projects/probe-c8055efe','/tmp/fg-probe/home/projects/probe-c8055efe/program']:\n    os.makedirs(cwd,exist_ok=True)\n    print(cwd,subprocess.run(['forgel','session','--json','--home',h],capture_output=True,text=True,cwd=cwd).stdout)\nprint(subprocess.run(['forgel','session','--json','--session','probe-c8055efe','--home',h],capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-c", "import subprocess\nfor c in ('projects','use','say','tasks','session','history'):\n    r=subprocess.run(['forgel',c,'--help'],capture_output=True,text=True)\n    print('==',c,r.returncode); print(r.stdout or r.stderr)"]` → exit 0
- `["python3", "-c", "import subprocess,os\nh='/tmp/fg-probe/home'\nbase='/tmp/fg-probe/home/projects/probe-c8055efe/repos/api'\nos.makedirs(base+'/.git',exist_ok=True)\nfor d in (base, base+'/.git'):\n    print(d, subprocess.run(['forgel','session','--json','--home',h],capture_output=True,text=True,cwd=d).stdout.strip())"]` → exit 0
- `["python3", "-c", "import subprocess\nh='/tmp/fg-probe/home';p='probe-c8055efe'\nfor args in (['status','--json','--project',p],['projects','--json'],['session','--json',p]):\n    r=subprocess.run(['forgel']+args+['--home',h],capture_output=True,text=True)\n    print(args, r.returncode, r.stdout.strip()[:1500])\nprint(subprocess.run(['forgel','session','--json','--home',h],capture_output=True,text=True).stdout.strip())\nprint(subprocess.run(['forgel','projects','--json','--home',h],capture_output=True,text=True).stdout.strip()[:800])"]` → exit 0
- `["python3", "-c", "import subprocess\nh='/tmp/fg-probe/home';p='probe-c8055efe';s='/tmp/fg-probe/repo1'\nfor args in (['use',p,'--session',s],['session','--session',s],['session'],['use',p]):\n    r=subprocess.run(['forgel']+args+['--json','--home',h],capture_output=True,text=True)\n    print(args,r.returncode,r.stdout.strip()[:400])\nfor args in (['session','--session',s],['session']):\n    r=subprocess.run(['forgel']+args+['--json','--home',h],capture_output=True,text=True)\n    print('after',args,r.stdout.strip()[:400])"]` → exit 0
- `["python3", "-c", "import subprocess,os\nh='/tmp/fg-probe/home'\ndef snap():\n    out=[]\n    for root,dirs,files in os.walk(h):\n        for f in files: out.append(os.path.join(root,f).replace(h,''))\n    return sorted(out)\nbefore=snap()\nprint(subprocess.run(['forgel','session','--json','--session','/tmp/never-used-place','--home',h],capture_output=True,text=True).stdout.strip())\nafter=snap()\nprint('NEW:',[p for p in after if p not in before])"]` → exit 0
- `["python3", "_patch_readme.py"]` → exit 0
- `["python3", "_patch_changelog.py"]` → exit 1
- `["python3", "_patch_changelog.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "-v"]` → exit 1
- `["python3", "_patch_tests.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project"]` → exit 1
- `["python3", "_patch_tests.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "_patch_none.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_localization", "tests.test_interactive", "tests.test_regions", "tests.test_work_section", "tests.test_idle_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "tests.test_cli", "tests.test_stub_contract", "tests.test_no_daemon"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "_patch_session.py"]` → exit 0
- `["python3", "_smoke.py"]` → exit 0
- `["python3", "-c", "import subprocess,os\nenv=dict(os.environ);env['FORGEL_HOME']='/tmp/fg-probe/home'\nprint(subprocess.run(['forgel','session','--json'],capture_output=True,text=True,env=env).stdout.strip())\nprint(subprocess.run(['forgel','projects','--json'],capture_output=True,text=True,env=env).stdout.strip()[:300])"]` → exit 0
- `["python3", "_smoke.py"]` → exit 0
- `["python3", "-c", "import shutil,glob;[shutil.rmtree(p,ignore_errors=True) for p in ['/tmp/fg-probe']+glob.glob('/tmp/forgel-code-smoke-*')+glob.glob('/tmp/forgel-code-place-*')+glob.glob('/tmp/fg-home-probe')]"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_cli", "tests.test_stub_contract"]` → exit 0
- `["python3", "_patch_regions.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_regions"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-c", "import subprocess,os\np=os.getcwd()\nfor args in (['session','--json'],['session','--json','--session',p],['session','--json','--session',p+'/forgel_code'],['projects','--json']):\n    r=subprocess.run(['forgel']+args,capture_output=True,text=True)\n    print(args, r.returncode, r.stdout.strip()[:900])"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_interactive", "tests.test_work_section"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_project"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "tests.test_install_engine", "tests.test_install_acquisition", "tests.test_engine_confirmation", "tests.test_minimum_engine", "tests.test_version_report", "tests.test_install_timeout_verdict"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_interactive", "tests.test_work_section", "tests.test_localization", "tests.test_regions", "tests.test_prompt_echo", "tests.test_screen"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_project"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_cli", "tests.test_stub_contract", "tests.test_interactive"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-c", "import forgel,os;print(os.path.dirname(forgel.__file__))"]` → exit 1
- `["which", "-a", "forgel"]` → exit 0
- `["python3", "-c", "import subprocess;r=subprocess.run(['forgel','--help'],capture_output=True,text=True);print(r.stdout);print(r.stderr)"]` → exit 0
- `["python3", "-c", "import shutil,os;print(os.environ.get('PATH'));print(shutil.which('forgel'))"]` → exit 0
- `["python3", "-c", "import subprocess;r=subprocess.run(['forgel','session','--json'],capture_output=True,text=True);print(r.returncode,r.stdout,r.stderr);r=subprocess.run(['forgel','active','--help'],capture_output=True,text=True);print(r.returncode,r.stdout,r.stderr[-400:]);r=subprocess.run(['forgel','project-for','--help'],capture_output=True,text=True);print(r.returncode,r.stdout,r.stderr[-400:])"]` → exit 0
- `["python3", "-c", "import subprocess\nfor a in (['--version'],['session','--help'],['active','--json'],['project-for','/tmp','--json']):\n r=subprocess.run(['forgel']+a,capture_output=True,text=True)\n print(a,r.returncode)\n print(r.stdout[-600:])\n print(r.stderr[-400:])\n print('---')"]` → exit 0
- `["curl", "-fsSL", "https://raw.githubusercontent.com/forgel-dev/forgel/v0.5.0-alpha.1/src/forgel/project_resolution.py"]` → exit 0
- `["curl", "-fsSL", "https://raw.githubusercontent.com/forgel-dev/forgel/v0.5.0-alpha.1/src/forgel/client.py"]` → exit 0
- `["curl", "-fsSL", "https://raw.githubusercontent.com/forgel-dev/forgel/v0.5.0-alpha.1/src/forgel/client_cli.py"]` → exit 0
- `["curl", "-fsSL", "-o", "_engine_client_cli.py", "https://raw.githubusercontent.com/forgel-dev/forgel/v0.5.0-alpha.1/src/forgel/client_cli.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_project"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_interactive", "tests.test_work_section", "tests.test_stub_contract", "tests.test_cli", "tests.test_localization", "tests.test_regions"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_section", "tests.test_interactive"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 768 tests in 501.122s

OK

```

## Actions

- read_file: forgel_code/project.py — inspect the current resolution layer
- search_files: session|project-for|active|records it for|finds it as @ README.md — check README wording about folder resolution
- read_file: forgel_code/session.py — inspect the engine session wrapper
- read_file: docs/engine-contract.md — read the recorded engine contract, especially section 7
- search_files: project-for|project_for|active_project|"active"|'active' @ . — find the engine's real project interfaces
- bash: python3 -c "import forgel,os;print(os.path.dirname(forgel.__file__))" 2>&1; which -a forgel 2>&1 — locate the installed engine source to read its real command surface
- run: ['python3', '-c', 'import forgel,os;print(os.path.dirname(forgel.__file__))'] — locate the installed engine source
- recall — see earlier engine probes for the real command surface
- run: ['which', '-a', 'forgel'] — find the installed engine entry point
- run: ['forgel', '--help'] — read the engine's published command surface
- run: ['python3', '-c', "import subprocess;r=subprocess.run(['forgel','--help'],capture_output=True,text=True);print(r.stdout);print(r.stderr)"] — read the engine's command surface
- run: ['python3', '-c', "print(open('/Users/okalistratov/.local/bin/forgel').read()[:800])"] — find the engine source the entry point runs
- run: ['python3', '-c', "import shutil,os;print(os.environ.get('PATH'));print(shutil.which('forgel'))"] — see which engine the tests' environment resolves
- run: ['python3', '-c', "import subprocess;r=subprocess.run(['forgel','session','--json'],capture_output=True,text=True);print(r.returncode,r.stdout,r.stderr);r=subprocess.run(['forgel','active','--help'],capture_output=True,text=True);print(r.returncode,r.stdout,r.stderr[-400:]);r=subprocess.run(['forgel','project-for','--help'],capture_output=True,text=True);print(r.returncode,r.stdout,r.stderr[-400:])"] — check the engine's session, active and project-for commands
- search_files: project-for|`active`|forgel active|project_for @ docs — look for recorded references to the engine's project-for and active commands
- search_files: project-for|forgel active|active --json @ releases — look for recorded engine command references in release plans
- list_files — inspect the engine stand-in used by tests
- read_file: tests/test_project.py — inspect the current project resolution tests
- search_files: owns a working place|owns the working place|project that owns|working place @ . — find the recorded engine wording for folder ownership
- search_files: forgel session|session --json|--session @ . — find documented uses of the session command
- read_file: tests/stub_engine.py — inspect the shared stand-in engine's command surface
- search_files: kind.*project|project.*kind|"project" @ forgel_code — see how the client reads project fields from engine answers
- list_files — see the repository's recorded documents
- search_files: project-for|project_for|forgel active|`active` @ docs/program — look for the engine interface record in program docs
- run: ['python3', '-c', "import subprocess\nfor a in (['--version'],['session','--help'],['active','--json'],['project-for','/tmp','--json']):\n r=subprocess.run(['forgel']+a,capture_output=True,text=True)\n print(a,r.returncode)\n print(r.stdout[-600:])\n print(r.stderr[-400:])\n print('---')"] — probe the engine's session, active and project-for commands
- read_file: forgel_code/__init__.py — check the declared minimum engine version
- search_files: github.com|pypi|FORGEL_SOURCE|Repository|Homepage @ pyproject.toml — find the engine distribution channel
- read_file: CHANGELOG.md — check changelog state and version entries
- read_file: README.md — read the active project section of the README
- read_file: install.sh — find the engine source channel used by installation
- read_file: README.md — read the README header and project links
- run: ['python3', '-c', "import urllib.request\nfor name in ('client.py','project_resolution.py'):\n url='https://raw.githubusercontent.com/forgel-dev/forgel/v0.5.0-alpha.1/src/forgel/'+name\n try:\n  data=urllib.request.urlopen(url,timeout=20).read().decode()\n  print('=== '+name+' '+str(len(data)))\n  print(data[:3000])\n except Exception as e:\n  print(name,'ERR',e)"] — fetch the engine's project resolution source to derive the real interface
- run: ['curl', '-fsSL', 'https://raw.githubusercontent.com/forgel-dev/forgel/v0.5.0-alpha.1/src/forgel/project_resolution.py'] — fetch the engine module that answers the folder's project
- run: ['curl', '-fsSL', 'https://raw.githubusercontent.com/forgel-dev/forgel/v0.5.0-alpha.1/src/forgel/client.py'] — read the engine's client command surface for project-for and active
- run: ['curl', '-fsSL', 'https://raw.githubusercontent.com/forgel-dev/forgel/v0.5.0-alpha.1/src/forgel/client_cli.py'] — read the JSON answer forms of project-for and active
- run: ['curl', '-fsSL', '-o', '_engine_client_cli.py', 'https://raw.githubusercontent.com/forgel-dev/forgel/v0.5.0-alpha.1/src/forgel/client_cli.py'] — download the engine client module to read the exact answer forms
- search_files: ^def (active|project_for)\( @ _engine_client_cli.py — read the project-for and active handlers
- read_file: _engine_client_cli.py — read the exact active and project-for answer envelopes
- read_file: forgel_code/engine.py — check how Engine.run builds the child argv
- read_file: tests/test_project.py — read the remaining project resolution tests
- read_file: tests/test_project.py — read the rest of the project tests
- search_files: resolve_active_project|project\.resolve|folder_failure|engine_failure|FROM|origin @ forgel_code/interactive.py — inspect how the interactive session consumes the resolution
- read_file: forgel_code/interactive.py — read the resolution call site and origin wording
- read_file: forgel_code/interactive.py — read the startup messages about the resolved project
- search_files: project\.places|project\.readable|from \.project import|from forgel_code\.project|MAX_ENCLOSING_PLACES|readable\(|places\( @ . — check for other users of the helper functions
- delete_file: _engine_client_cli.py — remove the downloaded engine reference file from the working tree
- write_file: forgel_code/project.py — resolve the folder through project-for and the engine fallback through active
- read_file: forgel_code/interactive.py — check the project names imported by the interactive session
- edit_file: tests/test_project.py — make the stand-in engine speak project-for and active
- edit_file: tests/test_project.py — record the engine's active project under its own state key
- edit_file: tests/test_project.py — record the engine's active project under its own state key
- edit_file: tests/test_project.py — record the engine's active project under its own state key
- edit_file: tests/test_project.py — drop the walk-up helper test now that the engine answers folder ownership
- edit_file: tests/test_project.py — drop the walk-up helper test now that the engine answers folder ownership
- edit_file: tests/test_project.py — assert the real folder and engine interfaces
- edit_file: tests/test_project.py — assert the real folder and engine interfaces
- edit_file: tests/test_project.py — make both sources fail in the screen test
- edit_file: tests/test_project.py — target the engine's active answer in the failure tests
- edit_file: tests/test_project.py — make both sources fail in the screen test
- edit_file: tests/test_project.py — target the engine's active answer in the failure tests
- run: ['python3', '-m', 'unittest', 'tests.test_project', '-v'] — run the project resolution tests after switching interfaces
- edit_file: tests/test_project.py — let the innermost attached repository decide, as the contract says
- edit_file: tests/test_project.py — let the innermost attached repository decide, as the contract says
- run: ['python3', '-m', 'unittest', 'tests.test_project'] — confirm the project resolution tests pass
- edit_file: docs/engine-contract.md — name the new client-only commands among those that take no project key
- edit_file: docs/engine-contract.md — name the new client-only commands among those that take no project key
- edit_file: docs/engine-contract.md — record the engine's real project-for and active reports
- read_file: README.md — read the documented minimum engine version
- read_file: tests/test_version_report.py — check what the version tests assert about the minimum
- search_files: 0\.1\.0|0\.5\.0|minimum supported @ README.md — check concrete version statements in the README
- search_files: FORGEL_STUB_VERSION|stub_engine|StubEngine @ tests/test_interactive.py — see whether interactive tests pin an engine version
- search_files: confirm\(|MIN_ENGINE_VERSION|engine_ready @ forgel_code — see how the session confirms the engine version
- read_file: forgel_code/interactive.py — read how the interactive session confirms the engine
- read_file: forgel_code/interactive.py — read the standalone session construction
- search_files: 0\.1\.0|FORGEL_ENGINE|version @ tests/test_engine_confirmation.py — see whether confirmation tests pin engine 0.1.0 as supported
- search_files: 0\.1\.0|FORGEL_STUB_VERSION @ tests/test_cli.py — see the engine version the CLI tests use
- search_files: def one_step_below @ tests/test_minimum_engine.py — check the minimum-version test helper for pre-release handling
- read_file: tests/test_minimum_engine.py — read the one_step_below helper
- edit_file: README.md — state the older-engine outcome truthfully
- edit_file: README.md — state the older-engine outcome truthfully
- search_files: --session <place>|session --json --session|selected in that session|working place @ docs/engine-contract.md — check the contract no longer describes place resolution through a session
- search_files: "session"|session --session|project-for|"active" @ forgel_code — check the client no longer resolves a place through a session
- read_file: tests/test_stub_contract.py — check whether the stub contract test reads the engine contract document
- run: ['python3', '-m', 'unittest', 'tests.test_project', 'tests.test_interactive', 'tests.test_work_section', 'tests.test_stub_contract', 'tests.test_cli', 'tests.test_localization', 'tests.test_regions'] — verify the interface change across the session and stub tests
- search_files: session|active|project @ tests/test_work_section.py — inspect the work section test engine and fixtures
- read_file: tests/test_work_section.py — read the work section stand-in engine
- edit_file: tests/test_work_section.py — answer the engine's real folder-project question in the work section stub
- search_files: session|project-for|active @ tests/test_interactive.py — inspect the interactive test stand-in engine
- read_file: tests/test_interactive.py — read the interactive stub engine
- read_file: tests/test_interactive.py — read the interactive test fixtures
- read_file: tests/test_interactive.py — read the project screen test
- edit_file: tests/test_interactive.py — answer the engine's real folder-project question in the interactive stub
- run: ['python3', '-m', 'unittest', 'tests.test_work_section', 'tests.test_interactive'] — confirm the updated stubs make the screen tests pass
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — run the repository test gate
- search_files: records|recorded|finds it|selected earlier|earlier session|the place @ README.md — verify the README no longer describes recording a selection for a place
- search_files: recorded|earlier session|finds it|working place|selected before @ CHANGELOG.md — verify the changelog matches the implemented behaviour
- search_files: "0\.[0-4]\.\d+"|'0\.[0-4]\.\d+' @ tests — find tests that would break if the minimum engine version rises
- search_files: 0\.4\.0 @ tests — find engine 0.4.0 fixtures in tests
- read_file: tests/test_install.py — see how the installer tests read the declared minimum
- search_files: MIN_ENGINE|minimum @ install.sh — see whether the installer reads the declared minimum from the source
- read_file: docs/engine-contract.md — review the rewritten section for accuracy
- edit_file: docs/engine-contract.md — describe the folder exactly as the client names it
- search_files: names no project for a folder|session --json --session|project of a working place is reported|remembered place @ . — check for leftover contradictory documentation
- search_files: session --session|select_earlier|PLACE_STUB_FAIL_PLACE @ tests — check test leftovers from the old place-through-session model
- edit_file: tests/test_project.py — cover an earlier selection of the same place and the exact questions asked
- edit_file: tests/test_project.py — show the screen takes the folder's project over a selection made for that place
- read_file: tests/test_project.py — verify the added screen test reads correctly
- run: ['python3', '-m', 'unittest', 'tests.test_project'] — run the project tests with the added cases
- read_file: forgel_code/interactive.py — review the explicit switch implementation
- edit_file: tests/test_project.py — match the engine's containment rule for every root
- read_file: docs/engine-contract.md — verify the end of the contract section
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — run the repository test gate after the final changes
- read_file: forgel_code/interactive.py — verify the origin wording on the project line
- search_files: project_folder|project_engine|project_selection|project_none|project_unknown @ forgel_code/interactive.py — check the localized origin labels
