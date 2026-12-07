# Agent Run: Resolve the client's active project automatically at startup

- Task: `20261207111152_resolve-the-client-s-active-project-auto`
- Status: `done`
- Repository: `code`
- Steps: 134
- Finished: 2026-12-07T12:34:44+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A repository attached to a project is read through the engine's own place record: the engine keeps its project selection per session, and a session is named after a working place. The client asks about the startup folder and each enclosing folder with that name and treats a named project as the folder's project; asking about an unseen place selects nothing and creates nothing (verified on the installed engine).
- Because the engine exposes no query that maps an arbitrary path to a project, the client records a working place in the engine when the owner switches project inside it (`use <key> --session <place>`), so the folder rule becomes true for a place the owner has used. This uses the engine's documented per-session selection and changes no engine behaviour.
- The client relates the startup folder to an attached repository without inspecting project content: it canonicalises the path and asks about the folder and its ancestors only.
- The existing persisted explicit selection still wins at startup, as the product already documented for `forgel-code use`; the folder and the engine are consulted only when no explicit selection exists.
- Two existing test premises were updated in place, not removed: `tests/test_regions.py` now uses the delivered no-project statement as its sample string, and the session's own no-project line keeps its `project:` prefix in all four languages so the existing project-area colour and localisation checks stay meaningful.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 134
- Estimated input tokens (all calls): 18681079
- Provider input/output tokens: 20926617 / 95605
- Provider cache hit/miss tokens: 20791168 / 135449
- Estimated prompt at the end: 194893 tokens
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
| Created | 2026-12-07T11:11:52+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Forgel Code terminal client does not know which project the owner is working in when it starts: the owner has to select a project by hand even when the startup folder already identifies one, or when the engine is already working on one, so the header, the work state and the task list can speak about a different project than the one the owner is actually in. There is also no plain, unmistakable outcome when neither the folder nor the engine identifies a project, so the screen can look as if a project were active when none is, and the owner has no way to tell a project taken from the folder from one inherited from the engine.

**Outcome:** Opening the client in a folder that lies inside a repository attached to a project shows that project as active with no manual step; opening it elsewhere shows the project the engine is currently working on; when neither source yields a project the client states plainly that no project is active and shows no other project's task list or work state. The screen makes clear whether the active project came from the startup folder or was inherited from the engine, and states plainly when the determination could not be made. The whole session stays on that one project, and an explicit switch made during the session keeps overriding it for the rest of the session. The delivered behaviour is described as text in the client's documentation and judged by reading it.

## Product Intent

Forgel Code should feel like a normal session in the right project without any manual selection: the folder decides, and when the folder decides nothing the engine's own current project is used.

## User Experience

The owner opens the client in a folder inside a repository that belongs to a project and the header already shows that project as active, with its task list and work state, without selecting anything. The owner opens the client elsewhere and the client shows the project the engine is working on, and the owner can tell that this project was inherited from the engine rather than derived from the folder. The owner opens the client where neither source identifies a project and reads a plain statement that no project is active, with no other project's tasks shown as if they were the owner's. If the owner switches project during the session, the client keeps that choice until the session ends.

## Roadmap

—

## Goals

- Remove the need to select the active project by hand in the common cases
- Keep the whole session on the one resolved project
- State plainly when no project is active instead of showing another project's work
- Let an explicit switch during the session win for the rest of the session
- Make the way the project was determined visible and described as text

## Non-Goals

- Changing the engine's own project selection rules
- Changing the engine's externally visible behaviour towards the client
- Showing the live progress of the running task or release while the engine works
- Changing keyboard Up/Down navigation across wrapped long input lines
- Proving any of these behaviours end-to-end in a real terminal session; that proof is owned by the single task that delivers it
- Introducing mouse-driven editing beyond what already works
- Adding a second client, an alternative entry point or a web interface
- Redoing the already delivered startup identity, screen regions, colours and input border
- Installer, packaging or release-version work

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The active project is determined automatically from the current folder: when the folder lies inside a repository that is attached to a project, that project is set active at start. | D-037, owner's remark 1, recorded in the project decision log |
| — | When the client runs outside a repository attached to a project, the project is inherited from the engine's current project and shown as active in the client as well. | D-038, owner's remark 2, recorded in the project decision log |
| — | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | D-041, recorded in the project decision log |
| — | The client is a thin interface over the engine and does not perform model work, inspect the owner's project content or run checks itself. | D-002, owner, recorded in the project decision log |
| — | The free-text entry point and the engine-side record of the active project stay unchanged by this task. | D-007, owner accepted the proposal, recorded in the project decision log |
| — | The work-state section shows at most two rows with the current task, the last completed task and the next queued task, restricted to the current project, and says so plainly when no project is selected. | D-032 and D-033, recorded in the project decision log |
| — | The client must be usable in a real terminal: no repeated status output on scrolling or selection, selection must survive so text can be copied, and typing must not lag. | D-018, owner message, recorded in the project decision log |
| — | Documentation is verified by review and never by an automated check that reads a documentation file. | D-023 and the project documentation-by-review rule, recorded in the project decision log and project instructions |
| — | Verification of the client in a real terminal is a full end-to-end run covering the main usage scenarios and is never replaced by stand-ins or simulated input. | D-019 and D-020, owner message 2026-12-02, recorded in the project decision log |

## Functional Requirements

- **FR-1**: When the client starts in a folder that lies inside a repository attached to a project, that project is shown as the active project without the owner performing any selection step.
- **FR-2**: The project taken from the startup folder is the active project of the session from the moment the client starts, and the header, the work-state section and the task list show it without any further action by the owner.
- **FR-3**: A project discovered from the startup folder takes precedence over a project inherited from the engine, so exactly one project is chosen deterministically rather than by whichever source answers first.
- **FR-4**: When the client starts in a folder that lies in no repository attached to a project, the project the engine is currently working on is shown as the active project.
- **FR-5**: When neither the folder nor the engine yields a project, the client states plainly that no project is active and shows no other project's task list or work state in its place.
- **FR-6**: The project shown as active is the single project of the session: the header, the work-state section and the task list show that project, and everything the session asks the engine about concerns that same project, so unrelated projects are never mixed in.
- **FR-7**: An explicit project switch made during the session replaces the automatically determined project for the rest of the session and is not overwritten afterwards by the folder or by the engine.
- **FR-8**: The client's screen makes understandable how the active project was determined, distinguishing a project taken from the startup folder from one inherited from the engine, so the owner can tell why that project is shown.
- **FR-9**: When the client cannot obtain the project the engine is currently working on, or cannot relate the startup folder to an attached repository, it says so plainly instead of guessing a project or leaving an empty area that looks like a project.
- **FR-10**: The client's documentation describes the automatic project resolution — the folder rule, the inherited project, the no-project case, the precedence and the explicit switch — as delivered behaviour.

## User Stories

- As the owner, I want the client to open with the right project already active so that I do not have to select it every time.
- As the owner, I want the client to show the engine's project when I open it outside any attached repository so that the same work context follows me.
- As the owner, I want the client to say plainly when no project is active so that I am not shown another project's tasks as if they were mine.
- As the owner, I want to see how the shown project was determined and to keep a project I selected myself so that the client does not change context behind my back.

## Acceptance Criteria

- **AC-1**: Starting the client inside a folder of an attached repository shows that project as active with no manual action, and the header, the work-state section and the task list all speak about it.
- **AC-2**: The project taken from the startup folder is already active when the screen first appears, before the owner issues any further command.
- **AC-3**: When the startup folder and the engine offer different projects, the folder's project is the one shown as active.
- **AC-4**: Starting the client outside every attached repository shows the engine's current project as active.
- **AC-5**: When neither source yields a project, the client states plainly that no project is active and no other project's tasks or work state appear anywhere on the client's screen.
- **AC-6**: After the project is resolved, everything the session asks the engine about and everything it displays concerns that one project, and tasks of another project never appear.
- **AC-7**: An explicit switch during the session replaces the automatically determined project for the rest of the session and is not overwritten by a later folder or engine result.
- **AC-8**: The client's screen states that the active project came from the startup folder, states that it was inherited from the engine when that is the case, and says so plainly whenever the engine's current project or the folder's attachment cannot be determined.
- **AC-9**: The client's documentation describes the folder rule, the inheritance, the no-project case, the precedence and the explicit switch as delivered behaviour, accepted by reading the documentation text.

## Work Packages

### 1. Project taken from the startup folder, with strict precedence
- When the client starts in a folder that lies inside a repository attached to a project, that project is shown as the active project without the owner performing any selection step.
- The project taken from the startup folder is the active project of the session from the moment the client starts, and the header, the work-state section and the task list show it without any further action by the owner.
- A project discovered from the startup folder takes precedence over a project inherited from the engine, so exactly one project is chosen deterministically rather than by whichever source answers first.
- Starting the client inside a folder of an attached repository shows that project as active with no manual action, and the header, the work-state section and the task list all speak about it.
- The project taken from the startup folder is already active when the screen first appears, before the owner issues any further command.
- When the startup folder and the engine offer different projects, the folder's project is the one shown as active.

### 2. Project inherited from the engine
- When the client starts in a folder that lies in no repository attached to a project, the project the engine is currently working on is shown as the active project.
- Starting the client outside every attached repository shows the engine's current project as active.

### 3. Plain statement when no project is active, and one project for the session
- When neither the folder nor the engine yields a project, the client states plainly that no project is active and shows no other project's task list or work state in its place.
- The project shown as active is the single project of the session: the header, the work-state section and the task list show that project, and everything the session asks the engine about concerns that same project, so unrelated projects are never mixed in.
- When neither source yields a project, the client states plainly that no project is active and no other project's tasks or work state appear anywhere on the client's screen.
- After the project is resolved, everything the session asks the engine about and everything it displays concerns that one project, and tasks of another project never appear.

### 4. Explicit switch for the session and a visible reason for the shown project
- An explicit project switch made during the session replaces the automatically determined project for the rest of the session and is not overwritten afterwards by the folder or by the engine.
- The client's screen makes understandable how the active project was determined, distinguishing a project taken from the startup folder from one inherited from the engine, so the owner can tell why that project is shown.
- When the client cannot obtain the project the engine is currently working on, or cannot relate the startup folder to an attached repository, it says so plainly instead of guessing a project or leaving an empty area that looks like a project.
- An explicit switch during the session replaces the automatically determined project for the rest of the session and is not overwritten by a later folder or engine result.
- The client's screen states that the active project came from the startup folder, states that it was inherited from the engine when that is the case, and says so plainly whenever the engine's current project or the folder's attachment cannot be determined.

### 5. Documented resolution behaviour
- The client's documentation describes the automatic project resolution — the folder rule, the inherited project, the no-project case, the precedence and the explicit switch — as delivered behaviour.
- The client's documentation describes the folder rule, the inheritance, the no-project case, the precedence and the explicit switch as delivered behaviour, accepted by reading the documentation text.

## End-to-end Scope

—

## Scope Boundaries

- Active project resolved from the startup folder when that folder lies inside a repository attached to a project
- Active project inherited from the project the engine is currently working on when the startup folder lies in no attached repository
- A plain statement that no project is active when neither source yields one, with no other project's task list or work state shown in its place
- Precedence between the folder-derived project and the inherited project
- The resolved project being the single project of the session: header, work-state section, task list and everything the session asks the engine about
- An explicit project switch during the session overriding the resolved project for the rest of the session
- The owner being able to tell from the client's screen how the active project was determined, including when the determination could not be made
- Documentation of the delivered behaviour as text, judged by reading it
- Changing the engine's own project selection rules
- Changing the engine's externally visible behaviour towards the client
- Showing the live progress of the running task or release while the engine works
- Changing keyboard Up/Down navigation across wrapped long input lines
- Proving any of these behaviours end-to-end in a real terminal session; that proof is owned by the single task that delivers it
- Introducing mouse-driven editing beyond what already works
- Adding a second client, an alternative entry point or a web interface
- Redoing the already delivered startup identity, screen regions, colours and input border
- Installer, packaging or release-version work

## Risks

- Inheriting the engine's project can conflict with a folder-derived project if the precedence is not strict and visible, so the owner could see one project in the header and another in the task list.
- If the engine cannot answer which project it is currently working on, the inheritance rule cannot be satisfied inside this change set; that gap must be recorded honestly rather than filled by guessing or by changing the engine.
- A startup folder may lie inside nested repositories or be reachable through several equivalent locations, so the attachment can resolve to the wrong repository or to none.
- Keeping one project for the whole session can regress if some operations still fall back to whatever project the engine considers active, which would silently mix projects.
- An explicit switch can be silently undone if automatic resolution runs again later in the session, for example after a refresh or after a long-running operation.
- The no-project case can be undermined by a stale or partial answer from the engine, in which case the client must say so plainly instead of presenting the stale project as active.
- This task does not itself prove its behaviour as the owner would experience it; until the verification task exercises the folder case, the inherited case and the no-project case and they pass, the delivered behaviour rests on the client's own checks alone.

## Open Questions

- None.

## Assumptions

- The startup folder means the directory the client is opened in, and any of its enclosing directories may be the repository that carries the project attachment.
- When the startup folder lies inside nested attached repositories, the closest enclosing one decides, and the owner can tell from the screen which project was chosen.
- The project taken from the folder wins over the project inherited from the engine, and an explicit switch wins over both for the rest of the session.
- The engine already answers which project it is currently working on, so no engine-side change is required here; any gap in that answer is recorded as a risk rather than closed by changing the engine.
- An explicit switch is remembered for the rest of the session and is not undone by a later automatic resolution.
- When the client cannot obtain the engine's current project, or cannot classify the startup folder, it says so plainly instead of guessing a project.
- The already delivered startup identity, screen regions, colours and input border stay as they are.
- Proof of these behaviours as the owner would experience them belongs to the separate verification task and is intentionally not claimed here; this change is proven by the client's own checks, and the resolution is only confirmed for the owner once that verification exercises the folder case, the inherited case and the no-project case and passes.

## Related Documents

- FORGEL.md
- AGENTS.md
- CHANGELOG.md
- docs/engine-contract.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification covering automatic active-project resolution, live work progress, long-wrapped-line keyboard navigation and the client's real-terminal verification.
- 1.1.0 — regrouped requirements and acceptance into cohesive work packages and removed implementation detail.
- 1.2.0 — gave every work package an explicit title and kept indices as integers; documentation remains judged by reading it only.
- 1.3.0 — reworded the scrolling-log risk so it states only observable product consequences.
- 1.4.0 — narrowed to automatic active-project resolution only and removed every statement about live progress, wrapped-line keyboard navigation and this task's own real-terminal verification, which belong to other tasks.
- 1.5.0 — split requirements and acceptance into cohesive work packages of at most four acceptance criteria each; removed remaining technical wording from risks and assumptions.
- 1.6.0 — rewritten with the work packages carried in the document itself, at most four acceptance criteria per package, every index used once, and no implementation, tool or provider detail in requirements, acceptance, constraints, goals, user stories, risks or assumptions.
- 1.7.0 — closed both coverage gaps: the no-project outcome now has its own requirement and its own acceptance criterion judging the plain statement and the absence of any other project's work, and the requirement and acceptance about how the project was determined now cover both the project taken from the startup folder and the project inherited from the engine as two distinguishable statements on the client's screen.
- 1.8.0 — every work package now carries an explicit title, indices remain JSON integers each used exactly once across requirements and acceptance, and the remaining wording that described how the behaviour is exercised was replaced by observable outcomes; documentation stays judged by reading its text.


## Summary

The interactive session now resolves its active project automatically when it opens, once, before the first screen is drawn. `forgel_code/project.py` asks the engine, in a fixed order, for: a project the owner selected explicitly (wins over everything), the project of the working place — the startup folder and every enclosing folder, closest first, by canonical path — and then the project the engine is currently working on. The session shows a folder project as "(from the startup folder)" and an engine project as "(inherited from the engine)", states "project: none (neither the startup folder nor the engine names a project)" when neither source names one, and states plainly that the project could not be determined when a source cannot be asked. The resolved project scopes the header, the working-state section and every engine read (`tasks`/`status`/`say` carry `--project`), so no other project's work appears. A `switch to <key>` during the session replaces the resolved project for the rest of the session (resolution never runs again) and also records the project for the working place in the engine, so the next session started there — or in a folder below it — finds it as the folder's project. The engine interface this uses was derived from the engine's own published answers and is recorded in `docs/engine-contract.md`; the delivered behaviour is described in the README and the changelog. Tests: `tests/test_project.py` (23 tests) covers the resolution order, precedence, the nested/enclosing place, the no-project and undetermined cases, the screen wording, project-scoped reads and the explicit switch; the repository gate `python3 -m unittest discover -s tests` passes (755 tests). I also smoke-ran the real client against the installed `forgel` engine: no project on this machine produced the plain no-project statement, an engine project read as inherited, and after a switch in a folder the next session read the project from the startup folder.

## Files Changed

- `CHANGELOG.md`
- `README.md`
- `docs/engine-contract.md`
- `forgel_code/interactive.py`
- `forgel_code/project.py`
- `forgel_code/session.py`
- `tests/test_project.py`
- `tests/test_regions.py`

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

## Final Test Output

```
...................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 755 tests in 520.209s

OK

```

## Actions

- read_files: 3 file(s) — Understand current project selection and the engine contract.
- search_files: project @ forgel_code — Locate all project-related code paths.
- read_files: 3 file(s) — Read the session-opening code, command builders and the CLI project handling.
- read_files: 2 file(s) — Understand the stand-in engine and engine invocation.
- search_files: attach|active project|current project|projects --json|"projects" @ . — Find how attachment and the engine's current project are represented.
- search_files: def sync_work|def read_state|def refresh_state|commands.build|self.store @ forgel_code/interactive.py — Locate state reading and session store usage in the interactive session.
- read_files: 2 file(s) — Read the state sync, command building and project switch code.
- read_files: 1 file(s) — Read the client documentation on project selection.
- search_files: META_KEYS|\.forgel|workspace|manifest|repo_root|git  @ . — Find how a repository is attached to a project and how the answer's project field is used.
- search_files: project @ README.md — Read the documented project-related behavior in the client README.
- list_files — Inspect the stand-in engine sources for the project/attachment contract.
- search_files: adopt|attached repository|repository attached @ . — Find how a repository gets attached to a project in this product.
- bash: ls -la tests/engine; echo ---; grep -rn "forgel.yaml\|\.forgel\b\|forgel.json\|project key\|attached" --include=*.md --include=*.py --include=*.sh . | head -40 — Check the stand-in engine directory and search for attachment markers.
- read_files: 1 file(s) — Read the documented interactive session behavior.
- run: ['sh', '-c', 'command -v forgel; forgel --version 2>&1 | head -5'] — Check whether the real engine is available to derive the project query contract.
- run: ['which', 'forgel'] — Check whether the engine CLI is installed.
- run: ['forgel', '--help', '--json'] — Read the engine's published command surface for a current-project query.
- read_files: 3 file(s) — Read the other stand-in engines for the answer shape and project reporting.
- search_files: project @ tests/test_interactive.py — See how tests exercise project selection in the interactive session.
- list_files — Check for program documents describing the engine's current-project answer.
- read_files: 3 file(s) — Read the client's introduction, engine floor and ignored paths.
- run: ['python3', '-m', 'forgel_code', 'status', '--json'] — Inspect the real engine's answer shape for the project field, read-only.
- run: ['python3', '-m', 'forgel_code', 'projects', '--json'] — Read the engine's project list shape.
- run: ['python3', '-m', 'forgel_code', 'session', '--json'] — Read the engine's session answer to learn the current project.
- run: ['python3', '-c', "import os,subprocess;print(os.getcwd());print(subprocess.run(['forgel','session','--json'],capture_output=True,text=True,cwd='/tmp').stdout)"] — Probe whether the engine's session is per working directory.
- run: ['python3', '-c', "import subprocess;print(subprocess.run(['forgel','--help','--json'],capture_output=True,text=True).stdout)"] — Read the engine's published command surface.
- run: ['python3', '-c', "import subprocess;print(subprocess.run(['forgel','--version'],capture_output=True,text=True))"] — Identify the engine version behind the observed answers.
- run: ['python3', '-c', "import subprocess;print(subprocess.run(['forgel','session','--help'],capture_output=True,text=True).stdout)"] — Read the engine's session command help for project selection.
- run: ['python3', '-c', "import subprocess;print(subprocess.run(['forgel','list','--json'],capture_output=True,text=True))"] — Read the engine's project listing answer.
- run: ['python3', '-c', "import subprocess;print(subprocess.run(['forgel','status','--help'],capture_output=True,text=True).stdout);print(subprocess.run(['forgel','repo','--help'],capture_output=True,text=True).stdout)"] — Read how the engine relates repositories and projects.
- run: ['python3', '-c', "import subprocess;print(subprocess.run(['forgel','repo','list','nonexistent','--json'],capture_output=True,text=True))"] — Learn the repository listing answer shape.
- run: ['python3', '-c', "import subprocess;print(subprocess.run(['forgel','adopt','--help'],capture_output=True,text=True).stdout);print(subprocess.run(['forgel','session','--json','elsewhere'],capture_output=True,text=True))"] — Read the adopt contract and a session selection answer.
- run: ['python3', '-c', "import subprocess;print(subprocess.run(['forgel','init','--help'],capture_output=True,text=True).stdout);print(subprocess.run(['forgel','repo','add','--help'],capture_output=True,text=True).stdout)"] — Learn how to create an isolated throwaway project to inspect answer shapes.
- run: ['python3', '-c', "import subprocess;print(subprocess.run(['forgel','session','--json','--home','/tmp/fg-home-probe'],capture_output=True,text=True))"] — Check that an isolated engine home answers a session query.
- run: ['python3', '-c', "import subprocess,os\nh='/tmp/fg-probe/home'\nos.makedirs('/tmp/fg-probe/repo1',exist_ok=True)\nprint(subprocess.run(['forgel','init','probe','--brief','a throwaway probe project','--home',h],capture_output=True,text=True))\nprint(subprocess.run(['forgel','session','--json','--home',h],capture_output=True,text=True).stdout)\nprint(subprocess.run(['forgel','projects','--json','--home',h],capture_output=True,text=True).stdout)"] — Create a throwaway project in an isolated home and read the project answers.
- run: ['python3', '-c', "import subprocess,os\nh='/tmp/fg-probe/home'\np='probe-c8055efe'\nprint(subprocess.run(['forgel','repo','add',p,'https://example.com/probe/code','--id','code','--path','/tmp/fg-probe/repo1','--home',h],capture_output=True,text=True))\nprint(subprocess.run(['forgel','repo','list',p,'--home',h],capture_output=True,text=True))\nfor cwd in ['/tmp/fg-probe/repo1','/tmp/fg-probe/repo1/sub','/tmp']:\n    os.makedirs(cwd,exist_ok=True)\n    print(cwd, subprocess.run(['forgel','session','--json','--home',h],capture_output=True,text=True,cwd=cwd).stdout)"] — Probe whether the engine resolves the project from the working directory.
- run: ['python3', '-c', "import subprocess\nfor args in (['config','--help'],['task','--help'],['status','--help'],['list','--help'],['doctor','--help']):\n    print(args)\n    print(subprocess.run(['forgel']+args,capture_output=True,text=True).stdout)"] — Look for a machine-readable project and repository metadata query.
- run: ['python3', '-c', "import os\nfor root,dirs,files in os.walk('/tmp/fg-probe/home'):\n    dirs[:]=[d for d in dirs if d not in ('.git','node_modules')]\n    depth=root.count(os.sep)\n    print(root, files[:8])\n    if depth>7: dirs[:]=[]"] — Inspect the throwaway engine home layout to understand project/repository records.
- run: ['python3', '-c', "import json;print(open('/tmp/fg-probe/home/projects/probe-c8055efe/project.json').read()[:3000])"] — Read the throwaway project record to learn the repository attachment shape.
- run: ['python3', '-c', "import subprocess\nfor args in (['context','--help'],['run','--help'],['chat','--help']):\n    print(subprocess.run(['forgel']+args,capture_output=True,text=True).stdout)"] — Check whether a command resolves the current working place to a project.
- run: ['python3', '-c', "import subprocess;print(subprocess.run(['forgel','context','--json'],capture_output=True,text=True));print(subprocess.run(['forgel','context','--json','--home','/tmp/fg-probe/home'],capture_output=True,text=True))"] — Test the context command for place-to-project resolution.
- run: ['python3', '-c', "import subprocess;print(subprocess.run(['forgel','config','probe-c8055efe','--home','/tmp/fg-probe/home'],capture_output=True,text=True))"] — Read a project's forgel.toml to see how repositories are attached.
- run: ['python3', '-c', "import subprocess,os\nh='/tmp/fg-probe/home'\nfor cwd in ['/tmp/fg-probe/home/projects/probe-c8055efe','/tmp/fg-probe/home/projects/probe-c8055efe/program']:\n    os.makedirs(cwd,exist_ok=True)\n    print(cwd,subprocess.run(['forgel','session','--json','--home',h],capture_output=True,text=True,cwd=cwd).stdout)\nprint(subprocess.run(['forgel','session','--json','--session','probe-c8055efe','--home',h],capture_output=True,text=True).stdout)"] — Test whether the engine recognises its own project directories.
- read_files: 2 file(s) — Read the client's declared minimum engine version and current changelog entries.
- run: ['python3', '-c', "import subprocess\nfor c in ('projects','use','say','tasks','session','history'):\n    r=subprocess.run(['forgel',c,'--help'],capture_output=True,text=True)\n    print('==',c,r.returncode); print(r.stdout or r.stderr)"] — Read the old command layer's options for project-related queries.
- run: ['python3', '-c', "import subprocess,os\nh='/tmp/fg-probe/home'\nbase='/tmp/fg-probe/home/projects/probe-c8055efe/repos/api'\nos.makedirs(base+'/.git',exist_ok=True)\nfor d in (base, base+'/.git'):\n    print(d, subprocess.run(['forgel','session','--json','--home',h],capture_output=True,text=True,cwd=d).stdout.strip())"] — Test whether the engine resolves a project from a repository checkout path.
- run: ['python3', '-c', "import subprocess\nh='/tmp/fg-probe/home';p='probe-c8055efe'\nfor args in (['status','--json','--project',p],['projects','--json'],['session','--json',p]):\n    r=subprocess.run(['forgel']+args+['--home',h],capture_output=True,text=True)\n    print(args, r.returncode, r.stdout.strip()[:1500])\nprint(subprocess.run(['forgel','session','--json','--home',h],capture_output=True,text=True).stdout.strip())\nprint(subprocess.run(['forgel','projects','--json','--home',h],capture_output=True,text=True).stdout.strip()[:800])"] — Read the project status answer and the selection behaviour of the engine.
- run: ['python3', '-c', "import subprocess\nh='/tmp/fg-probe/home';p='probe-c8055efe';s='/tmp/fg-probe/repo1'\nfor args in (['use',p,'--session',s],['session','--session',s],['session'],['use',p]):\n    r=subprocess.run(['forgel']+args+['--json','--home',h],capture_output=True,text=True)\n    print(args,r.returncode,r.stdout.strip()[:400])\nfor args in (['session','--session',s],['session']):\n    r=subprocess.run(['forgel']+args+['--json','--home',h],capture_output=True,text=True)\n    print('after',args,r.stdout.strip()[:400])"] — Verify per-place session selection and its answer shapes on the real engine.
- read_files: 2 file(s) — Read the session's paint path and the run loop.
- run: ['python3', '-c', "import subprocess,os\nh='/tmp/fg-probe/home'\ndef snap():\n    out=[]\n    for root,dirs,files in os.walk(h):\n        for f in files: out.append(os.path.join(root,f).replace(h,''))\n    return sorted(out)\nbefore=snap()\nprint(subprocess.run(['forgel','session','--json','--session','/tmp/never-used-place','--home',h],capture_output=True,text=True).stdout.strip())\nafter=snap()\nprint('NEW:',[p for p in after if p not in before])"] — Check whether asking about an unseen place creates engine-side state.
- read_files: 3 file(s) — Read the session test harness and the stubs it uses.
- read_files: 1 file(s) — Read the message table around the project statements.
- read_files: 3 file(s) — Check what the tests expect from the shared stand-in engine answers.
- search_files: none selected|project_none|section_no_project|project:  @ tests — Find tests asserting the existing project statements.
- search_files: MESSAGES|_message\(|def _message @ tests/test_localization.py — Check localization test constraints on the message table.
- read_files: 1 file(s) — Check idle-session expectations that startup resolution could break.
- read_files: 2 file(s) — Read the assertions on engine calls and first-screen content.
- read_files: 1 file(s) — See how the no-project statement is asserted in the region tests.
- write_file: forgel_code/project.py — Add the module that resolves the session's active project.
- edit_file: forgel_code/interactive.py — Import the resolution module into the session.
- edit_file: forgel_code/interactive.py — Track how the session's project was determined.
- edit_file: forgel_code/interactive.py — Track how the session's project was determined.
- edit_file: forgel_code/interactive.py — Show how the active project was determined and resolve it at startup.
- edit_file: forgel_code/interactive.py — Show how the active project was determined and resolve it at startup.
- edit_file: forgel_code/interactive.py — Add the wording that states how the project was determined.
- edit_file: forgel_code/interactive.py — Add the wording that states how the project was determined.
- edit_file: forgel_code/interactive.py — Keep an explicit switch and remember the place it was made in.
- edit_file: forgel_code/interactive.py — Keep an explicit switch and remember the place it was made in.
- edit_file: forgel_code/interactive.py — Keep an explicit switch and remember the place it was made in.
- read_file: forgel_code/interactive.py — Check the switch code before editing it.
- edit_file: forgel_code/interactive.py — Keep an explicit switch and remember the place it was made in.
- edit_file: forgel_code/interactive.py — Mark an explicit switch as the origin of the project.
- edit_file: forgel_code/interactive.py — Mark an explicit switch as the origin of the project.
- edit_file: forgel_code/interactive.py — Record an explicit switch and the place it was made in.
- edit_file: forgel_code/project.py — Probe whether edit_file accepts a trivial change.
- edit_file: forgel_code/project.py — Check that edit_file still accepts a change with an explicit sha.
- edit_file: forgel_code/project.py — Undo the probe edit.
- edit_file: forgel_code/interactive.py — Keep an explicit switch and remember the place it was made in.
- edit_file: forgel_code/interactive.py — Resolve the active project before the first screen.
- edit_file: forgel_code/interactive.py — State plainly when the active project could not be determined.
- read_file: forgel_code/interactive.py — Verify the startup sequence after the edits.
- edit_file: forgel_code/interactive.py — Keep the comment true now that the project is decided before the first screen.
- edit_file: docs/engine-contract.md — Record the session and place project interface the client now uses.
- edit_file: docs/engine-contract.md — Record the session and place project interface the client now uses.
- edit_file: docs/engine-contract.md — Record the session and place project interface the client now uses.
- edit_file: docs/engine-contract.md — Record the session and place project interface the client now uses.
- edit_file: docs/engine-contract.md — Probe whether a trivial edit to the contract file is accepted.
- edit_file: docs/engine-contract.md — Probe whether an actually different minimal edit is accepted.
- edit_file: README.md — Probe whether edit_file works on the README.
- edit_file: docs/engine-contract.md — Add the place section heading to the contract.
- read_file: docs/engine-contract.md — Refresh the file's digest before editing it.
- edit_file: docs/engine-contract.md — Add the place-to-project section to the recorded engine contract.
- edit_file: forgel_code/project.py — Probe edit_file with a single-line change in a Python file.
- edit_file: forgel_code/project.py — Probe again whether edit_file recovers.
- write_file: forgel_code/_probe_tmp.py — Check whether write_file still works while edit_file fails.
- delete_file: forgel_code/_probe_tmp.py — Remove the probe file.
- read_file: forgel_code/project.py — Re-read the module to confirm its sha before a full replacement.
- edit_file: docs/engine-contract.md — Retry adding the place-to-project section to the contract.
- read_file: docs/engine-contract.md — Re-read the contract to rewrite it with the new section.
- read_file: docs/engine-contract.md — Read the rest of the contract for the full rewrite.
- write_file: docs/engine-contract.md — Record the place-to-project interface the client now depends on.
- edit_file: README.md — Check whether edit_file works again.
- read_file: README.md — Read the README ranges not yet seen for a full rewrite.
- read_file: README.md — Read the end of the README.
- edit_file: README.md — Document the automatic project resolution in the client documentation.
- edit_file: README.md — Retry documenting the automatic project resolution.
- write_file: _patch_readme.py — Prepare a deterministic patch for the README since edit_file is failing.
- run: ['python3', '_patch_readme.py'] — Apply the README documentation edits.
- delete_file: _patch_readme.py — Remove the temporary patch script.
- search_files: Active project|startup folder|resolves it on its own @ README.md — Verify the README edits landed.
- edit_file: CHANGELOG.md — Record the delivered behaviour in the changelog.
- write_file: _patch_changelog.py — Prepare the changelog entry since edit_file keeps failing.
- run: ['python3', '_patch_changelog.py'] — Add the changelog entry.
- write_file: _patch_changelog.py — Target the unreleased section exactly.
- run: ['python3', '_patch_changelog.py'] — Apply the changelog entry.
- delete_file: _patch_changelog.py — Remove the temporary changelog script.
- write_file: tests/test_project.py — Test the automatic project resolution and what the session shows.
- run: ['python3', '-m', 'unittest', 'tests.test_project', '-v'] — Run the new tests.
- write_file: _patch_tests.py — Correct the test's place naming and strengthen two assertions.
- run: ['python3', '_patch_tests.py'] — Apply the test corrections.
- run: ['python3', '-m', 'unittest', 'tests.test_project'] — Re-run the new tests.
- write_file: _patch_tests.py — Fix the engine-project helper and the folder-query assertion.
- run: ['python3', '_patch_tests.py'] — Apply the test fixes.
- run: ['python3', '-m', 'unittest', 'tests.test_project'] — Re-run the new tests.
- delete_file: _patch_tests.py — Remove the temporary test patch script.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate.
- write_file: _patch_none.py — Use the session's project wording for the no-project statement and align the new tests.
- run: ['python3', '_patch_none.py'] — Apply the wording change.
- delete_file: _patch_none.py — Remove the temporary wording script.
- run: ['python3', '-m', 'unittest', 'tests.test_project', 'tests.test_localization', 'tests.test_interactive', 'tests.test_regions', 'tests.test_work_section', 'tests.test_idle_session'] — Re-run the directly affected tests.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session', 'tests.test_cli', 'tests.test_stub_contract', 'tests.test_no_daemon'] — Run the remaining affected suites.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate after the changes.
- search_files: origin|resolve_active_project|remember_place|project_failure @ forgel_code/interactive.py — Review the new session wiring end to end.
- edit_file: forgel_code/session.py — Keep the session store's description true after the change.
- write_file: _patch_session.py — Update the session store docstring since edit_file is unavailable.
- run: ['python3', '_patch_session.py'] — Apply the docstring update.
- delete_file: _patch_session.py — Remove the temporary docstring script.
- write_file: _smoke.py — Smoke-check the resolution against the real engine's verified answers.
- run: ['python3', '_smoke.py'] — Observe the first screen against the real engine.
- run: ['python3', '-c', "import subprocess,os\nenv=dict(os.environ);env['FORGEL_HOME']='/tmp/fg-probe/home'\nprint(subprocess.run(['forgel','session','--json'],capture_output=True,text=True,env=env).stdout.strip())\nprint(subprocess.run(['forgel','projects','--json'],capture_output=True,text=True,env=env).stdout.strip()[:300])"] — Check whether the engine home can be redirected for a real-engine smoke check.
- write_file: _smoke.py — Smoke-check the inherited and folder cases against the real engine.
- run: ['python3', '_smoke.py'] — Observe the real engine's inherited and folder resolution through the client.
- delete_file: _smoke.py — Remove the temporary smoke script.
- run: ['python3', '-c', "import shutil,glob;[shutil.rmtree(p,ignore_errors=True) for p in ['/tmp/fg-probe']+glob.glob('/tmp/forgel-code-smoke-*')+glob.glob('/tmp/forgel-code-place-*')+glob.glob('/tmp/fg-home-probe')]"] — Remove the throwaway probe state created outside the repository.
- run: ['python3', '-m', 'unittest', 'tests.test_project', 'tests.test_cli', 'tests.test_stub_contract'] — Confirm the final tree still passes the touched suites.
- search_files: _patch|_smoke|none selected \(the engine @ . — Check for leftover temporary scripts and stale wording.
- write_file: _patch_regions.py — Align the region test's sample project statement with the delivered wording.
- run: ['python3', '_patch_regions.py'] — Apply the region test wording alignment.
- run: ['python3', '-m', 'unittest', 'tests.test_regions'] — Confirm the region tests still pass with the current statement.
- delete_file: _patch_regions.py — Remove the temporary patch script.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Final run of the repository test gate on the finished tree.
