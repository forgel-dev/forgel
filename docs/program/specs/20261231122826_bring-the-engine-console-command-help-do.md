# Task Spec: Bring the engine console, command help, doctor output and command documentation in line with the commands that exist

## Document Information

| Field | Value |
|-------|-------|
| Feature | Bring the engine console, command help, doctor output and command documentation in line with the commands that exist |
| Project | — |
| Task | `20261231122826_bring-the-engine-console-command-help-do` |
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

After the deployment capability was removed from the engine, what the engine says about its own commands stopped being true: the interactive console still offers a command it does not handle, the console's offered command list and its suggestions omit commands the engine does handle, the help it shows describes only a few of the commands the engine accepts, the installation diagnostic still presents itself as checking deployment prerequisites, and the project's command documentation lists only part of the real command surface. A user offered a command that does not exist is told the product has a capability it no longer has, and a user looking for a command that does work has no way to discover it.

**Outcome:** Everything the engine shows about its own commands matches reality. The commands the engine's interactive console offers, and the suggestions it shows while a command is being typed, name every command the engine handles in that console and nothing else: the leftover entry for a capability that no longer exists is gone and the handled commands missing from the list are offered. The help the console shows describes the handled commands with how each is written, what it takes and what it does, every command shown in it is accepted exactly as written, and nothing about task acceptance or deployment appears. An unknown command, and a handled command given missing or invalid arguments, is refused with a clear explanation instead of leaving the entry unanswered or passing the text on as an ordinary message; this clear refusal is the single intended change in what a handled command answers, while every handled command given the arguments it accepts replies exactly as before. The installation diagnostic describes and reports only the installation checks it really performs and no longer refers to a deployment. The project's command documentation matches the handled command set, judged by reading the text. The project's own checks pin the offered list, the suggestions, the help and the diagnostic so a drift fails. The behaviour of handled commands given the arguments they accept, release approval and rejection gates, reconciliation decisions, file-proposal decisions and the meaning of acceptance criteria are untouched.

## Product Intent

Forgel is being prepared for a public launch, and a newcomer must find a clean, truthful command surface: every command the product shows works, every working command can be discovered, and the product advertises nothing it does not have. Nothing may advertise or accept what does not exist.

## User Experience

A person working in the engine's own interactive console types a command and sees that the offered list and the suggestions contain only commands that work; opening the help shows each handled command with how it is written and what it does, so nothing has to be guessed; a mistyped command, or a command used without its argument, produces a clear statement of what is wrong and what to do next, and the text is never left unanswered or quietly passed to the model as a chat message, while a command used correctly answers exactly as it did before; running the installation diagnostic shows checks that really ran, described by something that promises only those checks and mentions no deployment; and a reader of the project's documentation finds the same commands the engine actually accepts.

## Roadmap

—

## Goals

- Offer only commands that work, both in the offered list and in the suggestions.
- Make the help complete and truthful so every handled command can be discovered with its syntax and purpose.
- Answer an unknown command, and a handled command given missing or invalid arguments, with a clear explanation instead of silence or a pass-through to the model, while every answer given to accepted arguments stays as it was.
- Make the installation diagnostic describe and report only the checks it really performs, with no deployment wording.
- Bring the documented command surface into line with the commands that exist, judged by reading the text.
- Pin the offered list, the suggestions, the help, the refusals and the diagnostic in the project's own checks so the surface cannot silently drift.

## Non-Goals

- Changing what any handled command accepts, replies or does when it is given the arguments it accepts; the clear refusal of missing or invalid arguments is the one intended change to a handled command's answer.
- Re-adding task acceptance in any command, prompt, help entry or documentation line.
- Re-introducing the deployment capability or any deployment documentation.
- Changing release approval and rejection gates, reconciliation decisions, file-proposal decisions or the meaning of acceptance criteria.
- Inventing new console commands or new console features.
- The command surface and the suggestions of the separate interactive terminal client, which are covered by other work.
- A full documentation rewrite; only the command documentation and the diagnostic description are brought into line.
- Any automated check that reads a documentation file.
- Adding, rewriting or extending a declared end-to-end scenario: the real-terminal proof of the console's own offered commands, its help and the diagnostic's wording is delivered by a separate later task.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Delete deploy everywhere: the client command, the engine command-line capability, handlers, documentation and tests. | D-169 (owner request, Decisions section and section 4.2) |
| — | Quick dead-command fixes are included in this request. | D-171 (owner request, Decisions section and section 4.3) |
| — | Task acceptance is removed everywhere and rework stays; the engine console, its help and its diagnostics must show no task-acceptance command or decision. | D-164 (owner request, Decisions section and section 4.1) |
| — | This is one request covering the engine repository and the client repository; this task is the engine's share of it. | D-174 (owner request, opening paragraph) |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 (earlier owner messages on the rule prohibiting documentation tests) |
| — | Every end-to-end scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups; this task declares none, because it changes no scenario's expectations. | D-122 (binding e2e rules delivered through the runtime process model) |

## Functional Requirements

- **FR-1**: The commands the engine's interactive console offers, and the commands it suggests while one is being typed, name every command the engine handles in that console and nothing else: a command the engine does not handle is never offered, and a command it handles is never missing.
- **FR-2**: The offered set contains the handled commands missing from it today — those for releasing, for controlling the running work, for running work, for synchronising external changes, for reconciling them, for listing proposals, for approving a human gate, for rejecting a human gate, for the real end-to-end verification, for listing projects and for the starting view — together with every command already offered that the engine still handles, and it no longer contains a command for deploying.
- **FR-3**: Every command the engine handles, when it is given the arguments it accepts, behaves exactly as it does today: the same arguments are accepted, the reply is the same and the effect is the same, and removing the entry that was not handled changes nothing for any of them. The only intended change in how a handled command answers is the clear refusal of missing or invalid arguments stated below; a command's own usage message is left as it is wherever it already explains the problem clearly.
- **FR-4**: The help the console shows lists every command the engine handles in that console with how it is written, what it takes and a short description of what it does, and lists no command the engine does not handle.
- **FR-5**: Every command shown in the help is accepted by the engine exactly as the help writes it and behaves as its description states; no command shown in the help is refused as unknown.
- **FR-6**: The help is produced in every language the console already supports, and every such language names the same set of handled commands with the same syntax.
- **FR-7**: Neither task acceptance nor deployment appears in the help as a command, an operation or an example.
- **FR-8**: A command the engine does not handle receives a clear refusal stating that the command is unknown and how to see the commands that exist; the console neither leaves that entry without an answer nor passes the text on to the model as an ordinary message.
- **FR-9**: A command the engine handles, given arguments that are missing or invalid, receives a clear explanation of what is wrong and how to use it; this refusal is the one intended change in what a handled command answers, and the entry is neither left without an answer, nor passed to the model, nor allowed to change any project state.
- **FR-10**: The description the engine gives of its installation diagnostic speaks about the local installation checks that diagnostic performs and makes no reference to a deployment.
- **FR-11**: The report the installation diagnostic produces names only the checks it actually performs, gives a value for each, and keeps no item belonging to a removed capability — a deployment, the removed built-in messaging channel, or task acceptance.
- **FR-12**: The project's documentation of the engine's commands names every command the engine handles in its console with how it is written and names no command the engine does not handle; deployment and task acceptance do not appear in it.
- **FR-13**: Where the documentation describes the installation diagnostic, its description matches the checks that diagnostic performs and does not describe a deployment.
- **FR-14**: The project's own checks pin the offered command set, the suggested set and the help against the set of commands the engine handles, so that a handled command missing from any of them, or an offered command the engine does not handle, makes them fail.
- **FR-15**: The project's own checks pin the installation diagnostic's description and report so that a reference to deployment, or an item the diagnostic does not perform, makes them fail.

## User Stories

- As a person using the engine's console, I want the offered commands and the suggestions to contain only commands that work, so that I never type a command the product cannot perform.
- As a newcomer, I want a help screen that shows every handled command with its syntax and a short description, so that I can discover the whole command surface without reading source.
- As a person who mistypes a command or forgets its argument, I want a clear statement of what is wrong and what to do next, so that my text is not left unanswered and not sent to the model as a chat message.
- As a person whose command was accepted, I want it to answer exactly as before, so that making the command surface truthful does not change work I already rely on.
- As a person running the installation diagnostic, I want it to describe and report the checks it really performs, so that I trust what it verified and see no reference to a capability that no longer exists.
- As a reader of the project's documentation, I want the documented commands to match the commands the engine accepts, so that the documentation does not send me to a command that fails.

## Acceptance Criteria

- **AC-1**: {'criterion': 'The commands the console offers, and the commands it suggests while one is typed, are exactly the commands the engine handles in that console: no leftover entry for a command that does not exist remains, and the handled commands missing today — releasing, controlling running work, running work, synchronising, reconciling, listing proposals, approving a gate, rejecting a gate, end-to-end verification, listing projects and the starting view — are offered.', 'check': 'command'}
- **AC-2**: {'criterion': "Every command the engine handles, given the arguments it accepts, still accepts the same arguments and gives the same reply and the same effect as before the change; removing the entry that was not handled altered none of them, and the only change in a handled command's answer is the clear refusal it gives when its arguments are missing or invalid.", 'check': 'command'}
- **AC-3**: {'criterion': 'The help names every handled command with its syntax and a short description, and any command typed exactly as the help writes it is accepted rather than refused as unknown.', 'check': 'command'}
- **AC-4**: {'criterion': 'The help names neither task acceptance nor deployment as a command, an operation or an example, and every supported console language names the same handled commands with the same syntax.', 'check': 'command'}
- **AC-5**: {'criterion': 'A command the engine does not handle, and a handled command given missing or invalid arguments, each produce a clear explanation of what is wrong and what to do next, with the entry never left unanswered, never passed to the model, and no project state changed; a handled command used with the arguments it accepts is answered as before.', 'check': 'command'}
- **AC-6**: {'criterion': "The installation diagnostic's description and its report contain no reference to a deployment and name only the checks it actually performs, each with a value.", 'check': 'command'}
- **AC-7**: {'criterion': 'Reading the command documentation shows the handled console command set with its syntax, no command that does not exist, and neither deployment nor task acceptance; the documented description of the installation diagnostic matches the checks it performs.', 'check': 'review'}
- **AC-8**: {'criterion': "The project's own checks are green and include checks on the offered command set, the suggested set, the help, the refusal of unknown and invalid commands, and the installation diagnostic's description and report, so that a handled command missing from any of them, an offered command the engine does not handle, or a deployment reference turns them red.", 'check': 'command'}

## Work Packages

### 1. Offered console commands and suggestions
- The commands the engine's interactive console offers, and the commands it suggests while one is being typed, name every command the engine handles in that console and nothing else: a command the engine does not handle is never offered, and a command it handles is never missing.
- The offered set contains the handled commands missing from it today — those for releasing, for controlling the running work, for running work, for synchronising external changes, for reconciling them, for listing proposals, for approving a human gate, for rejecting a human gate, for the real end-to-end verification, for listing projects and for the starting view — together with every command already offered that the engine still handles, and it no longer contains a command for deploying.
- Every command the engine handles, when it is given the arguments it accepts, behaves exactly as it does today: the same arguments are accepted, the reply is the same and the effect is the same, and removing the entry that was not handled changes nothing for any of them. The only intended change in how a handled command answers is the clear refusal of missing or invalid arguments stated below; a command's own usage message is left as it is wherever it already explains the problem clearly.
- {'criterion': 'The commands the console offers, and the commands it suggests while one is typed, are exactly the commands the engine handles in that console: no leftover entry for a command that does not exist remains, and the handled commands missing today — releasing, controlling running work, running work, synchronising, reconciling, listing proposals, approving a gate, rejecting a gate, end-to-end verification, listing projects and the starting view — are offered.', 'check': 'command'}
- {'criterion': "Every command the engine handles, given the arguments it accepts, still accepts the same arguments and gives the same reply and the same effect as before the change; removing the entry that was not handled altered none of them, and the only change in a handled command's answer is the clear refusal it gives when its arguments are missing or invalid.", 'check': 'command'}

### 2. Help output of the engine console
- The help the console shows lists every command the engine handles in that console with how it is written, what it takes and a short description of what it does, and lists no command the engine does not handle.
- Every command shown in the help is accepted by the engine exactly as the help writes it and behaves as its description states; no command shown in the help is refused as unknown.
- The help is produced in every language the console already supports, and every such language names the same set of handled commands with the same syntax.
- Neither task acceptance nor deployment appears in the help as a command, an operation or an example.
- {'criterion': 'The help names every handled command with its syntax and a short description, and any command typed exactly as the help writes it is accepted rather than refused as unknown.', 'check': 'command'}
- {'criterion': 'The help names neither task acceptance nor deployment as a command, an operation or an example, and every supported console language names the same handled commands with the same syntax.', 'check': 'command'}

### 3. Refusal of unknown and invalid commands
- A command the engine does not handle receives a clear refusal stating that the command is unknown and how to see the commands that exist; the console neither leaves that entry without an answer nor passes the text on to the model as an ordinary message.
- A command the engine handles, given arguments that are missing or invalid, receives a clear explanation of what is wrong and how to use it; this refusal is the one intended change in what a handled command answers, and the entry is neither left without an answer, nor passed to the model, nor allowed to change any project state.
- {'criterion': 'A command the engine does not handle, and a handled command given missing or invalid arguments, each produce a clear explanation of what is wrong and what to do next, with the entry never left unanswered, never passed to the model, and no project state changed; a handled command used with the arguments it accepts is answered as before.', 'check': 'command'}

### 4. Installation diagnostic description and report
- The description the engine gives of its installation diagnostic speaks about the local installation checks that diagnostic performs and makes no reference to a deployment.
- The report the installation diagnostic produces names only the checks it actually performs, gives a value for each, and keeps no item belonging to a removed capability — a deployment, the removed built-in messaging channel, or task acceptance.
- {'criterion': "The installation diagnostic's description and its report contain no reference to a deployment and name only the checks it actually performs, each with a value.", 'check': 'command'}

### 5. Command documentation
- The project's documentation of the engine's commands names every command the engine handles in its console with how it is written and names no command the engine does not handle; deployment and task acceptance do not appear in it.
- Where the documentation describes the installation diagnostic, its description matches the checks that diagnostic performs and does not describe a deployment.
- {'criterion': 'Reading the command documentation shows the handled console command set with its syntax, no command that does not exist, and neither deployment nor task acceptance; the documented description of the installation diagnostic matches the checks it performs.', 'check': 'review'}

### 6. Project checks over the command surface
- The project's own checks pin the offered command set, the suggested set and the help against the set of commands the engine handles, so that a handled command missing from any of them, or an offered command the engine does not handle, makes them fail.
- The project's own checks pin the installation diagnostic's description and report so that a reference to deployment, or an item the diagnostic does not perform, makes them fail.
- {'criterion': "The project's own checks are green and include checks on the offered command set, the suggested set, the help, the refusal of unknown and invalid commands, and the installation diagnostic's description and report, so that a handled command missing from any of them, an offered command the engine does not handle, or a deployment reference turns them red.", 'check': 'command'}

## End-to-end Scope

—

## Scope Boundaries

- The commands the engine's interactive console offers and the suggestions it shows while a command is being typed.
- The help the engine console shows, in every language the console supports.
- How the engine console answers a command it does not handle and a handled command given missing or invalid arguments.
- The engine's own description of its installation diagnostic and the items that diagnostic reports.
- The project's documentation of the engine's command surface.
- The project's own checks that pin the offered command set, the suggested set, the help, the refusals and the installation diagnostic.
- Removal of the leftover offered entry for the capability this release deleted, which this task owns.
- Changing what any handled command accepts, replies or does when it is given the arguments it accepts; the clear refusal of missing or invalid arguments is the one intended change to a handled command's answer.
- Re-adding task acceptance in any command, prompt, help entry or documentation line.
- Re-introducing the deployment capability or any deployment documentation.
- Changing release approval and rejection gates, reconciliation decisions, file-proposal decisions or the meaning of acceptance criteria.
- Inventing new console commands or new console features.
- The command surface and the suggestions of the separate interactive terminal client, which are covered by other work.
- A full documentation rewrite; only the command documentation and the diagnostic description are brought into line.
- Any automated check that reads a documentation file.
- Adding, rewriting or extending a declared end-to-end scenario: the real-terminal proof of the console's own offered commands, its help and the diagnostic's wording is delivered by a separate later task.

## Risks

- No declared end-to-end scenario observes the console's offered command list, its suggestions, its help or the installation diagnostic's wording, so today only the project's own checks and review of the text stand behind them; a real-terminal proof arrives with the separate later task that owns it.
- Removal of the deployment capability belongs to another task of this release; an incomplete removal elsewhere can leave a deployment reference that this task's checks do not see.
- An existing check forbids the word for task acceptance anywhere in the help, while reconciliation keeps its own legitimate decision word for accepting an outcome; deleting that check would silently remove the protection against task acceptance returning, so it must stay and be narrowed to task acceptance.
- Adding the clear refusal of missing or invalid arguments widens the surface of answers a handled command can give; the change must stay limited to inputs the command does not accept, so no answer given to accepted arguments is altered.
- The help and the diagnostic wording exist in several languages; updating one leaves another advertising a subset of commands or a removed capability.
- The help text is shared by other command surfaces of the engine, so an edit written for the console can make another surface's text wrong.
- Documentation is judged by reading only, so a stale documented command set can survive a fully green check run.
- A later task of this release extends the configuration capability, so help written now can drift again.
- Keeping the help short is tempting: leaving out rarely used handled commands would break the completeness requirement.

## Open Questions

- None.

## Assumptions

- The set of commands the engine handles in its console is what the engine's command handling accepts plus the console's own local commands (the spending report and leaving the session); the plain words that end a session are not commands and are not part of the offered set.
- The suggested set is the set of commands offered while a command is being typed; the choices offered once a command names a project stay as they are.
- The deployment capability was removed earlier in this release; this task removes the leftover offered entry and any listing text that still mentions it.
- The help keeps its plain-language preamble and examples; only its command section must become complete and accurate.
- The help text is shared with the engine's other command surfaces, so the same text must stay accurate wherever it is shown.
- The installation diagnostic's checks, labels and report lines stay as they are; only its description wording and any deployment reference change.
- No declared end-to-end scenario asserts the console's offered command list or its suggestions, the console's help text, or the installation diagnostic's wording: the declared scenario that drives the engine from a real terminal observes the engine's offered command set and recorded command outcomes, which is the removal of the deployment command and belongs to a separate task of this release, not to this one. This task therefore declares no end-to-end scenario and is proven by the project's own checks plus review of the text, while a real-terminal proof of the console's own offering, help and diagnostic wording is delivered by a separate later task.
- A handled command's own usage message stays as it is, except where a clear refusal of invalid arguments is missing altogether; supplying that missing refusal is the one intended change in a handled command's answer, and every answer a handled command gives to the arguments it accepts stays the same.
- Documentation edits stay limited to the command documentation and the diagnostic description; no full documentation rewrite is expected.
- Artifacts the project's own workflow keeps for its internal process are outside this task's documentation scope.

## Related Documents

- README.md
- docs/engine-behaviour.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification for aligning the engine console's offered commands, its help, its installation diagnostic description and the command documentation with the commands that actually exist.
- 1.1.0 — requirements and acceptance restated as observable behaviour only.
- 1.2.0 — removed the remaining repository references so the text states product behaviour only.
- 1.3.0 — the end-to-end scope was widened to two declared real-terminal commands and named scenarios, with a requirement, an acceptance criterion and a work package asking for their expectations to be aligned.
- 1.4.0 — work packages restated as objects carrying their title, requirement indices and acceptance indices.
- 1.5.0 — the contradiction about declared real-terminal scenarios is resolved: no existing declared scenario asserts the console's offered command list and suggestions, the console's help text or the installation diagnostic's wording, and the declared scenario that observes the engine's offered command set belongs to the task that removes the deployment command. The claim about aligning an existing scenario's expectations and everything that carried it are removed, the task declares no end-to-end scenario, and the assumptions and risks state that the task is proven by the project's own checks plus review of the text while the real-terminal proof comes from a separate later task.
- 1.6.0 — every requirement and acceptance criterion is grouped into cohesive work packages with integer indices, each package covering at most four acceptance criteria, and the remaining implementation wording was removed from constraints and assumptions.
- 1.7.0 — the contradiction about handled commands is resolved: the guarantee that a handled command's arguments, reply and effect stay unchanged is narrowed to a command given the arguments it accepts, and the clear refusal of missing or invalid arguments is stated in the outcome, the requirements, the acceptance criterion, the matching constraint, the non-goal and the assumptions as the single intended change in a handled command's answer.
- 1.8.0 — the work packages are carried explicitly as six cohesive packages with integer requirement and acceptance indices, covering every index exactly once and at most four acceptance criteria each; wording that described implementation detail was removed from the remaining fields.
