# Agent Run: Release audit: The owner cannot confirm that installing the released client yields a stable, ru

- Task: `20261202104018_release-audit-the-owner-cannot-confirm-t`
- Status: `done`
- Repository: `code`
- Steps: 87
- Finished: 2026-12-02T15:32:46+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Only the wheel file name is normalized to its PEP 440 canonical spelling; the declared version itself, the distribution metadata and the report stay exactly as declared, because the acceptance requires the installed copy to report the declared intermediate version verbatim and pip refuses a non-canonical wheel file name.
- The documented install and update command points at the repository's installer on its default branch, which installs the newest published release source; no client version appears in the documentation, so the documented path cannot go stale, and the client installed is always a published release.
- An explicitly chosen `FORGEL_CODE_TAG` still installs that published tag instead of the newest release; it stays an input for scripts and is documented without naming a version.
- No client 0.4.0 release exists yet, so the observation record covers an installation from this release's own source, reporting 0.4.0-alpha.1, and says so rather than claiming a published-release install.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 87
- Estimated input tokens (all calls): 9062679
- Provider input/output tokens: 13035295 / 80873
- Provider cache hit/miss tokens: 12902016 / 133279
- Estimated prompt at the end: 137949 tokens
- State: not needed

## Specification (`docs/program/specs/20261202104018_release-audit-the-owner-cannot-confirm-t.md`)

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


## Summary

Fixed the release-audit gap: an installed Forgel Code copy could not be installed at all from this release's source (its declared version `0.4.0-alpha.1` was packaged as a wheel whose file name pip rejects), the installer carried its own stale client version (`v0.3.0`) and so installed an older release when run without a checkout, an upgrade left the earlier version's installation record beside the new one, the installer leaked its engine temporary directory, and the documentation pinned a stale release version while restating the engine floor.

Changes:
- `_build_backend.py`: the wheel file name now carries the PEP 440 canonical spelling of the declared version (derived, never restated), so an intermediate declared version installs; the distribution metadata, its installation record and the client report keep the declared version verbatim.
- `install.sh`: no client version literal remains — `FORGEL_CODE_TAG` defaults to empty, and without a checkout or a chosen tag the run reads the release the repository publishes (`/releases/latest`) and installs that released source; a previous copy in the prefix is removed before installing (one package, one installation record, one script set); the engine temporary directory is released on every exit path, not only when the bounded shell check had not already cleaned up; header, variable documentation and help text updated.
- `forgel_code/compat.py`: the install/upgrade instruction names no version (stable installer URL); the now unused version import is gone.
- `README.md`: one install/update path that names no version and states that the newest published release is installed; removed the source-only installation step, the second (source-pinned) Windows path, the stale pinned-version test command, and every restatement of the engine floor.
- `releases/0.4.0/observation.md`: records only the observed installed-copy version identity (`0.4.0-alpha.1`, this release's internal version) and marks every interactive behaviour, and the pairing with an engine able to answer, as not observed; the earlier `0.3.0` observation is explicitly not carried over.
- `tests/test_release_audit_installed.py`: added scenarios for an intermediate declared version reported exactly, a declaration-only change moving the reported version, installing over an earlier copy, installing twice (same report, one installation record, one launcher, one PATH block, no temporary traces), installing with no checkout from the release a served repository names, an engine at the floor that refuses free-form requests (session opens, names the capability and its remedy, input stays usable), and the installed copy behaving identically with its sources removed.

Testing: `python3 -m unittest discover -s tests` — 603 tests pass (was 596, with the uninstallable version failing 100 of them before the fix).

## Files Changed

- `README.md`
- `_build_backend.py`
- `forgel_code/compat.py`
- `install.sh`
- `releases/0.4.0/observation.md`
- `tests/test_release_audit_installed.py`

## Commands

- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["git", "log", "--oneline", "-20"]` → exit 0
- `["git", "show", "--stat", "ada54f6"]` → exit 0
- `["git", "tag", "--list"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_packaging", "tests.test_packaging_types", "tests.test_install.PlainPipInstallTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "tests.test_release_audit_installed", "tests.test_version_report"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_installed.VersionIdentityTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_installed.VersionIdentityTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_installed.ReleasedSourceTest", "tests.test_release_audit_installed.CapabilityNoticeTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_installed.CapabilityNoticeTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_installed.OutsideSourcesTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "--", "_build_backend.py", "forgel_code"]` → exit 0
- `["git", "diff", "--", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest", "tests.test_version_report"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_installed", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
...........................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 603 tests in 419.306s

OK

```

## Actions

- read_files: 5 file(s) — Read the core version/install surface to see where versions are declared.
- read_files: 4 file(s) — Read the existing audit-focused tests and release observation record.
- bash: grep -n "TAG\|forgel_code-0\|version\|VERSION" install.sh | sed -n '1,200p' — Locate every version statement inside the installer.
- bash: grep -rn "v0\.3\.0\|0\.3\.0" README.md CHANGELOG.md docs/ install.sh forgel_code/ _build_backend.py | head -60 — Find stale version references across docs and code.
- search_files: TAG|VERSION|version @ install.sh — Locate version statements inside the installer.
- search_files: v?0\.3\.0 @ . — Find stale version references across the repository.
- read_files: 1 file(s) — Read the install tests to see what they expect from the installer's source selection.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Baseline the repository test gate before changing anything.
- read_files: 1 file(s) — See how the distribution version is derived and normalized.
- search_files: alpha|normaliz|Version: |version @ tests/test_packaging.py — Check packaging test expectations for the version form.
- read_file: install.sh — Read how the installer selects and obtains the client source.
- read_file: install.sh — Read the client installation and version-report steps.
- search_files: INSTALL_INSTRUCTION|raw.githubusercontent|releases/tag|upgrade_instruction @ . — See how the install instruction URL is tested and derived.
- run: ['git', 'log', '--oneline', '-20'] — Review recent history for version/tag handling.
- run: ['git', 'show', '--stat', 'ada54f6'] — See what the runtime's internal-version commit changed.
- run: ['git', 'tag', '--list'] — Confirm the tag form the runtime assigns.
- run: ['python3', '-c', "import zipfile, pathlib, tempfile, subprocess, sys\nbase = pathlib.Path(tempfile.mkdtemp())\ndi = base / 'demo-1.0a1.dist-info'\ndi.mkdir()\n(di / 'METADATA').write_text('Metadata-Version: 2.1\\nName: demo\\nVersion: 1.0-alpha.1\\n')\n(di / 'WHEEL').write_text('Wheel-Version: 1.0\\nGenerator: t\\nRoot-Is-Purelib: true\\nTag: py3-none-any\\n')\n(di / 'RECORD').write_text('')\n(base / 'demo.py').write_text('VALUE = 1\\n')\nwhl = base / 'demo-1.0a1-py3-none-any.whl'\nwith zipfile.ZipFile(whl, 'w') as z:\n    for p in base.rglob('*'):\n        if p.is_file() and p != whl:\n            z.write(p, p.relative_to(base).as_posix())\ntarget = base / 'target'\nr = subprocess.run([sys.executable, '-m', 'pip', 'install', '--no-index', '--no-deps', '--target', str(target), '--disable-pip-version-check', str(whl)], capture_output=True, text=True)\nprint('RC', r.returncode)\nprint(r.stdout[-2000:])\nprint(r.stderr[-2000:])\nprint(sorted(p.name for p in target.iterdir()) if target.is_dir() else 'no target')\nfor m in target.glob('*.dist-info/METADATA'):\n    print(repr(m.read_text()[:120]))"] — Confirm pip accepts a canonical wheel filename carrying a non-canonical declared version in metadata.
- read_files: 2 file(s) — Read packaging expectations before changing version handling.
- read_files: 1 file(s) — Read the engine readiness/version contract the client relies on.
- search_files: readiness|capabilit|free.?text|ready|degraded @ forgel_code — Find the session-start readiness handling in the client.
- read_file: forgel_code/interactive.py — Read the session startup pairing and readiness handling.
- search_files: capabilit|unavailable|readiness|not configured|disabled @ tests — Find existing coverage of an engine that cannot serve a capability.
- search_files: def show_failure|def notice|startup_failure @ forgel_code — See how the session reports an engine failure and stays open.
- read_file: forgel_code/interactive.py — Read the client run/startup path and its failure handling.
- read_file: forgel_code/interactive.py — Read notice and show_failure to see what the owner reads.
- edit_file: _build_backend.py
- run: ['python3', '-m', 'unittest', 'tests.test_packaging', 'tests.test_packaging_types', 'tests.test_install.PlainPipInstallTest'] — Verify the canonical wheel name builds and installs with pip.
- run: ['python3', '-m', 'unittest', 'tests.test_install', 'tests.test_release_audit_installed', 'tests.test_version_report'] — Check the installer end to end after the packaging fix.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Re-run the full gate to find remaining failures.
- search_files: FORGEL_CODE_TAG|FORGEL_CODE_REPOSITORY|archive/refs/tags @ . — Find what depends on the installer's tag/repository inputs.
- read_file: tests/test_install_acquisition.py — Read the acquisition tests to see what the installer's network path must do.
- search_files: INSTALL_SH|install\.sh @ tests/test_check_cleanup.py — Check whether cleanup tests run the installer without a source.
- read_file: tests/test_check_cleanup.py — Read the cleanup test setup for the source it installs from.
- read_file: README.md — Read the install and update instructions to judge them against R10.
- read_file: README.md — Read the rest of the README to find every install/update path and version statement.
- search_files: resolve_source|released|no checkout|FORGEL_CODE_SOURCE @ tests — Find tests that exercise the installer's fallback source resolution.
- read_file: install.sh — Re-read the header I am about to change.
- read_file: install.sh — Re-read the variable block I am about to change.
- edit_file: install.sh — Remove the stale version literal from the installer header and state the resolution rule.
- edit_file: install.sh — Placeholder no-op; the real edit follows.
- edit_file: install.sh — Drop the stale default tag so the installer names no client version.
- read_file: install.sh — Read the environment variable documentation to update it.
- edit_file: install.sh — Document the tag input without restating a version.
- edit_file: install.sh — No-op guard; the helper is added next.
- read_file: install.sh — Locate the end of the engine fetch helper to add the client release helper after it.
- edit_file: install.sh — Add the helper that reads the released client tag from the repository.
- edit_file: install.sh — Resolve the released client source without any version literal.
- read_file: tests/test_install_engine.py — Confirm the shared engine-install case configures a client source.
- run: ['sh', '-n', 'install.sh'] — Check the installer still parses after the edit.
- search_files: forgel-dev @ tests — Check tests for URL expectations before changing the install instruction.
- edit_file: forgel_code/compat.py — Stop deriving a release URL from the declared version, which restated and could misstate it.
- search_files: __version__ @ forgel_code — Check remaining uses of __version__ after removing it from the install instruction.
- edit_file: forgel_code/compat.py — Drop the now unused version import.
- edit_file: README.md — Point the install instruction at one path that names no version and installs a released client.
- edit_file: README.md — Use the same single released path for the client-only mode.
- edit_file: README.md — Make the documented install path name no version and state what it installs.
- edit_file: README.md — Update the update and uninstall instructions to the same version-free path.
- edit_file: README.md — Remove a step that works only from a source checkout from the installation instructions.
- edit_file: README.md — Drop the second, source-bound installation path the instructions described.
- edit_file: README.md — Remove a stale pinned source-archive install example from the README.
- search_files: mktemp|TMPDIR|CHECK_PREFIX|forgel-code-check @ install.sh — See where the installer keeps temporary directories for the leftover-trace check.
- search_files: ENGINE_TMP|cleanup @ install.sh — Confirm the installer removes its temporary directories.
- read_file: forgel_code/engine.py — Read how engine failures are raised so the capability test answers realistically.
- search_files: -m", "forgel_code"|python -m forgel_code|forgel_code",\] @ tests — Find subprocess-based interactive session tests to reuse their pattern.
- search_files: def test_|class  @ tests/test_interactive.py — See what the interactive test module covers.
- read_file: tests/test_interactive.py — Read the interactive test case to add the capability-unavailable scenario consistently.
- read_file: tests/test_interactive.py — Read the engine-trouble session tests to extend the same area for a capability refusal.
- read_file: tests/test_interactive.py — Read the stub engine used by the interactive tests.
- read_file: tests/test_release_audit_installed.py — Re-read the audit test header and imports before extending it.
- edit_file: tests/test_release_audit_installed.py — Add the imports and module map the new scenarios need.
- edit_file: tests/test_release_audit_installed.py — Add acceptance tests for version identity, released-source acquisition and the capability notice.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed.VersionIdentityTest', '-v'] — Verify the new version-identity acceptance scenarios.
- read_file: install.sh — Read the cleanup path that should remove the installer's temporary directories.
- read_file: install.sh — Read the engine temporary directory lifecycle.
- read_file: install.sh — Read the launcher writer and the client install prefix layout.
- edit_file: install.sh — Release the engine's temporary directory even when the bounded check already cleaned itself up.
- edit_file: install.sh — Replace any earlier client installation instead of adding to it.
- edit_file: install.sh — Clear the earlier copy before installing the resolved source.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed.VersionIdentityTest', '-v'] — Re-run the version identity scenarios after the installer fixes.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed.ReleasedSourceTest', 'tests.test_release_audit_installed.CapabilityNoticeTest', '-v'] — Verify the released-source installation and the capability notice.
- edit_file: tests/test_release_audit_installed.py — Accept the conversation context a later request legitimately carries.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed.CapabilityNoticeTest', '-v'] — Re-run the capability notice scenario.
- edit_file: tests/test_release_audit_installed.py — Add the acceptance scenario for an installed copy running with its sources absent.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed.OutsideSourcesTest', '-v'] — Verify the sources-absent acceptance scenario.
- write_file: releases/0.4.0/observation.md — Correct this release's observation record to state only what was observed and the installed version.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the full repository gate after the implementation and documentation changes.
- search_files: 0\.1\.0|0\.4\.0-alpha\.1|0\.3\.0 @ . *.md — Find version restatements left in documentation.
- search_files: 0\.1\.0|0\.3\.0|0\.4\.0-alpha\.1 @ install.sh — Find version literals left in the installer.
- read_file: README.md — Re-read the engine-version section before removing the restated floor.
- edit_file: README.md — Remove the restated engine floor so the one declaration is the only statement of it.
- read_file: README.md — Re-read the client-only paragraph that still names the floor.
- edit_file: README.md — Remove the last restatement of the engine floor from the installation instructions.
- edit_file: install.sh — Keep the ordering example from naming a real released version.
- search_files: 0\.1\.0|0\.2\.0|0\.3\.0|0\.4\.0 @ . *.md — Confirm no product documentation restates the versions.
- search_files: 0\.4\.0|0\.1\.0|0\.3\.0 @ forgel_code — Confirm the product code states each version once.
- read_file: README.md — Review the rewritten install section for coherence.
- read_file: README.md — Review the rewritten options and update sections.
- run: ['git', 'diff', '--stat'] — Review the size and shape of the change set.
- run: ['git', 'diff', '--', '_build_backend.py', 'forgel_code'] — Review the product code changes in detail.
- run: ['git', 'diff', '--', 'install.sh'] — Review the installer changes in detail.
- search_files: Usage: install.sh|--help @ tests — Check whether tests pin the installer's usage text.
- edit_file: install.sh — State in the installer's own help which client version is installed and where it comes from.
- search_files: FORGEL_CODE_SOURCE|Windows|pinned revision|v0\. @ README.md — Confirm no source-only or stale-version installation step remains.
- read_file: README.md — Confirm the uninstall section and its ending read correctly.
- edit_file: tests/test_release_audit_installed.py — Keep the new test readable and within the file's line style.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Final full gate run over the complete change set.
- edit_file: releases/0.4.0/observation.md — State exactly what the recorded installation observation exercised.
- read_file: releases/0.4.0/observation.md — Final review of the observation record.
- edit_file: releases/0.4.0/observation.md — Keep the record to observed behaviour without predictions.
- run: ['sh', '-n', 'install.sh'] — Confirm the installer still parses after the final help-text edit.
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest', 'tests.test_version_report'] — Re-verify the installer and version report after the final edits.
- read_file: tests/test_release_audit_installed.py — Final review of the new acceptance tests.
- edit_file: tests/test_release_audit_installed.py — Prove the released archive itself was fetched over the served connection.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed', '-v'] — Run the complete audit suite one final time.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Final repository gate run on the exact tree that will be committed.
