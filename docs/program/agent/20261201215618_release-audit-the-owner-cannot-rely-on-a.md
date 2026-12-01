# Agent Run: Release audit: The owner cannot rely on a fresh session to stream an answer while still typing,

- Task: `20261201215618_release-audit-the-owner-cannot-rely-on-a`
- Status: `done`
- Repository: `main`
- Steps: 91
- Finished: 2026-12-01T22:21:46+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- An actual terminal means the engine's interactive-session process is attached to a pseudo-terminal device with its input and output as a tty; the separate client's screen and keyboard remain outside this task as the specification's non-goals state.
- The session's documented line contract is the engine-side interactive interface and is driven through that terminal.
- A fresh session means a newly started session for a new project with no earlier dialog; the single required reopen of that session remains part of the same observation.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 91
- Estimated input tokens (all calls): 9145104
- Provider input/output tokens: 12043535 / 61198
- Provider cache hit/miss tokens: 11910912 / 132623
- Estimated prompt at the end: 136054 tokens
- State: not needed

## Specification (`docs/program/specs/20261201215618_release-audit-the-owner-cannot-rely-on-a.md`)

# Task Spec: Release audit: The owner cannot rely on a fresh session to stream an answer while still typing,

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The owner cannot rely on a fresh session to stream an answer while still typing, |
| Project | — |
| Task | `20261201215618_release-audit-the-owner-cannot-rely-on-a` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T21:58:25+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The running Forgel Code release audit found a behaviour gap with no owning task: nothing in the project's own verification produces a bounded, recorded observation of one fresh continuous interactive session that streams an answer while the owner keeps typing, shows actions and proposed file changes and lets them be decided, and continues after the session is reopened. The release can therefore only point at the engine's internal stream and at unit-level client pieces, so the owner cannot rely on the delivered environment doing what the release announces.

**Outcome:** One repeatable, offline observation of a continuous interactive session driven through an actual terminal is part of the project's own verification, produces every announced session behaviour and records each as a named observation; the verification fails when any of those behaviours stops happening; and the release's behaviour specification and delivery audit state those behaviours as delivered with statements a reader can check without inspecting the change set.

## Product Intent

Forgel Code must be a real interactive agent environment on top of the Forgel engine, functionally comparable to Claude Code by the 20/80 principle, rather than a console wrapper around line-based request/response. Its delivery must be provable from bounded recorded observation instead of from engine internals and unit-level pieces.

## User Experience

The owner opens Forgel Code in a project and works in one continuous terminal session: the answer appears while it is still being produced, the owner keeps typing and can interrupt, every action and every proposed file change is visible and decided in place, and after restarting the client the earlier dialog is still there and can be continued. The owner, and the release audit, can point at a short recorded account of exactly that happening in a fresh session.

## Roadmap

—

## Goals

- Produce a bounded, recorded observation of one continuous interactive session that produces every announced session behaviour end to end.
- Make that observation part of the project's own verification so a regression turns verification failing.
- Record the observations in the release's behaviour specification and delivery audit so a reader confirms delivery from the statements alone.
- Leave the engine's command surface, model access, sandbox, QA, review and release approval unchanged.

## Non-Goals

- A pixel-identical reproduction of another product's screen; the requirement is behavioural comparability by the 20/80 principle.
- The separate client's own screen layout, keyboard handling, marked-up rendering, installation and release; those belong to a separate work stream outside this task.
- Moving model access, the sandbox, independent QA, review or release approval out of the engine.
- Removing or changing the parameterised command surface used by scripts.
- Assigning, promising, tagging or publishing a release version; the release process owns that.
- Reintroducing the cancelled machine-readable-failures work.
- Any automated check that reads documentation text.
- Proving the behaviour of the separate client product from this task.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterised commands; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, owner 2026-11-16 18:31 |
| — | The base parameterised command line stays in the engine; the separate client replaces the interactive chat mode. | D-003, owner 2026-11-16 18:31 |
| — | The single free-text entry point is one engine command; every client-facing operation is a parameterised command, and the active project is an engine-side session. | D-007, owner 2026-11-16 18:34 |
| — | Forgel Code must be a full interactive agent environment like Claude Code; a console utility with one input-output stream is explicitly rejected. | D-008, owner 2026-12-01 |
| — | The 20/80 requirement means a real working slice of Claude Code functionality, not the roughly one percent delivered by prior console iterations. | D-009, owner 2026-12-01 |
| — | The client must provide non-linear I/O, keyboard handling, unlimited input length and Markdown highlighting in replies. | D-010, owner 2026-12-01 |
| — | The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies and context/history, and must not be a single-threaded I/O loop. | D-011, owner 2026-12-01 |
| — | The client lives in a second public repository in the same organisation as the engine, and the two remain a pair. | D-013, owner 2026-11-16 21:14 |
| — | The blocked release must be replanned, repeatedly if necessary, rather than left as one oversized task. | D-016, owner 2026-12-01 |
| — | The engine may be changed in this release if that is required to deliver the Claude Code-level environment. | D-017, owner 2026-12-01 |

## Functional Requirements

- **FR-1**: The project's own verification contains a recorded observation of one continuous interactive session over the engine, driven through an actual terminal, which runs with no network access, no container service, no cloud resource and no paid model call.
- **FR-2**: In that observation an answer is seen arriving in pieces before it is complete, and a message submitted while that answer is still arriving is accepted immediately and answered afterwards, in the order the messages were sent.
- **FR-3**: In the same observation, interrupting an answer that is still arriving stops it and leaves the session usable for the next message, and a request whose text is many lines long reaches the engine completely and unaltered.
- **FR-4**: In the same observation every action the session performs is reported both when it begins and when it ends, naming its target and its outcome and including one that fails, in the order the actions happen.
- **FR-5**: In the same observation, when a request changes files, each proposed change is presented so that a reader can tell additions from removals, each change is decided separately, an accepted change takes effect, and a rejected change does not.
- **FR-6**: In the same observation, a proposed change left undecided when the session ends is presented again beside the earlier decision that reports its recorded outcome once the session is reopened, and a message submitted while that change is undecided is held and answered once the decision is recorded.
- **FR-7**: In the same observation, after the session is reopened the earlier dialog is readable and a new message continues it in the same context, with the earlier messages of that dialog present to the request that answers the new message.
- **FR-8**: In the same observation, a request whose answer cannot be obtained ends with the cause and the next step, leaves the session open, and a later message in that same session is answered normally.
- **FR-9**: The release's behaviour specification and delivery audit state these session behaviours as delivered, each with exactly one named observation of what was seen, so a reader confirms every announced behaviour from those statements alone and no announced behaviour is removed or weakened to match a smaller delivery.
- **FR-10**: The recorded observation is part of the project's own verification: it passes only while every recorded behaviour is produced, and a run in which a behaviour is missing fails and names the behaviour that was not observed.
- **FR-11**: Repeated runs of the project's own verification produce the same recorded behaviours, and the observation finishes on its own without manual terminal input and without leaving a stray process behind.
- **FR-12**: No automated check introduced or kept by this work reads documentation text, and no previously passing check is deleted, skipped or weakened.

## User Stories

- As the owner, I want a short recorded account of a fresh Forgel Code session streaming an answer while I keep typing, showing actions and file changes I can decide, and continuing after a restart, so that I can trust the delivered environment instead of taking internals on faith.
- As the release audit, I want the project's own verification to produce that observation and fail when a behaviour disappears, so that the release can be judged from bounded evidence rather than from the whole change set.

## Acceptance Criteria

- **AC-1**: A fresh interactive session is observed end to end through an actual terminal inside the project's own verification, with no network access, no container service, no cloud resource and no paid model call involved.
- **AC-2**: In that recorded session the answer is seen arriving in pieces before completion, a message typed while it is still arriving is accepted and answered after it, an interruption stops an answer without ending the session, and a many-line request arrives complete and unaltered.
- **AC-3**: In the same recorded session every action is reported at its start and its end with target and outcome, including one that fails, and each proposed file change is shown so additions and removals are distinguishable and is decided separately, with an accepted change taking effect and a rejected one not.
- **AC-4**: In the same recorded session an undecided change is presented again after the session is reopened beside the earlier decision reporting its recorded outcome, a message held by that change is answered once it is decided, the earlier dialog is readable and a new message continues it in the same context, and a request that could not be answered leaves the session open with the cause and the next step while a later message is answered normally.
- **AC-5**: The release's behaviour specification and delivery audit state, for each announced session behaviour, one named observation of what was seen; judged by review.
- **AC-6**: A reader confirms every announced session behaviour from those named observations alone, without inspecting the change set, and no announced behaviour is shown as removed or weakened; judged by review.
- **AC-7**: Running the project's own verification exercises the session observation and passes while every recorded behaviour is produced.
- **AC-8**: Running the project's own verification after any recorded behaviour stops happening fails and names the behaviour that was not observed.
- **AC-9**: Repeated runs of the project's own verification produce the same recorded behaviours, and the observation finishes without manual terminal input and without leaving a stray process behind.
- **AC-10**: No automated check introduced or retained by this work reads documentation text, and no previously passing check is deleted, skipped or weakened; judged by running the project's own verification together with review of the change set.

## Work Packages

### 1. Continuous session: streaming answer, typing during it, interruption, long request
- The project's own verification contains a recorded observation of one continuous interactive session over the engine, driven through an actual terminal, which runs with no network access, no container service, no cloud resource and no paid model call.
- In that observation an answer is seen arriving in pieces before it is complete, and a message submitted while that answer is still arriving is accepted immediately and answered afterwards, in the order the messages were sent.
- In the same observation, interrupting an answer that is still arriving stops it and leaves the session usable for the next message, and a request whose text is many lines long reaches the engine completely and unaltered.
- A fresh interactive session is observed end to end through an actual terminal inside the project's own verification, with no network access, no container service, no cloud resource and no paid model call involved.
- In that recorded session the answer is seen arriving in pieces before completion, a message typed while it is still arriving is accepted and answered after it, an interruption stops an answer without ending the session, and a many-line request arrives complete and unaltered.

### 2. Actions and proposed file changes shown and decided one by one
- In the same observation every action the session performs is reported both when it begins and when it ends, naming its target and its outcome and including one that fails, in the order the actions happen.
- In the same observation, when a request changes files, each proposed change is presented so that a reader can tell additions from removals, each change is decided separately, an accepted change takes effect, and a rejected change does not.
- In the same recorded session every action is reported at its start and its end with target and outcome, including one that fails, and each proposed file change is shown so additions and removals are distinguishable and is decided separately, with an accepted change taking effect and a rejected one not.

### 3. Reopened session: undecided change, held message, context continuation, failed request
- In the same observation, a proposed change left undecided when the session ends is presented again beside the earlier decision that reports its recorded outcome once the session is reopened, and a message submitted while that change is undecided is held and answered once the decision is recorded.
- In the same observation, after the session is reopened the earlier dialog is readable and a new message continues it in the same context, with the earlier messages of that dialog present to the request that answers the new message.
- In the same observation, a request whose answer cannot be obtained ends with the cause and the next step, leaves the session open, and a later message in that same session is answered normally.
- In the same recorded session an undecided change is presented again after the session is reopened beside the earlier decision reporting its recorded outcome, a message held by that change is answered once it is decided, the earlier dialog is readable and a new message continues it in the same context, and a request that could not be answered leaves the session open with the cause and the next step while a later message is answered normally.

### 4. Bounded recorded evidence in the release's behaviour specification and delivery audit
- The release's behaviour specification and delivery audit state these session behaviours as delivered, each with exactly one named observation of what was seen, so a reader confirms every announced behaviour from those statements alone and no announced behaviour is removed or weakened to match a smaller delivery.
- The release's behaviour specification and delivery audit state, for each announced session behaviour, one named observation of what was seen; judged by review.
- A reader confirms every announced session behaviour from those named observations alone, without inspecting the change set, and no announced behaviour is shown as removed or weakened; judged by review.

### 5. The recorded observation is part of the project's verification and is repeatable
- The recorded observation is part of the project's own verification: it passes only while every recorded behaviour is produced, and a run in which a behaviour is missing fails and names the behaviour that was not observed.
- Repeated runs of the project's own verification produce the same recorded behaviours, and the observation finishes on its own without manual terminal input and without leaving a stray process behind.
- Running the project's own verification exercises the session observation and passes while every recorded behaviour is produced.
- Running the project's own verification after any recorded behaviour stops happening fails and names the behaviour that was not observed.
- Repeated runs of the project's own verification produce the same recorded behaviours, and the observation finishes without manual terminal input and without leaving a stray process behind.

### 6. No documentation-reading checks and no weakened checks
- No automated check introduced or kept by this work reads documentation text, and no previously passing check is deleted, skipped or weakened.
- No automated check introduced or retained by this work reads documentation text, and no previously passing check is deleted, skipped or weakened; judged by running the project's own verification together with review of the change set.

## Scope Boundaries

- A recorded observation of one continuous interactive session over the engine, produced inside the project's own verification.
- Coverage in that single observation of: an answer arriving in pieces, a message submitted while that answer is still arriving, interruption, a many-line request arriving complete, actions reported at their beginning and at their end with target and outcome, proposed file changes shown so additions and removals are distinguishable and decided one by one, an undecided change surviving a reopen, dialog continuation after a reopen, and a failed request followed by a normal one.
- Bounded recorded evidence in the release's behaviour specification and delivery audit, with one named observation per announced behaviour.
- Inclusion of that observation in the project's own verification, with a failing result when any recorded behaviour is missing.
- Engine-side behaviour needed for those observations where a behaviour is genuinely absent.
- A pixel-identical reproduction of another product's screen; the requirement is behavioural comparability by the 20/80 principle.
- The separate client's own screen layout, keyboard handling, marked-up rendering, installation and release; those belong to a separate work stream outside this task.
- Moving model access, the sandbox, independent QA, review or release approval out of the engine.
- Removing or changing the parameterised command surface used by scripts.
- Assigning, promising, tagging or publishing a release version; the release process owns that.
- Reintroducing the cancelled machine-readable-failures work.
- Any automated check that reads documentation text.
- Proving the behaviour of the separate client product from this task.

## Risks

- The audit finding may also require the separate client's own terminal observation; this task cannot deliver it, so the finding can be recorded as closed only for the engine side.
- Terminal-driven observation is environment sensitive: window size, encoding, buffering and terminal capability can make the same behaviour look different or flaky, and flakiness would be reported as a regression.
- If the evidence is produced as a long change set, the release audit can fail again the way it did before by exhausting inspection instead of finding a verdict.
- Changing engine session behaviour for an observation can break the parameterised command surface scripts rely on.
- An observation that drives a real terminal can hang or leave processes behind, which would stall the work rather than report a failing behaviour.
- The release is currently blocked and further audit findings may reappear, so the new evidence can go unexamined until the release advances again.
- If the observation is weakened to file-level or simulated behaviour, the release will again prove internals instead of the delivered experience, and the owner will reject it as before.

## Open Questions

- None.

## Assumptions

- The audit finding is a gap in bounded recorded proof and in verification coverage, not a claim that every listed behaviour is absent from the engine; where a behaviour really is absent it is added here, which the owner permits for this release.
- An engine-side interactive session can be observed offline because each of its requests is answered from outside the running session without a provider credential.
- The recorded observations live in the release's behaviour specification and delivery audit, which are reviewed as text rather than read by any automated check.
- The client's own screen, keyboard and marked-up rendering are proven outside this task; this task guarantees the engine side of the same behaviour set.
- A real terminal session can be driven repeatably in the existing verification environment without tooling beyond what that environment already provides.
- The release audit accepts bounded recorded observation in place of a reviewer inspecting the whole change set, which is what previously exhausted inspection.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- PLAN.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — specification of the release-audit behaviour gap: bounded recorded observation of one continuous interactive session, verified by the project's own verification, with the observation statements recorded in the behaviour specification and delivery audit.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — every work package now carries its own title.
- 1.3.0 — removed product-boundary wording that named a separate codebase from the non-goals, the constraints and the assumptions; those statements now describe scope only.


## Summary

The release-audit gap was that the recorded interactive-session evidence was driven over pipes, not through an actual terminal, so the owner could not rely on a fresh session to stream an answer while still typing. This change makes the one continuous session gate drive the real live session process through an actual terminal and records every announced session behaviour as exactly one named observation.

What changed:
- `tests/e2e/run_session_e2e.py`: the engine process now gets its stdin and stdout from a real pseudo-terminal device in raw mode (no echo, no line-length limit, no output translation), and the driver writes and reads the session's line contract through that terminal. A new observation confirms the fresh session ran on an actual terminal with no provider credential, no network/container/cloud, and no earlier dialog. The driver now tracks both sessions, closes them idempotently in a `finally` cleanup, records that both processes ended, and adds an observation that a request which only reads state produces no proposal.
- `docs/engine-behaviour.md`: the interactive-session area now states delivery and lists exactly one named observation (S1–S11) for each session behaviour the recorded run covers — fresh terminal session, live pieces, input during the answer, many-line request, interruption, actions at start and end, proposals shown, separate decisions, reopened dialog/context, undecided change with held message, and a failed request followed by a normal one.
- `docs/engine-behaviour-audit.md`: section 6 was rebuilt as a one-row-per-named-observation table (S1–S11) describing what the terminal run actually saw; volatile counts and local device names were removed. The audit summary and method now state the terminal-driven fresh run.
- `tests/e2e/README.md` and `environment.yaml`: the session gate description now states that the session is driven through an actual terminal and that no container, cloud resource or provider credential is used.

Evidence:
- `env PYTHONPATH=src python3 tests/e2e/run_session_e2e.py` — green, 34 named checks, identical output on repeated runs; the terminal observation reports the pty device, the fresh dialog and the offline file bridge.
- A simulated missing behaviour makes the gate exit 1 and print `FAIL answer arrives in pieces before its end` and `FAIL session e2e is red: answer arrives in pieces before its end`, so a missing behaviour is named.
- No `-m forgel live` process remains after the gate, and the gate's own no-stray-process check passes.
- `python3 -m unittest tests.test_e2e` — 5 tests OK, including all declared e2e commands.
- Repository gate `python3 -m unittest discover -s tests` — 976 tests OK.
- No automated check reads documentation text; no test was deleted, skipped or weakened.

## Files Changed

- `docs/engine-behaviour-audit.md`
- `docs/engine-behaviour.md`
- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_session_e2e.py`

## Commands

- `["ls", "-la"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["find", "src", "-maxdepth", "3"]` → exit 0
- `["find", "tests/e2e", "tests/scenarios", "-type", "f"]` → exit 0
- `["grep", "-rn", "run_session_e2e", "--include=*.py", "--include=*.yaml", "--include=*.md", "."]` → exit 0
- `["grep", "-rn", "-i", "pty\\|openpty\\|actual terminal\\|pseudo-terminal\\|pseudoterminal", "tests", "src", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "tests/e2e/README.md"]` → exit 0
- `["grep", "-n", "live", "src/forgel/cli.py"]` → exit 0
- `["grep", "-rn", "def .*live\\|\\\"live\\\"\\|'live'", "src/forgel"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["sed", "-n", "1,80p", "docs/program/specs/20261201204857_release-audit-the-owner-cannot-rely-on-t.md"]` → exit 0
- `["ls", "tests/test_live.py", "tests/test_session_context.py", "tests/test_client.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["grep", "-n", "response\\.txt\\|error\\.json\\|stream\\|Bridge\\|bridge", "src/forgel/model.py"]` → exit 0
- `["grep", "-n", "engine = Engine", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["grep", "-rn", "session e2e\\|not observed\\|no gate was evaluated\\|driver crashed", "tests"]` → exit 0
- `["grep", "-n", "-i", "names the behaviour\\|missing behaviour\\|not observed\\|AC-8\\|red", "docs/program/agent/20261201204857_release-audit-the-owner-cannot-rely-on-t.review.md", "docs/program/agent/20261201204857_release-audit-the-owner-cannot-rely-on-t.qa.md"]` → exit 0
- `["grep", "-rn", "recorded from one continuous run\\|driven over its line contract\\|over its documented line-JSON contract\\|one observation per behaviour", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "tests/e2e/README.md", "tests/e2e/run_session_e2e.py", "environment.yaml"]` → exit 1
- `["grep", "-n", ".\\{89\\}", "tests/e2e/run_session_e2e.py"]` → exit 1
- `["cat", "Makefile"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0, 'tests/e2e'); import run_session_e2e as m; m.run = lambda checks: checks.append(('answer arrives in pieces before its end', False, 'simulated missing behaviour')); raise SystemExit(m.main())"]` → exit 1
- `["grep", "-rn", "one continuous interactive session\\|continuous session\\|run_session_e2e\\|session e2e", "README.md", "CONTRIBUTING.md", "PLAN.md", "docs/limits.md", "docs/install.md"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["python3", "-c", "import subprocess; out = subprocess.run(['ps', '-ax'], capture_output=True, text=True).stdout; rows = [line for line in out.splitlines() if 'forgel live' in line or 'forgel' + chr(32) + 'live' in line]; print(rows or 'no stray session process')"]` → exit 0
- `["python3", "-c", "import subprocess; out = subprocess.run(['ps', '-ax'], capture_output=True, text=True).stdout; needle = '-m ' + 'forgel live'; rows = [line for line in out.splitlines() if needle in line]; print(rows or 'no stray session process')"]` → exit 0
- `["grep", "-n", "-i", "line-JSON\\|line contract\\|pipes\\|pipe\\b\\|terminal", "docs/engine-behaviour-audit.md", "docs/engine-behaviour.md", "tests/e2e/README.md"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["grep", "-rn", "each announced behaviour\\|every announced behaviour\\|exactly one named observation", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-rn", "10,940\\|22 live\\|477\\|15,625\\|7,501\\|19 recorded\\|22 earlier", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e"]` → exit 0
- `["grep", "-n", ".\\{81\\}", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "tests/e2e/README.md"]` → exit 0
- `["grep", "-rln", "README.md\\|docs/engine-behaviour\\|engine-behaviour.md", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
[agent] 20261201221806_inspect-and-finish: context handoff to session 2 (~8263/3072 tokens)
[agent] 20261201221813_record-the-handoff: context handoff to session 2 (~4507/3072 tokens)
[agent] 20261201221813_record-the-handoff: context handoff to session 3 (~8782/3072 tokens)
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
[github] demo-3a5867b5: no API credentials (no usable GitHub credentials; GitHub App is not configured; no PAT; no GitHub CLI session); pushing the branch without a pull request
..................................................................................error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpg3u5aao_/model-script.json does not exist
.....error: say needs text: --text "..." or a trailing argument
....................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 976 tests in 266.200s

OK

```

## Actions

- run: ['ls', '-la'] — inspect repository root
- list_files — see the existing verification suite
- bash: ls -R src | head -60; echo ---; cat pyproject.toml — inspect package layout and dependencies
- run: ['ls', 'tests'] — list test files
- run: ['find', 'src', '-maxdepth', '3'] — inspect package layout
- read_file: docs/engine-behaviour.md
- read_file: docs/engine-behaviour-audit.md
- run: ['find', 'tests/e2e', 'tests/scenarios', '-type', 'f'] — inspect existing e2e/scenario harness
- read_file: environment.yaml
- read_file: tests/e2e/run_session_e2e.py
- read_file: tests/test_e2e.py
- read_file: tests/e2e/README.md
- read_file: src/forgel/live.py
- run: ['grep', '-rn', 'run_session_e2e', '--include=*.py', '--include=*.yaml', '--include=*.md', '.'] — find references to the session gate
- run: ['grep', '-rn', '-i', 'pty\\|openpty\\|actual terminal\\|pseudo-terminal\\|pseudoterminal', 'tests', 'src', 'docs/engine-behaviour.md', 'docs/engine-behaviour-audit.md', 'tests/e2e/README.md'] — check whether any existing verification drives an actual terminal
- run: ['grep', '-n', 'live', 'src/forgel/cli.py'] — find the live command implementation
- run: ['grep', '-rn', 'def .*live\\|\\"live\\"\\|\'live\'', 'src/forgel'] — locate the live CLI command
- read_file: src/forgel/client_cli.py
- run: ['ls', 'docs/program/specs'] — list task specs to compare the prior similar task
- run: ['sed', '-n', '1,80p', 'docs/program/specs/20261201204857_release-audit-the-owner-cannot-rely-on-t.md'] — compare the prior similar audit task spec
- run: ['ls', 'tests/test_live.py', 'tests/test_session_context.py', 'tests/test_client.py'] — check for a live session test module
- read_file: src/forgel/client.py
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_session_e2e.py'] — establish the current session gate baseline
- run: ['grep', '-n', 'response\\.txt\\|error\\.json\\|stream\\|Bridge\\|bridge', 'src/forgel/model.py'] — understand the file bridge streaming and error contract
- read_file: src/forgel/model.py
- edit_file: tests/e2e/run_session_e2e.py
- edit_file: tests/e2e/run_session_e2e.py
- edit_file: tests/e2e/run_session_e2e.py
- edit_file: tests/e2e/run_session_e2e.py
- read_file: tests/e2e/run_session_e2e.py
- read_file: tests/e2e/run_session_e2e.py
- read_file: tests/e2e/run_session_e2e.py
- edit_file: tests/e2e/run_session_e2e.py
- run: ['grep', '-n', 'engine = Engine', 'tests/e2e/run_session_e2e.py'] — locate the restart construction
- read_file: tests/e2e/run_session_e2e.py
- edit_file: tests/e2e/run_session_e2e.py
- edit_file: tests/e2e/run_session_e2e.py
- edit_file: tests/e2e/run_session_e2e.py
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_session_e2e.py'] — verify the gate now drives a real terminal and stays green
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_session_e2e.py'] — confirm repeated runs produce the same recorded behaviours
- edit_file: docs/engine-behaviour.md
- edit_file: docs/engine-behaviour-audit.md
- edit_file: docs/engine-behaviour-audit.md
- edit_file: docs/engine-behaviour-audit.md
- edit_file: docs/engine-behaviour-audit.md
- edit_file: docs/engine-behaviour-audit.md
- read_file: docs/engine-behaviour-audit.md
- edit_file: docs/engine-behaviour-audit.md
- edit_file: docs/engine-behaviour-audit.md
- edit_file: tests/e2e/README.md
- edit_file: environment.yaml
- run: ['grep', '-rn', 'session e2e\\|not observed\\|no gate was evaluated\\|driver crashed', 'tests'] — check existing coverage of the gate's failure reporting
- run: ['grep', '-n', '-i', 'names the behaviour\\|missing behaviour\\|not observed\\|AC-8\\|red', 'docs/program/agent/20261201204857_release-audit-the-owner-cannot-rely-on-t.review.md', 'docs/program/agent/20261201204857_release-audit-the-owner-cannot-rely-on-t.qa.md'] — see how a prior identical acceptance was evidenced
- read_file: tests/e2e/run_session_e2e.py
- edit_file: docs/engine-behaviour.md
- edit_file: docs/engine-behaviour-audit.md
- run: ['grep', '-rn', 'recorded from one continuous run\\|driven over its line contract\\|over its documented line-JSON contract\\|one observation per behaviour', 'docs/engine-behaviour.md', 'docs/engine-behaviour-audit.md', 'tests/e2e/README.md', 'tests/e2e/run_session_e2e.py', 'environment.yaml'] — find stale wording after the doc update
- run: ['grep', '-n', '.\\{89\\}', 'tests/e2e/run_session_e2e.py'] — check code line length style
- run: ['cat', 'Makefile'] — check the project test entry points
- run: ['python3', '-m', 'unittest', 'tests.test_e2e', '-v'] — verify the declared e2e gate invokes the terminal-driven session gate
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — run the repository test gate end to end
- edit_file: tests/e2e/run_session_e2e.py
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_session_e2e.py'] — confirm the fresh-dialog assertion holds on the terminal gate
- edit_file: docs/engine-behaviour.md
- edit_file: docs/engine-behaviour-audit.md
- read_file: docs/engine-behaviour.md
- run: ['python3', '-c', "import sys; sys.path.insert(0, 'tests/e2e'); import run_session_e2e as m; m.run = lambda checks: checks.append(('answer arrives in pieces before its end', False, 'simulated missing behaviour')); raise SystemExit(m.main())"] — demonstrate that a missing recorded behaviour makes the gate fail and name it
- run: ['grep', '-rn', 'one continuous interactive session\\|continuous session\\|run_session_e2e\\|session e2e', 'README.md', 'CONTRIBUTING.md', 'PLAN.md', 'docs/limits.md', 'docs/install.md'] — find other user-facing descriptions of the session gate that should match
- read_file: docs/engine-behaviour-audit.md
- edit_file: docs/engine-behaviour-audit.md
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_session_e2e.py'] — confirm repeatability of the full terminal observation
- run: ['pgrep', '-fl', 'forgel live'] — confirm no stray session process remains after the gate
- run: ['python3', '-c', "import subprocess; out = subprocess.run(['ps', '-ax'], capture_output=True, text=True).stdout; rows = [line for line in out.splitlines() if 'forgel live' in line or 'forgel' + chr(32) + 'live' in line]; print(rows or 'no stray session process')"] — confirm no stray session process remains after the gate
- run: ['python3', '-c', "import subprocess; out = subprocess.run(['ps', '-ax'], capture_output=True, text=True).stdout; needle = '-m ' + 'forgel live'; rows = [line for line in out.splitlines() if needle in line]; print(rows or 'no stray session process')"] — confirm no stray engine session process remains
- run: ['grep', '-n', '-i', 'line-JSON\\|line contract\\|pipes\\|pipe\\b\\|terminal', 'docs/engine-behaviour-audit.md', 'docs/engine-behaviour.md', 'tests/e2e/README.md'] — verify terminal wording is consistent and no stale pipe claim remains
- edit_file: docs/engine-behaviour.md
- edit_file: docs/engine-behaviour-audit.md
- read_file: tests/e2e/run_session_e2e.py
- read_file: tests/e2e/run_session_e2e.py
- read_file: tests/e2e/run_session_e2e.py
- read_file: tests/e2e/run_session_e2e.py
- edit_file: tests/e2e/run_session_e2e.py
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_session_e2e.py'] — confirm the gate remains green after the cleanup guard
- read_file: docs/engine-behaviour.md
- run: ['grep', '-rn', 'each announced behaviour\\|every announced behaviour\\|exactly one named observation', 'docs/engine-behaviour.md', 'docs/engine-behaviour-audit.md'] — check the delivery-audit claims are scoped correctly
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — final full repository test gate against the completed change
- run: ['grep', '-rn', '10,940\\|22 live\\|477\\|15,625\\|7,501\\|19 recorded\\|22 earlier', 'docs/engine-behaviour.md', 'docs/engine-behaviour-audit.md'] — confirm volatile recorded counts were removed from documentation
- edit_file: docs/engine-behaviour.md
- edit_file: docs/engine-behaviour.md
- edit_file: docs/engine-behaviour-audit.md
- edit_file: docs/engine-behaviour-audit.md
- edit_file: tests/e2e/run_session_e2e.py
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_session_e2e.py'] — verify the added no-proposal observation
- run: ['python3', '-m', 'unittest', 'tests.test_e2e'] — confirm the declared e2e gate passes with the final session driver
- run: ['grep', '-n', '.\\{81\\}', 'docs/engine-behaviour.md', 'docs/engine-behaviour-audit.md', 'tests/e2e/README.md'] — check prose line wrapping in the edited documentation
- read_file: docs/engine-behaviour-audit.md
- edit_file: docs/engine-behaviour-audit.md
- read_file: docs/engine-behaviour-audit.md
- run: ['grep', '-rln', 'README.md\\|docs/engine-behaviour\\|engine-behaviour.md', 'tests'] — confirm no test reads the documentation files edited by this task
