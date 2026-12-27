# Task Spec: Prove the installed client on the SDK path in the real-terminal end-to-end run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove the installed client on the SDK path in the real-terminal end-to-end run |
| Project | — |
| Task | `20261226223742_prove-the-installed-client-on-the-sdk-pa` |
| Plan | `20261226213635_forgel-code-in-its-existing-repository-c` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-27T05:45:22+00:00 |
| Source | Plan `20261226213635_forgel-code-in-its-existing-repository-c` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release moved Forgel Code onto the project's client library over the daemon's documented contract, and the product still needs proof that the installed client behaves exactly as before in a real terminal against a real running daemon, with the engine's own command-line interface used only for the daemon's life cycle and the engine's version report. That proof cannot be green with the client delivered for this release: with a project active the answer text the daemon streams carries no attribution to the project and the client shows none of it; a command the client forwards to the daemon comes back in a form the client cannot read and is reported as a failure; and a request that turns into an action hides its answer when the reported progress held no visible text. All three are the daemon's side of the contract the client relies on, so they belong in this repository.

**Outcome:** The project's declared real-terminal end-to-end check installs the client delivered for this release together with the project's real client library and drives that installed client on a real interactive terminal against a real running daemon of the engine over the daemon's documented contract, and it finishes green with every scenario it declares proving the same behaviour as before. On that path the daemon attributes the answer text it streams to the project the request belongs to, answers a forwarded command in a form the client reports, and still shows the answer of a request that became an action, while the unfiltered no-project mode is unchanged. Every use of the engine's own command-line interface made on behalf of the client is recorded and judged per scenario: only the local daemon's life cycle and the engine's version report are allowed, and any client operation that falls back to the engine's command line fails the scenario and the run, naming the offending use. Every scenario has a deterministic, reliably verifiable outcome and starts from freshly reset state, so running it alone, repeatedly or in another order gives the same result, with a reset whose cost stays proportionate to what it protects.

## Product Intent

Forgel Code is the product's real interactive terminal client and it now works through the project's client library over the daemon's documented contract; clients no longer depend on the engine's command line or its text output, while the daemon's own life cycle stays a direct command-line operation. The daemon's contract must therefore carry everything the client needs to show the owner what was shown before: which project a message belongs to, a readable answer for a forwarded command, and the answer of a request that became an action. The product is proven only when the real client, installed as the owner installs it, is exercised on a real terminal against a real daemon and the proof fails loudly on any fallback to the old path or any regression in behaviour.

## User Experience

The owner installs Forgel Code as shipped, starts it in a real terminal and works with a running daemon: messages are sent, answers appear while they are written and after they end, questions are asked and answered in every form, a request in flight is interrupted, both project modes behave as before, entries begun with a slash show their suggestions, are picked or typed by hand, and show their answers or their failures with the stated reason; screen regions, work state, the bounded startup history, line editing, scrolling and resize behave as before, and the owner accepts a finished task or sends it back with a reason. Behind the scenes the client never uses the engine's command-line interface for a client operation — only to start, stop or report the local daemon and to read the engine's version — and the proof turns red the moment a client operation falls back to the old path or any of these behaviours regresses.

## Roadmap

—

## Goals

- Prove the installed client delivered for this release behaves exactly as before on the new path in a real interactive terminal against a real running daemon.
- Supply the daemon's side of the contract the delivered client needs: the project its answer text belongs to, a readable answer for a forwarded command, and the answer of a request that became an action.
- Keep the engine's command line out of client operations: it serves only the local daemon's life cycle and the engine's version report, and any fallback fails the check.
- Keep every scenario deterministic, order-independent and freshly reset, and refuse stand-ins.

## Non-Goals

- Changing the client repository or the client library repository; the client delivered for this release is used unmodified.
- Changing the engine's own command-line interface or its human-readable output; the daemon's life cycle stays a direct command-line operation and the engine's command line stays the engine's own interface.
- New client features, new screens, new slash entries or any behaviour the client does not have today.
- Remote access model changes, tokens or a transport change beyond what the daemon already serves.
- Any new repository, any new release of the client library, a Telegram bot or a web interface.
- Automated checks that read documentation files; correctness of documentation is established by reviewing the text.
- Removing, skipping or weakening any declared scenario to make the check green.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-047: Exactly two project modes — an explicitly set project, by command or from the folder, inside which only its messages are shown and everything is attributed to it, or no project where every daemon message is shown unfiltered. | Owner message, item 4 of the Forgel Code remarks |
| — | D-049: Entries begun with a slash show a suggestion list navigable by arrows and accepted with Enter, and hand-typing also works without breaking normal arrow and Enter behaviour. | Owner message, item 5 of the Forgel Code remarks |
| — | D-051/D-071: Real-terminal end-to-end verification remains mandatory, exercises the real client's terminal handling and must fail on a regression; stub or simulated input is not evidence. | Owner messages 2026-12-02 and the later remarks (D-019, D-020, D-041) |
| — | D-052: Project inheritance from the engine is dropped; when no project is set by folder or command the client shows every daemon message unfiltered. | Owner: «Вариант 1. Убираем старое решение D-038 и заменяем его новым…» |
| — | D-122/D-142: Every end-to-end scenario has a deterministic, verifiable outcome (change the criterion or remove the scenario with justification), and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Owner message recorded as the binding end-to-end rules |
| — | D-123/D-143: Automated tests that read documentation files are forbidden; correctness of documentation is established by reviewing the text. | Owner messages on removing the documentation test |
| — | D-118/D-127/D-139: The machine-readable command line is no longer the client's entry point; client operations go through the daemon's contract and the client library, and the engine's command line keeps the daemon's life-cycle operations. | Owner message, refactor request items 2 and 4 |
| — | D-112/D-138: The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon's contract. | Owner message, refactor request item 2 |
| — | D-125/D-114: Forgel Code is rewritten on the client library instead of using the engine's command line and parsing its output, keeping its current behaviour, and stays in its own repository. | Owner message, refactor request item 4 |
| — | D-119/D-128: Forgel Code lives in its own public repository in the same organisation as the engine and imports nothing from the engine. | Owner messages on separating the client into a second public repository |
| — | D-121/D-141: The engine may be changed when that is required to achieve the goal. | Owner message: «Да можешь менять движок в этом релизе если это требуется» |
| — | D-073/D-083: Pressing Enter in the client's input window sends the typed message, including after the task list was opened and shown empty. | Owner messages on the Enter failure |

## Functional Requirements

- **FR-1**: Package A — R1: The project's real-terminal end-to-end check installs the client delivered for this release together with the project's real client library and launches that installed client on a real interactive terminal against a real running daemon of the engine, reached only through the client library over the daemon's documented contract; a stand-in, copy or subset of the client, the library or the daemon is never accepted as evidence.
- **FR-2**: Package A — R2: Every scenario of that check keeps proving the same behaviour as before on the new path: messages and answers shown while they are written and after they end; agent questions and answers in every form (one option chosen, own text typed, several options chosen at once, a list of questions); interruption of a request in flight and continuing the session afterwards; both project modes; entries begun with a slash, their suggestions, and hand-typed entries; screen regions, work state, the bounded startup history, editing of multi-line and long lines, pasting, scrolling and resize behaviour; and the owner's decisions to accept a finished task and to send one back with a stated reason.
- **FR-3**: Package A — R3: Every scenario has a deterministic, reliably verifiable outcome and starts from freshly reset state, so running it alone, repeatedly or in another order yields the same result, and the cost of that reset stays proportionate to what it protects.
- **FR-4**: Package B — R4: While a session works on one project, the daemon attributes the answer text it streams for a request to the project the request belongs to, so the installed client shows the answer while it is written and after it ends with that project active; with no project active every daemon message still appears unfiltered, exactly as before.
- **FR-5**: Package B — R5: A command the installed client forwards to the daemon is answered in a form the client can report: a successful command shows its answer on the terminal, a failing command is reported as a failure with the daemon's stated reason, and the daemon never leaves the client with an answer it cannot read.
- **FR-6**: Package B — R6: When a request becomes an action, the request's answer still appears on the terminal after the action, including when the progress reported for that answer carried no visible text.
- **FR-7**: Package B — R7: The documented daemon contract states the project to which streamed answer text belongs and that a forwarded command receives a readable answer, so an author of another client can rely on both; its correctness is established by reviewing the text, not by an automated check.
- **FR-8**: Package C — R8: Every use of the engine's own command-line interface made on behalf of the client is recorded and judged for each scenario: only the local daemon's life cycle — starting it when none is running, stopping it and reporting its state — and the engine's own version report are allowed, and any other use, being a client operation that fell back to the engine's command line, fails the scenario and the check and is named.
- **FR-9**: Package C — R9: The judged uses show that one daemon the client started itself served the client's operations over the daemon's documented contract, that the engine was used only for the local daemon's life cycle and the version report, and that a substitute client, library, engine or daemon is refused rather than accepted.

## User Stories

- As the owner of Forgel I want the installed Forgel Code client to work on a real terminal against a real daemon exactly as it did before, so that I can trust the client after it moved onto the daemon's contract.
- As the owner I want the engine's command line to be used only to start, stop and report the local daemon and to read its version, so that a client silently falling back to the old path is caught immediately.
- As the owner I want the real-terminal check to fail when an answer, a forwarded entry or the answer of an action stops appearing, so that a regression never reaches a release.
- As an author of another daemon client I want the documented contract to state which project the streamed answer text belongs to and that a forwarded command receives a readable answer, so that I can build a client from the contract alone.

## Acceptance Criteria

- **AC-1**: Package A — AC1: The project's declared real-terminal end-to-end check is green on the installed client delivered for this release, exercising every scenario it declares, with the installed client, the real client library and a real running daemon.
- **AC-2**: Package A — AC2: Each scenario of that check shows the behaviour it proves today, including answers shown while written and after they end, forwarded slash entries with their suggestions, both project modes, questions and answers in every form, interruption, and the screen, work-state, history, editing, scrolling and resize behaviours.
- **AC-3**: Package A — AC3: Running the scenarios alone, repeatedly and in another order yields the same outcomes, and no scenario's outcome depends on the order in which the set runs.
- **AC-4**: Package B — AC4: With a project active, the answer text of a message sent from the installed client appears on the terminal while it is written and after it ends; with no project active every daemon message appears unfiltered.
- **AC-5**: Package B — AC5: A slash entry forwarded by the installed client shows its answer on the terminal, and a failing one is reported as a failure with the daemon's stated reason rather than as an unreadable answer.
- **AC-6**: Package B — AC6: A request that becomes an action still shows its answer on the terminal after the action.
- **AC-7**: Package B — AC7: Reviewing the documented daemon contract finds the project attribution of streamed answer text and the readable answer of a forwarded command stated, and finds no statement contradicting the behaviour proved in the real-terminal check.
- **AC-8**: Package C — AC8: The judgement of the recorded engine uses is green for the run of the delivered client, and turns red naming the use when a client operation runs the engine's command line instead of the daemon's contract.
- **AC-9**: Package C — AC9: The check fails and names which part is not the real one when the installed client, the client library or the daemon is replaced by a stand-in, copy or subset.

## Work Packages

### 1. The installed client proven on the new path in a real terminal
- Package A — R1: The project's real-terminal end-to-end check installs the client delivered for this release together with the project's real client library and launches that installed client on a real interactive terminal against a real running daemon of the engine, reached only through the client library over the daemon's documented contract; a stand-in, copy or subset of the client, the library or the daemon is never accepted as evidence.
- Package A — R2: Every scenario of that check keeps proving the same behaviour as before on the new path: messages and answers shown while they are written and after they end; agent questions and answers in every form (one option chosen, own text typed, several options chosen at once, a list of questions); interruption of a request in flight and continuing the session afterwards; both project modes; entries begun with a slash, their suggestions, and hand-typed entries; screen regions, work state, the bounded startup history, editing of multi-line and long lines, pasting, scrolling and resize behaviour; and the owner's decisions to accept a finished task and to send one back with a stated reason.
- Package A — R3: Every scenario has a deterministic, reliably verifiable outcome and starts from freshly reset state, so running it alone, repeatedly or in another order yields the same result, and the cost of that reset stays proportionate to what it protects.
- Package A — AC1: The project's declared real-terminal end-to-end check is green on the installed client delivered for this release, exercising every scenario it declares, with the installed client, the real client library and a real running daemon.
- Package A — AC2: Each scenario of that check shows the behaviour it proves today, including answers shown while written and after they end, forwarded slash entries with their suggestions, both project modes, questions and answers in every form, interruption, and the screen, work-state, history, editing, scrolling and resize behaviours.
- Package A — AC3: Running the scenarios alone, repeatedly and in another order yields the same outcomes, and no scenario's outcome depends on the order in which the set runs.

### 2. The daemon's side of the contract the delivered client relies on
- Package B — R4: While a session works on one project, the daemon attributes the answer text it streams for a request to the project the request belongs to, so the installed client shows the answer while it is written and after it ends with that project active; with no project active every daemon message still appears unfiltered, exactly as before.
- Package B — R5: A command the installed client forwards to the daemon is answered in a form the client can report: a successful command shows its answer on the terminal, a failing command is reported as a failure with the daemon's stated reason, and the daemon never leaves the client with an answer it cannot read.
- Package B — R6: When a request becomes an action, the request's answer still appears on the terminal after the action, including when the progress reported for that answer carried no visible text.
- Package B — R7: The documented daemon contract states the project to which streamed answer text belongs and that a forwarded command receives a readable answer, so an author of another client can rely on both; its correctness is established by reviewing the text, not by an automated check.
- Package B — AC4: With a project active, the answer text of a message sent from the installed client appears on the terminal while it is written and after it ends; with no project active every daemon message appears unfiltered.
- Package B — AC5: A slash entry forwarded by the installed client shows its answer on the terminal, and a failing one is reported as a failure with the daemon's stated reason rather than as an unreadable answer.
- Package B — AC6: A request that becomes an action still shows its answer on the terminal after the action.
- Package B — AC7: Reviewing the documented daemon contract finds the project attribution of streamed answer text and the readable answer of a forwarded command stated, and finds no statement contradicting the behaviour proved in the real-terminal check.

### 3. The engine's command line used only for the daemon's life cycle and the version report
- Package C — R8: Every use of the engine's own command-line interface made on behalf of the client is recorded and judged for each scenario: only the local daemon's life cycle — starting it when none is running, stopping it and reporting its state — and the engine's own version report are allowed, and any other use, being a client operation that fell back to the engine's command line, fails the scenario and the check and is named.
- Package C — R9: The judged uses show that one daemon the client started itself served the client's operations over the daemon's documented contract, that the engine was used only for the local daemon's life cycle and the version report, and that a substitute client, library, engine or daemon is refused rather than accepted.
- Package C — AC8: The judgement of the recorded engine uses is green for the run of the delivered client, and turns red naming the use when a client operation runs the engine's command line instead of the daemon's contract.
- Package C — AC9: The check fails and names which part is not the real one when the installed client, the client library or the daemon is replaced by a stand-in, copy or subset.

## End-to-end Scope

—

## Scope Boundaries

- The project's declared real-terminal end-to-end check of the installed client, installed together with the project's real client library and driven on a real terminal against a real running daemon over the daemon's documented contract.
- Every existing scenario of that check continuing to prove the same behaviour on the new path.
- The daemon's side of the contract the delivered client relies on: attribution of streamed answer text to the project of the request, a readable answer for a forwarded command, and the answer of a request that became an action.
- Recording and judging, per scenario, every use of the engine's own command-line interface made on behalf of the client.
- Deterministic scenario outcomes and freshly reset state between scenarios or related groups.
- The documented daemon contract stating the attribution the daemon now carries, accepted by reviewing the text.
- Changing the client repository or the client library repository; the client delivered for this release is used unmodified.
- Changing the engine's own command-line interface or its human-readable output; the daemon's life cycle stays a direct command-line operation and the engine's command line stays the engine's own interface.
- New client features, new screens, new slash entries or any behaviour the client does not have today.
- Remote access model changes, tokens or a transport change beyond what the daemon already serves.
- Any new repository, any new release of the client library, a Telegram bot or a web interface.
- Automated checks that read documentation files; correctness of documentation is established by reviewing the text.
- Removing, skipping or weakening any declared scenario to make the check green.

## Risks

- The three behaviours that make the delivered client unusable on the new path can also be fixed inside the client repository; this task fixes the daemon's side. If the audit prefers the client-side correction, the client task of this release owns it and this task's proof must be re-judged against that choice.
- Attributing streamed answer text to the project must not leak messages between projects or change the unfiltered no-project mode; a mistake breaks the project-mode scenarios that already pass.
- Answering a forwarded command in a readable form may change what the recorded behaviour baseline of the engine's command-line surface expects; those expectations must be updated deliberately rather than relaxed.
- The real-terminal check is long and depends on a real terminal capability; nondeterminism or an over-expensive reset would make it flaky, which the deterministic-outcome and reset rules forbid.
- A check that passes by accepting a stand-in client, library or daemon would hide a regression; the check must refuse any substitute.
- Progress that carries no visible text is easy to reintroduce; the scenario must keep proving that the answer of a request that became an action appears on the terminal.

## Open Questions

- None.

## Assumptions

- The real-terminal check is declared as a whole unit because every one of its scenarios exercises the installed client's path and the change to the daemon's side of the contract reaches every scenario that sends a message or a forwarded command.
- The client repository and the client library repository are integral parts of the product mounted by the end-to-end environment; they are not external dependencies, and this task does not modify them.
- The real-terminal check already installs the client and the library, records the engine's command-line uses and judges them per scenario; this task makes the delivered client behave on that path and proves the check green.
- The daemon already reaches same-machine clients over the documented contract without user configuration; that access model is unchanged by this task.
- Attributing streamed answer text to the project, answering a forwarded command in a readable form and showing an action's answer are additive to the documented contract: existing operations, results, errors and versioning stay compatible for the client library and other clients.
- The engine's own command line keeps its current human-readable output and its documented behaviour; only the daemon's answer to the client changes.
- The client's filtering rule stays as the owner decided: with a project active only that project's messages appear, with no project every message appears unfiltered.

## Related Documents

- docs/daemon-api.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — first version: declared the real-terminal check on the installed client over the daemon's contract with every existing scenario green and engine command-line use limited to the daemon's life cycle and the version report.
- 2.0.0 — respecified after the review defect: the previous version required green answer, command and action-answer scenarios on the client delivered for this release while excluding both client and engine changes, which was unachievable in this repository. Engine changes are now in scope, the daemon's side of the contract the delivered client needs is stated as requirements, the client and client-library repositories stay out of scope.
- 3.0.0 — requirements and acceptance grouped into three work packages with integer indices of at most four acceptance criteria each; every command, path, tool and environment detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; the documented contract's acceptance is review of its text only.
