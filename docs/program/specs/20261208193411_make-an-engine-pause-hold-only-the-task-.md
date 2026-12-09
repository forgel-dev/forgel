# Task Spec: Make an engine pause hold only the task it pauses

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make an engine pause hold only the task it pauses |
| Project | — |
| Task | `20261208193411_make-an-engine-pause-hold-only-the-task-` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-09T10:14:08+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A pause placed on one task is treated by the engine as if the whole project were on hold: the paused task holds the queue back, the project's other queued tasks stop being taken and reported, and the project's reported state describes the project as stopped or waiting for a decision instead of naming the one task that is paused. The engine's own behaviour description does not say plainly that a pause holds only its own task, so a reader of the engine's record cannot tell a paused task from a stopped project.

**Outcome:** A pause is a hold on exactly the task that was paused: the engine never starts that task while the pause stands, the project's other queued tasks keep being taken, worked on and reported exactly as they are when no pause exists, and the project's reported state names the paused task as paused instead of describing the project as blocked, idle, waiting its turn or waiting for a decision. Only an explicit retry, rework or restart lifts the pause, plus the acceptance of the task a handover produced, and a resumed task continues from the stage the pause recorded. The engine's own behaviour description states this same pause semantics — a non-final hold on one task, the project's other tasks running, the project naming the paused task, the named operations lifting it, a resumed task continuing from the recorded stage — and every pause-related check of the project's verification passes, with nothing removed, skipped or weakened and no new failure introduced.

## Product Intent

A hold placed on one task must not be paid for by everything else in the same project, and the engine's own behaviour description must say plainly that a pause holds one named task, so that a paused task reads as a paused task rather than as a stopped project.

## User Experience

The owner pauses one task, and the rest of that project's queue keeps moving: other tasks are still taken, worked on and reported as they were before. The project's state says plainly that one named task is paused instead of saying the project is blocked, idle or waiting for a decision. When the owner retries, reworks or restarts that task, or accepts the task it was handed over to, it carries on from the stage where the pause stopped it, and nothing else in the project was ever held back.

## Roadmap

—

## Goals

- Make a pause hold the one task it was placed on, so the rest of the project's queue keeps moving and keeps being reported as before.
- Make the project's reported state name the paused task instead of describing the project as stopped, idle or waiting for a decision.
- Keep the ways a pause is lifted explicit, and make a resumed task continue from the stage the pause recorded, including the automatic resume through an accepted handover.
- Make the engine's own behaviour description state the delivered pause semantics plainly, without removing, skipping or weakening anything else.
- Leave the failures already recorded exactly as they are, note them with the change and hand them to the work that owns them, and introduce no new failure.

## Non-Goals

- Changing the rules by which the engine selects the project it works on.
- Changing the pause and resume of the engine as a whole, which stops new work starting anywhere.
- Changing the peak-hour policy that holds paid model work, or the reason it states for holding it.
- Changing the retry schedule of failed tasks or the growing wait between attempts.
- Changing the interruption path that stops a task, retires it permanently and keeps its produced work.
- Changing the behaviour that ends a decision when no readable answer can be obtained from the model service, or the coverage that guards it.
- Changing the interactive client, its screen, its keyboard handling or its release.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Checks that read documentation text are forbidden by the process rules; correctness of documentation is judged by reading it, because such checks were written before those rules and made the process loop. | User decision log D-023 |
| — | A respec issue is binding: the rewritten requirements and acceptance remove the option the issue rejected, stay consistent with each other, and the writer decides the remaining details instead of leaving an open alternative. | Project instructions, AGENTS.md and FORGEL.md (D-107) |

## Functional Requirements

- **FR-1**: The engine never starts a task that is on an explicit pause while that pause stands, whichever position the task holds in its project's queue.
- **FR-2**: While one task of a project is paused, that project's other queued tasks are still taken in their order and worked on, and are reported exactly as they are reported when no task of the project is paused.
- **FR-3**: While a task is paused, the project's reported state names that task as paused and does not describe the project as blocked, as idle, as waiting its turn or as waiting for a decision.
- **FR-4**: A pause is lifted only by an explicit retry, a rework or a restart of that task, or by the acceptance of the task a handover produced from it; nothing else causes a paused task to be started.
- **FR-5**: A task resumed from a pause continues from the stage the pause recorded and keeps the work it produced before the pause.
- **FR-6**: When the task produced by a handover is accepted, the source task paused pending that handover leaves the pause and continues from the stage the pause recorded; while the handed-over task is not accepted, its source stays paused.
- **FR-7**: The engine's own behaviour description states the delivered pause semantics plainly and consistently: a pause is a non-final hold on its own task, the project's other tasks keep running, the project state names the paused task, only an explicit retry, rework, restart or the acceptance of a handed-over task lifts it, and a resumed task continues from the recorded stage.

## User Stories

- As the owner, I want a pause on one task to hold only that task so that the rest of the project keeps moving.
- As the owner, I want the project's state to name the paused task so that I can tell a paused task from a stopped project.
- As the owner, I want a resumed task to carry on from where it was paused so that it does not redo work it already produced.
- As the owner, I want the engine's behaviour description to say plainly that a pause holds one task so that I can trust what the engine's record reports.

## Acceptance Criteria

- **AC-1**: A paused task is left unstarted while its pause stands, judged by the project's own verification.
- **AC-2**: A project's other queued tasks are still taken and reported while one of its tasks is paused, judged by the project's own verification.
- **AC-3**: A project's reported state names the paused task as paused and does not describe the project as blocked, idle or waiting for a decision, judged by the project's own verification.
- **AC-4**: Only an explicit retry, rework, restart or the acceptance of a handed-over task starts a paused task again, judged by the project's own verification.
- **AC-5**: A task resumed from a pause continues from the stage the pause recorded and keeps the work it produced before the pause, judged by the project's own verification.
- **AC-6**: An accepted handover resumes its paused source, and a handover not yet accepted leaves that source paused, judged by the project's own verification.
- **AC-7**: The engine's own behaviour description states the pause semantics plainly and consistently with the delivered behaviour, judged by review of the text.
- **AC-8**: The change introduces no new failure in the project's own verification: every pause-related check passes, the four failures already recorded before the change stay exactly as found — an agent's checkpoint reported without an answer, a run that cannot obtain an answer, a free-text request whose declared dependency is unavailable, and a stopped plan that blocks its remaining tasks — and those four are noted with the change and handed to the work that owns that part, judged by comparing the verification result before and after the change together with that note.

## Work Packages

### 1. A pause holds its own task
- The engine never starts a task that is on an explicit pause while that pause stands, whichever position the task holds in its project's queue.
- While one task of a project is paused, that project's other queued tasks are still taken in their order and worked on, and are reported exactly as they are reported when no task of the project is paused.
- While a task is paused, the project's reported state names that task as paused and does not describe the project as blocked, as idle, as waiting its turn or as waiting for a decision.
- A paused task is left unstarted while its pause stands, judged by the project's own verification.
- A project's other queued tasks are still taken and reported while one of its tasks is paused, judged by the project's own verification.
- A project's reported state names the paused task as paused and does not describe the project as blocked, idle or waiting for a decision, judged by the project's own verification.

### 2. Lifting a pause, resuming from the recorded stage and the accepted handover
- A pause is lifted only by an explicit retry, a rework or a restart of that task, or by the acceptance of the task a handover produced from it; nothing else causes a paused task to be started.
- A task resumed from a pause continues from the stage the pause recorded and keeps the work it produced before the pause.
- When the task produced by a handover is accepted, the source task paused pending that handover leaves the pause and continues from the stage the pause recorded; while the handed-over task is not accepted, its source stays paused.
- Only an explicit retry, rework, restart or the acceptance of a handed-over task starts a paused task again, judged by the project's own verification.
- A task resumed from a pause continues from the stage the pause recorded and keeps the work it produced before the pause, judged by the project's own verification.
- An accepted handover resumes its paused source, and a handover not yet accepted leaves that source paused, judged by the project's own verification.

### 3. The behaviour description states the same pause semantics, and the change leaves verification no worse
- The engine's own behaviour description states the delivered pause semantics plainly and consistently: a pause is a non-final hold on its own task, the project's other tasks keep running, the project state names the paused task, only an explicit retry, rework, restart or the acceptance of a handed-over task lifts it, and a resumed task continues from the recorded stage.
- The engine's own behaviour description states the pause semantics plainly and consistently with the delivered behaviour, judged by review of the text.
- The change introduces no new failure in the project's own verification: every pause-related check passes, the four failures already recorded before the change stay exactly as found — an agent's checkpoint reported without an answer, a run that cannot obtain an answer, a free-text request whose declared dependency is unavailable, and a stopped plan that blocks its remaining tasks — and those four are noted with the change and handed to the work that owns that part, judged by comparing the verification result before and after the change together with that note.

## End-to-end Scope

—

## Scope Boundaries

- A paused task is never started while the pause stands.
- The project's other queued tasks keep being taken, worked on and reported as they are when no task is paused.
- The project's reported state names the paused task instead of describing the project as blocked, idle, waiting its turn or waiting for a decision.
- A pause is lifted only by an explicit retry, rework or restart of that task, or by the acceptance of the task a handover produced.
- A task resumed from a pause continues from the stage the pause recorded, and the work it produced before the pause is kept.
- The acceptance of a handed-over task resumes its paused source; a source whose handed-over task is not yet accepted stays paused.
- The engine's own behaviour description states this pause semantics plainly and consistently with the delivered behaviour.
- Changing the rules by which the engine selects the project it works on.
- Changing the pause and resume of the engine as a whole, which stops new work starting anywhere.
- Changing the peak-hour policy that holds paid model work, or the reason it states for holding it.
- Changing the retry schedule of failed tasks or the growing wait between attempts.
- Changing the interruption path that stops a task, retires it permanently and keeps its produced work.
- Changing the behaviour that ends a decision when no readable answer can be obtained from the model service, or the coverage that guards it.
- Changing the interactive client, its screen, its keyboard handling or its release.

## Risks

- The behaviour description and the delivered behaviour can drift again if only one of them is changed, leaving the same inconsistency somewhere else.
- Reporting a paused task could be read as a hold on the project and bring back the very behaviour this change removes, especially if the project's state mentions a pause without naming its task.
- Resuming from the recorded stage could redo work the task already produced, which would waste effort and contradict the requirement that produced work is kept.
- Repairing the failures already recorded would mean changing the part that owns them or weakening its coverage; that is outside this change and would collide with in-flight work there.
- A paused task inside a running release could leave that release waiting without a visible reason if the release's own handling of a paused task is not stated beside the task-level rule.
- The change is proven by the project's own verification, so a defect that appears only while the engine runs unattended would surface later rather than here.

## Open Questions

- None.

## Assumptions

- A pause is set on a single task, so the hold is scoped to that task and never to its project or to the engine as a whole.
- The project's reported state already tells blocked, idle and waiting-for-a-decision apart, so naming the paused task is a matter of reporting the pause rather than introducing a new project state.
- The stage a pause recorded is already kept with the task, so resuming means continuing from that stage rather than starting the task over.
- The behaviour description already covers the pause area, so this change makes the description and the delivered behaviour agree rather than adding a new area to it.
- The project's own verification is the proof of the scheduling and reporting behaviour; the whole-product verification scenarios do not exercise a pause, so that surface stays untouched.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification of the pause semantics for one task.
- 1.1.0 — rewritten after the respec issue: the demand that the whole of the project's verification pass is removed, because failures already recorded in a part this change does not own cannot be repaired here without changing it or weakening its coverage. Requirements and acceptance now demand that no new failure is introduced, that every pause-related check is green, that nothing is removed, skipped or weakened, and that the existing failures are noted with the change and handed to the work that owns that part.
- 1.2.0 — the requirements and acceptance are grouped into three cohesive work packages, and implementation detail is removed from every field: the pre-existing failures are described by their observed behaviour instead of by the parts of the system that report them.
- 1.3.0 — every work package now carries an explicit title, so each package is named as well as indexed.
- 1.4.0 — the constraint that mentioned other repositories, releases, packages and images is rewritten as a plain statement that the described behaviour is delivered by this change alone and depends on nothing undelivered.
- 1.5.0 — the requirement and the acceptance that asked the project's checks to describe the pause semantics are removed, because documentation is judged by reading and never by a check; the behaviour description is now covered by one requirement verified by review, the demand that no existing check is removed, skipped or weakened moved to the constraints, and the work packages are regrouped accordingly.
