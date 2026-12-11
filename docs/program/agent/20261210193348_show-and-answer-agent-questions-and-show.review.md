# Task Review: Show and answer agent questions, and show every daemon message when no project is set

- Task: `20261210193348_show-and-answer-agent-questions-and-show`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-11T20:46:43+00:00

## Summary

The attributed change is coherent and complete for its requirements: `forgel_code/interactive.py` gains the pending-question surface (prompt, options with descriptions, always-available free-text answer, ordered list of simultaneous questions, single- and multi-select marking, answers routed by question identity, answered questions leaving the screen) and the two project modes (no project = every daemon message unfiltered and no adoption of the engine's project; project set by folder or command = that project's messages only), while the session reads pending questions and the daemon report while the owner waits and after every request. `tests/delivery_engine.py` extends the deterministic stand-in that speaks the recorded engine contract (questions, per-message project, project-for, engine current project, folder project), and `tests/test_release_audit_session.py` drives the client the real installer installed, on a real terminal, to prove the question surface, answer routing, multi-answer delivery and both project modes, while `tests/test_idle_session.py` covers questions and the unfiltered report at rest by the repository test gate. Documentation (README, CHANGELOG) is updated as text; no test was removed, skipped or weakened; the diff contains no unrelated, temporary, debug or generated file. QA's environment e2e (real engine plus real installed client on a real terminal) and the repository test command both passed, so the deterministic evidence is green, and the review-only criteria (real interactive session, delivered behaviours unchanged, no stubbed user behaviour) hold: the terminal, the keystrokes and the client are real, and only the engine's scripted answer content is supplied by the contract-conforming stand-in used by this repository's whole-session proof.

## Requirements

- A pending question is shown with its prompt, its ready-made options with descriptions and an always-available free-text answer (FR-1, AC-1).: pass — interactive.py renders the question with prompt, per-option label and description, and a free-text line; the real-terminal test asserts all four fragments on the real screen.
- A pending question is shown at rest, at the moment a request is sent and while a request runs, so a question reported mid-request appears before the request finishes (FR-2, AC-3).: pass — Questions are read from the engine state while the owner waits and from the live stream during a request; the real-terminal test checks the request is still open (open marker) when the question is displayed, and test_idle_session covers the at-rest read.
- Several simultaneously pending questions are one ordered, stable list, each with its own prompt, options and free-text answer (FR-3, AC-2).: pass — The session keeps an ordered list, marks the current question and states how many wait after it; both the real-terminal list test and the idle-session test cover it.
- A single-answer question marks at most one option, a marked option and a typed answer replace one another, free text stays available (FR-4).: pass — Real-terminal test picks the second option, then types a replacement and asserts the marked option is dropped while the options remain available.
- A multi-answer question shows independently markable entries with visible state and a free-text form usable with or without marks (FR-5, AC-4, AC-7).: pass — Multi-select rendering with distinguishable ticked/unticked state and combined delivery is exercised by the real-terminal multi-answer test, which also marks entries together with typed words.
- The owner's pick, picks or typed words reach exactly the question that asked them, and no other (FR-6, AC-5, AC-6).: pass — Answers carry the question identity to the engine's own answer command and onto the input of the request that asked; the real-terminal tests assert exactly one answer record for the asked question while the other stays waiting, and the delivery engine logs every answer verbatim.
- After answering, the question disappears, the remaining keep their order, the agent continues; an unanswered question keeps waiting and nothing is delivered without an explicit pick or typed text (FR-7, FR-8, AC-8).: pass — Answered questions leave the screen with a stated answer-taken notice; an undeliverable answer is stated and the question stays; the real-terminal test leaves a second question waiting with no request in flight and asserts nothing was delivered before confirmation.
- A question appears only when a granted agent poses one (FR-9).: pass — The client shows only questions the engine reports; the grant is engine-side and untouched here, and a request that asks nothing shows no question in the existing checks.
- With no project set the client shows every daemon message unfiltered and never adopts the engine's current project (FR-10, AC-9, AC-15).: pass — The no-project mode reads the daemon's report of every project and shows its messages unfiltered while still stating that no project is set; the real-terminal no-project test starts work of two projects and fails if any message is suppressed or the engine's project is adopted.
- With a project set, by explicit selection or from the folder, only that project's messages appear (FR-11, AC-10, AC-11).: pass — Real-terminal tests cover the explicitly selected project and the folder-derived project, failing when another project's message appears.
- Both surfaces are reached only through the client's own interactive session; a fake screen, recorded transcript or simulated input is not evidence (FR-12, AC-12).: pass — The real-terminal test starts the client installed by the real installer from an unrelated working place on a real terminal, types real keystrokes and judges the real screen; only the engine's answer content is provided by the contract-conforming stand-in, and the environment gate additionally runs the real engine with the real client.
- Every earlier delivered client behaviour stays unchanged (FR-13, AC-13).: pass — Startup identity, screen regions, working-state section, resize redraw, paste, typing, scrolling and selection are unchanged in the diff and remain covered by the unchanged real-terminal checks; the repository test gate passed with no test removed, skipped or weakened.
- The client's real-terminal verification exercises the question surface and both project modes and fails on regression (FR-14, AC-14).: pass — New real-terminal tests fail when a waiting question is not shown, when an answer reaches another question, when an answered question stays or a waiting one disappears, and when another project's message appears or a no-project message is suppressed.
- Documentation is text judged by reading; no automated check reads a documentation file.: pass — README and CHANGELOG changes are prose describing behaviour; no test or guard reads them.
- No unrelated, temporary, debug or generated file is committed, and every needed file is present.: pass — The diff contains only the client implementation, the stand-in engine, the two affected test modules and the documentation; no test was removed and no leftover artefact is included.

## Blocking

- none

## Test Removals

- none


