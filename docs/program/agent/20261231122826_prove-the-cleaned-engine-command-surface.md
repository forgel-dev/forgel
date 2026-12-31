# Agent Run: Prove the cleaned engine command surface in a declared real-terminal end-to-end scenario

- Task: `20261231122826_prove-the-cleaned-engine-command-surface`
- Status: `done`
- Repository: `main`
- Steps: 165
- Finished: 2026-12-31T15:15:32+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The real engine is driven through `python -m forgel` (the engine's module entry) as the sibling release-session scenarios do, so the scenario needs no installation step and keeps the fresh-state reset cheap while every console, CLI, daemon, chat agent and controlling agent path is the real product.
- The console is run with its documented `--no-daemon` option so command-surface checks do not start background work; the daemon path is exercised separately with a real `forgel daemon --once` run of the controlling agent.
- Removed-command examples used to state the general absence property: console `/deploy` and `/accept`, CLI `deploy`, chat actions `accept`/`reject`/`deploy`, and the controller unknown operation and `accept`.
- The console completion binding fix for the libedit backend is included because the real-terminal proof showed that the console's completion offering was not reachable on this platform without it.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 165
- Estimated input tokens (all calls): 37977928
- Provider input/output tokens: 49737180 / 166596
- Provider cache hit/miss tokens: 49394688 / 342492
- Estimated prompt at the end: 355543 tokens
- State: not needed

## Specification (`docs/program/specs/20261231122826_prove-the-cleaned-engine-command-surface.md`)

# Task Spec: Prove the cleaned engine command surface in a declared real-terminal end-to-end scenario

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove the cleaned engine command surface in a declared real-terminal end-to-end scenario |
| Project | — |
| Task | `20261231122826_prove-the-cleaned-engine-command-surface` |
| Plan | `20261231114501_deploy-is-deleted-everywhere-the-console` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-31T12:28:26+00:00 |
| Source | Plan `20261231114501_deploy-is-deleted-everywhere-the-console` |
| Author | Forgel requirements writer |

## Research

—

## Overview

This release removes the engine's obsolete command layer: deploy, dead console commands, missing chat actions and the controlling agent's silent rework fallback. Nothing yet proves, on the real product in a real terminal, that the resulting surface is truthful — that no removed command is offered or accepted, that the console's help and suggestions name exactly the commands that execute, that the chat agent offers only actions the engine can carry out, and that the controlling agent refuses an operation it does not recognise. Without that proof a regression would quietly restore a dead command or a silent substitution.

**Outcome:** A declared real-terminal end-to-end scenario drives the real interactive engine console and the real engine command line from a terminal and proves the cleaned command surface: deploy is neither offered nor accepted anywhere, the console's help and its suggestion and completion offering name exactly the live commands and every one of them is reachable, removed commands are refused clearly and do nothing, the chat agent offers only actions the engine can execute, and the controlling agent refuses an unknown operation instead of performing a different one. Each scenario starts from fully reset state, has a deterministic verifiable outcome, fails naming the broken property, and belongs to the product's declared end-to-end set; existing declared scenarios whose command-surface expectations change are brought into line in place without deleting or weakening any other check.

## Product Intent

A launch-ready product presents a clean and truthful command surface: everything listed works, nothing removed is still advertised or accepted, and the product states plainly what it refused to do. This task is the proof of that surface on the real product, not a restatement of the rules behind it.

## User Experience

In the real engine console on a terminal the owner sees help output and command suggestions that list the commands the console actually answers, each of them working when entered, and gets a clear statement instead of silence or an invented action when a removed command is typed. On the engine command line, the command listing, the installation diagnostic and the command documentation agree with the commands that exist and mention deploy nowhere; asking the command line for deploy is refused as an unknown command. When the chat agent is asked what it can do it offers only actions the engine can perform, and when the controlling agent is handed an operation name it does not know it says so and changes nothing instead of quietly sending work back.

## Roadmap

—

## Goals

- The cleaned engine command surface is proven on the real product in a declared real-terminal end-to-end scenario.
- Deploy is proven absent from user-facing offerings and refused when requested anywhere.
- The console's help, its suggestion and completion offering and its accepted commands are proven to agree, with every live command reachable and every removed command refused.
- The chat agent is proven to offer only actions the engine can carry out, and the controlling agent is proven to refuse an unknown operation instead of substituting another one.
- The scenario is deterministic, resets its state, names the broken property on failure and belongs to the declared end-to-end set.

## Non-Goals

- Implementing the removal of deploy, the console command cleanup, the chat-action cleanup or the controlling agent's operation handling, which the earlier tasks of this release deliver
- Removing task acceptance or changing release approval and rejection gates, reconciliation decisions, file-proposal decisions or the meaning of acceptance criteria
- Any change to the terminal client product's command surface, terminal interface or acceptance scenarios
- A web interface, a new provider or a new messaging channel
- Automated checks that read documentation; command documentation is judged by review of its text
- Rewriting the whole end-to-end suite or replacing its existing scenario framework

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-169: Delete deploy everywhere — including the engine command-line capability, its handlers, documentation and tests. | docs/program/decisions.md (user decision log), owner request Decisions section and section 4.2 |
| — | D-171: Quick dead-command fixes are included in this request — no advertised action that does not exist, a declared reject action removed or actually handled, no obsolete accept operation in the controlling agent, an unknown operation never silently becomes rework, dead console commands removed, live commands listed in help and in the console's suggestion and completion offering. | docs/program/decisions.md (user decision log), owner request section 4.3 |
| — | D-163 and D-164: the approved command set includes rework and excludes task acceptance; task acceptance is removed everywhere and rework stays. | docs/program/decisions.md (user decision log), owner request Decisions section and section 4.1 |
| — | D-174: this is one request covering the engine product and the terminal client product; this task itself changes only the engine product. | docs/program/decisions.md (user decision log), owner request opening paragraph |
| — | D-122: end-to-end rules are binding — every scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | docs/program/decisions.md and AGENTS.md End-to-End Verification Rules |
| — | D-019, D-020, D-051, D-071: real-terminal end-to-end verification is mandatory and stubs, fake screens, recorded transcripts or simulated input never count as evidence. | docs/program/decisions.md and AGENTS.md End-to-End Verification Rules |
| — | D-123: automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | docs/program/decisions.md and FORGEL.md |
| — | The deploy human gate of the runtime process model (staging and production approval) stays unchanged, because release approval gates, reconciliation decisions, file-proposal decisions and acceptance criteria keep their meaning. | Planner notes recorded for this release (binding owner decisions summarised there) |
| — | The declared-but-unhandled reject action of the chat agent is removed rather than wired up, because sending work back stays reachable through the existing rework path. | Planner notes recorded for this release (binding owner decisions summarised there) |
| — | The dead console entry for deploy is removed together with the rest of the console command list by the console-surface task of this release, so console commands have a single owning task; this task proves the result end to end. | Planner notes recorded for this release (task ordering and ownership) |

## Functional Requirements

- **FR-1**: The product's declared end-to-end set contains a scenario that runs the real interactive engine console as a real interactive terminal session and the real engine command line from a terminal and judges what they actually show and do; a stub, a fake screen, a recorded transcript, simulated input or any path that bypasses the product's own interfaces is never that evidence.
- **FR-2**: Every scenario in that set starts from freshly reset engine and project state, so that the order in which scenarios run cannot change any outcome, and the cost of that reset stays proportionate to the goal it serves.
- **FR-3**: Every property the scenario checks has one deterministic, reliably verifiable outcome; when a property does not hold, the run is reported failed and names the property that is broken.
- **FR-4**: The scenario belongs to the product's declared end-to-end set, so the full declared run executes it and counts its failure as a defect, and the scenario can also be selected and run on its own by name.
- **FR-5**: In the real interactive console on a terminal, the help output and the console's suggestion and completion offering name the same set of commands, and that set is exactly the set of commands the console handles: neither contains a removed or dead command, and neither omits a handled one.
- **FR-6**: Every command named in the console's help and in its suggestion and completion offering is reachable in the session: entering it reaches that command's own behaviour and is not answered as an unknown command.
- **FR-7**: A command that no longer exists in the product is absent from console help, from the console's suggestions and completion and from what the console accepts; entering it performs nothing, changes no state and returns a clear explanation that the command does not exist.
- **FR-8**: The engine command line neither advertises nor accepts the deploy capability: deploy appears in no user-facing command listing, in no diagnostic output of the engine and in no command documentation, and requesting deploy on the command line is refused as an unknown command and performs nothing.
- **FR-9**: The engine command line's own command listing, its diagnostic output about the commands it has, and its user-facing command documentation name only commands that exist and agree with one another; no removed or dead command appears in any of them.
- **FR-10**: Release approval and rejection gates, the human approval gates before staging and production, reconciliation decisions, file-proposal decisions and the meaning of acceptance criteria keep their behaviour unchanged.
- **FR-11**: In the real interactive console session the chat agent offers only actions the engine can carry out: every action it advertises exists among the engine's executable actions, and an action the engine cannot carry out is neither offered nor performed.
- **FR-12**: The controlling agent refuses an operation name it does not recognise instead of carrying out a different operation: an unknown operation never becomes rework, the refusal is reported, and the obsolete accept operation is neither offered nor accepted.
- **FR-13**: Existing declared scenarios whose command-surface expectations change are updated in place so that they assert the cleaned surface while keeping their other checks, and no unit test and no declared scenario check is deleted or weakened to make anything pass.

## User Stories

- As a newcomer evaluating the product, I want the engine console's help and suggestions to list exactly the commands that work, so that I never hit a command that no longer exists.
- As the owner, I want typing a removed command to tell me clearly that it does not exist instead of doing nothing or inventing an action, so that I trust what the product says.
- As the owner, I want the chat agent to offer only actions the engine can actually perform, so that following its suggestions never leads to a failure.
- As the owner, I want the controlling agent to refuse an operation name it does not recognise instead of silently sending work back, so that a misreading never quietly changes the state of my work.
- As a maintainer, I want a declared real-terminal scenario that fails naming the broken property when any of this regresses, so that the cleaned command surface stays cleaned.

## Acceptance Criteria

- **AC-1**: Running the declared end-to-end set on the cleaned product executes the scenario and reports a pass, with each checked property reported under its own name (judged by the declared run and review of its recorded observations).
- **AC-2**: Running the scenario twice from fresh state, and running it alongside its sibling scenarios in the same set, yields the same outcome and leaves no state that changes any other outcome (judged by the declared run and its recorded observations).
- **AC-3**: When a checked property does not hold, the scenario's reporting marks the run failed and names that property rather than returning one undifferentiated failure (judged by review of how the scenario judges and reports its properties).
- **AC-4**: In the terminal run, the console's help output and its suggestion and completion offering contain the same set of commands, and each of those commands is accepted by the console and reaches its own behaviour (recorded observations of the declared run).
- **AC-5**: In the same terminal run, a command that no longer exists appears in neither the console's help nor its suggestions and completion, and entering it produces a clear refusal while leaving the recorded state unchanged (recorded observations of the declared run).
- **AC-6**: The scenario judges the console's help, its suggestions and completion, and what the console accepts against one another, so a command present in one and absent from another turns the run red and names the mismatch (judged by review of the scenario and of the declared run).
- **AC-7**: In the terminal run, the engine command line's own command listing names no deploy capability, and a deploy request is refused as an unknown command without changing any recorded project or task state (recorded observations of the declared run).
- **AC-8**: Reading the engine's diagnostic output and its user-facing command documentation shows only commands that exist and no mention of deploy or of any other removed command (judged by review of the text; no automated check reads a documentation file).
- **AC-9**: Release approval and rejection gates, the human approval gates before staging and production, reconciliation decisions, file-proposal decisions and the meaning of acceptance criteria behave as before (judged by the repository test suites and the declared end-to-end set staying green without any check weakened).
- **AC-10**: In the terminal run, every action the chat agent offers exists among the engine's executable actions and no removed action appears among its offerings (recorded observations of the declared run).
- **AC-11**: Handing the controlling agent an operation name it does not recognise, and handing it the obsolete accept operation, produces a reported refusal, performs no rework and changes no recorded task state (recorded observations of the declared run).
- **AC-12**: The declared scenarios updated by this change remain green with their other checks intact, and no repository unit test or declared scenario check is deleted or weakened (judged by the affected declared run and by review of the change).

## Work Packages

### 1. A deterministic declared real-terminal scenario for the cleaned command surface
- The product's declared end-to-end set contains a scenario that runs the real interactive engine console as a real interactive terminal session and the real engine command line from a terminal and judges what they actually show and do; a stub, a fake screen, a recorded transcript, simulated input or any path that bypasses the product's own interfaces is never that evidence.
- Every scenario in that set starts from freshly reset engine and project state, so that the order in which scenarios run cannot change any outcome, and the cost of that reset stays proportionate to the goal it serves.
- Every property the scenario checks has one deterministic, reliably verifiable outcome; when a property does not hold, the run is reported failed and names the property that is broken.
- The scenario belongs to the product's declared end-to-end set, so the full declared run executes it and counts its failure as a defect, and the scenario can also be selected and run on its own by name.
- Running the declared end-to-end set on the cleaned product executes the scenario and reports a pass, with each checked property reported under its own name (judged by the declared run and review of its recorded observations).
- Running the scenario twice from fresh state, and running it alongside its sibling scenarios in the same set, yields the same outcome and leaves no state that changes any other outcome (judged by the declared run and its recorded observations).
- When a checked property does not hold, the scenario's reporting marks the run failed and names that property rather than returning one undifferentiated failure (judged by review of how the scenario judges and reports its properties).

### 2. The console names exactly the commands it handles and refuses removed ones
- In the real interactive console on a terminal, the help output and the console's suggestion and completion offering name the same set of commands, and that set is exactly the set of commands the console handles: neither contains a removed or dead command, and neither omits a handled one.
- Every command named in the console's help and in its suggestion and completion offering is reachable in the session: entering it reaches that command's own behaviour and is not answered as an unknown command.
- A command that no longer exists in the product is absent from console help, from the console's suggestions and completion and from what the console accepts; entering it performs nothing, changes no state and returns a clear explanation that the command does not exist.
- In the terminal run, the console's help output and its suggestion and completion offering contain the same set of commands, and each of those commands is accepted by the console and reaches its own behaviour (recorded observations of the declared run).
- In the same terminal run, a command that no longer exists appears in neither the console's help nor its suggestions and completion, and entering it produces a clear refusal while leaving the recorded state unchanged (recorded observations of the declared run).
- The scenario judges the console's help, its suggestions and completion, and what the console accepts against one another, so a command present in one and absent from another turns the run red and names the mismatch (judged by review of the scenario and of the declared run).

### 3. Deploy is neither advertised nor accepted on the command line, and other meanings stay untouched
- The engine command line neither advertises nor accepts the deploy capability: deploy appears in no user-facing command listing, in no diagnostic output of the engine and in no command documentation, and requesting deploy on the command line is refused as an unknown command and performs nothing.
- The engine command line's own command listing, its diagnostic output about the commands it has, and its user-facing command documentation name only commands that exist and agree with one another; no removed or dead command appears in any of them.
- Release approval and rejection gates, the human approval gates before staging and production, reconciliation decisions, file-proposal decisions and the meaning of acceptance criteria keep their behaviour unchanged.
- In the terminal run, the engine command line's own command listing names no deploy capability, and a deploy request is refused as an unknown command without changing any recorded project or task state (recorded observations of the declared run).
- Reading the engine's diagnostic output and its user-facing command documentation shows only commands that exist and no mention of deploy or of any other removed command (judged by review of the text; no automated check reads a documentation file).
- Release approval and rejection gates, the human approval gates before staging and production, reconciliation decisions, file-proposal decisions and the meaning of acceptance criteria behave as before (judged by the repository test suites and the declared end-to-end set staying green without any check weakened).

### 4. The chat agent offers only executable actions and the controlling agent refuses an unknown operation
- In the real interactive console session the chat agent offers only actions the engine can carry out: every action it advertises exists among the engine's executable actions, and an action the engine cannot carry out is neither offered nor performed.
- The controlling agent refuses an operation name it does not recognise instead of carrying out a different operation: an unknown operation never becomes rework, the refusal is reported, and the obsolete accept operation is neither offered nor accepted.
- Existing declared scenarios whose command-surface expectations change are updated in place so that they assert the cleaned surface while keeping their other checks, and no unit test and no declared scenario check is deleted or weakened to make anything pass.
- In the terminal run, every action the chat agent offers exists among the engine's executable actions and no removed action appears among its offerings (recorded observations of the declared run).
- Handing the controlling agent an operation name it does not recognise, and handing it the obsolete accept operation, produces a reported refusal, performs no rework and changes no recorded task state (recorded observations of the declared run).
- The declared scenarios updated by this change remain green with their other checks intact, and no repository unit test or declared scenario check is deleted or weakened (judged by the affected declared run and by review of the change).

## End-to-end Scope

—

## Scope Boundaries

- A declared end-to-end scenario that drives the real interactive engine console as a real terminal session and the real engine command line from a terminal
- Proof that deploy is absent from the console, from the command line's own command listing, from its diagnostic output and from its command documentation, and is refused when requested
- Proof that the console's help output and its suggestion and completion offering name the same set of commands, that this set is exactly the set the console handles, and that every listed command is reachable
- Proof that a removed command typed in the console is refused clearly and performs nothing
- Proof that the chat agent offers only actions the engine can execute and never offers a removed action
- Proof that the controlling agent refuses an unknown operation instead of performing another one and does not accept the obsolete accept operation
- Declaration of the scenario in the product's declared end-to-end set and in that set's named-scenario selection
- Bringing existing declared scenarios whose command-surface expectations change into line in place
- Implementing the removal of deploy, the console command cleanup, the chat-action cleanup or the controlling agent's operation handling, which the earlier tasks of this release deliver
- Removing task acceptance or changing release approval and rejection gates, reconciliation decisions, file-proposal decisions or the meaning of acceptance criteria
- Any change to the terminal client product's command surface, terminal interface or acceptance scenarios
- A web interface, a new provider or a new messaging channel
- Automated checks that read documentation; command documentation is judged by review of its text
- Rewriting the whole end-to-end suite or replacing its existing scenario framework

## Risks

- The cleaned surface is produced by the earlier tasks of this release; if one of them leaves a dead or removed command in the console, in the chat action set or on the command line, this scenario is where it surfaces, so task ordering matters.
- Driving the console's interactive suggestion and completion offering through a terminal can be fragile if the check depends on timing; the scenario must judge deterministic observable output and reset state between scenarios.
- Scripted model answers still naming a removed action would mask the defect; the answers used for the chat-agent and controlling-agent parts must be written against the cleaned action set.
- Updating existing declared scenarios whose command-surface expectations change carries a risk of quietly dropping one of their other checks; the change must keep them intact.
- The documentation side of the proof cannot be established by an automated run; if no one reads the command documentation, a stale deploy mention survives. It is judged by review.
- Combining the scenario's checks into a single undifferentiated result would lose the name of the broken property a regression must report.
- A new scenario declared in the full set but missing from the named-scenario selection would make the declaration and the selection disagree; both must carry the same scenario name.

## Open Questions

- None.

## Assumptions

- The new scenario joins the product's already declared real-terminal end-to-end gate that drives the installed engine from a real interactive terminal session and lets named scenarios be selected; it is declared both in the product's declared end-to-end set, so the full declared run executes it, and in that set's named-scenario selection, so it can be run alone.
- No existing declared scenario asserts the console's command offering, the console's help, the chat agent's action offerings or the controlling agent's handling of an operation name, so the only scenario declared by this change is the one this task adds; should the implementation reveal an existing declared scenario whose command-surface expectation genuinely changes, that scenario is named alongside it in the declared end-to-end set and updated in place rather than weakened.
- Console help and the console's suggestion and completion offering are judged from the observable output of the real console session on a real terminal, not from timing-sensitive keystroke behaviour.
- Where a model answer is required to observe what the chat agent offers and how the controlling agent answers an operation name, the product's own scripted answering supplies it, as in the sibling declared engine scenarios; the console, the command line, the runtime and the controlling agent are the real product.
- The exact wording of the refusal for a removed command and for an unknown operation is not fixed here, only that it is clear and names what does not exist.
- Judging the absence of a removed command is stated generally (no removed or dead command offered or accepted) rather than tied to a single command name.
- The scenario's declaration and any change to existing declared scenarios are expressed in the product's declared end-to-end configuration, which the release audit runs in full once.

## Related Documents

- environment.yaml
- docs/scenarios.md
- docs/engine-behaviour.md
- tests/e2e/README.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification for the task that proves the cleaned engine command surface in a declared real-terminal end-to-end scenario.
- 1.1.0 — grouped the requirements and acceptance criteria into four cohesive work packages of at most four acceptance criteria each and restated all behavioural text free of implementation detail.
- 1.2.0 — replaced the whole-command end-to-end declaration with the single scenario this task adds inside the declared command that lets named scenarios be selected.
- 1.3.0 — added the four explicit work packages with integer requirement and acceptance indices, and removed remaining implementation detail (scenario identifier, paths and decision identifiers) from requirements, acceptance, constraints, goals, stories, risks, open questions and assumptions.
- 1.4.0 — gave every work package its explicit title field alongside its requirement and acceptance indices.


## Summary

Added the declared real-terminal `command_surface` end-to-end scenario to `tests/e2e/run_release_session_e2e.py`, which drives the real interactive engine console (`forgel chat`) on a pseudo-terminal and the real engine command line from a real terminal, with fresh isolated engine/project state per run and the external model's answers supplied through the engine's file bridge. Each checked property is reported under its own name: the console session is attached to a real interactive terminal; console help, its suggestion/completion offering and the console's handled commands name exactly the same 30 live commands; every one of those commands works in the session; removed commands `/deploy` and `/accept` are absent from help/completion and refused clearly without changing recorded state; the command line listing, help and `forgel doctor` diagnostic mention no deploy and `forgel deploy` is refused as an unknown command without changing project or task state; the listing, help, diagnostic and refusal names all exist; the chat agent's offered actions match the engine's executable action set, contain no removed action, and a removed action from the model is refused without changing task state; and the controlling agent refuses an unknown operation and the obsolete `accept` operation with a logged refusal, no rework, unchanged task state and unchanged release status. The scenario is registered in `SCENARIO_RUNNERS`/`SCENARIOS`, declared in `environment.yaml` in both the full e2e driver run and the named-scenario selection, and documented in `environment.yaml` comments and `tests/e2e/README.md`. Added `tests/test_command_surface_gate.py` for the declaration and for every property's failure sensitivity, and added a unit test for the console completion binding in `tests/test_command_surface.py`. Running the real-terminal proof exposed that console Tab completion was unreachable on macOS's libedit readline backend because the console only bound GNU-readline syntax; `src/forgel/console.py` now binds `rl_complete` for the editline backend and keeps `tab: complete` for GNU readline. Verified: `python3 -m unittest tests.test_command_surface_gate tests.test_command_surface` (34 passed), a wider related unit set (179 passed), and the declared scenario run twice from fresh state with matching signatures and reset within the proportionate limit (about 7.5s/run, 2.6s reset), plus the scenario run alongside sibling `confined_replan` with both green.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `src/forgel/console.py`
- `tests/e2e/README.md`
- `tests/e2e/run_release_session_e2e.py`
- `tests/test_command_surface.py`
- `tests/test_command_surface_gate.py`

## Commands

- `["python3", "-m", "forgel", "deploy"]` → exit 2
- `["python3", "-m", "forgel"]` → exit 2
- `["python3", "-c", "import subprocess,sys,time\nstart=time.monotonic()\nfor name in ['init','status','say','cost']:\n    subprocess.run([sys.executable,'-m','forgel',name,'--help'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)\nprint(round(time.monotonic()-start,2))"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_release_session_e2e.py"]` → exit 2
- `["python3", "-m", "unittest", "tests.test_command_surface_gate", "-v"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=command_surface", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_tmp_probe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tmp_probe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tmp_probe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tmp_probe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tmp_probe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tmp_probe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tmp_probe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tmp_probe", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_surface", "tests.test_command_surface_gate", "-v"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=command_surface", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=command_surface", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_surface", "tests.test_command_surface_gate", "tests.test_release_selection_gate", "tests.test_confined_replan_gate", "tests.test_daemon_command_surface_gate", "tests.test_console", "tests.test_e2e", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_surface_gate", "tests.test_command_surface"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=command_surface", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=command_surface,confined_replan", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_surface_gate"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=command_surface", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_surface_gate", "tests.test_command_surface"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_surface_gate", "tests.test_command_surface"]` → exit 0

## Final Test Output

```
running tests.test_command_surface_gate.CommandSurfaceDeclarationTest.test_the_scenario_adds_no_separate_declared_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceDeclarationTest.test_the_scenario_adds_no_separate_declared_run", "type": "test_start"}
passed tests.test_command_surface_gate.CommandSurfaceDeclarationTest.test_the_scenario_adds_no_separate_declared_run (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001455, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceDeclarationTest.test_the_scenario_adds_no_separate_declared_run", "type": "test_finish"}
running tests.test_command_surface_gate.CommandSurfaceDeclarationTest.test_the_scenario_is_declared_with_the_release_work_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceDeclarationTest.test_the_scenario_is_declared_with_the_release_work_set", "type": "test_start"}
passed tests.test_command_surface_gate.CommandSurfaceDeclarationTest.test_the_scenario_is_declared_with_the_release_work_set (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00124, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceDeclarationTest.test_the_scenario_is_declared_with_the_release_work_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceDeclarationTest.test_the_scenario_is_selectable_and_runnable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceDeclarationTest.test_the_scenario_is_selectable_and_runnable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_command_answered_as_unknown_fails_the_reachable_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceDeclarationTest.test_the_scenario_is_selectable_and_runnable
passed tests.test_command_surface_gate.CommandSurfaceDeclarationTest.test_the_scenario_is_selectable_and_runnable (0.000s)
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_command_answered_as_unknown_fails_the_reachable_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_command_answered_as_unknown_fails_the_reachable_property (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000162, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_command_answered_as_unknown_fails_the_reachable_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_command_missing_from_completion_fails_the_set_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_command_missing_from_completion_fails_the_set_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_command_missing_from_completion_fails_the_set_property (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000148, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_command_missing_from_completion_fails_the_set_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_deploy_request_changing_state_fails_the_deploy_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_deploy_request_changing_state_fails_the_deploy_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_deploy_request_changing_state_fails_the_deploy_property (0.000s)
FORGEL_TEST_EVENT {"duration": 8e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_deploy_request_changing_state_fails_the_deploy_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_diagnostic_mentioning_a_missing_command_fails", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_diagnostic_mentioning_a_missing_command_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_help_name_not_listed_fails_the_existing_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_diagnostic_mentioning_a_missing_command_fails
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_diagnostic_mentioning_a_missing_command_fails (0.000s)
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_help_name_not_listed_fails_the_existing_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_help_name_not_listed_fails_the_existing_property (0.000s)
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_help_name_not_listed_fails_the_existing_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_listing_name_that_does_not_exist_fails_the_existing_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_listing_name_that_does_not_exist_fails_the_existing_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_listing_name_that_does_not_exist_fails_the_existing_property (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000127, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_listing_name_that_does_not_exist_fails_the_existing_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_missing_diagnostic_observation_fails_the_cli_properties", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_missing_diagnostic_observation_fails_the_cli_properties
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_missing_diagnostic_observation_fails_the_cli_properties (0.000s)
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_missing_diagnostic_observation_fails_the_cli_properties", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_non_terminal_console_fails_the_terminal_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_non_terminal_console_fails_the_terminal_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_non_terminal_console_fails_the_terminal_property (0.000s)
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_non_terminal_console_fails_the_terminal_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_performed_removed_action_fails_the_chat_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_performed_removed_action_fails_the_chat_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_performed_removed_action_fails_the_chat_property (0.000s)
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_performed_removed_action_fails_the_chat_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_chat_action_offered_fails_the_chat_property", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_chat_action_offered_fails_the_chat_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_console_command_changing_state_fails_the_property", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_console_command_changing_state_fails_the_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_console_command_in_help_fails_the_set_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_chat_action_offered_fails_the_chat_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_chat_action_offered_fails_the_chat_property (0.000s)
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_console_command_changing_state_fails_the_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_console_command_changing_state_fails_the_property (0.000s)
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_console_command_in_help_fails_the_set_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_console_command_in_help_fails_the_set_property (0.000s)
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_console_command_in_help_fails_the_set_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_console_command_not_refused_fails_the_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_console_command_not_refused_fails_the_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_console_command_not_refused_fails_the_property (0.000s)
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_a_removed_console_command_not_refused_fails_the_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_an_accepted_deploy_request_fails_the_deploy_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_an_accepted_deploy_request_fails_the_deploy_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_an_accepted_deploy_request_fails_the_deploy_property (0.000s)
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_an_accepted_deploy_request_fails_the_deploy_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_an_executable_chat_action_not_offered_fails_the_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_an_executable_chat_action_not_offered_fails_the_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_an_executable_chat_action_not_offered_fails_the_property (0.000s)
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_an_executable_chat_action_not_offered_fails_the_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_deploy_in_the_command_listing_fails_the_deploy_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_deploy_in_the_command_listing_fails_the_deploy_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_deploy_in_the_command_listing_fails_the_deploy_property (0.000s)
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_deploy_in_the_command_listing_fails_the_deploy_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_deploy_in_the_diagnostic_fails_the_deploy_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_deploy_in_the_diagnostic_fails_the_deploy_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_deploy_in_the_diagnostic_fails_the_deploy_property (0.000s)
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_deploy_in_the_diagnostic_fails_the_deploy_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_details_name_the_observations", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_details_name_the_observations
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_details_name_the_observations (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_details_name_the_observations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_each_property_names_itself_in_its_detail", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_each_property_names_itself_in_its_detail
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_each_property_names_itself_in_its_detail (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000147, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_each_property_names_itself_in_its_detail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_accept_operation_refused_without_rework", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_accept_operation_refused_without_rework
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_accept_operation_refused_without_rework (0.000s)
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_accept_operation_refused_without_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_baseline_observations_hold_every_property", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_baseline_observations_hold_every_property
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_baseline_observations_hold_every_property (0.000s)
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_baseline_observations_hold_every_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_obsolete_accept_operation_offered_fails_the_controller", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_obsolete_accept_operation_offered_fails_the_controller
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_obsolete_accept_operation_offered_fails_the_controller (0.000s)
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_obsolete_accept_operation_offered_fails_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_unknown_operation_performing_rework_fails", "type": "test_start"}
running tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_unknown_operation_performing_rework_fails
passed tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_unknown_operation_performing_rework_fails (0.000s)
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_command_surface_gate.CommandSurfaceFactsTest.test_the_unknown_operation_performing_rework_fails", "type": "test_finish"}
running tests.test_command_surface.CommandSurfaceTest.test_console_quit_commands_are_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_console_quit_commands_are_recognised", "type": "test_start"}
passed tests.test_command_surface.CommandSurfaceTest.test_console_quit_commands_are_recognised (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007087, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_console_quit_commands_are_recognised", "type": "test_finish"}
running tests.test_command_surface.CommandSurfaceTest.test_every_help_command_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_every_help_command_is_accepted", "type": "test_start"}
passed tests.test_command_surface.CommandSurfaceTest.test_every_help_command_is_accepted (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008602, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_every_help_command_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_help_lists_every_handled_command_in_every_language", "type": "test_start"}
running tests.test_command_surface.CommandSurfaceTest.test_help_lists_every_handled_command_in_every_language
passed tests.test_command_surface.CommandSurfaceTest.test_help_lists_every_handled_command_in_every_language (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007946, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_help_lists_every_handled_command_in_every_language", "type": "test_finish"}
running tests.test_command_surface.CommandSurfaceTest.test_invalid_arguments_are_refused_without_model_or_state_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_invalid_arguments_are_refused_without_model_or_state_change", "type": "test_start"}
passed tests.test_command_surface.CommandSurfaceTest.test_invalid_arguments_are_refused_without_model_or_state_change (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012204, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_invalid_arguments_are_refused_without_model_or_state_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_offered_commands_match_handled_commands", "type": "test_start"}
running tests.test_command_surface.CommandSurfaceTest.test_offered_commands_match_handled_commands
passed tests.test_command_surface.CommandSurfaceTest.test_offered_commands_match_handled_commands (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007298, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_offered_commands_match_handled_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_readline_binds_completion_for_each_backend", "type": "test_start"}
running tests.test_command_surface.CommandSurfaceTest.test_readline_binds_completion_for_each_backend
passed tests.test_command_surface.CommandSurfaceTest.test_readline_binds_completion_for_each_backend (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030529, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_readline_binds_completion_for_each_backend", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_suggested_commands_match_offered_commands", "type": "test_start"}
running tests.test_command_surface.CommandSurfaceTest.test_suggested_commands_match_offered_commands
passed tests.test_command_surface.CommandSurfaceTest.test_suggested_commands_match_offered_commands (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009319, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_suggested_commands_match_offered_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_unknown_command_is_refused_without_model_or_state_change", "type": "test_start"}
running tests.test_command_surface.CommandSurfaceTest.test_unknown_command_is_refused_without_model_or_state_change
passed tests.test_command_surface.CommandSurfaceTest.test_unknown_command_is_refused_without_model_or_state_change (0.013s)

----------------------------------------------------------------------
Ran 34 tests in 0.102s

FORGEL_TEST_EVENT {"duration": 0.012599, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_unknown_command_is_refused_without_model_or_state_change", "type": "test_finish"}
OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 34, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: environment.yaml — Find the declared e2e set and named-scenario selection
- read_file: tests/e2e/README.md — Understand existing e2e scenario framework
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect existing real-terminal e2e driver pattern
- read_file: tests/e2e/terminal_driver.py — Inspect terminal driver utilities
- bash: sed -n '100,190p' environment.yaml — Read the rest of the declared e2e commands
- search_files: forgel\.console|from forgel import console|def console_main|forgel console @ . — Locate the interactive engine console
- bash: ls tests/e2e tests/e2e/*.py — List e2e drivers
- read_file: environment.yaml — Read the rest of declared e2e commands
- read_file: src/forgel/console.py — Inspect the interactive engine console commands
- read_file: tests/test_command_surface.py — See what the command surface test covers
- run: ['python3', '-c', "import re\nfrom pathlib import Path\np=Path('environment.yaml').read_text()\nfor m in re.finditer(r'e2e_scenarios(.|\\n)*', p):\n    print(m.group(0))"] — View the full declared scenario list
- run: ['python3', '-c', "from pathlib import Path\nfor f in sorted(Path('tests/e2e').glob('*.py')):\n    t=f.read_text()\n    print(f.name, len(t.splitlines()))\n    for i,l in enumerate(t.splitlines()[:40],1):\n        if 'scenario' in l.lower() or 'terminal' in l.lower():\n            print(' ',i,l)\n"] — Survey the e2e drivers for terminal-driven engine scenario
- read_file: environment.yaml — Read the declared e2e_scenarios list
- search_files: pty|real interactive terminal|terminal session|scenario @ tests/e2e run_*.py — Find the engine terminal e2e driver and its scenario selection mechanism
- search_files: daemon_command_surface|installed engine from a real|real interactive terminal session @ tests/e2e — Find the declared engine-terminal scenario gate
- read_file: tests/e2e/run_release_session_e2e.py — Inspect the release session e2e gate docstring
- read_file: tests/e2e/README.md — Read documentation of daemon_command_surface scenario
- read_file: tests/e2e/run_release_session_e2e.py — Inspect the existing terminal engine scenario
- read_file: tests/e2e/run_release_session_e2e.py — Read TerminalShell and scenario helpers
- read_file: tests/e2e/run_release_session_e2e.py — Continue reading terminal scenario helpers
- read_file: tests/e2e/run_release_session_e2e.py — Read scenario_daemon_command_surface body
- read_file: tests/e2e/run_release_session_e2e.py — Read scenario registry and runner
- read_file: tests/e2e/run_release_session_e2e.py — Read the rest of the daemon command surface scenario and run class
- read_file: tests/e2e/run_release_session_e2e.py — Read main runner and scenario registry
- search_files: ^COMMANDS|^def _completion_options|^def _help|def handle_console|COMMAND_METHODS|Unknown command @ src/forgel — Inspect console command table, completion and unknown command handling
- search_files: available_actions|ACTIONS|actions =|rework|accept @ src/forgel/chat.py — Inspect chat agent actions
- search_files: rework|operation|def _execute|unknown operation|accept @ src/forgel/controller.py — Inspect controller operation handling
- read_file: src/forgel/console.py — Read console command table, help and completion
- search_files: available actions|actions|rework|accept|deploy @ src/forgel/agent.py — Find chat agent action offerings
- read_file: src/forgel/chat.py — Read chat command and action sets
- read_file: src/forgel/agent.py — Read chat agent action declarations
- read_file: src/forgel/controller.py — Read controller unknown operation error
- search_files: COMMANDS|def cmd_|subparsers|add_parser|deploy|doctor @ src/forgel/cli.py — Inspect engine CLI command surface and doctor output
- read_file: tests/e2e/run_release_session_e2e.py — Read DaemonCommandSurfaceRun setup and install_engine
- search_files: def chat_declaration|CHAT_ACTION_SPECS|chat_declaration\( @ src/forgel — Trace how chat actions are declared and validated against executable actions
- search_files: deploy @ docs — Check documentation mentions of deploy
- search_files: chat_declaration|unknown action|available actions|action.*not offered|offered actions|declared actions @ tests — See existing tests asserting chat action offerings
- search_files: def cmd_chat|run_console\( @ src/forgel — Find how the console is launched and its input loop
- search_files: "help"|chat_unknown_command|cli_.*help|console_ @ src/forgel/locales/en.json — Inspect help locale text
- read_file: src/forgel/cli.py — Read CLI operations listing and entry point
- search_files: cli_operations_header|operations_header|Available operations|forgel --help|def main|parser = @ src/forgel/cli.py — Find CLI help output implementation
- search_files: ^#|^##|forgel |command @ docs/engine-behaviour.md — Inspect engine command documentation
- read_file: tests/e2e/run_release_session_e2e.py — Read main and selection of the e2e driver
- search_files: def scenario_selection|:: @ tests/e2e/run_release_session_e2e.py — Find named-scenario selection parser
- search_files: e2e_scenarios|run_release_session_e2e|environment.yaml @ tests — Find tests enforcing declaration consistency
- read_file: tests/e2e/run_release_session_e2e.py — Read scenario_selection implementation
- read_file: tests/test_e2e.py — Read the e2e declaration consistency test
- read_file: tests/test_daemon_command_surface_gate.py — See how the daemon command surface scenario is unit-tested
- search_files: file bridge|BRIDGE|answers_supplied_locally|FORGEL_MODEL @ src/forgel/model.py — Understand scripted model answering through the file bridge
- read_file: src/forgel/console.py — Read run_console main loop
- search_files: file_bridge|FORGEL_MODEL_BRIDGE|bridge_dir|FORGEL_MODEL_FILE @ tests/e2e/run_release_session_e2e.py — See how e2e supplies scripted model answers
- search_files: complet|suggest|readline|Tab @ src/forgel/console.py — Find console suggestion/completion offering mechanics
- read_file: src/forgel/chat.py — Read CommandRouter.handle unknown command path
- read_file: tests/e2e/run_release_session_e2e.py — Read the bridge used by the release session gate
- read_file: src/forgel/cli.py — Read cmd_chat launch
- search_files: RESET_SHARE_LIMIT @ tests/e2e/run_release_session_e2e.py — Find reset share limit used in scenario check
- read_file: tests/test_daemon_command_surface_gate.py — Read declaration and failure-surface tests for the sibling scenario
- read_file: tests/test_daemon_command_surface_gate.py — Read declaration test of the sibling scenario
- read_file: src/forgel/cli.py — Read chat parser arguments
- search_files: def explain_failure|unknown action|available actions @ src/forgel/agent.py — See how unknown actions are refused and what is offered
- read_file: src/forgel/model.py — Read the file bridge request/response format
- read_file: src/forgel/agent.py — Read chat_declaration and research actions
- read_file: tests/e2e/run_release_session_e2e.py — Read the scripted bridge responder class
- read_file: src/forgel/model.py — Read BridgeModelClient native tool support
- read_file: src/forgel/agent.py — Read action execution/refusal in agent
- search_files: supports_tools|complete_with_tools|tools= @ src/forgel/model.py — Check bridge tool declaration serialization
- search_files: CHAT_ACTION_SPECS|RESEARCH_ACTION_SPECS|chat_declaration|available_actions|ActionDeclaration @ src/forgel/agent.py — Find where chat actions are advertised in the chat prompt
- read_file: src/forgel/agent.py — Read agent action declaration class
- read_file: src/forgel/agent.py — Read chat agent system prompt with action list
- read_file: src/forgel/agent.py — Read chat agent prompt assembly and native declaration usage
- search_files: declaration\.|action_list|action_lines|available actions|names\) @ src/forgel/agent.py — Locate where the chat prompt lists available actions
- search_files: class ActionDeclaration|def names|def describe|def tool_specs|def prompt @ src/forgel/native_tools.py — Read ActionDeclaration and its prompt rendering
- read_file: src/forgel/agent.py — Read how the text answer path validates offered actions
- read_file: src/forgel/agent.py — Read the prompt sent to the chat agent (system prompt and capabilities)
- search_files: SYSTEM_PROMPT =|AGENT_ACTIONS|CHAT_ACTIONS|RESEARCH_ACTIONS = @ src/forgel — Find the chat system prompt and action constants
- read_file: src/forgel/agent.py — Read agent constants and actions
- search_files: def runtime_capabilities @ src/forgel — Inspect capabilities text for offered actions
- read_file: src/forgel/agent.py — Read parse_answer validation of action names
- read_file: src/forgel/controller.py — Read controller decision operations and map
- read_file: src/forgel/controller.py — Read decision operations and declaration
- read_file: src/forgel/controller.py — Read decision execution from operation
- search_files: task_action\(|release_action\(|ControllerOperationRefused @ src/forgel — Trace controller operation conversion to runtime action
- read_file: src/forgel/controller.py — Read text-path decision and unknown operation refusal
- read_file: src/forgel/daemon.py — Read how a controller decision becomes an action in the daemon
- read_file: src/forgel/release_train.py — Read how a release controller decision becomes an action
- read_file: src/forgel/coding_agent.py — Read progress checkpoint decision handling and refusal
- search_files: ControllerOperationRefused|task_progress|task_failure|controlling agent|unknown operation|refused operation @ tests/e2e — See how e2e drives the controlling agent
- search_files: controller\.decide|ControllerOperationRefused|task_action|release_action @ tests — See unit tests for controller refusal
- read_file: src/forgel/agent.py — Read rest of chat system prompt
- read_file: tests/test_controller.py — Read controller refusal unit tests
- read_file: tests/test_agent_native.py — Read test of chat declaration excluding removed actions
- search_files: deploy @ tests/e2e *.py — Check whether existing declared scenarios mention deploy
- search_files: forgel chat|forgel", "chat|console|/help|Unknown command @ tests/e2e — Check existing e2e console surface expectations
- read_file: src/forgel/cli.py — Read doctor diagnostic output
- search_files: cli_doctor|doctor @ src/forgel/locales/en.json — Read doctor diagnostic strings
- read_file: tests/test_doctor.py — See what doctor tests assert
- search_files: CLIENT_COMMANDS|JSON_COMMANDS|CLIENT_OPERATIONS|COMMANDS = @ src/forgel/client.py — Inspect the client command sets included in the engine operation listing
- search_files: "version"|"cost"|add_parser @ src/forgel/cli.py — Check whether version/cost are parser subcommands
- read_file: src/forgel/entry.py — Read entry dispatch for version/cost and commands
- read_file: src/forgel/client.py — Read client command sets
- read_file: src/forgel/cli.py — Read chat parser options
- read_file: src/forgel/console.py — Read console route and final answer helpers
- run: ['python3', '-m', 'forgel', 'deploy'] — Observe the engine command line refusal for deploy
- read_file: src/forgel/agent.py — Read rest of SYSTEM_PROMPT actions block and research actions
- read_file: src/forgel/agent.py — Read research action specs and native prompt declaration
- read_file: src/forgel/model.py — Read build_model_client bridge mode configuration
- read_file: src/forgel/agent.py — Read _finish_answer to see action execution
- read_file: src/forgel/agent.py — Read runtime capabilities and explain failure
- read_file: src/forgel/daemon.py — Read daemon task failure controller decision handling
- search_files: def _controller|controller\.decide\(|ControllerOperationRefused|_apply_controller_decision @ src/forgel/daemon.py — Find where daemon calls the controlling agent on task failure
- search_files: handle_failure\( @ src/forgel — Find how the daemon reaches handle_failure
- search_files: def run_once|def _run_once|handle_failure @ src/forgel/daemon.py — Read daemon iteration around failure handling
- read_file: src/forgel/daemon.py — Read daemon iteration failure handling
- read_file: src/forgel/daemon.py — Read run_once loop
- read_file: src/forgel/daemon.py — Read rest of run_once for failed task controller handling
- read_file: src/forgel/daemon.py — Read _run_once_in_scope loop
- read_file: src/forgel/daemon.py — Read handle_failure site in daemon flow
- search_files: _project_releases\(|def _project_releases|task.get\("status"\) == "failed"|status.*failed @ src/forgel/daemon.py — Find where failed tasks are handed to the controller
- search_files: handle_failure|task_failure|failed_task|ControllerOperationRefused|controller\.decide @ src/forgel/release_train.py — Find controller decisions on failed tasks in release train
- read_file: src/forgel/daemon.py — Read rest of handle_failure after apply
- read_file: src/forgel/release_train.py — Read release failed-task controller decision path
- search_files: def _owner_release|def _owner_task\(|def _owner_product_state @ tests/e2e/run_release_session_e2e.py — Find fixture helpers for release/task setup
- read_file: tests/e2e/run_release_session_e2e.py — Read project/task/release fixture helpers
- search_files: class OwnerMessageRun|def start_daemon|def open_say|class .*Bridge|def close\( @ tests/e2e/run_release_session_e2e.py — Inspect reusable run classes for real engine scenarios
- read_file: tests/e2e/run_release_session_e2e.py — Read OwnerMessageRun implementation
- read_file: tests/e2e/run_release_session_e2e.py — Read Bridge responder for scenario model answers
- search_files:     def _(new|adopt|repo|control|github|release|plan|tasks|task|projects|use|status|run|sync|reconcile|proposals|approve|reject|config|e2e|peak|secret|pause|resume)\( @ src/forgel/chat.py — Inspect command handlers for no-argument behavior
- read_file: src/forgel/chat.py — Read run/sync/reconcile handlers
- read_file: src/forgel/chat.py — Read reconcile, approvals handlers
- read_file: src/forgel/chat.py — Read plan handler no-arg behavior
- read_file: src/forgel/chat.py — Read task and control handlers
- read_file: src/forgel/chat.py — Read github, release and projects handlers
- read_file: src/forgel/chat.py — Read e2e, peak, config handlers
- search_files: def _target\(|def _target_args\(|def _selected\(|def _error\( @ src/forgel/chat.py — Read target resolution and error reply helper
- read_file: src/forgel/chat.py — Read projects, use, status handlers
- read_file: src/forgel/chat.py — Read target resolution and error helper
- read_file: src/forgel/chat.py — Read _error helper for explain flag
- read_file: src/forgel/approvals.py — Read approval recording prerequisites
- read_file: src/forgel/chat.py — Read pause, resume, secret handlers
- read_file: src/forgel/chat.py — Read config and secret handlers
- read_file: src/forgel/chat.py — Read router.handle and free-text message handling
- read_file: src/forgel/chat.py — Read repo handler empty-rest branch
- read_file: src/forgel/chat.py — Read tasks handler
- run: ['python3', '-m', 'forgel'] — Observe the engine command listing without arguments
- search_files: def cost_command|def version_command @ src/forgel — Check help handling for cost and version commands
- read_file: src/forgel/client.py — Read maybe_dispatch and client parser handling
- read_file: src/forgel/costs.py — Read cost_command argv handling
- read_file: src/forgel/engine_version.py — Read version_command argv handling
- read_file: src/forgel/playbook — noop
- read_file: docs/engine-behaviour.md — Read console session documentation for command surface accuracy
- search_files: /accept|acceptance command|task accept|/deploy|deploy|capabilities|/reject @ docs — Check command documentation for removed commands
- search_files: forgel [a-z-]+|Commands|command line @ README.md — Check README command listing for removed commands
- search_files: forgel task reject|forgel task accept|forgel deploy|/deploy|forgel accept|/accept|task accept @ README.md — Find stale removed commands in README
- search_files: forgel task|forgel [a-z-]+ [a-z-]+|--accept|task accept|accept task @ docs — Find stale removed commands in docs
- read_file: README.md — Read README command documentation section
- search_files: prove-the-cleaned-engine-command-surface @ docs — Locate the task specification in the repository
- read_file: README.md — Read README command listing lines
- read_file: README.md — Read README console command documentation
- read_file: README.md — Read the rest of README console command documentation
- search_files: def _cmd_task|task_parser|"task"|forgel task @ src/forgel/cli.py — Check CLI task subcommand choices against README
- read_file: src/forgel/cli.py — Read CLI parser for documented commands
- read_file: src/forgel/cli.py — Read repo/doctor/secret/token parser
- read_file: src/forgel/client.py — Read client task/plan/status/daemon parsers
- search_files: task_action|choices=\[|def task @ src/forgel/client_cli.py — Check client task command actions
- read_file: src/forgel/client_cli.py — Read client task action handling
- search_files: chat_no_project_selected|chat_unknown_command|chat_empty|chat_no_project|console_no_project @ src/forgel/locales/en.json — Read reply strings for no-project and unknown-command
- search_files: chat_no_project_selected|chat_unknown_command @ src/forgel/locales/ru.json — Read Russian reply strings for comparison
- read_file: src/forgel/daemon.py — Read _project_releases entry
- read_file: src/forgel/release_train.py — Read how release train selects active release and failed tasks
- search_files: def decide\(|_native_supported|supports_tools @ src/forgel/controller.py — Check controller decide path selection
- read_file: src/forgel/controller.py — Read controller.decide entry
- search_files: def _fixture\(|def _selection_settings\(|def _spec\(|TASK_TEST_COMMAND =|OWNER_TASK_ID|OWNER_RELEASE_ID @ tests/e2e/run_release_session_e2e.py — Read fixture and settings helpers available for reuse
- read_file: tests/e2e/run_release_session_e2e.py — Read shared constants and helper definitions at top
- read_file: tests/e2e/run_release_session_e2e.py — Read fixture builder
- read_file: tests/e2e/run_release_session_e2e.py — Read selection settings helper
- read_file: tests/e2e/run_release_session_e2e.py — Read constants marker definitions used by bridge
- search_files: ^def _result\(|^def _fact\(|^def _check\( @ tests/e2e/run_release_session_e2e.py — Read scenario result and fact helper pattern
- read_file: tests/e2e/run_release_session_e2e.py — Read result helper
- read_file: tests/e2e/run_release_session_e2e.py — Read _result and _fact helpers
- search_files: def _owner_stage_check @ tests/e2e/run_release_session_e2e.py — See how a scenario reports multiple fact checks
- search_files: FORGEL_E2E_SCENARIOS @ src/forgel — Find how named scenario selection is passed to the driver
- search_files: ^def scenario_selection|::  @ tests/e2e/run_release_session_e2e.py — Check driver argv handling for named scenarios
- read_file: tests/e2e/scenario_progress.py — Read e2e scenario selection wrapper
- read_file: src/forgel/console.py — Read end of run_console
- read_file: src/forgel/__main__.py — Check the module entry point of the engine
- bash: which forgel; python3 -c "import shutil; print(shutil.which('forgel'))" — Check whether a forgel executable exists in the environment
- search_files:     def _message\( @ src/forgel/chat.py — Read free-text message routing from the console
- read_file: src/forgel/chat.py — Read _message handler
- read_file: tests/e2e/run_release_session_e2e.py — Read OwnerMessageBridge role dispatch markers
- search_files: CLASSIFY_MARKER|AGENT_MARKER|NARRATE_MARKER|OWNER_MESSAGE =|NEW_MESSAGE = @ tests/e2e/run_release_session_e2e.py — Read bridge prompt markers
- read_file: tests/e2e/run_release_session_e2e.py — Read OwnerMessageBridge answers per role
- read_file: src/forgel/chat.py — Read rest of _message reply handling
- read_file: tests/e2e/run_release_session_e2e.py — Recheck classification marker location in request
- search_files: def _classify\( @ src/forgel/agent.py — Read classification request composition
- read_file: src/forgel/agent.py — Read _classify implementation
- search_files: ^from .* import .*RESEARCH_ACTIONS|RESEARCH_ACTIONS =|def chat_declaration @ src/forgel/agent.py — Find research actions constant used by chat declaration
- read_file: tests/e2e/run_release_session_e2e.py — Check imports available at top of driver
- search_files: RESEARCH_ACTIONS @ src/forgel — Find the research action set definition
- read_file: src/forgel/repo_tools.py — Read research actions set and context page action
- search_files: def _select_next_release @ src/forgel/daemon.py — Check selection step with an active release
- search_files: def active_release|def current_release @ src/forgel/selection.py — Check active release semantics
- read_file: src/forgel/daemon.py — Read selection step in daemon
- read_file: src/forgel/selection.py — Read active_release and current_release
- search_files: def _finished\( @ src/forgel/release_train.py — Check finished task predicate
- read_file: src/forgel/release_train.py — Read release train status handling before failed-task branch
- read_file: src/forgel/forwarding.py — Read forwarding rules for daemon command
- search_files: def should_forward @ src/forgel/forwarding.py — Read should_forward decision for legacy commands
- read_file: src/forgel/forwarding.py — Read should_forward implementation
- search_files: def _parse_ok @ src/forgel/forwarding.py — Read _parse_ok to see which commands forward
- search_files: def forward\( @ src/forgel/forwarding.py — Read forward entry to see handling of direct legacy commands
- read_file: src/forgel/forwarding.py — Read _parse_ok
- read_file: src/forgel/forwarding.py — Read forward implementation
- search_files: doctor.*forward|should_forward.*doctor|DIRECT_COMMANDS|doctor @ tests/test_command_forwarding.py — Check forwarding tests for doctor and legacy commands
- search_files: "doctor"|doctor @ src/forgel/daemon_api.py — Check whether doctor is a daemon API operation
- read_file: tests/test_command_forwarding.py — Read forwarding probes for legacy commands like doctor
- search_files: _operation_names|legacy|cli\.build_parser|request_from_argv @ src/forgel/daemon_api.py — Check how legacy CLI operations are routed through daemon
- read_file: src/forgel/daemon_api.py — Read request_from_argv to understand forwarded legacy commands
- read_file: tests/test_command_forwarding.py — Read how forwarding probes are executed and judged
- read_file: src/forgel/agent.py — Read _plan_gaps behavior for empty actions
- run: ['python3', '-c', "import subprocess,sys,time\nstart=time.monotonic()\nfor name in ['init','status','say','cost']:\n    subprocess.run([sys.executable,'-m','forgel',name,'--help'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)\nprint(round(time.monotonic()-start,2))"] — Measure cost of probing engine operations with --help
- search_files: ^def create_project\( @ src/forgel/projects.py — Check create_project workspace setup for brownfield
- read_file: src/forgel/projects.py — Read create_project body
- read_file: src/forgel/controller.py — Read controller system prompt tail for bullet lines
- search_files:     def _write\(self, name: str, text: str @ tests/e2e/run_release_session_e2e.py — Check bridge response writing convention
- search_files: def _write\( @ tests/e2e/run_release_session_e2e.py — List all _write helpers
- search_files: ^def sync_release_tasks @ src/forgel/release_train.py — Check sync_release_tasks behavior
- read_file: src/forgel/release_train.py — Read sync_release_tasks
- search_files: deploy @ README.md — List all deploy mentions in README command documentation
- search_files: deploy|/accept|forgel accept|task accept|accept the task @ docs/engine-behaviour.md — List removed-command mentions in engine behaviour documentation
- search_files: deploy @ docs — List deploy mentions across docs
- search_files: ^def create_task\( @ src/forgel/tasks.py — Check create_task behavior for non-git container layout
- read_file: src/forgel/tasks.py — Read create_task
- search_files: ^def plan_release\( @ src/forgel/release_train.py — Check plan_release prerequisites
- read_file: src/forgel/release_train.py — Read plan_release body
- read_file: tests/e2e/README.md — Read release-session gate README section for placement
- read_file: tests/e2e/run_release_session_e2e.py — Read import block at top of driver
- search_files: ^def _json\(|^def _section\( @ tests/e2e/run_release_session_e2e.py — Check _json helper definition for reuse
- read_file: src/forgel/console.py — Check console loop indentation for final answer on free text
- edit_file: tests/e2e/run_release_session_e2e.py — Add hashlib and re imports needed by the new command-surface scenario
- edit_file: tests/e2e/run_release_session_e2e.py — Add the declared real-terminal cleaned command surface scenario
- search_files: def chat_responder|COMMAND_SURFACE_CHAT_REFUSED_REPLY|return None @ tests/e2e/run_release_session_e2e.py — Inspect inserted chat responder syntax
- read_file: tests/e2e/run_release_session_e2e.py — Read inserted chat responder to check syntax
- edit_file: tests/e2e/run_release_session_e2e.py — Register the new named scenario in the driver
- edit_file: environment.yaml — Declare the new scenario in the named-scenario selection
- read_file: environment.yaml — Read environment.yaml comment around daemon command surface scenario
- edit_file: environment.yaml — Document the new declared scenario in the environment contract comments
- edit_file: tests/e2e/README.md — Document the new named scenario in the e2e README
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_release_session_e2e.py'] — Syntax-check the edited e2e driver
- write_file: tests/test_command_surface_gate.py — Add unit tests for the new scenario declaration and property facts
- run: ['python3', '-m', 'unittest', 'tests.test_command_surface_gate', '-v'] — Run the new unit tests for the scenario declaration and facts
- run: ['env', 'FORGEL_E2E_SCENARIOS=command_surface', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Run the new declared real-terminal scenario on the real product
- run: ['python3', '-c', "import os,pty,subprocess,sys,tempfile,time,select\nhome=tempfile.mkdtemp()\nm,s=pty.openpty()\nenv=dict(os.environ);env['PYTHONPATH']='src';env['TERM']='xterm';env['COLUMNS']='120';env['FORGEL_MODEL_MODE']='bridge';env['FORGEL_MODEL_BRIDGE_DIR']=home+'/bridge';env['FORGEL_MODEL_API_KEY']=''\np=subprocess.Popen([sys.executable,'-m','forgel','chat','--home',home,'--no-daemon'],cwd='.',env=env,stdin=s,stdout=s,stderr=s,start_new_session=True)\nos.close(s)\ntime.sleep(1.0)\nos.write(m,b'/')\ntime.sleep(0.2)\nos.write(m,b'\\t')\ntime.sleep(0.3)\nos.write(m,b'\\t')\ntime.sleep(0.8)\nout=b''\nwhile select.select([m],[],[],0.1)[0]:\n    try: out+=os.read(m,4096)\n    except OSError: break\nprint(repr(out[-1200:]))\np.terminate(); p.wait(timeout=5)"] — Probe readline completion output in the real console pty
- write_file: tests/test_tmp_probe.py — Temporary probe of console readline completion output
- run: ['python3', '-m', 'unittest', 'tests.test_tmp_probe', '-v'] — Run the temporary console completion probe
- edit_file: tests/test_tmp_probe.py — Add window size setup imports to the probe
- edit_file: tests/test_tmp_probe.py — Give the probe terminal a real window size
- run: ['python3', '-m', 'unittest', 'tests.test_tmp_probe', '-v'] — Retest console completion with a terminal window size
- write_file: tests/test_tmp_probe.py — Probe whether readline completion works at all in the pty console
- run: ['python3', '-m', 'unittest', 'tests.test_tmp_probe', '-v'] — Run the readline completion probe
- write_file: tests/test_tmp_probe.py — Probe plain readline completion in a pty
- run: ['python3', '-m', 'unittest', 'tests.test_tmp_probe', '-v'] — Test plain readline completion behavior in a pty
- edit_file: tests/test_tmp_probe.py — Probe an explicit readline tab binding
- run: ['python3', '-m', 'unittest', 'tests.test_tmp_probe', '-v'] — Test explicit tab binding for readline completion
- write_file: tests/test_tmp_probe.py — Probe readline state inside the child process
- run: ['python3', '-m', 'unittest', 'tests.test_tmp_probe', '-v'] — Inspect readline state inside the pty child
- edit_file: tests/test_tmp_probe.py — Check readline backend and libedit binding syntax
- run: ['python3', '-m', 'unittest', 'tests.test_tmp_probe', '-v'] — Run the readline backend probe
- write_file: tests/test_tmp_probe.py — Probe libedit completion display with all console commands
- run: ['python3', '-m', 'unittest', 'tests.test_tmp_probe', '-v'] — Run the libedit completion display probe
- search_files: parse_and_bind|_setup_readline|_completion_options|completion @ tests — Check existing tests around console readline setup
- read_file: src/forgel/console.py — Read _setup_readline implementation before fixing the binding
- read_file: tests/test_command_surface.py — Read end of command surface unit test file
- edit_file: src/forgel/console.py — Bind console completion on the libedit backend used on macOS
- edit_file: tests/e2e/run_release_session_e2e.py — Allow digit command and action names and multi-action prompt lines in parsing
- delete_file: tests/test_tmp_probe.py — Remove the temporary probe file
- edit_file: tests/test_command_surface.py — Add a unit test for the console completion binding on both readline backends
- run: ['python3', '-m', 'unittest', 'tests.test_command_surface', 'tests.test_command_surface_gate', '-v'] — Run command surface unit tests and new gate tests
- run: ['env', 'FORGEL_E2E_SCENARIOS=command_surface', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Rerun the new declared scenario after the completion binding and parser fixes
- edit_file: tests/e2e/run_release_session_e2e.py — Dismiss the completion line with Enter so libedit returns to the prompt
- run: ['env', 'FORGEL_E2E_SCENARIOS=command_surface', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Rerun the scenario with the completion input dismissal fixed
- run: ['pgrep', '-fl', 'forgel'] — Check that the scenario left no engine daemon process running
- search_files: daemon_command_surface @ tests — Check other unit tests that reference the sibling scenario or its declaration
- search_files: SCENARIOS|SCENARIO_RUNNERS @ tests — Check tests asserting the scenario set
- run: ['python3', '-m', 'unittest', 'tests.test_command_surface', 'tests.test_command_surface_gate', 'tests.test_release_selection_gate', 'tests.test_confined_replan_gate', 'tests.test_daemon_command_surface_gate', 'tests.test_console', 'tests.test_e2e', '-v'] — Run unit tests related to the changed console, scenario declaration and e2e policy
- search_files: ::|FORGEL_E2E_SCENARIOS|scenarios @ src/forgel/test_wrapper.py — Confirm how named scenarios after :: are selected
- search_files: e2e_scenarios|FORGEL_E2E_SCENARIOS @ src/forgel/task_qa.py — Confirm QA sets FORGEL_E2E_SCENARIOS from declared scenario list
- read_file: src/forgel/task_qa.py — Read how task QA invokes declared e2e scenario selection
- search_files: def scenarios|e2e_scenarios @ src/forgel/environment.py — Check how environment scenarios parse ::
- search_files: daemon_command_surface|release_lifecycle|e2e @ docs/scenarios.md — Check whether scenarios documentation lists the declared e2e scenarios
- read_file: docs/scenarios.md — Read scenarios documentation
- search_files: forgel [a-z][a-z-]*|/[a-z][a-z-]* @ docs/engine-behaviour.md — Review engine behaviour documentation command mentions
- search_files: forgel [a-z][a-z-]* @ README.md — Review README command mentions against the cleaned command surface
- edit_file: tests/e2e/run_release_session_e2e.py — Require the diagnostic observation and its command names in the CLI properties
- edit_file: tests/e2e/run_release_session_e2e.py — Keep the removed-command detail to its own observation
- edit_file: tests/test_command_surface_gate.py — Test that a missing diagnostic observation fails the CLI properties
- run: ['python3', '-m', 'unittest', 'tests.test_command_surface_gate', 'tests.test_command_surface'] — Rerun the changed unit tests
- run: ['env', 'FORGEL_E2E_SCENARIOS=command_surface', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Re-verify the scenario after tightening the CLI properties
- search_files: def ensure_daemon @ src/forgel/daemon.py — Confirm the background daemon argv carries the home path for cleanup
- read_file: src/forgel/daemon.py — Read ensure_daemon background launch
- edit_file: tests/e2e/run_release_session_e2e.py — Match the resolved home path when cleaning up the diagnostic daemon
- run: ['env', 'FORGEL_E2E_SCENARIOS=command_surface,confined_replan', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Verify the new scenario alongside a sibling scenario in the same declared set
- edit_file: tests/e2e/run_release_session_e2e.py — Prepare a recorded task in the CLI home so the deploy refusal proves task state unchanged
- edit_file: tests/e2e/run_release_session_e2e.py — Include the unchanged release status in the controller property
- edit_file: tests/e2e/run_release_session_e2e.py — Report the release status observation in the controller detail
- edit_file: tests/test_command_surface_gate.py — Update the sample observations with the new controller status field
- run: ['python3', '-m', 'unittest', 'tests.test_command_surface_gate'] — Verify the updated gate unit tests
- run: ['env', 'FORGEL_E2E_SCENARIOS=command_surface', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Re-verify the scenario after the final property additions
- run: ['python3', '-m', 'unittest', 'tests.test_command_surface_gate', 'tests.test_command_surface'] — Run the exact changed unit tests before finishing
