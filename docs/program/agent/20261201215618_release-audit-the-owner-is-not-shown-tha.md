# Agent Run: Release audit: The owner is not shown that the delivered client can still be installed as a sta

- Task: `20261201215618_release-audit-the-owner-is-not-shown-tha`
- Status: `done`
- Repository: `code`
- Steps: 36
- Finished: 2026-12-01T22:59:14+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The product behaviours already held, so this task contributes gate evidence only and changes no product code; the change was validated by removing the startup confirmation and observing the new scenarios fail.
- The engine in the scenarios is a deterministic child process answering the version report in the recorded contract form, because the engine is delivered separately and only the client's side of the contract is guaranteed by this repository.
- 'Network unavailable' is represented by disabling the package index and pointing every proxy variable at an unreachable local address during the repeated installation.
- The combined installation's four outcomes and the client-only restriction are evidenced by the existing tests/test_install_engine.py rather than duplicated in the new module.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 36
- Estimated input tokens (all calls): 2115367
- Provider input/output tokens: 2937752 / 37047
- Provider cache hit/miss tokens: 2870272 / 67480
- Estimated prompt at the end: 72283 tokens
- State: not needed

## Specification (`docs/program/specs/20261201215618_release-audit-the-owner-is-not-shown-tha.md`)

# Task Spec: Release audit: The owner is not shown that the delivered client can still be installed as a sta

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The owner is not shown that the delivered client can still be installed as a sta |
| Project | — |
| Task | `20261201215618_release-audit-the-owner-is-not-shown-tha` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T22:30:31+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release audit found that nothing shows the owner whether the delivered client can still be installed as a stable copy, started against a compatible engine, and stopped by the established actionable message when the engine is missing or too old. Without that demonstration an installation or version-integration regression could ship in this release unnoticed, and the owner would meet it as the same bare 'engine not found' failure the pair installation was meant to remove.

**Outcome:** The owner installs the client once, opens a new terminal, starts it by name, and gets either a working session against an engine that meets the declared minimum or a message that names the requirement and the action that fixes it; the repository gate fails when the installed copy, the confirmation of a compatible engine, or any of the three refusals regresses, and the evidence for all of it is short enough to review.

## Product Intent

Forgel Code ships as one working installed pair with the Forgel engine: a thin terminal client that the owner installs once and runs as a stable copy, whose engine compatibility is confirmed at startup so that a missing or too-old engine produces a clear, actionable message instead of a raw execution failure.

## User Experience

The owner runs one installation command, opens a new terminal, types the client's name and gets a session against a compatible engine. If the engine is absent, too old or unable to state its version, the session does not start, and the message names the version required, the version found or offered where one is known, and the action that fixes it. The owner never has to guess whether the installed copy is stable or whether an engine an earlier run left in place is the one being used.

## Roadmap

—

## Goals

- Make it observable that the delivered client still installs as a stable copy and starts by name independently of where its source lives.
- Make it observable that an engine at or above the declared minimum lets the session start without a compatibility notice.
- Make it observable that a missing, too-old or unconfirmable engine refuses the session with a message naming the requirement and the action.
- Guarantee that one declared minimum governs both the startup confirmation and the combined installation.
- Keep the combined installation's four outcomes intact: install, keep, replace only on a strictly newer version, and fail with a naming message.
- Protect all of the above with the repository gate and bounded, reviewable evidence so the release audit can see it.

## Non-Goals

- Redesigning or extending the interactive agent environment; that is separate release work
- Pursuing Claude Code feature parity beyond the agreed 20/80 slice
- Changing the engine's own deliverable in any way
- Moving model access, sandbox execution, independent QA, review or release approval into the client
- Removing or altering the parameterized engine command surface used by scripts
- Assigning, changing or publishing a version, tag or release; the runtime owns that
- Depending on a release, package or image that does not exist yet
- Redesigning the engine's published version report
- Verifying behaviour against a live engine maintained outside the deliverable; only the client's own side of the published contract is guaranteed

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client lives in a second public repository in the same organization as the engine and is installed as its own command. | User decisions D-001, D-004, D-005, D-013 (docs/program/decisions.md) |
| — | The client is a thin UI over the engine: it does not call the model, read project files or run checks; model access, the sandbox, independent QA, review and release approval stay in the engine. | User decisions D-002, D-012, D-014 (docs/program/decisions.md) |
| — | The base parameterized engine command line stays in the engine and keeps working for scripts; the separate client replaces the interactive chat mode. | User decisions D-003, D-007 (docs/program/decisions.md) |
| — | Forgel and Forgel Code must install and run as one working pair: the installation offers both binaries together, is idempotent, compares versions when the engine is already present and installs only a strictly newer one, and the client declares a minimum supported engine version checked at startup so a missing or too-old engine produces a clear actionable message instead of a raw failure. | Released pair-installation decision recorded in the project runtime model (code 0.3.0 / main 0.1.0) |
| — | A single installation command is required; multi-step recipes, a hand-made environment, and an extra package manager that must itself be installed first are all rejected, and the installed command must be reachable from a new terminal without the owner editing anything by hand. | Owner feedback on the installation instruction, accepted as the release directive for the one-command installer |
| — | The previously invented machine-readable-failures requirement is cancelled and the recorded feature document is the source of truth. | User decision D-015 (docs/program/decisions.md) |

## Functional Requirements

- **FR-1**: Installed copy: installing the client as a stable copy places it independently of where its source lives and yields a command that starts it by name from any working directory with no further setup, states its own version when asked, and is unaffected by later edits to that source.
- **FR-2**: Installed copy: installing again over an existing installation succeeds and leaves exactly one working installed copy, needs no network access, and does not require the source afterwards.
- **FR-3**: Compatible engine: before any session work the client confirms that the engine it will use is at or above the declared minimum supported version; with a confirmed engine the session starts and no compatibility notice appears.
- **FR-4**: Compatible engine: the confirmation only reads the version the engine reports about itself, writes nothing, requires no project, no credential and no network, and leaves the engine installation it used unchanged.
- **FR-5**: Refusals: when the engine cannot be found or cannot be started, the client refuses to start a session and states that an engine at the declared minimum or newer is required together with the action that installs the engine.
- **FR-6**: Refusals: when the engine reports a version below the declared minimum, the client refuses to start a session and names both the version found and the version required, together with the action that installs a newer engine.
- **FR-7**: Refusals: when the engine's version report is absent, refused or carries no usable version, the client refuses to start a session, names the required minimum and the action, and never presents the engine as compatible.
- **FR-8**: One minimum: the minimum supported engine version is declared once, and the startup confirmation and the combined installation enforce that same value, so changing the declaration changes both and they cannot drift apart.
- **FR-9**: One minimum: the default installation still delivers the client together with a supported engine — an absent engine that meets the minimum is installed, a present engine that meets the minimum is kept untouched when the available engine is not strictly newer, a strictly newer available engine replaces it, and every other case ends as a failure naming the required minimum, the version found or offered and the action available; the installation can also be restricted to the client alone, touching no engine.
- **FR-10**: Evidence: the change carries concrete, bounded evidence for the behaviours above, so that a regression in installation or engine-version integration fails the repository gate instead of reaching the owner unnoticed.

## User Stories

- As the owner, I want to install the client once and start it by name from a new terminal, so that I am running a stable installed copy rather than working inside the source.
- As the owner, I want the client to confirm a compatible engine before doing anything, so that I do not discover a version mismatch in the middle of a session.
- As the owner, I want a missing or too-old engine to stop the client with a message that says what version is needed and what to do, so that I can fix it in one step instead of reading a raw execution error.
- As a maintainer, I want the repository gate to fail when installation or engine-version integration regresses, so that such a regression cannot ship silently in a release.

## Acceptance Criteria

- **AC-1**: A client installed as a stable copy, then started from a working directory unrelated to where its source lives, states its version and ends successfully.
- **AC-2**: Installing a second time over the same installation leaves the client startable and stating the same version, with network access unavailable.
- **AC-3**: With an engine at exactly the declared minimum, and separately with an engine above it, the installed client starts its session and shows no compatibility notice.
- **AC-4**: Starting the client leaves the engine installation it used unchanged, with the same version and the same files afterwards.
- **AC-5**: With no reachable engine, the client refuses to start a session and its message names the required minimum version and an action that installs the engine.
- **AC-6**: With an engine reporting a version below the minimum, the client refuses to start a session and its message names both the version found and the version required, with an action that installs a newer engine.
- **AC-7**: With a version report that is absent, refused or carries no usable version, the client refuses to start a session, names the required minimum and an action, and never presents the engine as compatible.
- **AC-8**: The minimum the startup confirmation enforces and the minimum the combined installation enforces are one declared value: altering the declaration alters both.
- **AC-9**: The combined installation shows each outcome — an absent engine meeting the minimum becomes installed; a present supporting engine is kept untouched when the available engine is not strictly newer; a strictly newer available engine replaces the present one; anything else fails with a message naming the required minimum, the version found or offered and the action available — and restricting the installation to the client alone touches no engine.
- **AC-10**: The change's evidence shows concretely and in bounded form the installed copy starting against a compatible engine and each of the three refusals.

## Work Packages

### 1. The installed copy stays startable
- Installed copy: installing the client as a stable copy places it independently of where its source lives and yields a command that starts it by name from any working directory with no further setup, states its own version when asked, and is unaffected by later edits to that source.
- Installed copy: installing again over an existing installation succeeds and leaves exactly one working installed copy, needs no network access, and does not require the source afterwards.
- A client installed as a stable copy, then started from a working directory unrelated to where its source lives, states its version and ends successfully.
- Installing a second time over the same installation leaves the client startable and stating the same version, with network access unavailable.

### 2. A compatible engine lets the session start
- Compatible engine: before any session work the client confirms that the engine it will use is at or above the declared minimum supported version; with a confirmed engine the session starts and no compatibility notice appears.
- Compatible engine: the confirmation only reads the version the engine reports about itself, writes nothing, requires no project, no credential and no network, and leaves the engine installation it used unchanged.
- With an engine at exactly the declared minimum, and separately with an engine above it, the installed client starts its session and shows no compatibility notice.
- Starting the client leaves the engine installation it used unchanged, with the same version and the same files afterwards.

### 3. Missing, too-old and unconfirmable engines are refused with an actionable message
- Refusals: when the engine cannot be found or cannot be started, the client refuses to start a session and states that an engine at the declared minimum or newer is required together with the action that installs the engine.
- Refusals: when the engine reports a version below the declared minimum, the client refuses to start a session and names both the version found and the version required, together with the action that installs a newer engine.
- Refusals: when the engine's version report is absent, refused or carries no usable version, the client refuses to start a session, names the required minimum and the action, and never presents the engine as compatible.
- With no reachable engine, the client refuses to start a session and its message names the required minimum version and an action that installs the engine.
- With an engine reporting a version below the minimum, the client refuses to start a session and its message names both the version found and the version required, with an action that installs a newer engine.
- With a version report that is absent, refused or carries no usable version, the client refuses to start a session, names the required minimum and an action, and never presents the engine as compatible.

### 4. One declared minimum governs the startup confirmation and the combined installation
- One minimum: the minimum supported engine version is declared once, and the startup confirmation and the combined installation enforce that same value, so changing the declaration changes both and they cannot drift apart.
- One minimum: the default installation still delivers the client together with a supported engine — an absent engine that meets the minimum is installed, a present engine that meets the minimum is kept untouched when the available engine is not strictly newer, a strictly newer available engine replaces it, and every other case ends as a failure naming the required minimum, the version found or offered and the action available; the installation can also be restricted to the client alone, touching no engine.
- The minimum the startup confirmation enforces and the minimum the combined installation enforces are one declared value: altering the declaration alters both.
- The combined installation shows each outcome — an absent engine meeting the minimum becomes installed; a present supporting engine is kept untouched when the available engine is not strictly newer; a strictly newer available engine replaces the present one; anything else fails with a message naming the required minimum, the version found or offered and the action available — and restricting the installation to the client alone touches no engine.

### 5. Bounded evidence the owner and the audit can rely on
- Evidence: the change carries concrete, bounded evidence for the behaviours above, so that a regression in installation or engine-version integration fails the repository gate instead of reaching the owner unnoticed.
- The change's evidence shows concretely and in bounded form the installed copy starting against a compatible engine and each of the three refusals.

## Scope Boundaries

- Installing the client as a stable copy that starts by name from any working directory independent of where its source lives
- Repeating the installation over an existing installation without leaving a second or a broken copy
- Confirming at startup that the engine in use meets the declared minimum supported version, and starting the session when it does
- Refusing to start with an actionable message when the engine is missing or cannot be started
- Refusing to start with an actionable message when the engine reports a version below the declared minimum
- Refusing to start with an actionable message when the engine's version cannot be read or confirmed
- Keeping one declared minimum engine version that both the startup confirmation and the combined installation enforce
- The combined installation's four outcomes: install an absent supported engine, keep a present supporting engine, replace it only with a strictly newer available engine, and fail with a naming message otherwise
- Verifying all of the above so that a regression fails the repository gate, and presenting bounded evidence for each behaviour
- Redesigning or extending the interactive agent environment; that is separate release work
- Pursuing Claude Code feature parity beyond the agreed 20/80 slice
- Changing the engine's own deliverable in any way
- Moving model access, sandbox execution, independent QA, review or release approval into the client
- Removing or altering the parameterized engine command surface used by scripts
- Assigning, changing or publishing a version, tag or release; the runtime owns that
- Depending on a release, package or image that does not exist yet
- Redesigning the engine's published version report
- Verifying behaviour against a live engine maintained outside the deliverable; only the client's own side of the published contract is guaranteed

## Risks

- The engine is delivered separately, so an engine that stops reporting a readable version, or reports one in an unexpected shape, cannot be caught here; only the client's own side of the contract is protected.
- The behaviour may already hold, in which case the change contributes verification and evidence only and must not duplicate or weaken existing coverage to look substantive.
- Evidence presented as open-ended narration previously exhausted reviewer inspection and produced no verdict; the evidence must stay short and concrete, and the gate rather than a reviewer must carry the proof.
- The declared minimum can drift from what the combined installation enforces, in which case the installation would place an engine the client then refuses.
- An installation step that depends on network reachability would make the gate fail at random on correct changes.
- A half-finished installation that leaves the earlier copy in place would make the stable-copy promise false while the gate stays green if only the happy path is observed.
- Terminal refusal behaviour can differ between shells and platforms; covering one shell would let the message regress for the owner.
- The interactive-environment release running in parallel touches the same client and could alter startup ordering, making the confirmation unreachable unless the gate covers it.

## Open Questions

- None.

## Assumptions

- Decided here: 'a stable copy' means an installation that is independent of where the source lives, starts by name from any directory, and is unaffected by later edits to that source.
- Decided here: a refusal message is adequate when it names the required minimum, names the version found or offered where one is known, and gives an action the owner can take; exact wording is free.
- Decided here: the evidence for the behaviour set is a short, concrete record attached to the change and judged by review, while the terminal-level behaviours themselves are judged by the repository gate.
- Decided here: version comparison ignores a leading marker and trailing zero components, so a release tag and a plain version denote the same version.
- Assumed: only the client's own side of the contract can be proven by this work; the engine is delivered separately and is not modified here, so its published contract is taken as recorded.
- Assumed: the shell and runtime the product already requires are the only prerequisites; nothing else must be installed first.
- Assumed: where the current gate already covers a criterion, the work confirms that coverage instead of replacing it.

## Related Documents

- docs/engine-contract.md
- README.md
- AGENTS.md
- FORGEL.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for the release-audit behaviour gap: installed copy, compatible-engine start, and missing/too-old engine refusals, with bounded evidence and gate coverage.
- 1.1.0 — split the requirements and acceptance into five cohesive work packages of at most four acceptance criteria each with integer indices; removed implementation detail from every list; corrected the evidence criterion to review only.
- 1.2.0 — gave every work package its title so the grouping is complete and unambiguous.
- 1.3.0 — removed repository and location wording from the non-goals and the remaining lists, restating them as product behaviour.


## Summary

Added bounded, end-to-end gate evidence for the release-audit gap: the delivered client installs as a stable copy, starts a session against a compatible engine, and refuses missing, too-old and unconfirmable engines with an actionable message. The product code already held every required behaviour, so the change is verification only (as the specification's risk section anticipates) and no product file was altered.

New module `tests/test_release_audit_installed.py` (13 scenarios, all through the real `install.sh` and the installed launcher run from a directory unrelated to the source tree):
- Installed copy: the installed command starts by name and by path from an unrelated directory and states its version; the copy is outside the source tree and ignores later edits to that source; a second installation with no index and every proxy pointing nowhere succeeds, leaves one dist-info, one launcher and one PATH block, states the same version, and still works after the source is deleted.
- Compatible engine: an engine at exactly the declared minimum and one above it both start the session, with the version confirmation recorded before the session work and no compatibility notice; a fingerprint (mode + content digest) of the engine installation and the version it reports are identical before and after the run.
- Refusals: no reachable engine, an engine that cannot be started, an engine below the minimum (names found and required), and absent / refused / unusable version reports all refuse the session, name the required minimum and the installing action, and never let the session work reach the engine.
- One declared minimum: with the declaration altered in a source copy, the combined installation fails naming the altered minimum and the offered version, while the installed client's own report and its startup confirmation enforce the same altered value against an engine below it.

Evidence that the gate really catches a regression: with the startup confirmation temporarily removed from the client, all refusal scenarios plus the one-minimum startup scenario failed (including the bare `engine forgel: executable not found: forgel`); the product file was restored byte-for-byte to its original content afterwards. The combined installation's four outcomes and the client-only restriction are already evidenced by `tests/test_install_engine.py` and were not duplicated; the new module's docstring names that coverage.

Verification: `python3 -m unittest tests.test_release_audit_installed -v` (13 tests, OK) and the repository gate `python3 -m unittest discover -s tests` (581 tests, OK).

## Files Changed

- `tests/test_release_audit_installed.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_release_audit_installed", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_installed", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_installed", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_installed.RefusalTest", "tests.test_release_audit_installed.OneDeclaredMinimumTest.test_the_startup_confirmation_enforces_the_same_declaration"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_installed", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_installed", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
.....................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 581 tests in 371.400s

OK

```

## Actions

- read_files: 4 file(s) — Understand the installer, compatibility check, engine integration and packaging.
- read_files: 5 file(s) — See existing coverage for installation and engine confirmation.
- bash: grep -n "def install\|class InstallerCase\|launcher\|--version\|def _run\|def _marker_count" tests/test_install.py | head -80 — Locate the installer test harness helpers.
- read_file: forgel_code/__init__.py — Read the declared minimum version and version.
- search_files: class InstallerCase|def install\(|self\.launcher|def _marker_count @ tests/test_install.py — Find the installation harness helpers and launcher usage.
- search_files: --version|def main|compat.confirm|confirm\( @ forgel_code/cli.py — See how the CLI reports its version and where confirmation happens.
- read_file: tests/test_install.py — Read the InstallerCase harness to reuse it.
- read_file: forgel_code/cli.py — Read CLI version reporting and argument handling.
- search_files: engine_minimum|MIN_ENGINE_VERSION|_declared_minimum @ . — Find where the minimum is read and asserted across tests.
- read_file: tests/test_install.py — Read the installer environment defaults and helpers.
- read_file: install.sh — Read how the installer reads the present engine version and the minimum.
- search_files: write_launcher\(\) @ install.sh — Read the launcher the installer writes.
- read_file: forgel_code/cli.py — Read how the CLI reports version and confirmation failure.
- read_file: install.sh — Read the exact launcher content.
- read_file: tests/test_version_report.py — See how the declaration is checked today for single-source evidence.
- read_file: forgel_code/cli.py — Read the success report shape to assert session output.
- read_file: tests/test_install.py — Read the _run helper signature.
- read_file: forgel_code/cli.py — Read success output printing.
- read_file: tests/test_install_engine.py — Re-read the top of the engine install tests for import surface.
- read_file: forgel_code/render.py — Check human rendering of a generic engine answer.
- search_files: def __init__|CONFIG|xdg|expanduser @ forgel_code/session.py — Confirm the session file stays inside the temp HOME.
- read_file: forgel_code/session.py — Confirm session storage path is under HOME.
- write_file: tests/test_release_audit_installed.py — Add the end-to-end evidence module for installed copy, compatible engine and refusals.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed', '-v'] — Run the new evidence tests.
- edit_file: tests/test_release_audit_installed.py — Let the shared installation carry the scenario engine log variable.
- bash: cd /Users/okalistratov/Documents/sites/code && grep -n "plain_install()" tests/test_release_audit_installed.py — Find refusal tests that should use the shared installation helper.
- search_files: plain_install\(\) @ tests/test_release_audit_installed.py — Locate the refusal tests that must use installed_once.
- read_file: tests/test_release_audit_installed.py — Read the refusal tests to replace the shared-install call.
- edit_file: tests/test_release_audit_installed.py — Use the shared installation that carries the scenario engine log.
- edit_file: tests/test_release_audit_installed.py — Use the shared installation that carries the scenario engine log.
- edit_file: tests/test_release_audit_installed.py — Use the shared installation that carries the scenario engine log.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed', '-v'] — Re-run the new evidence tests after the fix.
- edit_file: tests/test_release_audit_installed.py — Start each refusal scenario from an empty engine call log.
- edit_file: tests/test_release_audit_installed.py — Start each refusal scenario from an empty engine call log.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed', '-v'] — Re-run the evidence tests after clearing the shared log.
- edit_file: forgel_code/cli.py — Temporarily remove the startup confirmation to prove the new evidence catches the regression.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed.RefusalTest', 'tests.test_release_audit_installed.OneDeclaredMinimumTest.test_the_startup_confirmation_enforces_the_same_declaration'] — Confirm the refusal evidence fails when the startup confirmation regresses.
- edit_file: forgel_code/cli.py — Restore the product code the probe temporarily changed.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository gate with the restored product code.
- search_files: 126|not executable|cannot be started|chmod\(0o644\) @ tests — Check whether the cannot-be-started engine path is already evidenced.
- edit_file: tests/test_release_audit_installed.py — Add the cannot-be-started refusal required by the refusal work package.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed', '-v'] — Verify the added cannot-be-started refusal test.
- read_file: tests/test_release_audit_installed.py — Review the scenario harness for leftovers.
- read_file: tests/test_release_audit_installed.py — Review the refusal and declaration scenarios.
- edit_file: tests/test_release_audit_installed.py — Show the installed command starting by name from an unrelated directory.
- edit_file: tests/test_release_audit_installed.py — Assert the installation lives outside the source tree.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed', '-v'] — Verify the added by-name start test and stronger placement assertions.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the full repository gate on the final change.
