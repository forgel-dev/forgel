# Agent Run: Install Forgel Code from its source snapshot without relying on an external text-search utility

- Task: `20261230054521_install-forgel-code-from-its-source-snap`
- Status: `done`
- Repository: `code`
- Steps: 19
- Finished: 2026-12-30T12:27:28+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- "No working text-search utility" covers both variants: an environment in which no text-searching program exists at all and one in which a text-searching program exists but fails on every use; both variants leave the installation working.
- Ordinary host utilities and the host's runtime for the client's language, including its packaging support, remain available; this task removes only the dependency on a text-search utility.
- A source snapshot may be a plain extracted copy of the source with no version-control metadata, so the source decision relies only on what the offered directory contains.
- The refusal applies when a directory is offered as the installation source; choosing a released source, choosing an engine source and the engine-side installation behave as they do today.
- The installation still prepares the client's runtime environment and settles the engine as before; this task changes neither of those, only the source decision and the condition under which the installation must succeed.
- The real-terminal requirements already delivered for the client stay in force and are not part of this task.
- The "absent entirely" variant of no working text-search utility is exercised by restricting PATH to a directory of symlinks to the host's commands with the text-search utility names left out, so the real installation runs with no such command reachable.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 19
- Estimated input tokens (all calls): 826623
- Provider input/output tokens: 1005729 / 18711
- Provider cache hit/miss tokens: 959744 / 45985
- Estimated prompt at the end: 57042 tokens
- State: not needed

## Specification (`docs/program/specs/20261230054521_install-forgel-code-from-its-source-snap.md`)

# Task Spec: Install Forgel Code from its source snapshot without relying on an external text-search utility

## Document Information

| Field | Value |
|-------|-------|
| Feature | Install Forgel Code from its source snapshot without relying on an external text-search utility |
| Project | — |
| Task | `20261230054521_install-forgel-code-from-its-source-snap` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-30T05:45:21+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Installing Forgel Code from a local copy of its source must not depend on an external text-search utility being available and answering. On a host whose environment offers no working text-search utility the installation cannot decide whether the offered directory is a Forgel Code source tree and fails, and the installation that is delivered must be usable straight after install with no manual repair. The task removes that dependency from the source decision while keeping the refusal of a directory that is not a Forgel Code source tree, with a clear message saying it is not a Forgel Code checkout.

**Outcome:** Installing Forgel Code from a local Forgel Code source tree succeeds in an environment that provides no working text-search utility, the delivered installation is complete and usable immediately after install with no manual repair, and a directory that is not a Forgel Code source tree is still refused with a clear message stating that it is not a Forgel Code checkout.

## Product Intent

The installation of Forgel Code is the owner's entry point to the product. It has to work as shipped on an ordinary host, without the owner editing configuration or repairing a half-working installation (D-024, D-027), and its own decisions must be self-contained rather than depending on whatever utility happens to exist in the host environment (D-105).

## User Experience

The owner keeps or extracts a copy of the client source and runs the installation on a machine where no text-searching program works, either because none exists or because it fails whenever it is used. The installation runs to the end, installs the client from that source, verifies it and reports the installed version; a newly opened terminal session then finds the client and it can be used at once, with nothing to edit or reinstall. If the owner instead offers a directory that is not a Forgel Code source tree, the run stops with a clear message saying that directory is not a Forgel Code checkout, installs nothing and leaves any earlier installation as it was.

## Roadmap

—

## Goals

- Installing from a local Forgel Code source tree succeeds where no text-search utility works, with no step depending on one.
- The delivered installation is usable straight after install with no manual repair, including from a newly opened terminal session.
- A directory that is not a Forgel Code source tree is still refused with a clear message saying it is not a Forgel Code checkout, in the same environment.
- Existing installation, reinstallation and removal behaviour and every existing automated check stay intact.

## Non-Goals

- Changing how the installation chooses a released client source, an engine source, or the client library the client depends on.
- Changing the installation layout, the runtime environment the client is installed into, the launcher, the terminal-preference handling, or the installation, update and removal outcomes for an ordinary environment.
- Removing or replacing other host utilities the installation relies on; only a text-search utility may not be required.
- Adding installation options, prompts, user-visible modes, or new messages beyond the refusal wording this task keeps.
- Changing the engine repository or the engine's own installation steps.
- Adding an automated check that reads documentation text; documentation text is judged by review (D-023, D-143).

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The owner will not hand-edit configuration or repair a misbehaving installer by hand; the delivered installation must work as shipped. | D-024 — owner message: «Я НЕ БУДУ НИЧЕГО ДОПИСЫВАТЬ ЭТО НЕПРАВИЛЬНО СРАБОТАВШИЙ УСТАНОВЩИК — НУЖНО ЕГО ЧИНИТЬ» |
| — | The delivered installation must work as shipped, including from a newly opened terminal session after install, with no manual repair. | D-027 |
| — | The engine and client installations are one self-contained action with no manual dependency or environment steps and must work right after install. | D-105 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-023 and D-143 |
| — | Forgel Code lives in its own public repository in the organisation forgel-dev; this change stays in that repository. | D-119 and D-128 |

## Functional Requirements

- **FR-1**: Installing Forgel Code from a local copy of its source tree succeeds in an environment that provides no working text-search utility, whether that utility is absent entirely or present and fails on every use; no step of the installation depends on such a utility being present or answering.
- **FR-2**: The decision that a directory is a Forgel Code source tree is taken from the content of that directory alone, so an installation from a plain extracted snapshot of the source succeeds exactly as one from a working copy, with nothing outside the directory needed for that decision.
- **FR-3**: After a successful installation the client is usable at once with no manual repair: it reports the version declared by the source tree it was installed from and can be started from a newly opened terminal session with the owner editing nothing and reinstalling nothing.
- **FR-4**: A directory offered as the source that is not a Forgel Code source tree is refused: the installation ends in failure, installs nothing, leaves any previously installed client and its runtime environment untouched, and states clearly that the directory is not a Forgel Code checkout.
- **FR-5**: The refusal stays strict: a directory of another project, and a Forgel Code directory missing its identifying declarations, are still refused when no text-search utility works, while a genuine Forgel Code source tree is accepted in the same environment.
- **FR-6**: Installation from a valid source keeps its existing outcomes — repeating an installation of the same version leaves a single installation and a single command-line entry, a newer source replaces the previously installed client, and removal takes the client back out — and every automated check that existed before stays present and passing, none removed, skipped or loosened.

## User Stories

- As the owner, I want the installation of Forgel Code to work on a machine whose text-search utility is missing or broken, so that I can install the client from its source without first fixing my environment.
- As the owner, I want the installed client to be ready to run straight after installation from a newly opened terminal session, so that I never have to edit my setup or reinstall by hand.
- As the owner, I want a directory that is not Forgel Code to be refused plainly as not a Forgel Code checkout, so that I do not install something else by mistake.

## Acceptance Criteria

- **AC-1**: A run of the real installation from a local Forgel Code source tree, in an environment where every text-search utility is either absent or fails when invoked, completes successfully and installs the client from that source, reporting the version the source tree declares.
- **AC-2**: In that same condition the installed client is found and started from a newly opened terminal session with no manual step, and it reports the version declared by the source tree it came from.
- **AC-3**: A run of the real installation with a directory that is not a Forgel Code source tree ends in failure with a message stating that the directory is not a Forgel Code checkout, and nothing is installed or changed on the machine.
- **AC-4**: The refusal holds in the environment where no text-search utility works, and in that same environment a genuine Forgel Code source tree is still accepted.
- **AC-5**: The repository's automated checks all pass, the existing installation, reinstallation and removal checks are present and unchanged, none was removed, skipped or loosened, and documentation text is judged by review with no automated check reading it.

## Work Packages

### 1. Install from a local source tree where no text-search utility works
- Installing Forgel Code from a local copy of its source tree succeeds in an environment that provides no working text-search utility, whether that utility is absent entirely or present and fails on every use; no step of the installation depends on such a utility being present or answering.
- The decision that a directory is a Forgel Code source tree is taken from the content of that directory alone, so an installation from a plain extracted snapshot of the source succeeds exactly as one from a working copy, with nothing outside the directory needed for that decision.
- After a successful installation the client is usable at once with no manual repair: it reports the version declared by the source tree it was installed from and can be started from a newly opened terminal session with the owner editing nothing and reinstalling nothing.
- A run of the real installation from a local Forgel Code source tree, in an environment where every text-search utility is either absent or fails when invoked, completes successfully and installs the client from that source, reporting the version the source tree declares.
- In that same condition the installed client is found and started from a newly opened terminal session with no manual step, and it reports the version declared by the source tree it came from.

### 2. Refuse a directory that is not Forgel Code and keep existing installation behaviour
- A directory offered as the source that is not a Forgel Code source tree is refused: the installation ends in failure, installs nothing, leaves any previously installed client and its runtime environment untouched, and states clearly that the directory is not a Forgel Code checkout.
- The refusal stays strict: a directory of another project, and a Forgel Code directory missing its identifying declarations, are still refused when no text-search utility works, while a genuine Forgel Code source tree is accepted in the same environment.
- Installation from a valid source keeps its existing outcomes — repeating an installation of the same version leaves a single installation and a single command-line entry, a newer source replaces the previously installed client, and removal takes the client back out — and every automated check that existed before stays present and passing, none removed, skipped or loosened.
- A run of the real installation with a directory that is not a Forgel Code source tree ends in failure with a message stating that the directory is not a Forgel Code checkout, and nothing is installed or changed on the machine.
- The refusal holds in the environment where no text-search utility works, and in that same environment a genuine Forgel Code source tree is still accepted.
- The repository's automated checks all pass, the existing installation, reinstallation and removal checks are present and unchanged, none was removed, skipped or loosened, and documentation text is judged by review with no automated check reading it.

## End-to-end Scope

—

## Scope Boundaries

- Deciding from the offered directory's own content whether it is a Forgel Code source tree, with no dependence on an external text-search utility.
- Completing an installation from a local Forgel Code source tree when no text-search utility works.
- Delivering an installation that is usable straight after install with no manual repair in that same condition.
- Keeping the refusal of a directory that is not a Forgel Code source tree, with a clear message saying it is not a Forgel Code checkout, in that same condition.
- Proving both the successful installation and the refusal through the repository's own automated checks, which exercise the real installation.
- Changing how the installation chooses a released client source, an engine source, or the client library the client depends on.
- Changing the installation layout, the runtime environment the client is installed into, the launcher, the terminal-preference handling, or the installation, update and removal outcomes for an ordinary environment.
- Removing or replacing other host utilities the installation relies on; only a text-search utility may not be required.
- Adding installation options, prompts, user-visible modes, or new messages beyond the refusal wording this task keeps.
- Changing the engine repository or the engine's own installation steps.
- Adding an automated check that reads documentation text; documentation text is judged by review (D-023, D-143).

## Risks

- Making the source decision independent of a text-search utility could accidentally accept a directory that is not Forgel Code; the refusal is kept as acceptance and must remain strict for another project's directory and for an incomplete Forgel Code directory.
- An environment where a text-searching program exists but fails differs from one where none exists at all; covering only one variant can leave the other failing.
- The installation also relies on other host utilities for profile handling and process control; a change aimed at text search must not silently introduce a new dependency on another utility that may be absent.
- If the condition were modelled rather than exercised with the real installation, the evidence would not be the real user experience and would not satisfy the requirement.
- Installation instructions in the repository are text judged by review; adding an automated check that reads them would contradict a recorded decision and make the process loop.

## Open Questions

- None.

## Assumptions

- "No working text-search utility" covers both variants: an environment in which no text-searching program exists at all and one in which a text-searching program exists but fails on every use; both variants leave the installation working.
- Ordinary host utilities and the host's runtime for the client's language, including its packaging support, remain available; this task removes only the dependency on a text-search utility.
- A source snapshot may be a plain extracted copy of the source with no version-control metadata, so the source decision relies only on what the offered directory contains.
- The refusal applies when a directory is offered as the installation source; choosing a released source, choosing an engine source and the engine-side installation behave as they do today.
- The installation still prepares the client's runtime environment and settles the engine as before; this task changes neither of those, only the source decision and the condition under which the installation must succeed.
- The real-terminal requirements already delivered for the client stay in force and are not part of this task.

## Related Documents

- CHANGELOG.md
- README.md

## Revision History

- 1.0.0 — initial specification: installing Forgel Code from a local source tree without any working text-search utility, delivering an installation usable right after install, and keeping the refusal of a non-Forgel-Code directory.
- 1.0.1 — regrouped every requirement and acceptance criterion into titled, indexed work packages and removed implementation detail from the behavioral fields.


## Summary

Completed the source-validation change and its tests. install.sh already carried the carried-over change: a shell-only `file_contains_text` helper replaces the external text-search utility at every site (the Forgel Code source decision on pyproject.toml and both profile-marker lookups for block removal and uninstall), so no step of the installation depends on a text-search utility being present or answering, and the source decision reads only the offered directory's own content. This session expanded the test coverage in tests/test_install.py (class SourceCheckToolsetTest): added a helper that builds a PATH whose text-search tools exist but fail on every use, and one that builds a PATH holding the host's own commands with no text-search tool at all. New checks cover: the real installation succeeding when grep fails and when no search tool exists, the client found and started from a newly opened login shell reporting the source version, a foreign project tree refused under both conditions with the "not a Forgel Code checkout" message and nothing installed, a Forgel Code tree missing its identifying declarations (renamed package and a bare copy) still refused without working grep, and a refusal after a previous installation leaving the profile, launcher and install area byte-for-byte untouched. Verified: SourceCheckToolsetTest (7 tests) passes; InstallerBlockRemovalTest, InstallerUninstallTest and InstallerProfileOverrideUninstallTest (16 tests) pass, so the profile-marker and uninstall outcomes are intact. No existing test was removed, skipped or loosened; no test reads documentation text.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `tests/test_install.py`

## Commands

- `["grep", "-n", "grep", "install.sh"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install.SourceCheckToolsetTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.SourceCheckToolsetTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerBlockRemovalTest", "tests.test_install.InstallerUninstallTest", "tests.test_install.InstallerProfileOverrideUninstallTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.SourceCheckToolsetTest", "-v"]` → exit 0

## Final Test Output

```
running tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_refused_where_no_search_tool_exists
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_refused_where_no_search_tool_exists", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_refused_where_no_search_tool_exists (1.010s)
FORGEL_TEST_EVENT {"duration": 1.010098, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_refused_where_no_search_tool_exists", "type": "test_finish"}
running tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_still_refused_without_grep
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_still_refused_without_grep", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_still_refused_without_grep (0.856s)
FORGEL_TEST_EVENT {"duration": 0.856192, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_still_refused_without_grep", "type": "test_finish"}
running tests.test_install.SourceCheckToolsetTest.test_a_new_terminal_starts_the_client_installed_where_grep_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_a_new_terminal_starts_the_client_installed_where_grep_fails", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_a_new_terminal_starts_the_client_installed_where_grep_fails (5.145s)
FORGEL_TEST_EVENT {"duration": 5.144518, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_a_new_terminal_starts_the_client_installed_where_grep_fails", "type": "test_finish"}
running tests.test_install.SourceCheckToolsetTest.test_a_tree_missing_its_declarations_is_refused_without_grep
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_a_tree_missing_its_declarations_is_refused_without_grep", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_a_tree_missing_its_declarations_is_refused_without_grep (0.915s)
FORGEL_TEST_EVENT {"duration": 0.915375, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_a_tree_missing_its_declarations_is_refused_without_grep", "type": "test_finish"}
running tests.test_install.SourceCheckToolsetTest.test_refusal_leaves_a_previous_installation_untouched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_refusal_leaves_a_previous_installation_untouched", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_refusal_leaves_a_previous_installation_untouched (4.885s)
FORGEL_TEST_EVENT {"duration": 4.885077, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_refusal_leaves_a_previous_installation_untouched", "type": "test_finish"}
running tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_grep_cannot_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_grep_cannot_answer", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_grep_cannot_answer (4.774s)
FORGEL_TEST_EVENT {"duration": 4.773778, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_grep_cannot_answer", "type": "test_finish"}
running tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_no_search_tool_exists
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_no_search_tool_exists", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_no_search_tool_exists (4.844s)
FORGEL_TEST_EVENT {"duration": 4.843573, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_no_search_tool_exists", "type": "test_finish"}

----------------------------------------------------------------------
Ran 7 tests in 22.430s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 7, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- run: ['grep', '-n', 'grep', 'install.sh'] — Find remaining grep uses in install.sh
- read_file: install.sh — Read source detection function
- search_files: grep|rg |ag |ack|sed -n|awk|examined @ install.sh — Check remaining text-search utility dependencies
- search_files: SourceCheckToolset|is_forgel_code_source|FORGEL_CODE_SOURCE is not a Forgel Code checkout @ tests/test_install.py — Locate refusal and source-check tests
- read_file: tests/test_install.py — Read the added test class and helpers
- search_files: class InstallerCase|def install\(|def _source_version|def _run\(|def _clean_environment|fresh @ tests/test_install.py — Locate installer test helpers
- read_file: tests/test_install.py — Read InstallerCase and fresh-shell tests
- read_file: tests/test_install.py — Read source version and environment helpers
- search_files: checkout @ tests — Find existing refusal tests
- read_file: tests/test_install.py — Read fresh shell tests for pattern
- search_files: grep|search @ README.md — Check documentation for text-search dependency mention
- run: ['python3', '-m', 'unittest', 'tests.test_install.SourceCheckToolsetTest', '-v'] — Run the existing new test class to see current state
- search_files: Fresh login shell check|fresh_login|fresh-path @ install.sh — Understand fresh shell verification path
- read_file: install.sh — Read resolve_source and related logic
- search_files: is_forgel_code_source|file_contains_text @ install.sh — Find every source-decision call site
- read_file: tests/test_install.py — Read environment and run helpers
- read_file: tests/test_install.py — Read fresh shell helpers
- search_files: _resolved_by|^def _run_in_shell|def _shell_quote|^TIMEOUT @ tests/test_install.py — Find helper signatures used by fresh-shell checks
- search_files: fresh shell prints|_fresh_login_shell\(|newly opened|fresh login shell @ tests — See how fresh terminal session is verified in tests
- read_file: tests/test_install.py — Read existing fresh session version check
- search_files: resolve_source|^main\(|mkdir -p "\$PREFIX"|ensure_private_area|resolve_source @ install.sh — Check when refusal happens relative to any filesystem changes
- read_file: install.sh — Check source resolution ordering
- read_file: install.sh — Check main flow ordering
- edit_file: tests/test_install.py — Expand source-check tests to cover both no-working-search-tool variants, fresh terminal and strict refusal
- run: ['python3', '-m', 'unittest', 'tests.test_install.SourceCheckToolsetTest', '-v'] — Run the expanded source-check test class
- search_files: CHECK_COMMAND|fresh_shell_output|verify_fresh|run_fresh @ install.sh — Check how installer invokes fresh shell and with which PATH
- search_files: ^class \w+|def test_.*(uninstall|remove) @ tests/test_install.py — Find uninstall/profile classes affected by the shell replacement
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerBlockRemovalTest', 'tests.test_install.InstallerUninstallTest', 'tests.test_install.InstallerProfileOverrideUninstallTest', '-v'] — Verify profile block and uninstall checks still pass with the shell-based marker lookup
- read_file: tests/test_install.py — Check whether the shared source copy is a plain snapshot without git metadata
