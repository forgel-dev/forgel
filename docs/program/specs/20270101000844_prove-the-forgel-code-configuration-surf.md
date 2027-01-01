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
