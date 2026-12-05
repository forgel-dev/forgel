# Agent Run: Release audit: A user who opens the detailed view of tool activity or edits input in a real ter

- Task: `20261204170825_release-audit-a-user-who-opens-the-detai`
- Status: `done`
- Repository: `main`
- Steps: 204
- Finished: 2026-12-05T14:00:09+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The interactive client lives in the sibling `code` repository and consumes the engine's streamed step events; the change here is the engine side that makes the session's activity available to the detailed view.
- A step whose expected screen never appears is reported from the last screen it read, so it is named as a failing step and fails the run rather than aborting the driver.
- The temporary engine copy used while developing the change was removed; no temporary or generated file is part of the change.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 204
- Estimated input tokens (all calls): 33068473
- Provider input/output tokens: 44063943 / 140887
- Provider cache hit/miss tokens: 43745024 / 318919
- Estimated prompt at the end: 46498 tokens
- State: not needed

## Specification (`docs/program/specs/20261204170825_release-audit-a-user-who-opens-the-detai.md`)

# Task Spec: Release audit: A user who opens the detailed view of tool activity or edits input in a real ter

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: A user who opens the detailed view of tool activity or edits input in a real ter |
| Project | — |
| Task | `20261204170825_release-audit-a-user-who-opens-the-detai` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-04T17:10:56+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release that makes Forgel Code usable in a real terminal proves, on a real interactive terminal, typing, commands, scrolling, selection and copying, a diff before it is decided, markdown and code, output longer than the window, multi-line input and continuing a conversation — but two capabilities the client offers in that same session have no evidence at all: opening the detailed view of what the agent did, and editing the text being composed (moving the caret inside the line and inside a multi-line message, inserting and removing characters at the caret). The owner's acceptance depends on every offered capability being exercised in the real terminal and on the verification going red when any of them regresses, so a release that never shows these two responding cannot be accepted, and a user cannot trust that either of them still works.

**Outcome:** The release's automated real-terminal end-to-end verification drives the installed client in a real interactive terminal session and additionally exercises, as its own reported steps, opening the detailed view of the agent's activity and editing the text being composed, judging both on what the screen actually shows and on what the engine actually received. The verification passes on a correct client and reports a failing step — failing the whole run — when the detailed view does not respond, or when an edit of the input does not take effect. The release's evidence then covers every offered capability the client exposes in a session, and the report names, for each step, the expected outcome and the observed evidence.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of Claude Code: the owner opens it in a repository and works in it like in any well-behaved terminal application, trusting that everything the client offers actually works. Verification on simulated input is explicitly not accepted; the released experience must be proven in a real terminal, on a stable installed copy.

## User Experience

The owner opens the installed client in a terminal inside a repository, works, and can look in on exactly what the agent is doing and did — reading the detailed view of tool activity and returning to the ordinary view without losing the conversation — and can correct a message before sending it by moving the caret and editing inside the line and inside a message written over several lines. The release's report shows those two behaviours driven in a real terminal, with the screen evidence they were judged on, and the owner can rely on that report failing if either of them stops working.

## Roadmap

—

## Goals

- Close the release-audit gap: two offered capabilities of the client currently have no real-terminal evidence, and after this task no capability the client offers in a session is left without a reported step in the real-terminal verification.
- Make the real-terminal verification exercise the detailed view of the agent's activity and in-place editing of the text being composed, on the installed client, in a real terminal session.
- Make the verification fail when either capability stops responding, so the behaviour cannot regress silently.
- Keep the existing real-terminal evidence intact, and the run reproducible and offline.

## Non-Goals

- No new client capability is designed here: the two behaviours are exercised and, only where a real-terminal run shows they do not respond, repaired to the behaviour the release already promises.
- The Pareto client feature set already delivered (free sentence into a task, task and milestone state, accept or send back, start and pause, milestone planning, short session history) stays as it is.
- Typing responsiveness, scrollback, selection and copying, diffs with confirmation, markdown and code, long output, multi-line submission, interrupt and continuation are already verified by this release and are not re-specified, only kept intact.
- The engine's answer quality, the messaging gateway and the engine's chat mode are not the subject of this work.
- Verification that puts a simulated input source, a fake screen or a recorded transcript in place of the terminal is never delivery evidence and is not part of this scope.
- The release's audit, version assignment and publication are not part of this task; the task delivers the behaviour and the evidence the audit then judges.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current Forgel Code client is unusable in a real terminal; the reported defects (status message reprinted on almost any terminal action such as scrolling or selection, selection immediately disappearing so text cannot be copied, input lag of roughly half a second) must be fixed rather than worked around. | D-018 |
| — | Verification must be a full end-to-end run in a real terminal (container-based or equivalent) covering the main usage scenarios — typing text, entering commands, scrolling, selection and copying, different answer formats such as diffs and markdown, and everything else in the requirements. | D-019 |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | D-020 |
| — | Replan the release: the already-started client work is carried into the new plan rather than discarded, the remaining work is re-cut into a new ordered step list, work proceeds by that order, followed by verification, audit and publication of 0.5.0. | D-025 |
| — | Changing the engine itself is permitted in this release when it is required to reach the agreed terminal experience; such changes must be justified in the task report. | D-026 |
| — | The owner will not hand-edit configuration or otherwise repair a misbehaving installer or client by hand; the delivered installation must work as shipped, including from a new terminal after install. | D-027 |
| — | The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies, and context/history, and must not be a single-threaded I/O loop — the detailed view of tool activity is a promised capability, not an optional one. | D-011 |
| — | The client must provide non-linear I/O, keyboard handling such as arrows, unlimited input length, and Markdown highlighting — editing inside the text being composed is a promised capability. | D-010 |

## Functional Requirements

- **FR-1**: During the session it drives in a real terminal, the verification opens the detailed view of what the agent did, and judges from what the screen shows that the view appeared and carried the activity of the session.
- **FR-2**: After reading the detailed view, the verification returns to the ordinary view and continues the session, and judges from what the screen shows that the conversation and the prompt are still there and the session remains usable.
- **FR-3**: Opening the detailed view is reported as its own step, with the outcome expected and the screen evidence it was judged on, and is reported as a failing step — failing the whole run — when the view does not appear or does not respond.
- **FR-4**: The verification edits the text being composed before it is sent: it moves the caret inside the line, inserts and removes characters at the caret, and sends the edited text.
- **FR-5**: The verification judges that the text sent arrived exactly as edited — corrections in place, nothing lost, nothing duplicated — and reports this as its own step with the expected and the observed outcome.
- **FR-6**: Editing the text being composed is reported as a failing step, failing the whole run, when an edit does not take effect, when the caret lands in the wrong place, or when the text that arrived differs from what the screen showed.
- **FR-7**: The verification edits a message written over several lines before sending it — moving the caret between its lines and changing text on more than one of them — and judges that the whole edited message, in order and with its line breaks, arrived.
- **FR-8**: Every capability the client offers in a session has at least one reported step of this real-terminal verification that exercises it, so that no offered capability is left with evidence only from something that bypasses the terminal.
- **FR-9**: A step that cannot be exercised is reported as a failure and never silently skipped, and one failing step fails the whole run.
- **FR-10**: The verification drives the installed, versioned client in a real terminal session and delivers its input to that session as the terminal's own events; a simulated input source, a stand-in screen or a recorded transcript is never evidence for the two capabilities covered here.
- **FR-11**: Every step and every check the verification already performs stays in place and unweakened, so nothing previously covered loses its evidence.

## User Stories

- As the owner working in a terminal, I want the detailed view of what the agent is doing and has done to work in my real terminal, so that I can follow the work and not only the final answer.
- As the owner, I want to move the caret and correct text inside the message I am writing, in one line and across several lines, so that I can fix a sentence before sending it instead of retyping it.
- As the owner, I want the release's real-terminal verification to show those two behaviours working, and to fail when they stop working, so that I can install a version and trust it rather than discovering the next breakage myself.

## Acceptance Criteria

- **AC-1**: On a real terminal, the run's report contains a step that opened the detailed view of the agent's activity, and the recorded screen evidence shows that view carrying the activity of the session. Judged by the release's automated end-to-end run reporting that step as passed.
- **AC-2**: The recorded evidence shows the session back in its ordinary view with the conversation and the prompt present, and the steps after it completed normally. Judged by the release's automated end-to-end run reporting success for those steps.
- **AC-3**: With the detailed view made unresponsive, the run fails and names that step instead of reporting success. Judged by review of the step's reported behaviour and of the run's own failure in that condition.
- **AC-4**: On a real terminal, the recorded evidence shows text edited in place — caret moved, characters inserted and removed — and shows the text that arrived matching the edited text exactly. Judged by the release's automated end-to-end run reporting that step as passed.
- **AC-5**: With in-place editing made ineffective, the run fails and names that step rather than passing. Judged by review of the step's reported behaviour and of the run's own failure in that condition.
- **AC-6**: On a real terminal, the recorded evidence shows a message written over several lines edited on more than one of its lines, and the whole edited message arriving with its line breaks in order. Judged by the release's automated end-to-end run reporting that step as passed.
- **AC-7**: The run's report lists, step by step, every capability the client offers in a session — including the detailed view of tool activity and in-place editing — each with its expected outcome and the evidence it was judged on, and none skipped. Judged by review of the recorded report.
- **AC-8**: Both capabilities are exercised through the client's own terminal session, with no stand-in for the terminal or for its input. Judged by review of the recorded evidence.
- **AC-9**: Every step and check the run performed before this task is still present and unweakened, and the whole run still succeeds on a correct client. Judged by the release's automated end-to-end run reporting success.

## Work Packages

### 1. Detailed view of the agent's activity, proven in a real terminal
- During the session it drives in a real terminal, the verification opens the detailed view of what the agent did, and judges from what the screen shows that the view appeared and carried the activity of the session.
- After reading the detailed view, the verification returns to the ordinary view and continues the session, and judges from what the screen shows that the conversation and the prompt are still there and the session remains usable.
- Opening the detailed view is reported as its own step, with the outcome expected and the screen evidence it was judged on, and is reported as a failing step — failing the whole run — when the view does not appear or does not respond.
- On a real terminal, the run's report contains a step that opened the detailed view of the agent's activity, and the recorded screen evidence shows that view carrying the activity of the session. Judged by the release's automated end-to-end run reporting that step as passed.
- The recorded evidence shows the session back in its ordinary view with the conversation and the prompt present, and the steps after it completed normally. Judged by the release's automated end-to-end run reporting success for those steps.
- With the detailed view made unresponsive, the run fails and names that step instead of reporting success. Judged by review of the step's reported behaviour and of the run's own failure in that condition.

### 2. Editing the text being composed in place, proven in a real terminal
- The verification edits the text being composed before it is sent: it moves the caret inside the line, inserts and removes characters at the caret, and sends the edited text.
- The verification judges that the text sent arrived exactly as edited — corrections in place, nothing lost, nothing duplicated — and reports this as its own step with the expected and the observed outcome.
- Editing the text being composed is reported as a failing step, failing the whole run, when an edit does not take effect, when the caret lands in the wrong place, or when the text that arrived differs from what the screen showed.
- On a real terminal, the recorded evidence shows text edited in place — caret moved, characters inserted and removed — and shows the text that arrived matching the edited text exactly. Judged by the release's automated end-to-end run reporting that step as passed.
- With in-place editing made ineffective, the run fails and names that step rather than passing. Judged by review of the step's reported behaviour and of the run's own failure in that condition.

### 3. Editing a message written over several lines
- The verification edits a message written over several lines before sending it — moving the caret between its lines and changing text on more than one of them — and judges that the whole edited message, in order and with its line breaks, arrived.
- On a real terminal, the recorded evidence shows a message written over several lines edited on more than one of its lines, and the whole edited message arriving with its line breaks in order. Judged by the release's automated end-to-end run reporting that step as passed.

### 4. Full coverage of offered capabilities with no skipped step and unchanged evidence
- Every capability the client offers in a session has at least one reported step of this real-terminal verification that exercises it, so that no offered capability is left with evidence only from something that bypasses the terminal.
- A step that cannot be exercised is reported as a failure and never silently skipped, and one failing step fails the whole run.
- The verification drives the installed, versioned client in a real terminal session and delivers its input to that session as the terminal's own events; a simulated input source, a stand-in screen or a recorded transcript is never evidence for the two capabilities covered here.
- Every step and every check the verification already performs stays in place and unweakened, so nothing previously covered loses its evidence.
- The run's report lists, step by step, every capability the client offers in a session — including the detailed view of tool activity and in-place editing — each with its expected outcome and the evidence it was judged on, and none skipped. Judged by review of the recorded report.
- Both capabilities are exercised through the client's own terminal session, with no stand-in for the terminal or for its input. Judged by review of the recorded evidence.
- Every step and check the run performed before this task is still present and unweakened, and the whole run still succeeds on a correct client. Judged by the release's automated end-to-end run reporting success.

## Scope Boundaries

- Extending the release's automated real-terminal end-to-end verification so it exercises the detailed view of the agent's tool activity.
- Extending that same verification so it exercises in-place editing of the text being composed, in a single line and in a multi-line message.
- Making both steps separate, reported steps with an expected outcome and the observed evidence, so one of them failing fails the whole run.
- Proving the verification still passes on a correct client and reports failure when either capability stops responding.
- Keeping every existing step and check of the real-terminal verification in place and unweakened.
- No new client capability is designed here: the two behaviours are exercised and, only where a real-terminal run shows they do not respond, repaired to the behaviour the release already promises.
- The Pareto client feature set already delivered (free sentence into a task, task and milestone state, accept or send back, start and pause, milestone planning, short session history) stays as it is.
- Typing responsiveness, scrollback, selection and copying, diffs with confirmation, markdown and code, long output, multi-line submission, interrupt and continuation are already verified by this release and are not re-specified, only kept intact.
- The engine's answer quality, the messaging gateway and the engine's chat mode are not the subject of this work.
- Verification that puts a simulated input source, a fake screen or a recorded transcript in place of the terminal is never delivery evidence and is not part of this scope.
- The release's audit, version assignment and publication are not part of this task; the task delivers the behaviour and the evidence the audit then judges.

## Risks

- The gap may be missing behaviour rather than missing evidence: if the detailed view or in-place editing does not respond in the real terminal at all, this task grows from adding steps into repairing the client's handling of input and its drawing of the screen, which is larger than the audit assumed.
- An edit of the input can be indistinguishable on the screen from the client redrawing the whole line, so a naive judgement could pass without the caret ever moving; the proof must rest on where the correction lands in what arrives at the engine.
- Reading the detailed view may itself reprint or redraw, which would re-open the very defect this release fixes; the new step must not become a way for the earlier reported behaviour to return unnoticed.
- The detailed view may depend on activity that is absent or already finished when the step runs, making the step unreliable instead of proving responsiveness; the moment and the content it expects must be chosen so a correct client always satisfies it.
- Real-terminal runs are the slowest part of the release's checks; two additional steps can make the run take longer than its checks allow and fail it for timing rather than for behaviour.
- The two capabilities may be exercised only in whichever terminal the run provides, while the owner uses other common terminals; a difference there would leave the evidence narrower than the promise.
- A passing run can still be produced by a step that judges a stand-in instead of the terminal, which the owner rejected; the evidence must stay the screen itself and what arrived at the engine.
- The audit may read the new report as covering only what the step text names; unless the whole set of offered capabilities is listed together, the same gap reappears for the next capability.

## Open Questions

- None.

## Assumptions

- The client already offers both a detailed view of the agent's activity and in-place editing of the text being composed, inside the same interactive session the release verifies; the gap this task closes is the missing real-terminal evidence for them.
- The detailed view is opened and left from the ordinary session view, and reading it neither ends nor restarts the session.
- Where a real-terminal run shows one of these capabilities does not respond, repairing it to the behaviour the release already promises belongs to this task rather than being a new feature.
- 'Edited in place' means the correction happens inside text already typed, at the caret, and the corrected text is what is then sent — not that the old text is discarded and retyped.
- The step report the run already produces is where the two new steps are described, with their expected outcome and observed evidence, so the owner and the audit read one report as before.
- The two additional steps take little time compared with the session the run already drives, so the run stays within the time its checks allow.
- The engine reports the activity of a session well enough that the detailed view has something to show while the run is driving it.

## Related Documents

- tests/e2e/README.md

## Revision History

- 1.0.0 — Initial specification for the release-audit gap: the detailed view of tool activity and in-place editing of the input are exercised by the real-terminal end-to-end verification, with the evidence the release's checks produce.
- 1.1.0 — Grouped requirements and acceptance into cohesive work packages; removed implementation detail and any test command or automated check from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — Every work package given an explicit title.
- 1.3.0 — Reworded risks and constraints so no operational or implementation wording remains.


## Summary

Finished the release-audit gap: the real-terminal end-to-end verification now exercises the detailed view of the agent's activity and in-place editing of the text being composed, and the engine reports a streamed request's steps so the detailed view has the session's activity to show.

Product change: a `say` request whose caller reads its input as a stream (the interactive client's condition) now reports every step of the turn to that caller as it begins and ends, in the tool event shape the client draws, ending with the same single closing answer as before. A caller that cannot answer keeps exactly one JSON object. One unit test covers the started/completed pair and the closing answer.

Verification change (tests/e2e): five new reported steps drive the installed, versioned `forgel-code` in a real X11 terminal with input delivered as the terminal's own key and paste events — the turn's action drawn while it runs, the detailed view opened with the whole target of that action on screen, the return to the ordinary view with the conversation and prompt still usable and the next turn completed, a line corrected in place (caret moved, characters removed and inserted) arriving at the engine exactly as edited, and a three-line message edited on more than one line arriving whole with its breaks in order. Each step states its expected outcome and records the screen and what the engine received. A held answer keeps the entry live while the view is read and toggled; the fixture gained the long action target. Every pre-existing step is unchanged, nothing is skipped, and one red step still fails the run. The e2e README lists the new steps.

Tested: `python3 -m unittest discover -s tests` (1054 tests, OK) and `python3 tests/e2e/run_client_terminal_e2e.py` (every step PASS, run green, including the three detailed-view steps and both editing steps).

## Files Changed

- `src/forgel/client_cli.py`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/terminal_driver.py`
- `tests/test_client.py`

## Commands

- `["find", "tests", "-maxdepth", "2", "-type", "f"]` → exit 0
- `["ls", ".."]` → exit 0
- `["find", "../code/forgel_code", "-maxdepth", "2", "-type", "f", "-name", "*.py"]` → exit 0
- `["ls", "-la", ".venv/lib/python3.14/site-packages/forgel_code"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["grep", "-rn", "activity view", "docs/program/specs"]` → exit 0
- `["grep", "-rln", "Ctrl", "docs"]` → exit 0
- `["grep", "-no", "Ctrl[-+][A-Za-z0-9]*", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.transcript.jsonl"]` → exit 0
- `["grep", "-no", "detail[a-z]*", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.transcript.jsonl"]` → exit 0
- `["grep", "-rn", "action", "src/forgel/live.py"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["grep", "-rn", "on_step", "src/forgel"]` → exit 0
- `["grep", "-rn", "kind\": \"file_changes\"", "src/forgel/live.py"]` → exit 0
- `["grep", "-n", "observer", "src/forgel/agent.py"]` → exit 0
- `["grep", "-rn", "_step_taken", "src/forgel"]` → exit 0
- `["grep", "-n", "action", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["grep", "-n", "action\\|Observations\\|read_file", "tests/e2e/scripted_responder.py"]` → exit 0
- `["ls"]` → exit 0
- `["which", "Xvfb", "xterm"]` → exit 0
- `["grep", "-rn", "Ctrl", "README.md", "docs/engine-behaviour.md", "docs/program/decisions.md"]` → exit 0
- `["grep", "-rn", "toggle\\|expand", "tests/e2e"]` → exit 0
- `["grep", "-rln", "forgel-code", "docs"]` → exit 0
- `["grep", "-n", "Ctrl+O\\|detail\\|expand", "docs/program/agent/20261203120319_confine-in-place-redrawing-to-the-line-b.md"]` → exit 0
- `["grep", "-n", "Ctrl+O\\|detail\\|expand\\|arrow\\|Left", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.md"]` → exit 0
- `["grep", "-n", "Ctrl", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.md"]` → exit 0
- `["grep", "-rn", "read_file", "docs/program/agent/20261201123012_show-the-agent-s-actions-and-tool-calls-.review.md"]` → exit 1
- `["grep", "-rn", "ACTION_", "docs/program/agent/20261201123012_show-the-agent-s-actions-and-tool-calls-.md"]` → exit 0
- `["grep", "-n", "expanded", "docs/program/agent/20261201123012_show-the-agent-s-actions-and-tool-calls-.transcript.jsonl"]` → exit 0
- `["grep", "-rn", "action_outcome_done", "docs/program/agent"]` → exit 0
- `["grep", "-rn", "\\\"action_target\\\"", "docs/program/agent"]` → exit 1
- `["grep", "-rho", "action_outcome_[a-z_]*[\"']: [\"'][^\"']*", "docs/program/agent"]` → exit 1
- `["grep", "-rho", "action_target[^,}]*", "docs/program/agent"]` → exit 0
- `["grep", "-rho", "action_done[^,}]*", "docs/program/agent"]` → exit 1
- `["grep", "-rho", "action_outcome[^,}]*", "docs/program/agent"]` → exit 0
- `["grep", "-rho", "\\\"result\\\": {[^}]*}", "docs/program/agent"]` → exit 0
- `["grep", "-n", "step\\|stream\\|answerable\\|_answer_stream", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-rn", "STEP\\|event.*step", "src/forgel/agent.py"]` → exit 1
- `["grep", "-n", "def emit\\|def write\\|on_text\\|on_step\\|stream", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-n", "more message\\|waiting for the engine\\|accepted", "src/forgel/live.py"]` → exit 0
- `["grep", "-rho", "forgel live[^\\\"']*", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.md"]` → exit 1
- `["grep", "-rho", "forgel live[^\\\"']*", "docs/program/agent/20261203111750_keep-diffs-and-the-in-session-decision-r.md"]` → exit 2
- `["grep", "-rho", "forgel live[^\\\\\\\"']\\{0,40\\}", "docs/program/agent/20261203111750_keep-diffs-and-the-in-session-decision-r.transcript.jsonl"]` → exit 2
- `["ls", "docs/program/agent"]` → exit 0
- `["grep", "-n", "action-details\\|toggle\\|detail\\|Ctrl", "docs/program/agent/20261203120319_confine-in-place-redrawing-to-the-line-b.md"]` → exit 0
- `["grep", "-n", "## Summary", "docs/program/agent/20261203120319_confine-in-place-redrawing-to-the-line-b.md"]` → exit 0
- `["grep", "-rho", "\\\"(home|end|up|down|left|right)\\\": \\\"[a-z-]*\\\"", "docs/program/agent"]` → exit 1
- `["grep", "-rho", "KEY_[A-Z_]* = \\\"[a-z-]*\\\"", "docs/program/agent"]` → exit 1
- `["grep", "-rn", "Home", "docs/program/agent/20261201000618_compose-messages-with-full-keyboard-edit.md"]` → exit 2
- `["grep", "-rln", "Home end\\|home\\|line start", "docs/program/agent"]` → exit 0
- `["grep", "-n", "Home\\|End\\|Ctrl", "docs/program/agent/20261201123012_open-a-keyboard-driven-interactive-termi.md"]` → exit 0
- `["grep", "-rho", "((LEFT|RIGHT|UP|DOWN|HOME|END|BACKSPACE|DELETE)[A-Z_]* = \\\"[a-z-]*\\\")", "docs/program/agent"]` → exit 1
- `["grep", "-rho", "name == \\\"(left|right|up|down|home|end|backspace|delete)\\\"", "docs/program/agent"]` → exit 1
- `["grep", "-rho", "\"home\"[^,)]*", "docs/program/agent/20261201123012_open-a-keyboard-driven-interactive-termi.transcript.jsonl"]` → exit 1
- `["grep", "-rho", "\"end\"[^,)]*", "docs/program/agent/20261201123012_open-a-keyboard-driven-interactive-termi.transcript.jsonl"]` → exit 1
- `["grep", "-n", "live", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.md"]` → exit 0
- `["grep", "-rn", "\"event\"", "src/forgel/client_cli.py", "src/forgel/agent.py", "src/forgel/live.py"]` → exit 0
- `["grep", "-rn", "def emit", "src/forgel"]` → exit 0
- `["grep", "-n", "write(\\|emit(", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-rn", "say --json", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.review.md", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.qa.md"]` → exit 1
- `["grep", "-rn", "action\\|step", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.review.md"]` → exit 0
- `["grep", "-n", "say\\|live\\|stream", "src/forgel/cli.py"]` → exit 0
- `["grep", "-n", "add_parser\\|set_defaults", "src/forgel/client_cli.py"]` → exit 1
- `["grep", "-rn", "client_cli", "src/forgel/cli.py"]` → exit 1
- `["grep", "-n", "live\\|say", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-n", "def build(", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.transcript.jsonl"]` → exit 0
- `["grep", "-n", "-A", "18", "def _step_target", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "# -- ", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/terminal_driver.py"]` → exit 0
- `["python3", "-c", "import Xlib; print(Xlib.__version__)"]` → exit 0
- `["python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 124
- `["python3", "-m", "forgel", "version", "--json"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "forgel", "version", "--json"]` → exit 0
- `["grep", "-rln", "could not confirm the engine", "docs/program/agent"]` → exit 0
- `["grep", "-no", ".\\{0,300\\}could not confirm the engine.\\{0,500\\}", "docs/program/agent/20261124152248_check-the-engine-version-at-client-start.transcript.jsonl"]` → exit 2
- `["grep", "-n", "version", "docs/program/agent/20261124152248_check-the-engine-version-at-client-start.md"]` → exit 0
- `["python3", "-m", "forgel", "version", "--json", "--home", "/tmp/forgel-probe"]` → exit 0
- `["python3", "-m", "forgel", "--version"]` → exit 0
- `["grep", "-rn", "-A", "6", "version --json\\|\"kind\": \"version\"", "docs/engine-behaviour.md", "README.md"]` → exit 0
- `["grep", "-rn", "version", "src/forgel/engine_version.py"]` → exit 0
- `["grep", "-n", "def supported", "docs/program/agent/20261124152248_check-the-engine-version-at-client-start.transcript.jsonl"]` → exit 0
- `["grep", "-n", "class Engine", "docs/program/agent/20261124152248_check-the-engine-version-at-client-start.transcript.jsonl"]` → exit 0
- `["grep", "-rln", "The answer names", "docs/program/agent"]` → exit 0
- `["grep", "-rn", "The answer names", "docs/program/agent/20261202104018_release-audit-on-an-engine-at-the-declar.md", "docs/program/agent/20261202055601_release-audit-launching-the-installed-te.md"]` → exit 1
- `["grep", "-rn", "confirm", "docs/program/agent/20261202104018_release-audit-on-an-engine-at-the-declar.md"]` → exit 0
- `["grep", "-rln", "def reported_version", "docs/program/agent"]` → exit 0
- `["grep", "-n", "The answer names", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.transcript.jsonl"]` → exit 1
- `["grep", "-n", "def reported_version", "docs/program/agent/20261204170825_release-audit-a-user-who-opens-the-detai.transcript.jsonl"]` → exit 0
- `["python3", "-m", "forgel", "version", "--json", "--json"]` → exit 0
- `["python3", "-c", "import sys; print(sys.version); print(sys.executable)"]` → exit 0
- `["grep", "-n", "The answer names", "docs/program/agent/20261203120319_echo-typed-characters-immediately.transcript.jsonl"]` → exit 0
- `["grep", "-n", "version", "pyproject.toml"]` → exit 0
- `["grep", "-rn", "0.3.0-alpha.1", "docs/program/releases"]` → exit 1
- `["grep", "-rn", "0.3.0-alpha.1", "CHANGELOG.md"]` → exit 1
- `["grep", "-rn", "alpha", "docs/install.md", "README.md", "docs/program/releases/20261202180122204305_forgel-code-usable-terminal-session-and-real-ter/plan.md"]` → exit 0
- `["grep", "-n", "unconfirmed_message(found)", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.transcript.jsonl"]` → exit 0
- `["grep", "-rn", "0.3.0", "docs/program/releases/20261202180122204305_forgel-code-usable-terminal-session-and-real-ter/plan.md"]` → exit 0
- `["ls", "-la", "pyproject.toml", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-rln", "internal alpha", "docs/program/specs"]` → exit 1
- `["ls", "-la", "docs/program/specs", "docs/program/tasks"]` → exit 0
- `["grep", "-n", "0.3.0\\|0.2.0\\|version", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.qa.md"]` → exit 1
- `["grep", "-n", "0.3.0-alpha\\|engine.*version\\|minimum", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.md"]` → exit 0
- `["grep", "-n", "terminal", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.qa.md"]` → exit 0
- `["grep", "-n", "CLIENT TERMINAL", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.qa.md"]` → exit 1
- `["grep", "-no", "0\\.[23]\\.0[^\\\\\\\" ]*", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.transcript.jsonl"]` → exit 0
- `["grep", "-n", "-A", "8", "registry_path:templates_path\\|registry_path:", "src/forgel/config.py"]` → exit 0
- `["grep", "-rn", "registry_path", "src/forgel/entry.py", "src/forgel/cli.py", "src/forgel/config.py"]` → exit 0
- `["grep", "-n", "tmp", ".gitignore"]` → exit 0
- `["mkdir", "-p", "tmp/engine-final"]` → exit 0
- `["cp", "-R", "src", "tmp/engine-final/src"]` → exit 0
- `["cp", "pyproject.toml", "tmp/engine-final/pyproject.toml"]` → exit 0
- `["cp", "-R", "registry", "tmp/engine-final/registry"]` → exit 0
- `["cp", "-R", "jurisdiction", "tmp/engine-final/jurisdiction"]` → exit 0
- `["env", "PYTHONPATH=tmp/engine-final/src", "python3", "-m", "forgel", "version", "--json"]` → exit 0
- `["python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 124
- `["grep", "-n", "stream.Runner", "docs/program/agent/20261203120319_gate-the-client-on-a-real-terminal-end-t.transcript.jsonl"]` → exit 0
- `["grep", "-rln", "forgel_code/stream.py", "docs/program/agent"]` → exit 0
- `["grep", "-n", "ACTION = \\|TEXT = \\|PROPOSAL = \\|def parse_event\\|def event(", "docs/program/agent/20261201123012_show-the-agent-s-actions-and-tool-calls-.transcript.jsonl"]` → exit 0
- `["grep", "-n", "def classify\\|ACTION\\b", "docs/program/agent/20261201123012_show-proposed-file-changes-as-diffs-and-.transcript.jsonl"]` → exit 0
- `["grep", "-n", "ACTION_NAME_FIELDS\\|ACTION_STATE_FIELDS\\|STARTED_STATES\\|\\\"step\\\"", "docs/program/agent/20261201123012_show-proposed-file-changes-as-diffs-and-.transcript.jsonl"]` → exit 0
- `["grep", "-n", "step", "docs/program/agent/20261201123012_show-the-agent-s-actions-and-tool-calls-.md"]` → exit 0
- `["grep", "-rho", "ACTION_NAME_FIELDS = [^\\n]*", "docs/program/agent"]` → exit 0
- `["grep", "-rho", "ACTION_STATE_FIELDS = [^\\n]*", "docs/program/agent"]` → exit 0
- `["grep", "-A", "8", "ACTION_NAME_FIELDS = (", "docs/program/agent/20261201123012_show-proposed-file-changes-as-diffs-and-.transcript.jsonl"]` → exit 0
- `["grep", "-n", "say", "tests/test_client.py"]` → exit 0
- `["grep", "-n", "classify\\|def handle_outcome", "src/forgel/outcome.py", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "-A", "40", "def _message_outcome", "src/forgel/outcome.py"]` → exit 0
- `["grep", "-rn", "model-script", "src/forgel"]` → exit 0
- `["grep", "-n", "-A", "30", "class ScriptedModelClient", "src/forgel/model.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "-v"]` → exit 0
- `["rm", "-rf", "tmp/engine-final/src"]` → exit 0
- `["cp", "-R", "src", "tmp/engine-final/src"]` → exit 0
- `["python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "py_compile", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/terminal_driver.py", "src/forgel/client_cli.py", "tests/test_client.py"]` → exit 0
- `["python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "py_compile", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/terminal_driver.py"]` → exit 0
- `["python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-rn", "\"say\"", "tests"]` → exit 0
- `["grep", "-rn", "say --json\\|'say', '--json'\\|\"say\", \"--json\"", "tests", "src"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "tests.test_proposed_changes", "tests.test_live", "tests.test_integration"]` → exit 0
- `["rm", "-rf", "tmp/engine-final"]` → exit 0
- `["env", "FORGEL_MODEL_MODE=script", "PYTHONPATH=src", "python3", "tests/e2e/run_client_e2e.py"]` → exit 1
- `["grep", "-rn", "DETAIL_", "tests/e2e"]` → exit 1
- `["grep", "-rn", "engine-final", "tests", "src"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/terminal_driver.py", "src/forgel/client_cli.py", "tests/test_client.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--short", "--untracked-files=all"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "src/forgel/client_cli.py"]` → exit 0
- `["git", "diff", "tests/e2e/terminal_driver.py"]` → exit 0
- `["git", "diff", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["git", "diff", "tests/e2e/README.md", "tests/test_client.py"]` → exit 0
- `["python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["git", "status", "--short", "--untracked-files=all", "--", "tmp"]` → exit 0
- `["grep", "-rn", "engine-final", "tests", "src", "tests/e2e/README.md"]` → exit 1
- `["grep", "-rn", "exactly one JSON", "docs", "README.md", "INTERNAL.md"]` → exit 0
- `["grep", "-rn", "--include=*.md", "-e", "one JSON object", "docs/engine-behaviour.md", "docs/install.md", "README.md", "INTERNAL.md", "src/forgel"]` → exit 0
- `["grep", "-n", "install\\|source\\|forgel-code\\|launcher", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-n", "-A", "12", "def _add\\|def wait_for\\|def run_gate", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/terminal_driver.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
[agent] 20261205133312_inspect-and-finish: context handoff to session 2 (~8854/3072 tokens)
[agent] 20261205133318_record-the-handoff: context handoff to session 2 (~5095/3072 tokens)
[agent] 20261205133318_record-the-handoff: context handoff to session 3 (~9370/3072 tokens)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[github] GitHub API is unreachable; the branch is pushed without pull-request checks
[github] demo-237e37ca: no API credentials (no usable GitHub credentials; GitHub App is not configured; no PAT; no GitHub CLI session); pushing the branch without a pull request
...................................................................................error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpde4rxih_/model-script.json does not exist
.....[spec] task 1/1: writing
[plan] client-791e3446: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
.....................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................[spec] task 1/1: writing
[plan] proposals-ca299d6f: 1 task(s) recorded and queued
...........................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 1054 tests in 1660.894s

OK

```

## Actions

- bash: git status --short 2>/dev/null | head -50; echo ---; git log --oneline -5 2>/dev/null — See the current uncommitted state of the task files
- bash: cd /Users/okalistratov/Documents/sites/metaharness && python3 -m unittest discover -s tests 2>&1 | tail -20 — Run the repository test gate to see the current state
- run: ['git', 'status', '--short'] — See the working tree state of the task files
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate to check the current state
- run: ['git', 'status', '--short', '--untracked-files=all'] — Check for untracked temp files left by the previous attempt
- run: ['git', 'diff', '--stat'] — Size of the task diff
- run: ['git', 'diff', 'src/forgel/client_cli.py'] — Review the product change
- run: ['git', 'diff', 'tests/e2e/terminal_driver.py'] — Review the driver change
- run: ['git', 'diff', 'tests/e2e/run_client_terminal_e2e.py'] — Review the e2e verification change
- run: ['git', 'diff', 'tests/e2e/README.md', 'tests/test_client.py'] — Review documentation and unit test changes
- run: ['python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the real-terminal end-to-end verification this task extends
- run: ['git', 'status', '--short', '--untracked-files=all', '--', 'tmp'] — Confirm no leftover temporary engine copy remains
- run: ['grep', '-rn', 'engine-final', 'tests', 'src', 'tests/e2e/README.md'] — Confirm no reference to the temporary engine copy remains
- run: ['grep', '-rn', 'exactly one JSON', 'docs', 'README.md', 'INTERNAL.md'] — Check user documentation for the previous single-object claim
- run: ['grep', '-rn', '--include=*.md', '-e', 'one JSON object', 'docs/engine-behaviour.md', 'docs/install.md', 'README.md', 'INTERNAL.md', 'src/forgel'] — Check docs for a single-object contract for the say command
- read_file: README.md — Read the README statement about machine output
- run: ['grep', '-n', 'install\\|source\\|forgel-code\\|launcher', 'tests/e2e/run_client_terminal_e2e.py'] — Understand where the installed client comes from in the e2e
- run: ['grep', '-n', '-A', '12', 'def _add\\|def wait_for\\|def run_gate', 'tests/e2e/run_client_terminal_e2e.py', 'tests/e2e/terminal_driver.py'] — Check how a failing step is reported and whether a timeout aborts the run
- read_file: tests/e2e/terminal_driver.py — See what wait_for does on timeout
- read_file: tests/e2e/run_client_terminal_e2e.py — See run_gate exception handling and step reporting
- read_file: src/forgel/client_cli.py — Confirm the streamed-request condition and event wiring in say
