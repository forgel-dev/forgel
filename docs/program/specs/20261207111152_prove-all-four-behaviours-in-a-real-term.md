# Task Spec: Prove all four behaviours in a real terminal session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove all four behaviours in a real terminal session |
| Project | — |
| Task | `20261207111152_prove-all-four-behaviours-in-a-real-term` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-07T11:11:52+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Forgel Code client's real-terminal verification does not yet exercise the four behaviours the owner has just required: an active project chosen automatically from the startup folder, an inherited engine project when the folder decides nothing, visible progress of the running task or release, and keyboard navigation that reaches the ends of long wrapped input lines. Without that coverage, a client that picks the wrong project, silently loses live progress or traps the caret inside a wrapped line can still be released, because nothing in the product's own verification fails on it.

**Outcome:** The client's real-terminal verification, driving a freshly started real client in a real interactive terminal against the real engine, covers and enforces all four behaviours together: starting inside a repository attached to a project shows that project as active, starting elsewhere shows the engine's current project, a sent task shows its progress appearing and updating while the engine works, and a long wrapped message is navigated to its end with Down and back to its beginning with Up. The run fails when any of the four regresses, and it still fails on the previously fixed defects: repeated status output, a vanishing selection and a delayed keystroke.

## Product Intent

Forgel Code should feel like a normal session in the right project without any manual selection: the folder decides, and when the folder decides nothing the engine's own current project is used. While work runs, the owner must see it progressing rather than a silent wait. Navigating input with the keyboard must behave like a normal text editor, including on long, wrapped lines.

## User Experience

The owner opens the client in a folder inside a repository that belongs to a project and the header already shows that project as active, with its task list and work state. The owner opens the client elsewhere and the client shows the project the engine is working on. The owner sends a task and watches its progress appear and update while the engine works, instead of an empty screen. The owner types a long message that wraps over several rows and moves with Up and Down through the whole text — reaching the end of the last, wrapped row with Down and the beginning of the first with Up — instead of being stuck on the visible fragment. All of it is guarded for the owner by the client's own real-terminal run, which fails instead of releasing a client that loses any of it.

## Roadmap

—

## Goals

- Prove automatically that the active project is chosen from the startup folder when that folder belongs to an attached project, and otherwise inherited from the engine's current project.
- Prove automatically that a sent task shows its progress appearing and updating in the real client while the engine works.
- Prove automatically that Up and Down reach every part of a long wrapped input line, including its end and its beginning.
- Keep the real-terminal run able to fail on the previously fixed defects so the four behaviours cannot silently regress into another release.

## Non-Goals

- Changing the engine's own project selection rules
- Introducing mouse-driven editing beyond what already works
- Adding a second client or a web interface
- Redesigning the compact work-state section or the screen colours and borders already delivered
- Accepting a stand-in screen, a recorded transcript or simulated input as evidence in place of the real terminal

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The active project is determined automatically from the current folder: when the folder lies inside a repository attached to a project, that project is set active at start. | User decision log D-037, owner's remark 1 of the latest remarks |
| — | When the client runs outside a repository attached to a project, the project is inherited from the engine's current project and shown as active in the client as well. | User decision log D-038, owner's remark 2 of the latest remarks |
| — | The client must show current progress on the task or release in real time; the task must not simply go to the engine with nothing printed afterwards. | User decision log D-039, owner's remark 3 of the latest remarks |
| — | Up and Down must reach the start and the end on long lines; Down on a long last line moves the caret to the end of the line instead of doing nothing. | User decision log D-040, owner's remark 4 of the latest remarks |
| — | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | User decision log D-041 |
| — | The client is unusable in a real terminal until repeated status output on scrolling and selection, a vanishing selection and perceived input lag are fixed; these defects must fail the product's verification. | User decision log D-018 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, including typing text, entering commands, scrolling, selection and copying, and the different answer formats such as diffs and markdown. | User decision log D-019 |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | User decision log D-020 |
| — | The task section stays project-scoped and compact: the current task, the last completed task with a completed count, and the next queued task with a remaining count, or a plain statement that no project is selected. | User decision log D-028, D-029, D-032, D-033 |
| — | The startup identity with both versions and the visually distinct screen regions with a bordered input window remain in force. | User decision log D-030, D-031, D-034, D-035 |
| — | Changing the engine itself is permitted in this line of work when it is required to reach the agreed experience. | User decision log D-017, D-022, D-026 |

## Functional Requirements

- **FR-1**: Automatic active project: when the client is started in a folder that lies inside a repository attached to a project, that project is shown as the active project with no manual selection step.
- **FR-2**: Automatic active project: when the client is started in a folder that lies in no repository attached to a project, the project the engine is currently working on is shown as the active project.
- **FR-3**: Automatic active project: when neither rule yields a project, the client states plainly that no project is active, and the task list and work-state area never mix in tasks of other projects.
- **FR-4**: Automatic active project: the screen makes it understandable whether the active project came from the startup folder or was inherited from the engine, and a project explicitly chosen during the session overrides the automatic choice for the rest of that session.
- **FR-5**: Live work progress: after the owner sends a task, the client shows the progress of that work and keeps it updating while the engine works, instead of showing nothing until the answer arrives.
- **FR-6**: Live work progress: the progress covers the current task and, while a release is running, the current release stage, so the owner can tell what is happening and that work is moving; the display stays compact as already established rather than turning into a scrolling log.
- **FR-7**: Live work progress: when the work finishes the client settles into its normal state and the completed result is shown as before, without reprinting the status on scrolling, selection or idle time.
- **FR-8**: Long-line navigation: Up and Down move the caret between the visual rows of a wrapped input line, not only between short lines.
- **FR-9**: Long-line navigation: pressing Down on the last visual row of the input moves the caret to the end of the text, and pressing Up on the first visual row moves it to the beginning.
- **FR-10**: Long-line navigation: every row of a long wrapped line can be reached and edited, including the part after the wrap, while existing multiline editing and input history keep working.
- **FR-11**: Real-terminal proof: the client's own real-terminal run drives a freshly started real client in a real interactive terminal against the real engine and reports a separate, named outcome for each of the four behaviours above, failing when any one of them regresses.
- **FR-12**: Real-terminal proof: the same run still fails on repeated status output, a vanishing selection and a delayed keystroke, and none of its evidence comes from a stand-in screen, a recorded transcript or simulated input.

## User Stories

- As the owner, I want the client to open already in the right project so that I never have to select it by hand in the ordinary cases.
- As the owner, I want to watch a task's progress while the engine works so that I know it is working and what it is doing instead of staring at an empty screen.
- As the owner, I want Up and Down to reach every part of a long wrapped message so that I can correct text wherever it sits.
- As the owner, I want the product's own real-terminal run to fail when any of these breaks so that an unusable client is never released again.

## Acceptance Criteria

- **AC-1**: Starting the real client inside a repository attached to a project shows that project as the active project with no manual action; judged through the real-terminal run by the repository test gate.
- **AC-2**: Starting the real client where no attached repository exists shows the engine's current project as the active project; judged through the real-terminal run by the repository test gate.
- **AC-3**: Where neither rule yields a project, the screen plainly states that no project is active and shows no task of another project; judged through the real-terminal run together with review of the rendered screen.
- **AC-4**: Sending a task through the real client makes progress of that work visible and keeps it updating until the work ends, and the client then settles into its normal state; judged through the real-terminal run by the repository test gate.
- **AC-5**: The visible progress names the current task and, during a release, the current release stage, and the screen does not reprint itself on scroll, selection or idle while progress updates; judged through the real-terminal run by the repository test gate, whose existing outcome on repeated status output remains in force.
- **AC-6**: In a long message that wraps over several rows, Down reaches the end of the text and Up reaches the beginning, and every row of the message can be reached and edited; judged through the real-terminal run by the repository test gate.
- **AC-7**: Multiline editing and input history still behave as before in the same real-terminal run, and no previously passing behaviour is dropped or weakened; judged through the real-terminal run together with review of the outcomes it reports.
- **AC-8**: The real-terminal run names which of the four behaviours regressed instead of failing anonymously, and it still fails on repeated status output, a vanishing selection and a delayed keystroke using the real client's own terminal handling; judged by review of the outcomes it reports and of a deliberate regression exercised while reviewing it.

## Work Packages

### 1. Active project resolved automatically
- Automatic active project: when the client is started in a folder that lies inside a repository attached to a project, that project is shown as the active project with no manual selection step.
- Automatic active project: when the client is started in a folder that lies in no repository attached to a project, the project the engine is currently working on is shown as the active project.
- Automatic active project: when neither rule yields a project, the client states plainly that no project is active, and the task list and work-state area never mix in tasks of other projects.
- Automatic active project: the screen makes it understandable whether the active project came from the startup folder or was inherited from the engine, and a project explicitly chosen during the session overrides the automatic choice for the rest of that session.
- Starting the real client inside a repository attached to a project shows that project as the active project with no manual action; judged through the real-terminal run by the repository test gate.
- Starting the real client where no attached repository exists shows the engine's current project as the active project; judged through the real-terminal run by the repository test gate.
- Where neither rule yields a project, the screen plainly states that no project is active and shows no task of another project; judged through the real-terminal run together with review of the rendered screen.

### 2. Live progress of running work
- Live work progress: after the owner sends a task, the client shows the progress of that work and keeps it updating while the engine works, instead of showing nothing until the answer arrives.
- Live work progress: the progress covers the current task and, while a release is running, the current release stage, so the owner can tell what is happening and that work is moving; the display stays compact as already established rather than turning into a scrolling log.
- Live work progress: when the work finishes the client settles into its normal state and the completed result is shown as before, without reprinting the status on scrolling, selection or idle time.
- Sending a task through the real client makes progress of that work visible and keeps it updating until the work ends, and the client then settles into its normal state; judged through the real-terminal run by the repository test gate.
- The visible progress names the current task and, during a release, the current release stage, and the screen does not reprint itself on scroll, selection or idle while progress updates; judged through the real-terminal run by the repository test gate, whose existing outcome on repeated status output remains in force.

### 3. Keyboard navigation over long wrapped lines
- Long-line navigation: Up and Down move the caret between the visual rows of a wrapped input line, not only between short lines.
- Long-line navigation: pressing Down on the last visual row of the input moves the caret to the end of the text, and pressing Up on the first visual row moves it to the beginning.
- Long-line navigation: every row of a long wrapped line can be reached and edited, including the part after the wrap, while existing multiline editing and input history keep working.
- In a long message that wraps over several rows, Down reaches the end of the text and Up reaches the beginning, and every row of the message can be reached and edited; judged through the real-terminal run by the repository test gate.
- Multiline editing and input history still behave as before in the same real-terminal run, and no previously passing behaviour is dropped or weakened; judged through the real-terminal run together with review of the outcomes it reports.

### 4. Real-terminal proof of all four behaviours
- Real-terminal proof: the client's own real-terminal run drives a freshly started real client in a real interactive terminal against the real engine and reports a separate, named outcome for each of the four behaviours above, failing when any one of them regresses.
- Real-terminal proof: the same run still fails on repeated status output, a vanishing selection and a delayed keystroke, and none of its evidence comes from a stand-in screen, a recorded transcript or simulated input.
- The real-terminal run names which of the four behaviours regressed instead of failing anonymously, and it still fails on repeated status output, a vanishing selection and a delayed keystroke using the real client's own terminal handling; judged by review of the outcomes it reports and of a deliberate regression exercised while reviewing it.

## End-to-end Scope

—

## Scope Boundaries

- The real-terminal run starts the real client in a real interactive terminal in a folder inside a repository attached to a project and proves that project is shown as active with no manual selection
- The same run starts the real client where no attached repository exists and proves the engine's current project is shown as active, and that the absence of any project is stated plainly
- The same run sends a task through the real client and proves that progress of that work appears and keeps updating while the engine works, and that the client settles when the work ends
- The same run types a long message that wraps over several rows and proves that Down reaches the end of the text and Up reaches the beginning, with every row reachable
- The run keeps its existing properties that it fails on repeated status output, a vanishing selection and a delayed keystroke
- Changing the engine's own project selection rules
- Introducing mouse-driven editing beyond what already works
- Adding a second client or a web interface
- Redesigning the compact work-state section or the screen colours and borders already delivered
- Accepting a stand-in screen, a recorded transcript or simulated input as evidence in place of the real terminal

## Risks

- Live progress that redraws by reprinting would bring back the repeated-output and lost-selection defects and would contradict the assertions the same run must keep.
- Inheriting the engine's project can conflict with a folder-derived project; unclear precedence would make the same run intermittently pass and fail.
- Very long or streaming progress could break the compact work-state design and turn the screen into a scrolling log that loses the terminal's selection.
- The keyboard navigation change could regress the multiline editing and input history that the same run already covers.
- The proof depends on the client's behaviour: if that behaviour is not present when the run executes, the real-terminal check fails and this change cannot pass, which is intended rather than a reason to weaken it.
- If the execution host cannot provide a real interactive terminal, the run is blocked rather than skipped; substituting a stand-in would violate a recorded decision and is never acceptable.
- A verification that asserts too loosely could pass while the owner still cannot use the client, so each of the four behaviours must be observed from the real client's own screen rather than inferred from surrounding output.

## Open Questions

- None.

## Assumptions

- The four behaviours are delivered by the Forgel Code client itself and this task's change proves them and fails when any regresses.
- The behaviours this change touches are the ones that display and scope the active project, move the work state while work runs, and exercise line and multiline editing; the extended coverage lives inside those behaviours rather than as a separate run.
- A project derived from the startup folder takes precedence over the inherited engine project, and an explicit selection during the session overrides both for the rest of that session.
- 'Progress in real time' means the current task and the current release stage are shown and updated while work runs, not a full streaming transcript.
- Up and Down navigate by visual rows of the wrapped input line, so Down on the last visual row goes to the end of the text and Up on the first goes to the beginning.
- A run that cannot obtain a real interactive terminal is blocked rather than skipped and never counted as a pass.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/scenarios.md

## Revision History

- 1.0.0 — initial specification: real-terminal proof of automatic active project (folder-derived and engine-inherited), live task and release progress, and long-line Up/Down navigation, with the previously fixed terminal defects kept as failing conditions.
- 1.1.0 — grouped requirements and acceptance into four cohesive work packages, removed implementation detail from prose fields, and kept every index in exactly one package.
- 1.2.0 — every work package carries its own title; requirements, acceptance and prose fields carry behaviour only.
- 1.3.0 — reworded the risk about long or streaming progress so that no prose field carries a runtime or delivery action.
