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
