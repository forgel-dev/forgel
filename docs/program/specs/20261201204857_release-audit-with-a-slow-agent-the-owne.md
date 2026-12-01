# Task Spec: Release audit: With a slow agent the owner sees no text until the entire answer exists and only

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: With a slow agent the owner sees no text until the entire answer exists and only |
| Project | — |
| Task | `20261201204857_release-audit-with-a-slow-agent-the-owne` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T21:16:13+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine assembles an answer completely before releasing any of its text, so a viewer receives nothing until the whole answer exists and only then sees it appear in pieces. With a slow agent this leaves no live reading experience at all: text arriving while the agent is still writing — the behaviour the 20/80 Claude Code benchmark requires — is absent, and a step-by-step appearance afterwards is playback of an already finished answer rather than a live answer.

**Outcome:** An answer's text reaches its reader while the answer is still being written. The already-produced beginning is readable long before the answer completes; what arrives is the source's own text, in production order, with nothing lost, duplicated or reordered. The engine's own interactive session and any program that reads an answer both obtain text before completion, automation that asks for a finished answer still receives exactly one complete answer at the same cost, and interruption, failure and marked-up content leave the text already shown intact and correctly rendered.

## Product Intent

Forgel Code must be a real interactive agent environment on top of the Forgel engine, functionally comparable to Claude Code by the 20/80 principle — a genuine working slice of that behaviour, not a minimal console. Forgel Code stays a thin view over the engine: the engine owns model access, the sandbox, independent QA, review and release behaviour, and it owns the production of the answer the interface shows. None of that moves out of the engine.

## User Experience

The owner starts a request and begins reading the answer immediately instead of waiting at an empty screen. The text keeps growing while the owner reads, scrolls back or types the next message. Interrupting keeps what was already read on screen, marked as interrupted. A failure mid-answer leaves the shown text in place, explains what happened and what to do next, and the session stays open. Marked-up replies still read as headings, lists, emphasis, code and tables once complete, never as broken or doubled fragments.

## Roadmap

—

## Goals

- Make the answer's text available while it is being written, so a reader never waits at an empty screen for a slow agent.
- Deliver exactly the answer's own text, in order and without loss, and never an imitation of live text.
- Keep the engine's own interactive session and programmatic readers able to read early, while automation that asks for a finished answer stays unchanged and as cheap as before.
- Keep interruption, failure and marked-up rendering correct around the arrival of partial text.
- Close the release audit's behaviour gap so that the live reading experience the 20/80 benchmark requires exists on the engine side.

## Non-Goals

- The interface's own screen, keyboard handling, layout, installer and release — that side belongs to a separate repository
- A pixel-identical reproduction of another product's screen
- Pausing or slowing an already-complete answer to look live
- Changing where an answer is obtained from, or adding a paid source
- Removing or reshaping the way automation obtains answers
- Moving model access, sandbox execution, independent QA, review or release control out of the engine
- Any automated check that reads a documentation file
- Storing or replaying a dialog outside the engine
- Assigning, tagging or publishing a release version

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Rework Forgel Code into a full interactive agent environment like Claude Code; a console utility with one input-output stream is explicitly rejected. | D-008 in docs/program/decisions.md |
| — | The 20/80 requirement means a real slice of Claude Code functionality, not the roughly 1% delivered by earlier console iterations. | D-009 in docs/program/decisions.md |
| — | The interface must provide non-linear input and output, keyboard handling, unlimited input length, and Markdown highlighting in replies. | D-010 in docs/program/decisions.md |
| — | The agent dialog must not be single-threaded input and output; it must show tool calls and actions, diffs, Markdown-highlighted replies and context and history. | D-011 in docs/program/decisions.md |
| — | Forgel Code is a thin view over the engine; the parameterized engine command surface remains and the chat mode is what gets replaced. | D-012 in docs/program/decisions.md |
| — | Model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002 in docs/program/decisions.md |
| — | The engine may be changed in this release where that is required to deliver the Claude Code-level environment. | D-017 in docs/program/decisions.md |

## Functional Requirements

- **FR-1**: The text of an answer is passed on to its reader while the answer is still being written, so the part already produced is readable before the answer is complete.
- **FR-2**: What is passed on keeps the order in which it was produced, is never duplicated or dropped, and together equals the final answer text exactly.
- **FR-3**: When the answer source hands over its answer slowly and in parts, the reader sees that source's own already-produced text well before the answer completes; revealing a finished answer in small steps, or pausing between steps of a complete answer, does not satisfy this.
- **FR-4**: When the answer can only be obtained whole, it is passed on as soon as it exists, no delay is added, and the reader is told the answer arrived whole rather than live.
- **FR-5**: In the engine's own interactive session an answer becomes readable while it is still being written, text already shown stays readable as later text arrives, and the owner's next message is accepted during that time.
- **FR-6**: A program that reads an answer obtains the already-produced text before the answer completes, while automation that asks for a finished answer still receives exactly one complete answer whose final text is unchanged.
- **FR-7**: Obtaining an answer still costs one request for that answer, and the cost recorded for the run keeps the same kind of information as before.
- **FR-8**: Interrupting an answer while it is being written keeps the text already shown visible and marked as interrupted, stops further writing of that answer, and leaves the session able to take the next message.
- **FR-9**: A failure while an answer is being written keeps the text already produced visible and marked incomplete, states what happened and what to do next, and a later retry does not splice a new answer onto the discarded part.
- **FR-10**: A portion boundary falling inside marked-up content leaves the finished answer undamaged: each heading, list, emphasis, code span, code block, table and quote appears once and correctly, no text appears twice or in a different rendering, and a very long answer arriving in many portions keeps its earlier text readable and intact.

## User Stories

- As the owner, I want the agent's answer to appear while it is being written so that I start reading immediately instead of waiting at an empty screen.
- As the owner, I want to scroll back and keep typing while an answer is still arriving so that the session feels like one continuous conversation.
- As the owner, I want to interrupt a long answer and keep what I already read so that I lose neither time nor context.
- As someone writing automation, I want a finished answer to stay one complete answer at the same cost so that my automation is unaffected.

## Acceptance Criteria

- **AC-1**: With a slow answer the first text is readable well before the answer completes and is exactly the part produced at that moment; a complete answer shown step by step, or held back until complete, does not count as live.
- **AC-2**: Everything the reader received, read in order, is exactly the final answer text, with nothing duplicated, missing or out of order.
- **AC-3**: An answer that arrives whole is shown as soon as it exists, with no pause added, and the reader is told it arrived whole.
- **AC-4**: In the engine's own interactive session a slowly written answer is readable before it completes, earlier text stays readable, and the next message is accepted while it is still being written.
- **AC-5**: A program reading an answer gets text before the answer completes; automation asking for a finished answer gets exactly one complete answer with the same final text; and one answer still costs one request for that answer with the same kind of recorded cost.
- **AC-6**: Interrupting an answer mid-writing leaves the text already shown visible and marked as interrupted, stops further writing, and the session accepts the next message.
- **AC-7**: A failure mid-writing leaves the text already produced visible and marked incomplete, states what happened and the next action, and a retry does not append a new answer onto the discarded part.
- **AC-8**: A portion boundary inside marked-up content leaves the finished answer correct with every construct shown once, nothing shown twice or differently rendered, and a very long answer in many portions keeps its earlier text readable and intact.

## Work Packages

### 1. The answer's text arrives while it is being written
- The text of an answer is passed on to its reader while the answer is still being written, so the part already produced is readable before the answer is complete.
- When the answer source hands over its answer slowly and in parts, the reader sees that source's own already-produced text well before the answer completes; revealing a finished answer in small steps, or pausing between steps of a complete answer, does not satisfy this.
- With a slow answer the first text is readable well before the answer completes and is exactly the part produced at that moment; a complete answer shown step by step, or held back until complete, does not count as live.

### 2. Nothing lost, duplicated or reordered
- What is passed on keeps the order in which it was produced, is never duplicated or dropped, and together equals the final answer text exactly.
- Everything the reader received, read in order, is exactly the final answer text, with nothing duplicated, missing or out of order.

### 3. Honest behaviour when the answer can only arrive whole
- When the answer can only be obtained whole, it is passed on as soon as it exists, no delay is added, and the reader is told the answer arrived whole rather than live.
- An answer that arrives whole is shown as soon as it exists, with no pause added, and the reader is told it arrived whole.

### 4. Live reading inside the engine's own interactive session
- In the engine's own interactive session an answer becomes readable while it is still being written, text already shown stays readable as later text arrives, and the owner's next message is accepted during that time.
- In the engine's own interactive session a slowly written answer is readable before it completes, earlier text stays readable, and the next message is accepted while it is still being written.

### 5. Programmatic reading beside unchanged automation and cost
- A program that reads an answer obtains the already-produced text before the answer completes, while automation that asks for a finished answer still receives exactly one complete answer whose final text is unchanged.
- Obtaining an answer still costs one request for that answer, and the cost recorded for the run keeps the same kind of information as before.
- A program reading an answer gets text before the answer completes; automation asking for a finished answer gets exactly one complete answer with the same final text; and one answer still costs one request for that answer with the same kind of recorded cost.

### 6. Interruption and failure around partial text
- Interrupting an answer while it is being written keeps the text already shown visible and marked as interrupted, stops further writing of that answer, and leaves the session able to take the next message.
- A failure while an answer is being written keeps the text already produced visible and marked incomplete, states what happened and what to do next, and a later retry does not splice a new answer onto the discarded part.
- Interrupting an answer mid-writing leaves the text already shown visible and marked as interrupted, stops further writing, and the session accepts the next message.
- A failure mid-writing leaves the text already produced visible and marked incomplete, states what happened and the next action, and a retry does not append a new answer onto the discarded part.

### 7. Marked-up and very long answers across portion boundaries
- A portion boundary falling inside marked-up content leaves the finished answer undamaged: each heading, list, emphasis, code span, code block, table and quote appears once and correctly, no text appears twice or in a different rendering, and a very long answer arriving in many portions keeps its earlier text readable and intact.
- A portion boundary inside marked-up content leaves the finished answer correct with every construct shown once, nothing shown twice or differently rendered, and a very long answer in many portions keeps its earlier text readable and intact.

## Scope Boundaries

- Text of an answer reaching its reader while the answer is still being written
- Preserving order, completeness and exact equality with the final answer text
- Passing on the source's own produced text instead of revealing a finished answer in steps
- Honest behaviour when the answer can only arrive whole
- Live reading inside the engine's own interactive session, with reading, scrolling and the next message usable meanwhile
- Live reading for a program, with automation that asks for a finished answer unchanged
- Keeping the cost of one answer at one request for that answer
- Interruption and failure mid-answer, including marking the retained partial text
- Marked-up content and very long answers surviving portion boundaries
- The interface's own screen, keyboard handling, layout, installer and release — that side belongs to a separate repository
- A pixel-identical reproduction of another product's screen
- Pausing or slowing an already-complete answer to look live
- Changing where an answer is obtained from, or adding a paid source
- Removing or reshaping the way automation obtains answers
- Moving model access, sandbox execution, independent QA, review or release control out of the engine
- Any automated check that reads a documentation file
- Storing or replaying a dialog outside the engine
- Assigning, tagging or publishing a release version

## Risks

- If the configured source of answers cannot supply an answer in parts and nothing else supplies it, live reading cannot be delivered honestly from this side and would have to be imitated, which the owner rejected.
- The interface side may itself be replaying a finished answer in steps; fixing only the engine side leaves the visible symptom until that side renders arriving text.
- Boundary handling inside marked-up content is fragile and can produce doubled or broken fragments in the finished reply.
- Very long answers kept open for live delivery can meet source or connection limits; the recorded run state must still show where it stopped.
- Keeping the complete-answer path for automation beside the live path risks divergence between them; any difference in final text or cost is a defect.
- Long answers, many portions and frequent scrolling can degrade the reading experience if not handled carefully.
- Evidence for timing behaviour easily becomes subjective, and earlier reviews failed on unbounded inspection; it must stay concrete and bounded.

## Open Questions

- None.

## Assumptions

- The configured source of answers can supply an answer in parts; where it cannot, the whole answer is passed on at once and the reader is told so.
- The observed symptom has an engine-side cause — text is released only once the answer is complete — so passing text on progressively removes it at the source.
- The interface's own rendering of arriving text is a separate change in its own repository; this task guarantees only that the text becomes available early.
- The engine's own interactive session already renders marked-up replies, so markup integrity across portion boundaries is within reach here.
- Live delivery changes neither the answer's content nor the cost of obtaining it.
- Retaining and marking an interrupted partial answer is preferable to discarding it silently, in keeping with keeping the session open on failure.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- PLAN.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification for the release audit's behaviour gap: an answer's text must reach its reader while the answer is still being written, never as playback of a finished answer.
- 1.1.0 — Grouped requirements and acceptance into cohesive work packages and removed every reference to how acceptance is automated.
- 1.2.0 — Gave every work package an explicit title and removed the remaining environment detail from constraints.
