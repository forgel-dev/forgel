# Task Spec: Release audit: The owner cannot confirm that installing the released client yields a stable, ru

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The owner cannot confirm that installing the released client yields a stable, ru |
| Project | — |
| Task | `20261202104018_release-audit-the-owner-cannot-confirm-t` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-02T14:37:50+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release record for the interactive-environment release shows the installed client reporting version 0.3.0 while the release is recorded as client 0.4.0 and engine 0.2.0. The owner therefore cannot confirm that installing the released client yields a stable, runnable copy that reports the version actually released and is paired with an engine able to support a session. The same record shows the installed engine answering its own version but stating that plain-language requests are unavailable, so even a correctly installed copy can end up paired with an engine that cannot hold a session, and the owner receives no clear statement of that state.

**Outcome:** Installing the client from a given source always yields a runnable copy that reports exactly that source's version, states the oldest engine version it accepts, and works from any working directory unrelated to its sources. Starting that copy either proceeds against an engine that meets the oldest accepted version, or declines with a statement of which pairing condition failed, the version required and what resolves it; an engine that meets the version but cannot serve a plain-language request is reported as such while the session stays open. The client version and the oldest accepted engine version are each declared in one place only, so the installed copy, the version report and the startup comparison cannot disagree.

## Product Intent

Forgel Code is the terminal client of a Claude Code-level interactive agent environment over the Forgel engine, by the 20/80 principle: a real slice of daily behaviour rather than a one-stream console. The client stays a thin interface over the engine, which owns the model, the sandbox, independent checks, review and release approval; the parameterized command surface remains for scripts. The client lives in its own public product and is installed as a stable copy rather than run from its sources. The engine may be changed where the environment requires it, but this task's obligation is the client side of the pair.

## User Experience

The owner installs the client once, opens a new terminal, and starts it from any directory, including one far from any sources. What the client shows first is a version report reading as the client it is plus the oldest engine it accepts, and that report answers even when no engine is installed and no project is chosen. When the owner starts a session, the client either runs against an engine that meets the oldest accepted version, or says plainly which problem it found — no engine, or an engine older than accepted — what version is required, and what to do. If the engine is present and new enough but cannot answer a plain-language request, the owner still enters the session and reads which capability is unavailable and what would enable it, instead of a bare failure. An installed copy never shows a version belonging to a different release than the one that was installed.

## Roadmap

—

## Goals

- An installed copy of the client reports the version of the source it was installed from, never an older or unrelated release's version.
- The owner can read, from an installed copy in any directory, which client version is installed and the oldest engine it accepts, without an engine or a chosen project.
- Starting a session against a missing, too-old or capability-limited engine produces a clear, actionable outcome, and a session that can proceed does proceed.
- The client version and the oldest accepted engine version are each stated once, so the installed copy, the report and the startup comparison agree.
- The installation instructions describe one path for a released version, and this release's record claims only what was observed.

## Non-Goals

- Delivering the interactive session behaviours themselves — streamed answers, keyboard handling, tool and action display, diffs, markdown rendering, restored conversation — which belong to other tasks of this release
- A pixel-identical reproduction of another product's screen
- Moving model access, sandbox execution, independent checks, review or release approval into the client
- Removing or changing the parameterized command surface used by scripts
- Changing the engine's side of the pairing contract, or requiring any change in the engine's own product
- Making an installed copy report a version that has not been assigned and published
- Repairing an environment whose engine has no model configured
- The previously cancelled machine-readable-failures work
- Automated checks that read documentation text

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The interactive client lives in a separate public product in the same organization as the engine and is installed as a stable copy rather than run from its sources. | Recorded user decisions D-001, D-004, D-005, D-013, D-014 |
| — | The client is a thin interface over the engine's parameterized commands and does not call the model or own the sandbox, checks, review or release approval. | Recorded user decisions D-002, D-012 |
| — | The base parameterized command line stays in the engine; only the replaced chat mode moves to the client. | Recorded user decisions D-003, D-006, D-007 |
| — | The client must become a full interactive agent environment comparable to the named reference at the 20/80 level, not the minimal console delivered before. | Recorded user decisions D-008, D-009, D-010, D-011 |
| — | The engine may be changed in this release where required, provided the non-interactive command surface stays compatible. | Recorded user decision D-017 |
| — | The previously invented machine-readable-failures requirement is cancelled and is not part of this release. | Recorded user decision D-015 |
| — | The blocked release is replanned into ordered, independently verifiable tasks instead of one oversized task. | Recorded user decision D-016 |

## Functional Requirements

- **FR-1**: Installed-copy version identity — R1: A copy installed for ordinary use reports the version the client product declares for the source it was installed from; it never reports the version of a different or earlier release.
- **FR-2**: Installed-copy version identity — R2: The version an installed copy reports is exactly the version carried by what was installed from the same source, and that version is stated in one place only, so the report and the installed copy cannot disagree.
- **FR-3**: Installed-copy version identity — R3: Installing over an existing copy makes the installed client report the newly installed version, and the earlier version is no longer what it reports.
- **FR-4**: Installed-copy version identity — R4: Repeating an installation from the same source leaves the reported version unchanged, applies its change to the machine configuration once only, and leaves no temporary installation traces.
- **FR-5**: Engine pairing at session start — R5: The version report states both the installed client version and the oldest engine version the client accepts, and is available with no engine present, no project chosen and from a working directory unrelated to the sources.
- **FR-6**: Engine pairing at session start — R6: On starting a session the client compares the engine's own answered version with the oldest accepted version; it proceeds when the engine's version is at or above it, and when the engine is absent or older it declines to start a session and states which of the two cases applies, the oldest version accepted, and what action resolves it.
- **FR-7**: Engine pairing at session start — R7: When the engine meets the oldest accepted version but states that a capability the session needs is unavailable, the client opens the session, names the unavailable capability and what would make it available, and keeps the session open instead of ending input.
- **FR-8**: Single declared versions — R8: The oldest accepted engine version and the client version are each stated once within the client product, and the value enforced at installation, the value the version report shows and the value compared at session start are that same value.
- **FR-9**: Stable installed copy outside its sources — R9: An installed copy runs for ordinary use from any working directory unrelated to its sources, with the sources absent from the machine, and reports its version and reaches its pairing outcome there exactly as it does beside its sources.
- **FR-10**: Honest instructions and honest record — R10: The installation and update instructions for the released client describe one path for a released version and contain no step that works only from the sources.
- **FR-11**: Honest instructions and honest record — R11: This release's observation record states only behaviour actually observed, identifies the installed version under observation, and does not present an unobserved behaviour or an older installed version as confirmation of the release.

## User Stories

- As the owner installing a released client, I want the installed copy to report the version I actually installed so that the behaviour I read about belongs to the code on my machine.
- As the owner opening the client for the first time on a new machine, I want one readable line naming my client version and the oldest engine it accepts so that I know what to install beside it.
- As the owner whose engine is missing or too old, I want the client to say which of those it is, what version is required and what to do so that I am not left with an unexplained failure.
- As the owner whose engine answers but cannot handle a plain-language request, I want to be told that inside an open session so that I fix the configuration instead of assuming the client is broken.
- As the owner installing an update over an existing copy, I want the installed client to become the new version cleanly, with no leftovers and no duplicated configuration, so the machine stays predictable.
- As a reviewer of this release, I want the installation instructions and the observation record to state only what is true so that the release claims no behaviour nobody saw.

## Acceptance Criteria

- **AC-1**: Installed-copy version identity — A1: An installed copy made from a source that declares a version reports exactly that version, including when the declared version is an intermediate one not yet final; the observed report is equal to the declared version.
- **AC-2**: Installed-copy version identity — A2: The version an installed copy reports and the version carried by what was installed from the same source are equal, and a deliberate change of the declared version changes both with no other statement of the version needing to change.
- **AC-3**: Installed-copy version identity — A3: After installing over a copy of an earlier version, the installed client reports the new version and not the earlier one.
- **AC-4**: Installed-copy version identity — A4: Installing twice from the same source yields the same reported version, one single effect on the machine configuration, and no leftover installation traces.
- **AC-5**: Engine pairing at session start — A5: The version report is produced with no engine present and from a working directory outside the sources, and contains both the installed client version and the oldest accepted engine version.
- **AC-6**: Engine pairing at session start — A6: With an engine older than the oldest accepted version, starting a session is declined with a statement of the case, the oldest version accepted and the resolving action; with an engine at or above it, the session starts.
- **AC-7**: Engine pairing at session start — A7: With an engine at or above the oldest accepted version that declares a session capability unavailable, the session opens, names that capability and what would make it available, and input stays usable.
- **AC-8**: Single declared versions — A8: The oldest accepted engine version is stated once within the client product and nowhere else restated, and the values used at installation, in the report and at session start are that one value.
- **AC-9**: Stable installed copy outside its sources — A9: An installed copy started from a working directory unrelated to its sources, with the sources removed, reports its version and reaches the same pairing outcome as the same copy started beside its sources.
- **AC-10**: Honest instructions and honest record — A10: The installation and update instructions give a single path for a released version and contain no step that works only from the sources; judged by review of the text.
- **AC-11**: Honest instructions and honest record — A11: This release's observation record claims only behaviour that was observed and names the installed version under observation; judged by review of the text.

## Work Packages

### 1. An installed copy reports the version of the source it came from
- Installed-copy version identity — R1: A copy installed for ordinary use reports the version the client product declares for the source it was installed from; it never reports the version of a different or earlier release.
- Installed-copy version identity — R2: The version an installed copy reports is exactly the version carried by what was installed from the same source, and that version is stated in one place only, so the report and the installed copy cannot disagree.
- Installed-copy version identity — R3: Installing over an existing copy makes the installed client report the newly installed version, and the earlier version is no longer what it reports.
- Installed-copy version identity — R4: Repeating an installation from the same source leaves the reported version unchanged, applies its change to the machine configuration once only, and leaves no temporary installation traces.
- Installed-copy version identity — A1: An installed copy made from a source that declares a version reports exactly that version, including when the declared version is an intermediate one not yet final; the observed report is equal to the declared version.
- Installed-copy version identity — A2: The version an installed copy reports and the version carried by what was installed from the same source are equal, and a deliberate change of the declared version changes both with no other statement of the version needing to change.
- Installed-copy version identity — A3: After installing over a copy of an earlier version, the installed client reports the new version and not the earlier one.
- Installed-copy version identity — A4: Installing twice from the same source yields the same reported version, one single effect on the machine configuration, and no leftover installation traces.

### 2. Session start states the engine pairing outcome clearly
- Engine pairing at session start — R5: The version report states both the installed client version and the oldest engine version the client accepts, and is available with no engine present, no project chosen and from a working directory unrelated to the sources.
- Engine pairing at session start — R6: On starting a session the client compares the engine's own answered version with the oldest accepted version; it proceeds when the engine's version is at or above it, and when the engine is absent or older it declines to start a session and states which of the two cases applies, the oldest version accepted, and what action resolves it.
- Engine pairing at session start — R7: When the engine meets the oldest accepted version but states that a capability the session needs is unavailable, the client opens the session, names the unavailable capability and what would make it available, and keeps the session open instead of ending input.
- Engine pairing at session start — A5: The version report is produced with no engine present and from a working directory outside the sources, and contains both the installed client version and the oldest accepted engine version.
- Engine pairing at session start — A6: With an engine older than the oldest accepted version, starting a session is declined with a statement of the case, the oldest version accepted and the resolving action; with an engine at or above it, the session starts.
- Engine pairing at session start — A7: With an engine at or above the oldest accepted version that declares a session capability unavailable, the session opens, names that capability and what would make it available, and input stays usable.

### 3. Both versions are stated once
- Single declared versions — R8: The oldest accepted engine version and the client version are each stated once within the client product, and the value enforced at installation, the value the version report shows and the value compared at session start are that same value.
- Single declared versions — A8: The oldest accepted engine version is stated once within the client product and nowhere else restated, and the values used at installation, in the report and at session start are that one value.

### 4. The installed copy works outside its sources
- Stable installed copy outside its sources — R9: An installed copy runs for ordinary use from any working directory unrelated to its sources, with the sources absent from the machine, and reports its version and reaches its pairing outcome there exactly as it does beside its sources.
- Stable installed copy outside its sources — A9: An installed copy started from a working directory unrelated to its sources, with the sources removed, reports its version and reaches the same pairing outcome as the same copy started beside its sources.

### 5. Instructions and the release record claim only what is true
- Honest instructions and honest record — R10: The installation and update instructions for the released client describe one path for a released version and contain no step that works only from the sources.
- Honest instructions and honest record — R11: This release's observation record states only behaviour actually observed, identifies the installed version under observation, and does not present an unobserved behaviour or an older installed version as confirmation of the release.
- Honest instructions and honest record — A10: The installation and update instructions give a single path for a released version and contain no step that works only from the sources; judged by review of the text.
- Honest instructions and honest record — A11: This release's observation record claims only behaviour that was observed and names the installed version under observation; judged by review of the text.

## Scope Boundaries

- The version an installed copy of the client reports and its agreement with the source it was installed from
- The version report that names the installed client version together with the oldest accepted engine version
- The pairing outcome between the client and the installed engine at session start: sufficient, absent, too old, or present but unable to serve a plain-language request
- Installation over an earlier copy and repeated installation from the same source, as far as the resulting reported version and machine state are concerned
- Running the installed copy from a working directory unrelated to its sources, with the sources absent
- The installation and update instructions for the released client, judged as text
- The honesty of this release's observation record about what was actually observed
- Delivering the interactive session behaviours themselves — streamed answers, keyboard handling, tool and action display, diffs, markdown rendering, restored conversation — which belong to other tasks of this release
- A pixel-identical reproduction of another product's screen
- Moving model access, sandbox execution, independent checks, review or release approval into the client
- Removing or changing the parameterized command surface used by scripts
- Changing the engine's side of the pairing contract, or requiring any change in the engine's own product
- Making an installed copy report a version that has not been assigned and published
- Repairing an environment whose engine has no model configured
- The previously cancelled machine-readable-failures work
- Automated checks that read documentation text

## Risks

- The central risk is repeating the delivery pattern this task exists to correct: a copy that reports something other than what it is. Any acceptance that tolerates a reported version differing from the installed source reopens the defect.
- The environment in which the release was observed has an engine whose plain-language answering is disabled; after this task the owner may still be unable to hold a full interactive session until an engine is configured, and that must not be mistaken for a failure of this task nor hidden by a message claiming the pair is ready.
- If the version carried by a published release is not final when it is installed, the copy faithfully reports that intermediate version; the pairing and report behaviour still hold, but the owner may read it as an unfinished release, so the relation between the recorded release version and the declared version must be stated in the record.
- The startup comparison could be written to treat any engine that answers a version as sufficient, hiding an engine that cannot serve the session; acceptance must keep the reduced-readiness case distinct from the sufficient case.
- Meeting the pairing behaviour could require changing the engine's side, which lies in another product; if it cannot be expressed from the client side alone, the scope must be narrowed and the gap reported rather than reached across products.
- Terminal behaviour is hard to judge automatically and earlier attempts failed on inspection limits; every criterion here that is not judged by the product's own checks is deliberately kept review-sized and text-only.
- A machine where an older copy is already installed can mask a version-identity defect if installation is only exercised on a clean machine; the acceptance therefore covers installing over an earlier copy and repeating an installation.
- The release process can keep looping independently of this behaviour being delivered and hold publication for reasons unrelated to it.

## Open Questions

- None.

## Assumptions

- The earlier-version report seen in the record came from installing an earlier published release rather than the source of the release in progress; the fix is therefore version identity between an installed copy and its own source, which also makes a copy of a published release report that release's version.
- Because the version comes from the source, a copy installed from a published release whose version is final reports that final version; should a published release carry an intermediate version, the copy still reports exactly what its source states, which the acceptance requires.
- Which engine capabilities a session needs is expressed through the oldest accepted version plus the engine's own statement of its readiness; the client surfaces that statement rather than deciding capability support itself.
- The installed pair stays discoverable the way both products already are, and an explicitly provided engine location is still honoured.
- The version report is the owner's means of confirming an installation without needing a working engine, a chosen project or network access.
- The observation record is part of this release's artifacts and is corrected in place for the release in progress rather than rewritten for an already published version.

## Related Documents

- releases/0.4.0/observation.md
- CHANGELOG.md
- README.md
- docs/engine-contract.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — first specification of the release-audit gap: the installed client reports a version other than the release's, and the engine pair cannot be confirmed.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions, restating each as observable behaviour; documentation criteria kept review-only.
- 1.2.0 — restated the language constraint as a statement about the project's artifacts, removing the remaining process wording; no other scope changed.
