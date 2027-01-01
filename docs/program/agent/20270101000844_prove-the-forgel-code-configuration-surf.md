# Agent Run: Prove the Forgel Code configuration surfaces on the full stack

- Task: `20270101000844_prove-the-forgel-code-configuration-surf`
- Status: `done`
- Repository: `main`
- Steps: 155
- Finished: 2027-01-01T10:21:07+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The settings the panel scenario changes and resets, and the setting the command scenario configures, are chosen from the engine's own catalog at run time (engine-scope, non-secret, no restart, default in force, and a value the engine accepts that differs), so no specific setting name is hardcoded; the secret that must stay masked is the first secret catalog setting the engine reports as unset.
- The engine's own answers are derived by calling the engine's own settings operations on a scratch engine home, and the engine's refusal by calling the engine's settings API, so the checks compare the client's output against the engine itself rather than against literal wording.
- For the non-interactive listing the comparison of effective value and source is made on engine-scope and secret-scope settings (whose answer cannot depend on a project context), while every catalog key must be present in the listing.
- The secret's masked presence is verified for every secret catalog setting, and its value is checked to be absent from every recorded screen, every recorded command output and the client's own home; entering a secret without echo is not re-proven here because the existing configuration lifecycle scenario already proves it.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 155
- Estimated input tokens (all calls): 23054972
- Provider input/output tokens: 31046378 / 123684
- Provider cache hit/miss tokens: 30838784 / 207594
- Estimated prompt at the end: 230112 tokens
- State: not needed

## Specification (`docs/program/specs/20270101000844_prove-the-forgel-code-configuration-surf.md`)

# Task Spec: Prove the Forgel Code configuration surfaces on the full stack

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove the Forgel Code configuration surfaces on the full stack |
| Project | — |
| Task | `20270101000844_prove-the-forgel-code-configuration-surf` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2027-01-01T05:39:08+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine now owns runtime settings, and Forgel Code exposes two configuration surfaces besides the interactive text subcommands: the interactive settings panel opened inside a session, and the client's non-interactive configuration surface used from outside a session. Neither has been proven end to end on the real product stack. Nothing yet shows, from a fully reset state against a really running engine and the installed client, that the panel presents settings grouped with key, effective value, source and description, shows a secret only masked, changes a setting and resets a stored one with the engine's own state reflecting both while the session stays usable, or that the non-interactive surface lists, reads, changes and removes a setting on the running engine with the engine's own answers, its success or failure outcome, and a clear refusal of an unknown setting. Without that proof a public launch could ship an untested configuration experience, or one that silently diverged from what the engine actually holds.

**Outcome:** The declared end-to-end set contains two checks, selectable by name like every other scenario, that prove the configuration surfaces on the full product stack from a fully reset state. The first drives the installed client's real interactive terminal session against a really running engine, opens the settings panel, shows the engine's settings grouped as the engine groups them with key, effective value, source and description, shows a secret only in the masked form the engine reports, changes a setting and resets a stored setting so that the engine's own state reflects both, and closes back into a usable session. The second drives the installed client's non-interactive configuration surface against the really running engine and performs listing, reading, giving a value and removing a stored value, reporting the engine's own answers and its success or failure outcome, and refusing a setting the engine does not know. Both start from fully reset state, give the same outcome alone or in any order with the rest of the declared set, and fail naming the broken property on regression; existing checks stay intact and documentation is judged by review of its text.

## Product Intent

The owner wants Forgel Code and the engine ready for a public launch. A newcomer must be able to open Forgel Code, understand the engine's configuration state immediately, configure the engine from the client, discover every available command with its syntax and description, and use the commands without hitting broken or obsolete functionality. Everything the owner configures is owned and validated by the engine at runtime, and the client is only the interface. This task serves that intent by making the two configuration surfaces the owner uses besides the interactive text subcommands provably working on the real stack before the release is published.

## User Experience

The owner starts Forgel Code against a fresh engine in a real terminal, opens the configuration panel and sees the engine's settings grouped as the engine groups them; each entry shows the setting's key, the value in effect, where that value comes from and what the setting is for, and a secret setting appears only in the masked form the engine reports. The owner gives one setting a new value from the panel and resets another stored setting so the engine no longer holds a value for it, leaves the panel and keeps working in the same session. Separately, outside a session, the owner uses the client's non-interactive configuration surface to list the settings, read one, give one a value and remove a stored value against the running engine, getting the engine's own answers and a success outcome, and getting a clear refusal with a failure outcome when naming a setting the engine does not know. Both experiences are reproduced from scratch, in any order, and fail loudly, naming what broke, when the behaviour regresses.

## Roadmap

—

## Goals

- Both configuration surfaces the owner uses besides the interactive text subcommands are proven on the real product stack from a fully reset state.
- The panel proof shows grouping, key, effective value, source and description, a masked secret, a change and a reset reflected in the engine's own state, and a usable session afterwards.
- The non-interactive proof shows listing, reading, giving a value and removing a stored value against the really running engine with the engine's own answers, its success or failure outcome, and its refusal of an unknown setting.
- Both proofs are selectable by name, isolated and order-independent, and fail naming the broken property on regression.

## Non-Goals

- Changing the engine's settings catalog, its validation rules, its secret handling, its precedence or its runtime settings behaviour.
- Changing the client's panel layout, wording, key bindings, configuration command syntax, or the client library.
- Adding new configuration settings, new configuration surfaces or a connection command; bootstrap and connection settings stay outside configuration.
- Rewriting Forgel Code, the client library or the engine, or adding a web interface, a provider or a messaging channel.
- Fixing the client's occasional false masking in its display redaction.
- A full documentation rewrite; only the end-to-end description of the added checks is brought into line.
- Changing release approval or rejection gates, reconciliation decisions, file-proposal decisions, or the meaning of acceptance criteria.
- Weakening, skipping or deleting any existing check, or adding any check that reads a documentation file.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The engine owns one settings catalog of every runtime setting it reads, with key, type and validation, default, scope, description, secret flag, restart requirement and existing environment aliases; precedence stays environment over stored over default, an override is shown, and secrets live in the engine's secret handling, are never returned, echoed or written to the transcript or input history, and setting a secret asks for the value without echo. | D-175, owner request sections 2.1-2.3 |
| — | The client is only the interface: it never reads or writes configuration for the engine and never sets its own environment for the engine, and every configuration read and write goes through the engine's runtime settings behaviour. | D-173, owner request section 2.5 and Product intent |
| — | An unconfigured engine shows a clear state — not configured, the minimal data to set, which commands to use; on an unconfigured engine only configuration, help and exit work, any other free text gets the clear explanation that it was not sent to the model, and the client does not crash and stays usable. | D-176, owner request section 2.6 |
| — | Configured means a model key is present; defaults or stored values for the model endpoint and model name are sufficient and all other settings are optional. | D-166, owner request sections 2.6-2.7 |
| — | The approved Forgel Code command set includes the configuration command and excludes task acceptance. | D-163, owner request Decisions section |
| — | End-to-end verification tests the real user experience on the full product stack through the product's own surface; stubs, fake screens, recorded transcripts and simulated input are never acceptance evidence, and an interactive console product is verified as a real interactive session. | D-019, D-020, D-051, D-071 (owner messages on real-terminal end-to-end verification) |
| — | End-to-end rules are binding: every scenario has a deterministic verifiable outcome (change the criterion or remove the scenario with recorded justification) and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122, D-142 (owner message introducing the binding end-to-end rules) |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123, D-143 |
| — | Changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | D-162 (owner message opening paragraph) |

## Functional Requirements

- **FR-1**: Package 1 (interactive settings panel) R0: The declared end-to-end set contains a check, selectable by name like every other declared scenario, that drives the installed client's real interactive terminal session against a really running engine of this product, with no substitute for the engine, the client session or the terminal, and opens the configuration panel from a fully reset state.
- **FR-2**: Package 1 (interactive settings panel) R1: Opening the panel presents the engine's settings grouped as the engine groups them, and for every setting its key, the effective value, where that value comes from and what the setting is for; a setting whose value is secret is presented only in the masked form the engine reports, and the secret's value appears nowhere on the terminal screen or in any observation recorded by the check.
- **FR-3**: Package 1 (interactive settings panel) R2: From the panel one setting is given a new value and one stored setting is reset; the panel reports the engine's own answer for each action, the engine's own state holds the new value afterwards and no stored value for the reset setting, and after the panel closes the session still handles a further message or command without a restart.
- **FR-4**: Package 2 (non-interactive configuration surface) R3: The declared end-to-end set contains a check, selectable by name like every other declared scenario, that drives the installed client's non-interactive configuration surface against the really running engine and performs the four configuration operations — listing settings, reading one setting, giving a setting a value and removing a stored value — with every answer coming from the running engine rather than from any configuration the client keeps for itself.
- **FR-5**: Package 2 (non-interactive configuration surface) R4: Each successful operation reports the engine's own answer — the effective value, where it comes from, and a masked value where the setting is secret — together with a success outcome; naming a setting the engine does not know is reported as the engine's own refusal with a failure outcome and a clear explanation, and leaves the engine's state unchanged.
- **FR-6**: Package 2 (non-interactive configuration surface) R5: No secret value appears in the output of that check or in any observation it records, and when a secret's value is asked for interactively it is asked for without being echoed.
- **FR-7**: Package 3 (isolation, selection and regression signal) R6: Both checks belong to the declared end-to-end set, are selectable by name like every other declared scenario, start from fully reset state of their own, give the same outcome alone as with the rest of the declared set in any order, and leave no engine process or state of their own behind.
- **FR-8**: Package 3 (isolation, selection and regression signal) R7: Both checks judge the product's real behaviour only and fail naming the broken property when it regresses; no criterion is replaced by a substitute, a recorded screen or an assumption, and no existing check is weakened, skipped or removed.

## User Stories

- As the owner launching Forgel Code on a fresh engine, I want the configuration panel to show every setting with its value, source and purpose, so that I can configure the engine from the client without touching files or my environment.
- As the owner, I want the panel to show a secret only masked and to change or reset a setting so the engine's own state really changes, so that I trust what the engine is running with.
- As the owner setting my engine up outside a session, I want the client's non-interactive configuration surface to list, read, give a value and remove a stored value on the running engine and refuse an unknown setting clearly, so that configuration behaves the same inside and outside a session.
- As a maintainer, I want both proofs in the declared end-to-end set, isolated and selectable by name, failing with the broken property named, so that a regression in configuration is caught before a release is published.

## Acceptance Criteria

- **AC-1**: Package 1 (interactive settings panel) A0 — the panel check, started on its own from fully reset state, opens the configuration panel against a really running engine and shows the settings grouped as the engine groups them, each with its key, effective value, source and description. Judged by: the declared end-to-end run of that scenario reports each of these properties under its own name, with the observed session recorded against them.
- **AC-2**: Package 1 (interactive settings panel) A1 — the secret setting appears only in the masked form the engine reports, and its value appears on no terminal screen and in no observation recorded by the check. Judged by: the declared end-to-end run asserts the masked presentation and the absence of the secret's value from every recorded observation.
- **AC-3**: Package 1 (interactive settings panel) A2 — a setting given a new value from the panel and a stored setting reset from the panel are both reflected in the engine's own state, the panel shows the engine's answer for each action, and after the panel closes the session still handles a further message or command without a restart. Judged by: the declared end-to-end run inspects the engine's own report outside the client for both actions and exercises a further interaction in the same session.
- **AC-4**: Package 2 (non-interactive configuration surface) A3 — the non-interactive check performs listing, reading, giving a value and removing a stored value against the really running engine and reports the engine's own answer for each with a success outcome. Judged by: the declared end-to-end run of that scenario reports each operation's answer and outcome under its own named property.
- **AC-5**: Package 2 (non-interactive configuration surface) A4 — naming a setting the engine does not know is refused with the engine's own refusal and a failure outcome, with a clear explanation, and the engine's state is unchanged afterwards. Judged by: the declared end-to-end run asserts the refusal content, the failure outcome and the unchanged engine state.
- **AC-6**: Package 2 (non-interactive configuration surface) A5 — no secret value appears in that check's output or recorded observations. Judged by: the declared end-to-end run inspects every recorded output of the check for the secret's value.
- **AC-7**: Package 3 (isolation, selection and regression signal) A6 — each check can be selected by name on its own, starts from fully reset state, gives the same outcome alone as with the rest of the declared set in any order, and leaves nothing running behind. Judged by: the declared run of each scenario alone and within the declared set produces the same result and leaves no running work of its own.
- **AC-8**: Package 3 (isolation, selection and regression signal) A7 — a regression in grouping, in the shown key, value, source or description, in the masked secret, in the engine-reflected change or reset, or in any of the four configuration operations turns the corresponding check red naming the broken property. Judged by: the declared runs fail with the property name when that behaviour is broken, judged from the runs and by review of the checks.
- **AC-9**: Package 3 (isolation, selection and regression signal) A8 — the repository's own unit and declared end-to-end checks pass, nothing existing is weakened, skipped or deleted to pass, and documentation is judged by review of its text only. Judged by: the repository's own gates plus review of the documentation text.

## Work Packages

### 1. Interactive settings panel proven in a real terminal session
- Package 1 (interactive settings panel) R0: The declared end-to-end set contains a check, selectable by name like every other declared scenario, that drives the installed client's real interactive terminal session against a really running engine of this product, with no substitute for the engine, the client session or the terminal, and opens the configuration panel from a fully reset state.
- Package 1 (interactive settings panel) R1: Opening the panel presents the engine's settings grouped as the engine groups them, and for every setting its key, the effective value, where that value comes from and what the setting is for; a setting whose value is secret is presented only in the masked form the engine reports, and the secret's value appears nowhere on the terminal screen or in any observation recorded by the check.
- Package 1 (interactive settings panel) R2: From the panel one setting is given a new value and one stored setting is reset; the panel reports the engine's own answer for each action, the engine's own state holds the new value afterwards and no stored value for the reset setting, and after the panel closes the session still handles a further message or command without a restart.
- Package 1 (interactive settings panel) A0 — the panel check, started on its own from fully reset state, opens the configuration panel against a really running engine and shows the settings grouped as the engine groups them, each with its key, effective value, source and description. Judged by: the declared end-to-end run of that scenario reports each of these properties under its own name, with the observed session recorded against them.
- Package 1 (interactive settings panel) A1 — the secret setting appears only in the masked form the engine reports, and its value appears on no terminal screen and in no observation recorded by the check. Judged by: the declared end-to-end run asserts the masked presentation and the absence of the secret's value from every recorded observation.
- Package 1 (interactive settings panel) A2 — a setting given a new value from the panel and a stored setting reset from the panel are both reflected in the engine's own state, the panel shows the engine's answer for each action, and after the panel closes the session still handles a further message or command without a restart. Judged by: the declared end-to-end run inspects the engine's own report outside the client for both actions and exercises a further interaction in the same session.

### 2. Non-interactive configuration surface proven against a running engine
- Package 2 (non-interactive configuration surface) R3: The declared end-to-end set contains a check, selectable by name like every other declared scenario, that drives the installed client's non-interactive configuration surface against the really running engine and performs the four configuration operations — listing settings, reading one setting, giving a setting a value and removing a stored value — with every answer coming from the running engine rather than from any configuration the client keeps for itself.
- Package 2 (non-interactive configuration surface) R4: Each successful operation reports the engine's own answer — the effective value, where it comes from, and a masked value where the setting is secret — together with a success outcome; naming a setting the engine does not know is reported as the engine's own refusal with a failure outcome and a clear explanation, and leaves the engine's state unchanged.
- Package 2 (non-interactive configuration surface) R5: No secret value appears in the output of that check or in any observation it records, and when a secret's value is asked for interactively it is asked for without being echoed.
- Package 2 (non-interactive configuration surface) A3 — the non-interactive check performs listing, reading, giving a value and removing a stored value against the really running engine and reports the engine's own answer for each with a success outcome. Judged by: the declared end-to-end run of that scenario reports each operation's answer and outcome under its own named property.
- Package 2 (non-interactive configuration surface) A4 — naming a setting the engine does not know is refused with the engine's own refusal and a failure outcome, with a clear explanation, and the engine's state is unchanged afterwards. Judged by: the declared end-to-end run asserts the refusal content, the failure outcome and the unchanged engine state.
- Package 2 (non-interactive configuration surface) A5 — no secret value appears in that check's output or recorded observations. Judged by: the declared end-to-end run inspects every recorded output of the check for the secret's value.

### 3. Isolated, name-selectable checks with a named regression signal
- Package 3 (isolation, selection and regression signal) R6: Both checks belong to the declared end-to-end set, are selectable by name like every other declared scenario, start from fully reset state of their own, give the same outcome alone as with the rest of the declared set in any order, and leave no engine process or state of their own behind.
- Package 3 (isolation, selection and regression signal) R7: Both checks judge the product's real behaviour only and fail naming the broken property when it regresses; no criterion is replaced by a substitute, a recorded screen or an assumption, and no existing check is weakened, skipped or removed.
- Package 3 (isolation, selection and regression signal) A6 — each check can be selected by name on its own, starts from fully reset state, gives the same outcome alone as with the rest of the declared set in any order, and leaves nothing running behind. Judged by: the declared run of each scenario alone and within the declared set produces the same result and leaves no running work of its own.
- Package 3 (isolation, selection and regression signal) A7 — a regression in grouping, in the shown key, value, source or description, in the masked secret, in the engine-reflected change or reset, or in any of the four configuration operations turns the corresponding check red naming the broken property. Judged by: the declared runs fail with the property name when that behaviour is broken, judged from the runs and by review of the checks.
- Package 3 (isolation, selection and regression signal) A8 — the repository's own unit and declared end-to-end checks pass, nothing existing is weakened, skipped or deleted to pass, and documentation is judged by review of its text only. Judged by: the repository's own gates plus review of the documentation text.

## End-to-end Scope

—

## Scope Boundaries

- Adding a name-selectable check to the declared end-to-end set that proves the installed client's interactive settings panel in a real terminal session against a really running engine, from a fully reset state.
- Proving in that check that the panel presents settings grouped as the engine groups them with key, effective value, source and description, presents a secret only in the masked form the engine reports, changes a setting, resets a stored setting, that the engine's own state reflects both actions, and that the session is still usable after the panel closes.
- Adding a name-selectable check to the declared end-to-end set that proves the installed client's non-interactive configuration surface against the really running engine for listing, reading, giving a value and removing a stored value, including the engine's own answers, its success or failure outcome, and its refusal of a setting it does not know.
- Proving in both checks that no secret value reaches the terminal screen, the recorded observations or the output.
- Making both checks isolated, deterministic, order-independent and selectable by name, diagnosing the broken property by name on regression, and leaving nothing running behind.
- Bringing the declared end-to-end set and its description in line with the two added checks while keeping every existing check untouched.
- Changing the engine's settings catalog, its validation rules, its secret handling, its precedence or its runtime settings behaviour.
- Changing the client's panel layout, wording, key bindings, configuration command syntax, or the client library.
- Adding new configuration settings, new configuration surfaces or a connection command; bootstrap and connection settings stay outside configuration.
- Rewriting Forgel Code, the client library or the engine, or adding a web interface, a provider or a messaging channel.
- Fixing the client's occasional false masking in its display redaction.
- A full documentation rewrite; only the end-to-end description of the added checks is brought into line.
- Changing release approval or rejection gates, reconciliation decisions, file-proposal decisions, or the meaning of acceptance criteria.
- Weakening, skipping or deleting any existing check, or adding any check that reads a documentation file.

## Risks

- The proof may expose a real defect in the installed client (panel interaction, masked secret, success or failure outcome, refusal of an unknown setting) or in the engine's settings behaviour. This task's repository cannot fix the client side, so the check must stay red and name the defect rather than be narrowed; a follow-up in the owning repository would then be required.
- Driving an interactive panel can be sensitive to timing; the check must judge observable screen state so that its outcome stays deterministic and order-independent.
- A scenario that manages its own engine process must leave nothing running behind, or the order of the declared set changes outcomes and breaks the isolation requirement.
- Naming a specific setting in the proof couples it to the engine's current settings list; if that setting is renamed or removed the check fails for the wrong reason, so the proof should read the settings the engine itself reports where the criterion allows it.
- Adding named scenarios requires the declared end-to-end set to be brought into line; a forgotten declaration leaves the checks unselectable and fails acceptance.
- Observing that a secret's value is asked for without echo may be unreliable on a non-interactive input path; if that property cannot be verified reliably there, the criterion must be changed to one that can be, with the change recorded.
- The reset cost of the new scenarios must not dominate the declared set's time budget; an expensive reset requires a different approach rather than accepting the cost.

## Open Questions

- None.

## Assumptions

- The interactive settings panel and the client's non-interactive configuration surface already exist in the installed client, and the engine already serves its runtime settings behaviour; this task adds only the proof, in the repository that owns the declared end-to-end set.
- Both proofs are added as named scenarios of the declared end-to-end gate that already installs the real client together with its real client library and drives it against a really running engine; that gate already provides name selection, per-scenario fresh state and its own engine process management, which is what both proofs need.
- The engine's settings include at least one engine-wide setting with a default that can be given a new value and reset, and at least one secret setting whose masked presentation can be observed; the scenario puts the secret's value into the engine through the engine's own settings operations as part of its own setup, because entering a secret without echo is already proven by the existing configuration lifecycle scenario.
- A reset is observed as the engine no longer holding a stored value for that setting, checked from the engine's own report taken outside the client.
- The model provider is the only external service involved, so the model's answers may be supplied from outside the product for the panel check, exactly as the existing end-to-end checks already do.
- The real terminal session and the engine's running service come from the declared environment stack the existing gate already runs in.
- A still-usable session after the panel closes is observed by a further ordinary message or command being handled in the same session without a restart.
- Settings overridden by an outside environment value, and the precedence shown for them, are already proven by the existing configuration lifecycle scenario and are not re-proven here; the panel proof checks that the source shown is the source the engine reports.
- The declared end-to-end description is brought into line so it names the two added scenarios; that text is judged by review only.

## Related Documents

- FORGEL.md
- AGENTS.md
- environment.yaml
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification of the end-to-end proof for the interactive settings panel and the installed client's non-interactive configuration surface.
- 1.1.0 — requirements and acceptance grouped into three cohesive work packages with integer indices, at most four acceptance criteria per package; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — every work package now carries an explicit title; wording of requirements, acceptance, constraints, goals, user stories, risks and assumptions restricted to observable product behaviour.


## Summary

Added the two declared end-to-end scenarios that prove the Forgel Code configuration surfaces on the real stack, and declared them by name.

**Package 1 — interactive settings panel (`settings_panel`)**
A new scenario of the declared real-terminal gate. It starts one real interactive session of the installed client against a really running engine from freshly reset state, opens the client's configuration panel with its own command, and walks the panel entry by entry (the panel draws a scrolling window), reading what the client draws for each setting. It reports, each as its own named property: the panel opens in a real terminal session against a running engine from freshly reset state; the settings are grouped as the engine groups them (each setting sits under a heading naming the scope the engine reports, in the engine's own group order, every catalog setting once); every setting is presented under its own key; every setting shows the effective value the engine reports; every setting shows the source the engine reports; every setting shows its description; every secret setting appears only in the masked form the engine reports; giving a setting a new value from the panel is held in the engine's own state (read outside the client) and the panel prints the engine's own answer; resetting a stored setting leaves the engine holding no stored value for it and the panel prints the engine's own answer; after the panel closes the session still handles a further command without a restart; and the secret the scenario put into the engine's own secret store appears on no recorded terminal screen and in no file of the client's own home.

**Package 2 — non-interactive configuration surface (`configuration_commands`)**
A new scenario that drives the installed client's configuration commands in the owner's working folder against the really running engine: listing the settings, reading one setting (including a secret read that is masked), giving a setting a value and removing a stored value — each reporting the engine's own answer with a success outcome and each checked against the engine's own state read outside the client; naming a setting the engine does not know is refused with the engine's own refusal (message and reason taken from the engine's settings API), a failure outcome and a clear explanation naming the setting and how to see the settings, with the engine's settings and stored files unchanged; and no secret value appears in any recorded output or in the client's home. The scenario stores a secret and one setting value directly in the engine's own state outside the client, so the client's answers can only come from the running engine.

**Package 3 — isolation, selection, regression signal**
Both scenarios are declared in `SCENARIOS` and in the contract's named scenarios, so they are selectable by name like every other scenario. They use their own client home and engine config state, rely on the gate's per-scenario reset and daemon handling, and clean up their state on exit. Reading helpers (`_panel_row_parts`, `_panel_row`, `_panel_group`, `_panel_open`, `_panel_answer`, `_presented_value_matches`, `_different_valid_value`, `_client_success`, `_client_failure`) are covered by unit tests so a wrong key, value, source, description, group heading, revealed secret or missing outcome is refused. No existing check was weakened, skipped or removed. The end-to-end description in `tests/e2e/README.md` and `environment.yaml` was brought into line.

Verification: the two scenarios were run through the declared gate command and are green alone (`FORGEL_E2E_SCENARIOS=settings_panel`, `FORGEL_E2E_SCENARIOS=configuration_commands`) and together in both orders (`settings_panel,configuration_commands` and `configuration_commands,settings_panel`), including the gate's own isolation, daemon-life-cycle, cleanup and budget checks. Unit tests: `tests.test_client_terminal_configuration` (16 tests), plus the coupled `tests.test_client_terminal_verify`, `tests.test_client_terminal_gate`, `tests.test_environment` and `tests.test_e2e.DeclaredE2ETest` modules, all green.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/test_client_terminal_configuration.py`

## Commands

- `["python3", "-c", "import shutil;print(shutil.which('forgel-code'), shutil.which('forgel'))"]` → exit 0
- `["python3", "-c", "import subprocess;r=subprocess.run(['forgel-code','--help'],capture_output=True,text=True);print(r.returncode);print(r.stdout);print(r.stderr)"]` → exit 0
- `["python3", "-c", "import sys,os;sys.path.insert(0,'tests/e2e');sys.path.insert(0,'src');import run_client_terminal_e2e as m;print(m.ROOT);print(m.client_root());print(m.sdk_root())"]` → exit 0
- `["python3", "-c", "import platform,sys,shutil;print(platform.platform());print(sys.version);print(shutil.which('Xvfb'), shutil.which('xterm'))"]` → exit 0
- `["python3", "tmp/probe_panel.py"]` → exit 0
- `["python3", "tmp/probe_panel2.py"]` → exit 0
- `["python3", "tmp/probe_panel3.py"]` → exit 0
- `["python3", "tmp/probe_panel4.py"]` → exit 0
- `["python3", "-c", "import os;print(sorted((k,v) for k,v in os.environ.items() if k.startswith(('FORGEL','GITHUB'))))"]` → exit 0
- `["python3", "tmp/probe_env.py"]` → exit 0
- `["python3", "tmp/probe_env2.py"]` → exit 0
- `["python3", "tmp/probe_env3.py"]` → exit 0
- `["python3", "tmp/probe_env4.py"]` → exit 0
- `["python3", "tmp/probe_env5.py"]` → exit 0
- `["python3", "tmp/probe_env6.py"]` → exit 0
- `["python3", "tmp/probe_env7.py"]` → exit 0
- `["python3", "tmp/probe_env8.py"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["python3", "-c", "import sys;sys.path.insert(0,'src');sys.path.insert(0,'tests/e2e');import run_client_terminal_e2e as m;print(m.SCENARIOS[-3:]);print(callable(m.Steps.settings_panel), callable(m.Steps.configuration_commands))"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=settings_panel", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "tmp/probe_panel5.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=settings_panel,configuration_commands", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_configuration", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_terminal_configuration"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=configuration_commands,settings_panel", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=configuration_commands", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=settings_panel", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["rm", "-rf", "tmp/probe-install"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_configuration", "tests.test_client_terminal_verify", "tests.test_client_terminal_gate", "tests.test_environment"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.DeclaredE2ETest", "tests.test_e2e.NativeGateScenarioTest"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=settings_panel", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_configuration", "tests.test_client_terminal_verify", "tests.test_environment", "tests.test_e2e.DeclaredE2ETest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_configuration"]` → exit 0

## Final Test Output

```
running tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000466, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome", "type": "test_finish"}
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01406, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order", "type": "test_finish"}
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000979, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle", "type": "test_start"}
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle (0.000s)
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate", "type": "test_start"}
running tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate
passed tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate (0.004s)
running tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order
FORGEL_TEST_EVENT {"duration": 0.003763, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000175, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order", "type": "test_finish"}
running tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts", "type": "test_start"}
passed tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001155, "status": "passed", "test": "tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only", "type": "test_start"}
running tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only
passed tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000135, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only", "type": "test_finish"}
running tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source", "type": "test_finish"}
passed tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list", "type": "test_start"}
running tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list
passed tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000187, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list", "type": "test_finish"}
running tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by", "type": "test_start"}
passed tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000446, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group", "type": "test_start"}
running tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group
passed tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000146, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused", "type": "test_start"}
running tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused
passed tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000356, "status": "passed", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws", "type": "test_start"}
running tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws
passed tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000485, "status": "passed", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized", "type": "test_start"}
running tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized
passed tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized (0.554s)
FORGEL_TEST_EVENT {"duration": 0.554249, "status": "passed", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized", "type": "test_finish"}
running tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting", "type": "test_finish"}
passed tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting (0.000s)

----------------------------------------------------------------------
Ran 16 tests in 0.579s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 16, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: tests/e2e/README.md — Understand declared e2e set and conventions
- read_file: environment.yaml — See declared e2e commands
- read_file: environment.yaml — Continue reading declared e2e descriptions
- search_files: configuration_lifecycle @ tests — Find the existing config lifecycle scenario implementation
- search_files: ^SCENARIOS|^ISOLATED_DAEMON_SCENARIOS|^def scenario_selection|^def main|^class |^def _|^SCENARIO @ tests/e2e/run_client_terminal_e2e.py — Map the structure of the terminal e2e driver
- read_file: tests/e2e/README.md — Read the configuration lifecycle documentation section
- read_file: tests/e2e/run_client_terminal_e2e.py — Read scenario registry definition
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the existing configuration_lifecycle implementation
- read_file: tests/e2e/run_client_terminal_e2e.py — Read rest of configuration_lifecycle and broken_key_endpoint
- read_file: tests/e2e/run_client_terminal_e2e.py — Continue reading configuration_lifecycle
- search_files: config panel|panel|/config @ tests/e2e — Find existing knowledge of the config panel and subcommands in this repo
- search_files: forgel-code config|config list|config get|config set|config unset @ . — Find non-interactive configuration surface references
- read_file: internal/implementation/forgel-code-hn-ux-plan.md — Read the client configuration surface plan
- read_file: tests/test_client_terminal_configuration.py — Read existing unit tests for the configuration terminal scenario
- read_file: tests/e2e/client_path.py — Understand client provisioning
- read_file: src/forgel/api_settings.py — Read engine settings API surface
- search_files: ^SETTINGS|^def |^class |^@dataclass|^[A-Z_]+ = @ src/forgel/settings.py — Map the settings catalog module
- read_file: src/forgel/settings.py — Read Setting dataclass and catalog head
- read_file: src/forgel/settings.py — Read Entry as_dict shape
- search_files:     def (main|_session|_submit_typed|_wait_latest|_latest_window|_still|_enter_secret|_configuration_values|_add|_refresh_daemon|_tree_texts|_no_panel|configuration_lifecycle|broken_key_endpoint) @ tests/e2e/run_client_terminal_e2e.py — Locate helper methods in Steps
- read_file: tests/e2e/run_client_terminal_e2e.py — Read main() of driver
- read_file: tests/e2e/run_client_terminal_e2e.py — Read Steps helper methods
- read_file: tests/e2e/run_client_terminal_e2e.py — Read configuration helpers
- search_files: settings panel|panel|/config @ docs — Find documentation about the interactive settings panel
- search_files: panel|forgel-code config|Enter|Del @ CHANGELOG.md — Find changelog notes on the client panel and CLI config
- bash: which forgel-code forgel; ls -d /tmp/forgel* 2>/dev/null | head; python3 -c "import shutil;print(shutil.which('forgel-code'))" — Check whether the client is already installed in this environment
- run: ['python3', '-c', "import shutil;print(shutil.which('forgel-code'), shutil.which('forgel'))"] — Check if the client binary is installed
- run: ['forgel-code', '--help'] — Inspect the installed client command surface
- run: ['/Users/okalistratov/.local/bin/forgel-code', '--version'] — Check installed client version
- run: ['python3', '-c', "import subprocess;r=subprocess.run(['forgel-code','--help'],capture_output=True,text=True);print(r.returncode);print(r.stdout);print(r.stderr)"] — Inspect the installed client help output
- search_files: venv|FORGEL_REPO_CODE|install_client|provision|def run_gate @ tests/e2e — Find client provisioning details and venv location
- read_file: tests/e2e/run_client_terminal_e2e.py — Read run_gate to learn setup and scenario env
- run: ['python3', '-c', "import sys,os;sys.path.insert(0,'tests/e2e');sys.path.insert(0,'src');import run_client_terminal_e2e as m;print(m.ROOT);print(m.client_root());print(m.sdk_root())"] — Check whether the sibling client and SDK repositories are available to the gate
- search_files: class Terminal|xterm|Xvfb|pty|DISPLAY @ tests/e2e/run_client_terminal_e2e.py — Understand how the real terminal is driven
- run: ['python3', '-c', "import platform,sys,shutil;print(platform.platform());print(sys.version);print(shutil.which('Xvfb'), shutil.which('xterm'))"] — Check host platform and terminal tooling availability
- read_file: tests/e2e/terminal_driver.py — Read the terminal driver implementation
- read_file: tests/e2e/run_client_terminal_e2e.py — Read _session to learn how a real session is opened
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the environment() and prepare() helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read Fixture and prepare()
- search_files: ^class |^    def |^def  @ tests/e2e/terminal_driver.py — Locate Terminal class API
- read_file: tests/e2e/terminal_driver.py — Read Terminal constructor
- search_files: def configure_bridge|def first_frame_drawn|def secret_appears|def input_window_text|def screen_lines|PROMPT = @ tests/e2e/run_client_terminal_e2e.py — Locate helper functions used by scenarios
- search_files: ^PROMPT|^SEND_TIMEOUT|^CLEANUP_TIMEOUT|^from |^import  @ tests/e2e/run_client_terminal_e2e.py — Read imports and top constants of the driver
- write_file: tmp/probe_panel.py — Create a temporary probe to observe the real client's configuration surfaces
- run: ['python3', 'tmp/probe_panel.py'] — Observe the real client configuration surfaces
- write_file: tmp/probe_panel2.py — Probe the settings panel navigation, groups and edit key
- run: ['python3', 'tmp/probe_panel2.py'] — Observe panel navigation, groups and edit mode
- read_file: src/forgel/settings.py — Read ValueKind structure for choosing valid values
- write_file: tmp/probe_panel3.py — Probe panel edit/reset answer text and CLI JSON shapes
- edit_file: tmp/probe_panel3.py — Fix the probe script syntax
- run: ['python3', 'tmp/probe_panel3.py'] — Observe panel edit/reset answers and CLI JSON shapes
- context_page: obs-51 page 2 — Read the middle of the probe output including reset answer
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the scenario loop and per-scenario reset
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the part of the scenario loop that resets state before each scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — Read scenario loop cleanup after each scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the end of configuration_lifecycle including daemon cleanup
- read_file: src/forgel/settings.py — Read set_value/unset_value messages
- write_file: tmp/probe_panel4.py — Probe heading visibility during the panel walk and the reset answer
- run: ['python3', 'tmp/probe_panel4.py'] — Observe heading visibility along the panel walk and the reset answer
- read_file: environment.yaml — Read the e2e command declarations
- search_files: def _suggestions|def close\(|def _hold_daemon @ tests/e2e/run_client_terminal_e2e.py — Locate _suggestions and Steps.close
- read_file: tests/e2e/run_client_terminal_e2e.py — Read helper for parsing engine JSON output near configuration helpers
- search_files: key="(github.org|models.default|models.architecture|github.api_base)" @ src/forgel/settings.py — Check aliases of settings shown as environment
- read_file: src/forgel/settings.py — Read github.org and models.default definitions
- search_files: def write_engine_wrapper @ tests/e2e — Read the engine wrapper to see the daemon environment
- read_file: tests/e2e/client_path.py — Read write_engine_wrapper
- search_files: FORGEL_GITHUB_ORG|FORGEL_MODEL_NAME|WRAPPER_CODE =  @ tests/e2e/client_path.py — Find the engine wrapper environment additions
- read_file: tests/e2e/client_path.py — Read the engine wrapper code
- search_files: FORGEL_GITHUB_ORG|FORGEL_MODEL_NAME|FORGEL_MODEL_RETRIES @ src/forgel — Find where the engine sets these environment aliases
- read_file: src/forgel/local_env.py — Check how the engine loads local environment values
- search_files: env.local|FORGEL_MODEL_NAME|FORGEL_GITHUB_ORG|load_local_env @ src/forgel — Find who writes or loads the local env in the engine
- run: ['python3', '-c', "import os;print(sorted((k,v) for k,v in os.environ.items() if k.startswith(('FORGEL','GITHUB'))))"] — Check the host environment for Forgel variables
- search_files: init_local_env|\.env\.local|\.env\b @ src/forgel — Find who writes a local env file during project creation
- search_files: os\.environ\[|environ\.setdefault|os\.environ\.update @ src/forgel — Find where the engine or daemon sets process environment values
- write_file: tmp/probe_env.py — Probe the origin of environment-sourced settings in the panel
- run: ['python3', 'tmp/probe_env.py'] — Determine where environment-sourced setting values come from
- read_file: src/forgel/cli.py — Read CLI settings construction
- search_files: FORGEL_MODEL_BASE_URL|FORGEL_SANDBOX_MODE|FORGEL_TASK_QA @ src/forgel — Find who sets these aliases in the daemon environment
- search_files: env=|environ|settings @ src/forgel/daemon.py — Check how the daemon process environment is built
- read_file: src/forgel/daemon.py — Read the daemon spawn environment builder
- search_files: environ @ src/forgel/settings.py — Check whether the settings module writes process environment
- write_file: tmp/probe_env2.py — Inspect the daemon environment and the direct engine settings answer
- run: ['python3', 'tmp/probe_env2.py'] — Inspect the daemon environment sources
- search_files: \.aliases|secret_aliases|alias @ src/forgel — Find where catalog environment aliases are exported into the environment
- read_file: src/forgel/model.py — Read how model settings are applied to the environment
- search_files: replace\(\"\.\", \"_\"\)|putenv|upper\(\)\.replace @ src/forgel — Find dynamic environment export of settings
- read_file: src/forgel/settings.py — Read use_home/bind_home to see environment export
- write_file: tmp/probe_env3.py — Determine whether the engine or the client exports settings into the daemon environment
- run: ['python3', 'tmp/probe_env3.py'] — Check whether the engine alone exports setting aliases into the daemon environment
- search_files: export_settings|apply_settings|exported|EXPORTED|settings_environment @ src/forgel — Find the settings export into the process environment
- search_files: environment_variables|process_environment|project_environment|def .*environment @ src/forgel/daemon.py — Find how the daemon builds environments for children and itself
- search_files: FORGEL_%s|f\"FORGEL_|'FORGEL_'|FORGEL_\" \+ @ src/forgel — Find dynamic FORGEL_ environment names
- search_files: os\.environ|environ\. @ src/forgel/cli.py — Check the CLI for environment writes
- search_files: environ|settings @ src/forgel/config.py — Check whether Settings.from_env exports catalog settings
- search_files: catalog\(\)|list_entries\( @ src/forgel — Find callers of the settings catalog that might export aliases
- read_file: src/forgel/__main__.py — Read the engine module entry point
- read_file: src/forgel/entry.py — Read the engine entry point
- search_files: environ @ src/forgel/forwarding.py — Check forwarding for environment export
- read_file: src/forgel/forwarding.py — Read _prepare_environment in forwarding
- search_files: environment\[[^\]]+\] =|env\[[^\]]+\] = @ src/forgel — Find writes into an environment mapping
- read_file: src/forgel/config_store.py — Inspect config_store for environment generation
- run: ['python3', '-c', "import sys,tempfile,pathlib;sys.path.insert(0,'src');sys.path.insert(0,'tests/e2e');import run_client_terminal_e2e as g;h=pathlib.Path(tempfile.mkdtemp());e=g.engine_wrapper(h);v=g.environment(h,e,pathlib.Path('/bin/true'));print(sorted(k+'='+v[k] for k in v if k.startswith(('FORGEL','GITHUB'))))"] — Print the environment the gate gives the client and engine
- write_file: tmp/probe_env4.py — Print the environment keys the gate passes to the engine
- run: ['python3', 'tmp/probe_env4.py'] — Print Forgel variables in the gate environment
- search_files: os\.environ @ src/forgel — List all process environment uses in the engine
- read_file: src/forgel/process_state.py — Read the routing environment used inside the engine process
- write_file: tmp/probe_env5.py — Check the daemon environment from a minimal environment
- run: ['python3', 'tmp/probe_env5.py'] — Inspect the daemon environment from a minimal environment
- run: ['python3', '-c', "import pathlib;print([p.name for p in pathlib.Path('.').iterdir() if p.name.startswith('.env')]);print(pathlib.Path('.env.local').exists(), pathlib.Path('.env').exists())"] — Check for a local env file in the repository root
- write_file: tmp/probe_env6.py — Check for local env files in the repository root
- run: ['python3', 'tmp/probe_env6.py'] — Check for local env files in the repository root
- write_file: tmp/probe_env7.py — Check whether the working folder changes the daemon environment
- run: ['python3', 'tmp/probe_env7.py'] — Compare the daemon environment from the fixture folder and the run root
- write_file: tmp/probe_env8.py — Inspect the daemon environment when the client runs in the fixture folder
- run: ['python3', 'tmp/probe_env8.py'] — Inspect the daemon environment inside a real terminal session
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the end of broken_key_endpoint and its cleanup
- search_files: class ApiError|class ApiResult|def as_dict|INVALID_PARAMS = @ src/forgel/daemon_api.py — Read the daemon API error shape
- read_file: src/forgel/daemon_api.py — Read ApiError fields
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import the engine's own settings API for the new checks
- edit_file: tests/e2e/run_client_terminal_e2e.py — Declare the secrets and the unknown setting name for the two new scenarios
- edit_file: tests/e2e/run_client_terminal_e2e.py — Declare the two new scenarios in the gate's set
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add the panel and configuration-command helpers to the steps
- search_files: def scope_project @ src/forgel/api_questions.py — Check how the settings API picks the project when the request names none
- read_file: src/forgel/api_questions.py — Read scope_project
- search_files: def get_session_project|def set_session|DEFAULT_SESSION @ src/forgel/session.py — Check how the session project is resolved for a request naming no session
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add the two new real-terminal scenarios proving the configuration surfaces
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_client_terminal_e2e.py'] — Check the driver compiles
- run: ['python3', '-c', "import sys;sys.path.insert(0,'src');sys.path.insert(0,'tests/e2e');import run_client_terminal_e2e as m;print(m.SCENARIOS[-3:]);print(callable(m.Steps.settings_panel), callable(m.Steps.configuration_commands))"] — Confirm the scenarios are declared and implemented
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=settings_panel', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the new interactive settings panel scenario on the real stack
- write_file: tmp/probe_panel5.py — Replicate the panel comparison to see the exact mismatches
- run: ['python3', 'tmp/probe_panel5.py'] — Print the panel comparison mismatches
- edit_file: tests/e2e/run_client_terminal_e2e.py — Distinguish the panel's group headings from its other ruled areas
- edit_file: tests/e2e/run_client_terminal_e2e.py — Treat a setting whose value is an empty collection as presented empty
- edit_file: tests/e2e/run_client_terminal_e2e.py — Pass the engine's group names into the panel walk
- edit_file: tests/e2e/run_client_terminal_e2e.py — Read the group of each highlighted setting with the engine's group names
- edit_file: tests/e2e/run_client_terminal_e2e.py — Read the group of each highlighted setting with the engine's group names
- edit_file: tests/e2e/run_client_terminal_e2e.py — Pass the engine's group names to the panel-open test
- edit_file: tests/e2e/run_client_terminal_e2e.py — Pass the engine's group names into the panel walk call
- edit_file: tests/e2e/run_client_terminal_e2e.py — Compare the heading of each group's first setting against the engine's group names
- edit_file: tests/e2e/run_client_terminal_e2e.py — Compare the heading of each group's first setting against the engine's group names
- edit_file: environment.yaml — Declare the two new scenarios so they are selectable by name
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=settings_panel,configuration_commands', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run both new scenarios on the real stack
- search_files: def test_|skip|environ|e2e_scenarios|commands\( @ tests/test_e2e.py — Check how the repository suite treats the declared e2e commands
- read_file: tests/test_e2e.py — Read the environment contract tests about declared e2e commands and scenarios
- edit_file: tests/test_client_terminal_configuration.py — Extend the configuration scenario unit tests with panel and command checks
- edit_file: tests/test_client_terminal_configuration.py — Add unit tests for the panel readings, value comparison and command outcomes
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_configuration', '-v'] — Run the unit tests for the configuration scenarios
- edit_file: tests/e2e/run_client_terminal_e2e.py — Offer another declared choice for a setting that accepts a fixed set of values
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the value-offering helper to fix it
- edit_file: tests/e2e/run_client_terminal_e2e.py — Remove the unreachable duplicate branch
- edit_file: tests/e2e/run_client_terminal_e2e.py — Pick the settings the panel scenario can change and reset
- edit_file: tests/e2e/run_client_terminal_e2e.py — Pick a setting the configuration scenario can give a value to
- search_files: held_text|settings_store.set_value\(target.key @ tests/e2e/run_client_terminal_e2e.py — Check the setup code after the target selection
- edit_file: tests/e2e/run_client_terminal_e2e.py — Keep the value chosen when the setting was selected
- edit_file: tests/test_client_terminal_configuration.py — Draw the group heading above the secret setting in the answered screen fixture
- edit_file: tests/test_client_terminal_configuration.py — Draw the group heading above the secret setting in the answered screen fixture
- edit_file: tests/test_client_terminal_configuration.py — Cover settings that accept only their own fixed choices
- edit_file: tests/test_client_terminal_configuration.py — Import GateError for the offered-value test
- read_file: tests/test_client_terminal_configuration.py — Read the test imports to keep their order
- edit_file: tests/test_client_terminal_configuration.py — Keep the test imports in the file's order
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_configuration'] — Re-run the configuration scenario unit tests
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=configuration_commands,settings_panel', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the two scenarios in the opposite order to prove isolation and name selection
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=configuration_commands', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the non-interactive configuration scenario on its own
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=settings_panel', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the settings panel scenario on its own from fully reset state
- read_file: tests/e2e/README.md — Read the README section to extend with the two added scenarios
- edit_file: tests/e2e/README.md — Document the two added end-to-end scenarios in the e2e README
- read_file: tests/e2e/README.md — Read the named-selection sentence to bring it into line
- edit_file: tests/e2e/README.md — Name the added scenarios in the selection description
- read_file: environment.yaml — Read the place in the contract comment to describe the added scenarios
- edit_file: environment.yaml — Describe the two added scenarios in the environment contract comment
- delete_file: tmp/probe_panel.py — Remove the temporary observation probe
- delete_file: tmp/probe_panel2.py — Remove the temporary observation probe
- delete_file: tmp/probe_panel3.py — Remove the temporary observation probe
- delete_file: tmp/probe_panel4.py — Remove the temporary observation probe
- delete_file: tmp/probe_panel5.py — Remove the temporary observation probe
- delete_file: tmp/probe_env.py — Remove the temporary observation probe
- delete_file: tmp/probe_env2.py — Remove the temporary observation probe
- delete_file: tmp/probe_env3.py — Remove the temporary observation probe
- delete_file: tmp/probe_env4.py — Remove the temporary observation probe
- delete_file: tmp/probe_env5.py — Remove the temporary observation probe
- delete_file: tmp/probe_env6.py — Remove the temporary observation probe
- delete_file: tmp/probe_env7.py — Remove the temporary observation probe
- delete_file: tmp/probe_env8.py — Remove the temporary observation probe
- bash: rm -rf tmp/probe-install && ls tmp | head — Remove the temporary installed client used by the observation probes
- run: ['rm', '-rf', 'tmp/probe-install'] — Remove the temporary installed client used by the observation probes
- search_files: status_answers|broken_key_endpoint @ tests — Find tests coupled to the declared scenario list
- read_file: tests/test_client_terminal_verify.py — Read the scenario-list expectation in the verify test
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_configuration', 'tests.test_client_terminal_verify', 'tests.test_client_terminal_gate', 'tests.test_environment'] — Run the unit tests coupled to the terminal gate and the environment contract
- run: ['python3', '-m', 'unittest', 'tests.test_e2e.DeclaredE2ETest', 'tests.test_e2e.NativeGateScenarioTest'] — Check the declared e2e contract tests
- search_files: control = self.fixture.selected_layout.control|_unused|_stored, reset_message|changed_row|reset_row @ tests/e2e/run_client_terminal_e2e.py — Spot-check the new scenario code for unused values
- search_files: control @ tests/e2e/run_client_terminal_e2e.py — Check where control is used in the new scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Review the new panel scenario code
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the entries check to split it into named properties
- edit_file: tests/e2e/run_client_terminal_e2e.py — Report the key, effective value, source and description as their own named properties
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=settings_panel', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Re-run the panel scenario after splitting the properties
- read_file: tests/e2e/run_client_terminal_e2e.py — Review the change and reset parts of the panel scenario
- search_files: broken_key_endpoint|configuration_lifecycle|run_client_terminal|settings @ docs/scenarios.md — Check whether the scenarios document names the real-terminal gate scenarios
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_configuration', 'tests.test_client_terminal_verify', 'tests.test_environment', 'tests.test_e2e.DeclaredE2ETest'] — Run the changed and coupled unit tests one final time
