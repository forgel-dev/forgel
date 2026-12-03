# Task Spec: Leave already written output untouched so selection and copy work

## Document Information

| Field | Value |
|-------|-------|
| Feature | Leave already written output untouched so selection and copy work |
| Project | — |
| Task | `20261203111750_leave-already-written-output-untouched-s` |
| Plan | `20261203105546_the-owner-reports-that-the-released-forg` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-03T11:17:50+00:00 |
| Source | Plan `20261203105546_the-owner-reports-that-the-released-forg` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The released terminal client cannot be read from or copied out of. A mouse selection disappears almost immediately, so no text can be taken out of a session. The cause is the way the screen is kept current: while the session refreshes what it is showing, it reaches back over what it has already written and writes it again. Anything above the message being composed is therefore unstable — the text under the pointer changes and the terminal drops the selection — and the session can never keep a faithful conversation to scroll through. This task makes the displayed conversation append-only: anything that has been shown is never removed, replaced, moved or written over again, so the terminal's own scrolling, selection and copying behave as they do for any other program.

**Outcome:** Once a line of the conversation has appeared, it stays exactly as it appeared for the rest of the session and remains on the screen after the session ends. The owner can drag over earlier output, keep the selection after releasing the button, copy exactly that text, and scroll back through the whole session finding every line once and in the order it was produced. Nothing the owner does — waiting, receiving more output, interrupting an answer or leaving — removes, replaces or moves anything already displayed.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client, aiming at the experience of Claude Code. The owner wants to work in it like in any well-behaved terminal application: the screen is stable, the terminal's own scrolling and text selection work, and text can be copied. The current client does none of that, and the owner treats this as proof that the interactive behaviour was never exercised for real. This task is the step of the replanned 0.5.0 release that restores a normal reading, scrolling, selection and copy experience.

## User Experience

The owner opens the installed client in a working place and talks to the agent. Afterwards the owner drags the pointer across an earlier answer, releases the button and the text is still highlighted; the terminal's copy action puts exactly that text where the owner wants it. The wheel or the usual scrollback keys walk back through the whole session, every line exactly where and how it first appeared. Interrupting an answer and then leaving the client leaves the whole conversation on screen, ready to be read or copied.

## Roadmap

—

## Goals

- A displayed line of the conversation is never removed, replaced or moved during the session or after it ends.
- Only a transient area at the very end of the output may still change after it has been shown, and its content becomes part of the conversation once.
- The terminal's own selection survives the drag, the release and later output, and the copied text equals what was displayed.
- The terminal's own history holds the whole session in order, each line once, and the conversation is still readable after leaving.

## Non-Goals

- The delay with which typed characters appear (a separate step of this release).
- How often status and informational messages are produced (a separate step of this release).
- Answer formatting — diffs with confirmation, marked-up text and code — and reading very long output beyond the terminal's own history (other steps of this release).
- Multi-line editing, behaviour on window resizing, interrupts as a capability of their own and continuing an earlier conversation (already delivered or covered by other steps).
- The content of the answers and where they come from.
- New product capabilities of any kind.
- Building the release-wide verification of the whole product; the proof of the whole product comes with the step that owns it, not here.
- Deciding versions, tagging, publishing or deploying.
- Rewriting the client from scratch or replacing the way it shows a session.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The reported defects — the status message reprinted on almost any terminal action such as scrolling or selection, the selection disappearing so text cannot be copied, the input lag — must be fixed rather than worked around. | D-018, owner message 2026-12-02 |
| — | The release must be proven by a full end-to-end run in a real terminal covering the main usage scenarios, including scrolling, selection and copying. | D-019, owner message 2026-12-02 |
| — | Verification on stand-ins or simulated input does not count; the real client's terminal handling must be exercised. | D-020, owner message 2026-12-02 |

## Functional Requirements

- **FR-1**: Once a line of the conversation has been displayed in the session, it is never removed, its text is never replaced and it is never moved; every later piece of the conversation appears below the last displayed line.
- **FR-2**: Interrupting the running activity, receiving further output and ending the session leave every displayed line exactly as it was, and the conversation stays readable on the screen after the session ends rather than being cleared.
- **FR-3**: The only thing that may still change after it has been shown is a transient area at the very end of the output, holding the message being composed and the indication of what is currently happening; it never sits over a line of the conversation and never displaces one.
- **FR-4**: The whole conversation of a session stays in the terminal's own history, in the order it was produced and each line once, so scrolling back shows earlier output exactly as it appeared.
- **FR-5**: The client does not take pointer input from the terminal: dragging over displayed text creates the terminal's own selection, as it does for any other program's output.
- **FR-6**: A selection stays highlighted while the pointer moves, after the button is released and while the client continues to write, and the text copied through the terminal's usual copy action equals the text that was displayed at the selected position.

## User Stories

- As the owner working in a repository, I want the conversation to stay exactly as it was printed, so that I can read earlier answers and scroll back without anything shifting or repeating.
- As the owner, I want to select text with the pointer and copy it, so that I can take an answer or a proposed change into my editor or a message.
- As the owner, I want to leave the client and still find the conversation on screen, so that I can pick something out of it afterwards.

## Acceptance Criteria

- **AC-1**: After several exchanges, an answer longer than the window and further activity, every previously displayed line is still present, unchanged and in the order it appeared (judged by the repository checks and by review).
- **AC-2**: Interrupting the running activity and then ending the session leaves the conversation readable on the screen, with no displayed line removed, replaced or moved (judged by the repository checks).
- **AC-3**: A message the owner sends and the answer it produced appear once each, in their place, and are not changed afterwards (judged by the repository checks).
- **AC-4**: Scrolling back to the start of the session shows every line of the conversation once, in the order it was produced (judged by the repository checks).
- **AC-5**: Dragging with the pointer across displayed text produces a selection that stays visible after release and while the client continues to write (judged by the repository checks).
- **AC-6**: The copied text equals the text that was selected and matches what was displayed at that position (judged by the repository checks and by review).

## Work Packages

### 1. Displayed conversation is immutable
- Once a line of the conversation has been displayed in the session, it is never removed, its text is never replaced and it is never moved; every later piece of the conversation appears below the last displayed line.
- Interrupting the running activity, receiving further output and ending the session leave every displayed line exactly as it was, and the conversation stays readable on the screen after the session ends rather than being cleared.
- The only thing that may still change after it has been shown is a transient area at the very end of the output, holding the message being composed and the indication of what is currently happening; it never sits over a line of the conversation and never displaces one.
- After several exchanges, an answer longer than the window and further activity, every previously displayed line is still present, unchanged and in the order it appeared (judged by the repository checks and by review).
- Interrupting the running activity and then ending the session leaves the conversation readable on the screen, with no displayed line removed, replaced or moved (judged by the repository checks).
- A message the owner sends and the answer it produced appear once each, in their place, and are not changed afterwards (judged by the repository checks).

### 2. Terminal history, selection and copying
- The whole conversation of a session stays in the terminal's own history, in the order it was produced and each line once, so scrolling back shows earlier output exactly as it appeared.
- The client does not take pointer input from the terminal: dragging over displayed text creates the terminal's own selection, as it does for any other program's output.
- A selection stays highlighted while the pointer moves, after the button is released and while the client continues to write, and the text copied through the terminal's usual copy action equals the text that was displayed at the selected position.
- Scrolling back to the start of the session shows every line of the conversation once, in the order it was produced (judged by the repository checks).
- Dragging with the pointer across displayed text produces a selection that stays visible after release and while the client continues to write (judged by the repository checks).
- The copied text equals the text that was selected and matches what was displayed at that position (judged by the repository checks and by review).

## Scope Boundaries

- Append-only display of everything the owner has already seen in the conversation.
- Confining every change the client still makes after something has been shown to a transient area at the very end of the output.
- Leaving scrolling, selection and copying to the terminal: the client does not capture the pointer and does not clear what it has written.
- Keeping the whole conversation readable on the screen, including after the session ends.
- The delay with which typed characters appear (a separate step of this release).
- How often status and informational messages are produced (a separate step of this release).
- Answer formatting — diffs with confirmation, marked-up text and code — and reading very long output beyond the terminal's own history (other steps of this release).
- Multi-line editing, behaviour on window resizing, interrupts as a capability of their own and continuing an earlier conversation (already delivered or covered by other steps).
- The content of the answers and where they come from.
- New product capabilities of any kind.
- Building the release-wide verification of the whole product; the proof of the whole product comes with the step that owns it, not here.
- Deciding versions, tagging, publishing or deploying.
- Rewriting the client from scratch or replacing the way it shows a session.

## Risks

- The step of this release that addresses repeated status output touches the same part of the session; if the two steps settle on different rules, one may reintroduce the other's defect. Both must rest on the same rule: displayed lines are immutable.
- A session that keeps its own copy of the history could leave individual lines stable while taking the conversation out of the terminal's own history, which would defeat the stronger requirement.
- Copying itself cannot be guaranteed by the client; only the immutability of the text under a selection and the freedom of the pointer can.
- Any later message a session shows — a failure, a recovery, a closing summary — can lose a selection even when the ordinary path is correct, so every path must be covered.
- Turning the content of the end area into conversation content is an easy place to remove one line too many.
- The release-wide proof of the whole product comes with a later step; until it lands, and after, this rule must not be relaxed to let an older behaviour pass.

## Open Questions

- None.

## Assumptions

- The disappearing selection and the repeated status message share one cause: while the session works it keeps rewriting the area at the bottom of the screen. Making displayed lines immutable removes the cause rather than hiding the symptom.
- The area that may still change is the message being composed together with the indication of what is currently happening; everything else the owner has seen is conversation content.
- Copying is carried out by the terminal itself, so fidelity is judged by the text under a selection never changing and the pointer never being captured by the client.
- Standard terminal behaviour is what the owner's terminals provide, so a client that leaves written text untouched behaves the same in all of them.
- Reflowing already displayed text when the window is resized belongs to another step of this release and is not decided here.
- The screen a session is read from is the terminal the owner started it in, and a session whose output is captured rather than shown on a terminal follows the same append-only rule.

## Related Documents

- releases/0.4.0/plan.md
- releases/0.4.0/observation.md

## Revision History

- 1.0.0 — initial specification for the step of release 0.5.0 that makes the displayed conversation immutable.
- 1.1.0 — rewritten after the specification was rejected: requirements and acceptance are grouped into two work packages with integer indices and at most four acceptance criteria each; the package that required building verification was removed so the document states behaviour only and carries no automated check; implementation detail was removed from every behavioural field.
- 1.2.0 — rewritten again after the rejection reported an untitled work package: every work package now carries its title, and wording that described internal steps was replaced with what an owner observes.
