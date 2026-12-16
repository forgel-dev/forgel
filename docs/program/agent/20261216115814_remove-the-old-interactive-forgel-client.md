# Agent Run: Remove the old interactive Forgel client started without a command

- Task: `20261216115814_remove-the-old-interactive-forgel-client`
- Status: `done`
- Repository: `main`
- Steps: 68
- Finished: 2026-12-16T12:22:00+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Per the specification assumption, `forgel chat` remains an explicitly parameterized console operation and is still listed among the engine's offered operations; only the bare no-request launch no longer opens it.
- The no-request launch prints its operation description to standard output and returns exit code 2.
- The operation list is derived from the real dispatch tables (entry operations, client commands and legacy CLI parser) so it names only operations the engine offers.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 68
- Estimated input tokens (all calls): 11142050
- Provider input/output tokens: 10603742 / 63453
- Provider cache hit/miss tokens: 10445440 / 158302
- Estimated prompt at the end: 215338 tokens
- State: not needed

## Specification (`docs/program/specs/20261216115814_remove-the-old-interactive-forgel-client.md`)

# Task Spec: Remove the old interactive Forgel client started without a command

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove the old interactive Forgel client started without a command |
| Project | — |
| Task | `20261216115814_remove-the-old-interactive-forgel-client` |
| Plan | `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-16T11:58:14+00:00 |
| Source | Plan `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The product still exposes an old interactive Forgel client that starts when the engine is launched with no request. The owner decided that this legacy entry must be removed, so the interactive experience lives solely in Forgel Code and the explicitly parameterized operation surface becomes the engine's only entry point.

**Outcome:** Launching the engine with no request no longer opens an interactive client: the engine shows a description of the operations it offers and ends by itself. Every explicitly parameterized operation, including the free-text entry and its machine-readable output, behaves exactly as before. No launch path in the engine begins the retired interactive client, user-facing documentation no longer presents a no-request launch as an interactive client, and checks of the retired behaviour are removed or updated without weakening any other check.

## Product Intent

Forgel Code is the thin interactive client over the engine's parameterized operations, and the engine keeps only its parameterized operation surface as an entry point. The former interactive client reached by launching the engine without a request is removed because Forgel Code replaced it.

## User Experience

A person who launches the engine without a request sees a short list of the operations available and gets their prompt back instead of being dropped into an old interactive session. Interactive work happens in Forgel Code. Scripts and integrations are unaffected because every explicitly parameterized operation behaves as before.

## Roadmap

—

## Goals

- Remove the interactive client started by launching the engine with no request.
- Make the parameterized operation surface the only entry point of the engine.
- Keep every explicitly parameterized operation, the free-text entry and the machine-readable output unchanged.
- Leave no operation, option, default or fallback that begins the retired interactive client.
- Reflect the removal in user-facing documentation and keep the remaining checks green without weakening them.

## Non-Goals

- Removing or changing any explicitly parameterized engine operation, including the free-text entry and the messaging gateway.
- Changing Forgel Code or any repository other than the engine repository.
- Changing audit behaviour, the declared end-to-end scenario set, native tool calling or any other release item.
- Adding any new interactive mode, prompt or session to the engine.
- Replacing the retired client with a different interactive path in the engine.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The old interactive Forgel client invoked by launching the engine without arguments must be removed. | D-076 in docs/program/decisions.md; owner message, item 4: «Удалить старый интерактивный клиент Forgel (вызов `forgel` без аргументов).» |
| — | The base parameterized command line stays in the engine; the separate client replaces the interactive mode. | D-003 in docs/program/decisions.md; owner, 2026-11-16 18:31 |
| — | The interactive client moves to a separate public repository in the same organization as the engine and is a thin UI over the engine's parameterized operations; model access, the sandbox, independent verification, review and release approval stay in the engine. | D-001, D-002, D-005 and D-012 in docs/program/decisions.md |
| — | The single free-text engine entry is the dedicated free-text operation; every client-facing operation is an explicitly parameterized operation with an optional machine-readable output. | D-007 in docs/program/decisions.md; owner, 2026-11-16 18:34 |
| — | The work order was: machine-readable engine operations first, then the client repository and the console move, then removal of the replaced interactive mode from the engine. | D-006 in docs/program/decisions.md |

## Functional Requirements

- **FR-1**: A launch of the engine with no request must not begin an interactive session: the engine shows a description of the operations it offers and finishes by itself without presenting a prompt or waiting for further input.
- **FR-2**: A launch of the engine with no request must end in an unsuccessful outcome, signalling that no operation was requested.
- **FR-3**: The operation description shown on a launch with no request must name only operations the engine actually offers and must not present any retired interactive entry among the ways to start the engine.
- **FR-4**: Every explicitly parameterized operation offered before this change must remain offered with the same names, accepted inputs and observable outcome, including its machine-readable output form and its reading for people.
- **FR-5**: The single free-text entry operation must keep accepting free text and producing the same recorded result it produced before.
- **FR-6**: A launch naming an unrecognised operation or an invalid parameter must report the problem and end unsuccessfully, and must never fall into a retired interactive session.
- **FR-7**: No launch path may begin a retired interactive session: no operation, option, default behaviour or fallback may open an interactive prompt or session loop.
- **FR-8**: User-facing documentation must present the parameterized operation surface as the engine's entry point, must no longer describe a no-request launch as an interactive client, and must attribute the interactive experience to Forgel Code.
- **FR-9**: Checks covering the retired interactive behaviour must be removed or updated to the new behaviour; no other check may be removed, skipped or weakened, and documentation is judged by reading it rather than by an automated check.

## User Stories

- As the Forgel owner, I want a launch of the engine without a request to show the available operations and finish, so that no second, legacy interactive client competes with Forgel Code.
- As a script or automation author, I want every explicitly parameterized engine operation and its output to remain unchanged, so that removing the legacy client does not break my integration.
- As a maintainer, I want the retired interactive behaviour gone from every launch path and its checks updated, so that no hidden interactive path can reappear.

## Acceptance Criteria

- **AC-1**: A launch of the engine with no request shows a description of the operations available and ends unsuccessfully, verified by the repository test gate.
- **AC-2**: A launch of the engine with no request finishes on its own in a real interactive terminal session without presenting a prompt or awaiting input, verified by the repository test gate and by review.
- **AC-3**: The operation description shown on such a launch names only offered operations and contains no retired interactive entry among the ways to start the engine, verified by the repository test gate and by review.
- **AC-4**: The repository's existing checks of explicitly parameterized operations pass unchanged and their observable outputs are the same, verified by the repository test gate.
- **AC-5**: The free-text entry operation still accepts text and returns the same recorded result as before, verified by the repository test gate.
- **AC-6**: An unrecognised operation or an invalid parameter produces an error report and an unsuccessful outcome with no interactive session, verified by the repository test gate.
- **AC-7**: Review confirms that no launch path begins a retired interactive session, that checks of that behaviour are removed or updated, and that no other check was removed, skipped or weakened; the remaining checks pass in the repository test gate.
- **AC-8**: Review of the user-facing documentation confirms the parameterized operation surface is presented as the engine entry point, the retired interactive launch is no longer described, and the interactive experience is attributed to Forgel Code; documentation is judged by reading it and never by an automated check.

## Work Packages

### 1. No-request launch behaviour
- A launch of the engine with no request must not begin an interactive session: the engine shows a description of the operations it offers and finishes by itself without presenting a prompt or waiting for further input.
- A launch of the engine with no request must end in an unsuccessful outcome, signalling that no operation was requested.
- The operation description shown on a launch with no request must name only operations the engine actually offers and must not present any retired interactive entry among the ways to start the engine.
- A launch of the engine with no request shows a description of the operations available and ends unsuccessfully, verified by the repository test gate.
- A launch of the engine with no request finishes on its own in a real interactive terminal session without presenting a prompt or awaiting input, verified by the repository test gate and by review.
- The operation description shown on such a launch names only offered operations and contains no retired interactive entry among the ways to start the engine, verified by the repository test gate and by review.

### 2. Parameterized operation surface preserved
- Every explicitly parameterized operation offered before this change must remain offered with the same names, accepted inputs and observable outcome, including its machine-readable output form and its reading for people.
- The single free-text entry operation must keep accepting free text and producing the same recorded result it produced before.
- A launch naming an unrecognised operation or an invalid parameter must report the problem and end unsuccessfully, and must never fall into a retired interactive session.
- The repository's existing checks of explicitly parameterized operations pass unchanged and their observable outputs are the same, verified by the repository test gate.
- The free-text entry operation still accepts text and returns the same recorded result as before, verified by the repository test gate.
- An unrecognised operation or an invalid parameter produces an error report and an unsuccessful outcome with no interactive session, verified by the repository test gate.

### 3. Complete removal and consistency
- No launch path may begin a retired interactive session: no operation, option, default behaviour or fallback may open an interactive prompt or session loop.
- User-facing documentation must present the parameterized operation surface as the engine's entry point, must no longer describe a no-request launch as an interactive client, and must attribute the interactive experience to Forgel Code.
- Checks covering the retired interactive behaviour must be removed or updated to the new behaviour; no other check may be removed, skipped or weakened, and documentation is judged by reading it rather than by an automated check.
- Review confirms that no launch path begins a retired interactive session, that checks of that behaviour are removed or updated, and that no other check was removed, skipped or weakened; the remaining checks pass in the repository test gate.
- Review of the user-facing documentation confirms the parameterized operation surface is presented as the engine entry point, the retired interactive launch is no longer described, and the interactive experience is attributed to Forgel Code; documentation is judged by reading it and never by an automated check.

## End-to-end Scope

—

## Scope Boundaries

- Removing the interactive client that starts when the engine is launched with no request, together with the behaviour used only by that client.
- Defining the engine's behaviour on a launch with no request: show the available operations and finish.
- Keeping every explicitly parameterized operation and its observable output unchanged.
- Updating user-facing documentation that describes how the engine is started and where the interactive experience lives.
- Removing or changing any explicitly parameterized engine operation, including the free-text entry and the messaging gateway.
- Changing Forgel Code or any repository other than the engine repository.
- Changing audit behaviour, the declared end-to-end scenario set, native tool calling or any other release item.
- Adding any new interactive mode, prompt or session to the engine.
- Replacing the retired client with a different interactive path in the engine.

## Risks

- Presentation or input capabilities shared with the explicitly parameterized console operation or the messaging gateway could be removed wholesale, breaking unrelated behaviour.
- An unrecognised-operation path that previously opened the interactive client could survive as a fallback unless the removal is checked through operation recognition.
- User-facing documentation describing the retired interactive launch may lag behind; because documentation is never tested, the review step must check it explicitly.
- Any script or local habit that relies on a no-request launch starting an interactive client will now see an operation list and an unsuccessful outcome; this is the intended behaviour and should be stated in the report.

## Open Questions

- None.

## Assumptions

- A launch with no request ends unsuccessfully because no operation was asked for; this behaviour is chosen here and is observable.
- The parameterized console operation and the messaging gateway remain part of the explicit operation surface; neither is the client reached by launching the engine without a request, so both stay.
- Forgel Code is the only intended interactive experience for the owner after this change.
- Behaviour shared with explicitly parameterized operations stays; only the behaviour that exists solely for the retired interactive client goes.
- The retired behaviour can be verified by local repository checks, so no declared program end-to-end scenario is affected by this change.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification for the task removing the legacy no-argument interactive Forgel client.
- 1.0.1 — grouped requirements and acceptance into cohesive titled work packages and restated them as observable behaviour only.


## Summary

Removed the legacy no-argument interactive launch. `forgel` with no operation no longer maps to `chat`; it prints a localized description of the operations the engine actually offers (derived from the real entry, client and legacy parsers), exits unsuccessfully, and never opens the console or waits for input. Unknown operations and invalid parameters still report an error and exit unsuccessfully without starting a session, while every explicitly parameterized operation, including `forgel chat`, `forgel say` and `forgel telegram`, is unchanged. Updated user-facing documentation (README entry-point and M0 sections, install and deploy docs, PLAN compatibility, setup hint and console docstring) to present the parameterized operation surface as the engine entry point, stop describing a no-request launch as interactive, and attribute interactive terminal work to Forgel Code.

Added `tests/test_cli_entry.py`: no-request launch lists only real operations and fails, no launch path calls the console, unrecognized operations and invalid parameters fail without a session, and a launch attached to a real pty finishes on its own without a prompt. Ran the new tests and the existing client, console, locale and version test modules; all passed.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `PLAN.md`
- `README.md`
- `docs/deploy.md`
- `docs/install.md`
- `src/forgel/cli.py`
- `src/forgel/console.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `tests/test_cli_entry.py`

## Commands

- `["ls", "docs/program/plans"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["python3", "-c", "import argcomplete"]` → exit 1
- `["ls"]` → exit 0
- `["ls", "src/forgel/locales"]` → exit 0
- `["ls", "tools"]` → exit 0
- `["python3", "-c", "import forgel, sys; print(forgel.__file__); print(sys.version)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over"]` → exit 0
- `["python3", "-m", "forgel"]` → exit 2
- `["python3", "-m", "forgel", "not-an-operation"]` → exit 2
- `["python3", "-m", "unittest", "tests.test_cli_entry", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_cli_entry", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_i18n", "tests.test_engine_version", "tests.test_client", "tests.test_console"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/cli.py", "src/forgel/console.py", "tests/test_cli_entry.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_cli_entry", "tests.test_i18n"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_cli_entry"]` → exit 0

## Final Test Output

```
......
----------------------------------------------------------------------
Ran 6 tests in 0.710s

OK

```

## Actions

- search_files: interactive @ src/forgel — Locate the interactive client implementation
- list_files — Survey the core engine source layout
- search_files: def main|def _main|def run_cli|if __name__|console|banner @ src/forgel/cli.py — Find CLI entry point and where console is invoked
- read_file: src/forgel/cli.py — Read CLI module header and command dispatch
- read_file: src/forgel/cli.py — Read the chat console command and dispatch
- read_file: src/forgel/cli.py — Read the CLI parser and main entry
- search_files: forgel chat|run_console|cmd_chat|banner|no arguments|without arguments|interactive client|interactive console @ . — Find all references to the interactive client, chat command and docs
- search_files: chat|run_console @ tests — Find tests covering chat and interactive client
- read_file: README.md — Read README to find entry point documentation
- read_file: PLAN.md — Read PLAN compatibility section on forgel chat and bare forgel
- read_file: docs/engine-behaviour.md — Read engine behaviour documentation
- search_files: main\(\[\]|main\(\)|no arguments|without arguments|bare|chat @ tests — Find tests for CLI main no-arg behavior
- search_files: D-076 @ docs — Find decision D-076 text
- search_files: интерактив|interactive|без аргумент|no argument|bare `forgel`|forgel chat @ docs/program — Find decisions and plan details about removing the old interactive client
- search_files: chat|commands|entry point|no request|usage @ src/forgel/cli.py — Inspect CLI structure for command list and usage output
- list_files — Locate decisions and state documents
- read_file: docs/program/specs/20261216115814_remove-the-old-interactive-forgel-client.md — Re-read spec header and any extra context
- search_files: add_parser\( @ src/forgel/cli.py — List all CLI subcommands
- search_files: def cmd_|say|forgel chat @ src/forgel/cli.py — Find command handlers including say
- bash: ls src/forgel — List engine modules to find the interactive client and entry surface
- search_files: say|maybe_dispatch|client @ src/forgel — Find the say command and client dispatch
- search_files: maybe_dispatch|def maybe_dispatch|"say"|'say' @ src/forgel — Find the parameterized operation dispatch layer
- read_file: src/forgel/__main__.py — Read the module entry point
- read_file: src/forgel/entry.py — Read the top-level entry point
- read_file: src/forgel/client.py — Read the parameterized operation dispatch module
- search_files: 20261216102138_fix-immediate-forgel-code-and-release-au @ docs/program — Find the plan covering this task
- read_file: docs/program/state.md — Read current program state for task context
- search_files: 20261216115814_remove-the-old-interactive-forgel-client @ docs/program — Find all artifacts of this task
- read_file: docs/program/specs/20261216115814_remove-the-old-interactive-forgel-client.md — Read the rest of the task specification
- read_file: src/forgel/console.py — Read the console module docstring and purpose
- read_file: src/forgel/chat.py — Read chat module docstring and purpose
- read_file: src/forgel/banner.py — Read banner module
- read_file: src/forgel/console.py — Read run_console entry point
- search_files: Fix immediate Forgel Code|remove-the-old-interactive|Remove the old interactive @ docs — Find the release plan document
- search_files: parameterized console|console operation|forgel chat|bare `forgel` @ docs — Find documentation about console operation and chat
- search_files: 20261216102138 @ . — Locate the plan artifact for this release
- run: ['ls', 'docs/program/plans'] — List plan files
- read_file: docs/program/plans/20261216102138_fix-immediate-forgel-code-and-release-au.md — Read the release plan governing this task
- run: ['ls', 'docs/program/tasks'] — List task documents
- read_file: docs/program/tasks/20261216115814_remove-the-old-interactive-forgel-client.json — Read the task record for constraints and repository
- run: ['ls', 'docs/program/specs'] — List spec files to find related specs
- read_file: docs/program/specs/20261215165428_remove-the-old-interactive-forgel-client.md — Read the earlier version of this task spec
- read_file: docs/program/tasks/20261215165428_remove-the-old-interactive-forgel-client.json — Read the earlier task record for carry-over context
- run: ['ls', 'docs/program/agent'] — Find artifacts of earlier attempts
- run: ['ls', 'tests'] — List test modules to locate CLI entry tests
- search_files: cli_main|from forgel.cli import main|from forgel.entry import|entry\.main|main\(\[\]\)|no arguments|arguments = \["chat"\]|"chat"\] @ tests — Find tests exercising no-argument CLI launch
- search_files: main\(\[\]|main\(\[\]\)|\[\"chat\"\]|\['chat'\]|run_console|cmd_chat @ . tests/**/*.py — Find any test asserting bare launch or chat command
- read_file: tests/test_console.py — Read console CLI tests
- search_files: console_commands|usage|cli_choose|no operation|operations @ src/forgel/i18n.py — Find translation strings for console commands and usage
- run: ['ls', 'src/forgel'] — List source modules
- search_files: console_commands|console_greeting|cli_error|cli_operation_stopped @ src/forgel/locales — Find usage and console strings in locale files
- search_files: def _set_ui_language @ src/forgel/cli.py — Find UI language helper in CLI
- search_files: forgel<|forgel` |forgel \|bare|forgel\b.*console|One Client|local console|console chat|forgel>  @ docs — Find documentation describing the interactive launch
- read_file: src/forgel/cli.py — Read UI language and settings helper
- read_file: docs/deploy.md — Read deploy doc intro referencing forgel chat
- search_files: forgel` alone|forgel chat|bare `forgel`|without arguments|no arguments|Inter[ac]tive|One Client|Scripted Client @ README.md — Find all README spots describing launch
- search_files: README|PLAN\.md|forgel chat|One Client|console @ tests — Check tests referencing docs or chat CLI
- read_file: tests/test_client.py — Read the client dispatch test around chat
- read_file: tests/test_engine_version.py — Read entry-point test patterns
- read_file: src/forgel/client_cli.py — Read client CLI imports and structure
- read_file: tests/test_client.py — Read test client scaffolding for writing entry-point tests
- read_file: pyproject.toml — Read console script entry point and package config
- search_files: forgel\.entry|forgel\.cli|console_scripts|scripts @ . *.toml — Find defined console entry points
- search_files: openpty|pty|isatty|Popen|subprocess @ tests test_*.py — Find patterns for real-terminal subprocess tests
- search_files: openpty|pty\.|isatty @ tests — Find terminal test helpers including e2e
- search_files: from \.cli|from forgel\.cli|import cli @ src/forgel — Check for circular imports involving cli module
- search_files: def build_parser|_SubParsersAction|add_subparsers @ src/forgel — Find parser builders for deriving operation names
- search_files: build_parser @ . — Find usages of cli build_parser
- run: ['python3', '-c', 'import argcomplete'] — No-op probe
- read_file: src/forgel/i18n.py — Read i18n fallback behavior
- read_file: src/forgel/locales/en.json — Read CLI locale section end
- search_files: bare `forgel`|`forgel` alone|run `forgel`|Running `forgel`|Run `forgel`|opens the local console|interactive console|local console @ . — Find documentation describing bare forgel as interactive console
- search_files: forgel` without|forgel` with no|no arguments|without arguments|without a command|forgel chat @ . — Find all mentions of bare launch and chat entry
- read_file: README.md — Read install section in README
- read_file: docs/install.md — Read install documentation entry point
- read_file: src/forgel/locales/en.json — Read setup and console greeting strings
- read_file: src/forgel/locales/ru.json — Read Russian setup and console greeting strings
- search_files: forgel`|forgel\"|"$FORGEL|resolve|version|--resolve|bin/forgel @ install.sh — Check whether the installer invokes bare forgel
- run: ['ls'] — List repository root files
- read_file: tests/test_instructions.py — Check whether instruction tests read docs
- read_file: tests/test_documents.py — Check whether document tests read docs
- run: ['ls', 'src/forgel/locales'] — Confirm locale files present
- search_files: _SubParsersAction|_actions|choices\.keys|subparsers @ src — Check existing use of argparse internals
- search_files: CLIENT_COMMANDS|JSON_COMMANDS @ src — Find references to operation name sets
- search_files: redirect_stderr|usage:|required: |assertRaises\(SystemExit|except SystemExit @ tests test_*.py — See how CLI errors are asserted in tests
- read_file: tests/test_client_terminal_decisions.py — Read CLI entry test conventions
- read_file: tests/test_model.py — Read entry error handling test convention
- read_file: src/forgel/cli.py — Read CLI parser definitions for operations list and help
- read_file: tests/test_i18n.py — Check i18n test invariants on locale files
- search_files: console_commands|console_greeting|cli_setup_hint @ tests — Find tests asserting locale strings we may change
- search_files: Fill FORGEL_MODEL_API_KEY|run `forgel`|cli_setup_hint|setup_hint @ tests — Check tests asserting the setup hint text
- search_files: console_commands|console_greeting|cli_created @ tests — Check tests asserting setup output text
- search_files: \["forgel"\]|'forgel'|"forgel",\s*\]|run_forgel|forgel_bin @ tests — Check e2e and unit tests that launch bare forgel
- search_files: forgel chat|forgel\b["'\]] @ tools — Check tools scripts invoking forgel
- run: ['ls', 'tools'] — List tools directory
- run: ['python3', '-c', 'import forgel, sys; print(forgel.__file__); print(sys.version)'] — Check which interpreter and forgel source the tests import
- run: ['python3', '-m', 'unittest', 'tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over'] — Confirm baseline of the existing chat-dispatch test
- edit_file: src/forgel/cli.py — Add the text stream type for the operations description helper
- edit_file: src/forgel/cli.py — Replace the no-argument interactive default with an operations description and unsuccessful exit
- edit_file: src/forgel/locales/en.json — Point the setup hint at the parameterized operations and Forgel Code instead of a bare launch
- edit_file: src/forgel/locales/en.json — Add the no-request launch message strings in English
- edit_file: src/forgel/locales/ru.json — Point the Russian setup hint at the parameterized operations and Forgel Code
- edit_file: src/forgel/locales/ru.json — Add the no-request launch message strings in Russian
- run: ['python3', '-m', 'forgel'] — Verify the no-request launch output and exit code
- run: ['python3', '-m', 'forgel', 'not-an-operation'] — Verify an unrecognized operation fails without an interactive session
- read_file: README.md — Read exact README One Client section for rewrite
- read_file: README.md — Read exact README M0 skeleton section for update
- read_file: src/forgel/cli.py — Read init command to update M0 documentation accurately
- search_files: def cmd_new|"new"|def create_project @ src/forgel — Find the /new equivalent operation
- edit_file: README.md — Avoid showing a bare launch as the post-install check
- edit_file: README.md — Rewrite the entry-point documentation around parameterized operations and Forgel Code
- edit_file: README.md — Update the M0 skeleton section to the parameterized entry point and Forgel Code
- edit_file: docs/install.md — Avoid presenting a bare launch as the installed check
- edit_file: PLAN.md — Document the removed bare interactive launch in the compatibility section
- edit_file: docs/deploy.md — Attribute the interactive experience to Forgel Code in deployment docs
- search_files: run `forgel`|Run `forgel`|bare `forgel`|`forgel` alone|opens the local console|forgel>` @ README.md — Check README for leftover bare-launch interactive descriptions
- search_files: run `forgel`|Run `forgel`|bare `forgel`|`forgel` alone|opens the local console|forgel>` @ docs — Check docs for leftover bare-launch interactive descriptions
- search_files: forgel chat|bare `forgel`|run `forgel`|local console @ PLAN.md — Check PLAN for leftover compatibility statements
- edit_file: src/forgel/console.py — Update the console docstring to its explicit operation instead of a bare launch
- read_file: tests/e2e/run_session_e2e.py — Read existing pty helper for a robust pattern
- write_file: tests/test_cli_entry.py — Add tests for the no-request launch, operation listing and preserved failure paths
- run: ['python3', '-m', 'unittest', 'tests.test_cli_entry', '-v'] — Run the new no-request launch tests
- run: ['python3', '-c', "import os,pty,subprocess,sys,tty\nm,s=pty.openpty(); tty.setraw(s)\np=subprocess.Popen([sys.executable,'-c','print(123)'],stdin=s,stdout=s,stderr=s,close_fds=True,start_new_session=True)\nos.close(s); rc=p.wait(10)\ndata=b''\nwhile True:\n    try: c=os.read(m,4096)\n    except OSError as e: print('OSError',e); break\n    if not c: print('empty'); break\n    data+=c\nprint('rc',rc,'data',data)\nos.close(m)"] — Diagnose pty reading in the sandbox
- edit_file: tests/test_cli_entry.py — Add diagnostics to understand the pty test failure
- run: ['python3', '-m', 'unittest', 'tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal'] — Rerun the pty test with diagnostics
- edit_file: tests/test_cli_entry.py — Add select and time imports for concurrent pty reading
- edit_file: tests/test_cli_entry.py — Read the terminal output while the launch runs so nothing is lost
- run: ['python3', '-m', 'unittest', 'tests.test_cli_entry', '-v'] — Run the new tests after pty reading fix
- run: ['python3', '-m', 'unittest', 'tests.test_i18n', 'tests.test_engine_version', 'tests.test_client', 'tests.test_console'] — Verify existing client, console, version and locale tests still pass
- search_files: \["chat"\]|'chat'|run_console\(|cmd_chat @ src — Confirm no other launch path defaults to the interactive console
- search_files: forgel chat|bare `forgel`|run `forgel`|forgel>`|no arguments|without arguments @ . *.md — Check markdown docs for stale bare-launch interactive descriptions
- search_files: without a command|no command|no request|without arguments|no arguments|interactive session|interactive client @ docs — Confirm no user-facing docs still describe the retired no-request interactive launch
- read_file: src/forgel/cli.py — Review the final CLI helper and main implementation
- read_file: README.md — Review the rewritten README entry-point section
- read_file: README.md — Review the updated README M0 section
- run: ['python3', '-m', 'ruff', 'check', 'src/forgel/cli.py', 'src/forgel/console.py', 'tests/test_cli_entry.py'] — Lint the changed Python files if ruff is available
- run: ['python3', '-m', 'unittest', 'tests.test_cli_entry', 'tests.test_i18n'] — Re-run the new tests and locale consistency test
- search_files: ^.{101,}$ @ tests/test_cli_entry.py — Check new test file for lines over 100 characters
- search_files: ^.{101,}$ @ src/forgel/cli.py — Check edited CLI lines for length limit
