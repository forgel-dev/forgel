# Task Spec: Report the configured state and explain a broken key/endpoint pair from a real model call

## Document Information

| Field | Value |
|-------|-------|
| Feature | Report the configured state and explain a broken key/endpoint pair from a real model call |
| Project | — |
| Task | `20261231181951_report-the-configured-state-and-explain-` |
| Plan | `20261231164521_the-engine-owns-one-settings-catalog-cov` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-31T18:19:51+00:00 |
| Source | Plan `20261231164521_the-engine-owns-one-settings-catalog-cov` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine cannot yet tell a caller whether it is configured and what minimal data is still missing, and a model call that fails because the model key and the model address do not work together surfaces only a generic request failure. Without this the client cannot show an honest unconfigured state (D-176), and an owner who mistyped the key or the address, or who set a key with no usable address, gets a vague failure instead of a clear statement that the key/endpoint pair does not work (D-166).

**Outcome:** The engine reports, in its configuration report, whether it is configured — a model key is present, with a model address and a model name available from stored values or from defaults — and, when it is not, which minimal setting must still be set. When a model call really fails because the key/endpoint pair does not work (the endpoint refuses the presented credential, the address does not serve a model, or a key is present with no usable address), the failure delivered to the caller explains that the model key and endpoint pair does not work and that one of the two is specified incorrectly, names both settings and the address in use, never shows the key value, is attempted once without retry, and is not reported as the model-service unavailability that stops the process. The repository's own test run proves this by sending a real model request through the engine's unaltered request path to a locally reachable endpoint that really refuses the credential and to a locally reachable address that really serves no model.

## Product Intent

A newcomer must be able to open Forgel Code, understand the engine's configuration state immediately and configure the engine; everything the owner configures is owned and validated by the engine at runtime while the client is only the interface. A key/endpoint pair that does not work must be identified as such, so the owner learns that one of the two is wrong instead of seeing a generic model failure.

## User Experience

Against an engine with no model key the owner sees that the engine is not configured and exactly which setting to provide, while the model address and the model name are already satisfied by defaults or stored values. After the key is set, the engine reports itself configured and messages reach the model. If the key or the address is wrong, the owner reads a plain explanation that the model key and endpoint pair does not work and that one of the two is specified incorrectly, naming both settings and the address in use, with the key value absent from the answer, and the work continues rather than stopping as though the model service were unavailable.

## Roadmap

—

## Goals

- The engine answers whether it is configured and what minimal setting is still missing, identically for a local and a remote engine, without exposing any secret value.
- A model call that fails because the key/endpoint pair does not work produces a clear explanation naming the pair, with no key value, a single attempt and no model-service unavailability stop.
- That explanation is proven inside the repository's own test run by sending a real model request through the engine's unaltered request path to locally reachable endpoints that really refuse the credential and really serve no model, and no existing check is weakened.

## Non-Goals

- The settings catalog itself (its settings, types and validation, defaults, scopes, existing configuration sources, descriptions, secret flag, restart flag), the settings read and write operations, precedence handling and the secret store — delivered by the other tasks of this release.
- The terminal client's unconfigured screen, its configuration panel, its text subcommands and its command-line command — delivered by other tasks of this release.
- Any pre-flight connectivity probe, 'test connection' action or validation of the key/endpoint pair before a real model call.
- Changing retry policy, transient-failure classification, liveness judging, or the stop used when the model service is unavailable.
- Rewording existing statements that mean 'no model key at all' on paths unrelated to an unusable address.
- Reclassifying a dropped or refused connection as a key/endpoint failure; its existing wording and outcome stay as they are.
- Rewriting documentation beyond the configuration state and the key/endpoint failure description; no automated check may read a documentation file.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-166: Configured means a model key is present; defaults or stored values for the model endpoint and model name are sufficient, all other settings are optional; a failing key/endpoint pair must produce a clear explanation naming the broken pair. | Owner request, Decisions section and sections 2.6 and 2.7 |
| — | D-175: The engine owns one settings catalog covering every runtime setting it reads, with secret storage, precedence and source visibility; secrets are never returned or echoed. | Owner request, sections 2.1-2.3 |
| — | D-176: An unconfigured engine (no model key) shows a clear state — not configured, the minimal data to set and which commands to use — with free text explained as not sent to the model. | Owner request, section 2.6 |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Recorded user decision log (earlier owner messages on the rule prohibiting documentation tests) |

## Functional Requirements

- **FR-1**: The engine reports in its configuration report whether it is configured: an engine is configured exactly when a model key is present, with a model address and a model name available from stored values or from defaults; every other setting is optional for that report.
- **FR-2**: When the engine is not configured, that report states the minimal data still to be set — the model key — and states that the model address and the model name are already satisfied by defaults or stored values; when a key is present while the model address or the model name resolves to nothing usable, the report names exactly those settings as still missing.
- **FR-3**: The configured-state report needs no model call, gives the same conclusion for a locally running engine and for a remotely addressed engine, never contains a secret value, and agrees with the engine's own diagnostic report, which reaches the same conclusion and names the same missing setting.
- **FR-4**: When a real model call is made and the model endpoint refuses the presented credential, the failure delivered to the caller explains that the model key and endpoint pair does not work and that one of the two is specified incorrectly, names the model key setting, the model address setting and the address in use; the call is attempted once without retry and is not reported as the model-service unavailability that stops the process.
- **FR-5**: When a real model call is made and the configured address does not serve a model, the failure carries the same key/endpoint explanation, naming the model key setting, the model address setting and the address in use, instead of a generic request failure.
- **FR-6**: When a model key is present but no usable model address exists — the address is absent where it is required, or its value cannot be used as an address — the model call explains the broken key/endpoint pair and names the address as the missing or unusable part, instead of reporting that no model is configured.
- **FR-7**: The key/endpoint explanation never contains the model key value, and the existing redaction of secret values stays in force for every failure message.
- **FR-8**: Failures not caused by the key/endpoint pair — rate limiting and temporary model-service failures, timeouts, dropped or refused connections and empty or unusable answers — keep their current wording, retry behaviour and outcome.
- **FR-9**: Wherever the engine delivers a model failure to a caller — a failed client operation, a failed task outcome, or an answer to a message — the caller receives the key/endpoint explanation rather than a bare request-failure statement.
- **FR-10**: The repository's own test run sends a real model request through the engine's unaltered request path to a locally reachable endpoint that really refuses the presented credential and, separately, to a locally reachable address that really serves no model, and asserts the key/endpoint explanation on those real answers; it fails when the explanation, the absence of the key value from it, the single attempt, or the non-unavailability outcome regresses. A locally reachable stand-in for the genuinely external model provider is accepted as proof, because that provider is outside the product; a recorded answer, a canned response, a fabricated failure, or a replaced request path is not proof.
- **FR-11**: No existing check is deleted or weakened; a check whose expectation concerned the wording of a key/endpoint failure is brought in line with the new explanation only.
- **FR-12**: The documentation describing the configuration state and model failure reporting states that the model key is the only required setting, with defaults for the model address and the model name, that the engine reports whether it is configured and what is still missing, and that a key/endpoint pair that does not work is reported as a pair failure naming both settings; this documentation is text and its correctness is established by reading it, never by an automated check.

## User Stories

- As the owner, I want the engine to say whether it is configured and what minimal data is missing, so that the client can show me an honest starting state.
- As the owner, I want a clear statement that my model key and endpoint pair does not work when a model call fails for that reason, so that I know one of the two is wrong instead of reading a vague failure.
- As the owner, I want my model key never to appear in any failure message, so that a misconfiguration cannot leak the credential into my session or a report.
- As the maintainer, I want the key/endpoint behaviour proven by sending a real model request through the engine's unaltered request path to an endpoint that really refuses the credential and an address that really serves no model, rather than only against a fabricated failure, so that the guarantee matches the behaviour of a real endpoint.

## Acceptance Criteria

- **AC-1**: Against an engine with no model key present, the configuration report states the engine is not configured, names the model key as the minimal data to set, and marks the model address and the model name as already satisfied by defaults or stored values. Judged by the repository's test gate.
- **AC-2**: Against an engine with a model key present and no stored model address or model name, the configuration report states the engine is configured, and the report is produced without any model call. Judged by the repository's test gate.
- **AC-3**: The configured-state report contains no secret value, gives the same conclusion for a locally running and a remotely addressed engine, and the engine's own diagnostic report reaches the same conclusion and names the same missing setting. Judged by the repository's test gate.
- **AC-4**: A model request that reaches a locally reachable endpoint which really refuses the presented credential delivers an explanation that the key and endpoint pair does not work and that one of the two is wrong, naming the model key setting, the model address setting and the address in use, with no key value in the text, attempted once without retry, and ending as the broken-pair outcome instead of the model-service unavailability stop. Judged by the repository's test gate.
- **AC-5**: A model request that reaches a locally reachable address which really serves no model delivers the same key/endpoint explanation naming both settings and the address, not a generic request failure. Judged by the repository's test gate.
- **AC-6**: An engine holding a model key whose model address is absent where required or unusable as an address explains the broken key/endpoint pair and names the address as the problematic part, rather than reporting that no model is configured. Judged by the repository's test gate.
- **AC-7**: The key/endpoint explanation contains no model key value in any delivered form, and existing redaction of secret values still applies to every failure message. Judged by the repository's test gate.
- **AC-8**: Cases of rate limiting, temporary model-service failure, timeout, dropped or refused connection and empty or unusable answer keep their existing wording, retry behaviour and outcome. Judged by the repository's test gate.
- **AC-9**: A key/endpoint failure reaches callers of a failed client operation, of a failed task outcome and of an answer to a message as the key/endpoint explanation, not as a bare request-failure statement. Judged by the repository's test gate.
- **AC-10**: The repository's test run really carries a model request through the engine's unaltered request path to a locally reachable endpoint that answers with a credential refusal and to a locally reachable address that answers as serving no model, asserts the key/endpoint explanation on those real answers, and fails when the explanation, the absence of the key value, the single attempt or the non-unavailability outcome regresses; no recorded answer, canned response, fabricated failure or replaced request path stands in for the request. Judged by the repository's test gate.
- **AC-11**: The repository's unit checks pass in full with no check removed, skipped or weakened; only expectations about the wording of a key/endpoint failure changed to the new explanation. Judged by the repository's test gate.
- **AC-12**: Reading the documentation confirms that it presents the model key as the single required setting with defaults for the model address and the model name, the reported configured state with what is still missing, and a key/endpoint pair that does not work reported as a pair failure naming both settings; and confirms that no automated check reads a documentation file. Judged by review.

## Work Packages

### 1. Report whether the engine is configured and what is still missing
- The engine reports in its configuration report whether it is configured: an engine is configured exactly when a model key is present, with a model address and a model name available from stored values or from defaults; every other setting is optional for that report.
- When the engine is not configured, that report states the minimal data still to be set — the model key — and states that the model address and the model name are already satisfied by defaults or stored values; when a key is present while the model address or the model name resolves to nothing usable, the report names exactly those settings as still missing.
- The configured-state report needs no model call, gives the same conclusion for a locally running engine and for a remotely addressed engine, never contains a secret value, and agrees with the engine's own diagnostic report, which reaches the same conclusion and names the same missing setting.
- Against an engine with no model key present, the configuration report states the engine is not configured, names the model key as the minimal data to set, and marks the model address and the model name as already satisfied by defaults or stored values. Judged by the repository's test gate.
- Against an engine with a model key present and no stored model address or model name, the configuration report states the engine is configured, and the report is produced without any model call. Judged by the repository's test gate.
- The configured-state report contains no secret value, gives the same conclusion for a locally running and a remotely addressed engine, and the engine's own diagnostic report reaches the same conclusion and names the same missing setting. Judged by the repository's test gate.

### 2. Explain a key/endpoint pair that does not work
- When a real model call is made and the model endpoint refuses the presented credential, the failure delivered to the caller explains that the model key and endpoint pair does not work and that one of the two is specified incorrectly, names the model key setting, the model address setting and the address in use; the call is attempted once without retry and is not reported as the model-service unavailability that stops the process.
- When a real model call is made and the configured address does not serve a model, the failure carries the same key/endpoint explanation, naming the model key setting, the model address setting and the address in use, instead of a generic request failure.
- When a model key is present but no usable model address exists — the address is absent where it is required, or its value cannot be used as an address — the model call explains the broken key/endpoint pair and names the address as the missing or unusable part, instead of reporting that no model is configured.
- A model request that reaches a locally reachable endpoint which really refuses the presented credential delivers an explanation that the key and endpoint pair does not work and that one of the two is wrong, naming the model key setting, the model address setting and the address in use, with no key value in the text, attempted once without retry, and ending as the broken-pair outcome instead of the model-service unavailability stop. Judged by the repository's test gate.
- A model request that reaches a locally reachable address which really serves no model delivers the same key/endpoint explanation naming both settings and the address, not a generic request failure. Judged by the repository's test gate.
- An engine holding a model key whose model address is absent where required or unusable as an address explains the broken key/endpoint pair and names the address as the problematic part, rather than reporting that no model is configured. Judged by the repository's test gate.

### 3. Deliver the explanation to callers and keep other failures unchanged
- The key/endpoint explanation never contains the model key value, and the existing redaction of secret values stays in force for every failure message.
- Failures not caused by the key/endpoint pair — rate limiting and temporary model-service failures, timeouts, dropped or refused connections and empty or unusable answers — keep their current wording, retry behaviour and outcome.
- Wherever the engine delivers a model failure to a caller — a failed client operation, a failed task outcome, or an answer to a message — the caller receives the key/endpoint explanation rather than a bare request-failure statement.
- The key/endpoint explanation contains no model key value in any delivered form, and existing redaction of secret values still applies to every failure message. Judged by the repository's test gate.
- Cases of rate limiting, temporary model-service failure, timeout, dropped or refused connection and empty or unusable answer keep their existing wording, retry behaviour and outcome. Judged by the repository's test gate.
- A key/endpoint failure reaches callers of a failed client operation, of a failed task outcome and of an answer to a message as the key/endpoint explanation, not as a bare request-failure statement. Judged by the repository's test gate.

### 4. Prove the behaviour with the unaltered request path and keep existing checks
- The repository's own test run sends a real model request through the engine's unaltered request path to a locally reachable endpoint that really refuses the presented credential and, separately, to a locally reachable address that really serves no model, and asserts the key/endpoint explanation on those real answers; it fails when the explanation, the absence of the key value from it, the single attempt, or the non-unavailability outcome regresses. A locally reachable stand-in for the genuinely external model provider is accepted as proof, because that provider is outside the product; a recorded answer, a canned response, a fabricated failure, or a replaced request path is not proof.
- No existing check is deleted or weakened; a check whose expectation concerned the wording of a key/endpoint failure is brought in line with the new explanation only.
- The repository's test run really carries a model request through the engine's unaltered request path to a locally reachable endpoint that answers with a credential refusal and to a locally reachable address that answers as serving no model, asserts the key/endpoint explanation on those real answers, and fails when the explanation, the absence of the key value, the single attempt or the non-unavailability outcome regresses; no recorded answer, canned response, fabricated failure or replaced request path stands in for the request. Judged by the repository's test gate.
- The repository's unit checks pass in full with no check removed, skipped or weakened; only expectations about the wording of a key/endpoint failure changed to the new explanation. Judged by the repository's test gate.

### 5. Document the configuration state and the key/endpoint failure
- The documentation describing the configuration state and model failure reporting states that the model key is the only required setting, with defaults for the model address and the model name, that the engine reports whether it is configured and what is still missing, and that a key/endpoint pair that does not work is reported as a pair failure naming both settings; this documentation is text and its correctness is established by reading it, never by an automated check.
- Reading the documentation confirms that it presents the model key as the single required setting with defaults for the model address and the model name, the reported configured state with what is still missing, and a key/endpoint pair that does not work reported as a pair failure naming both settings; and confirms that no automated check reads a documentation file. Judged by review.

## End-to-end Scope

—

## Scope Boundaries

- Reporting whether the engine is configured and which minimal setting is still missing.
- Diagnosing a model key/endpoint pair that does not work, delivered from a real failing model call.
- Proving that explanation inside the repository's own test run by sending a real model request through the engine's unaltered request path to locally reachable endpoints that really refuse the credential and really serve no model.
- Bringing the documentation that describes the configuration state and model failure reporting in line with the delivered behaviour.
- The settings catalog itself (its settings, types and validation, defaults, scopes, existing configuration sources, descriptions, secret flag, restart flag), the settings read and write operations, precedence handling and the secret store — delivered by the other tasks of this release.
- The terminal client's unconfigured screen, its configuration panel, its text subcommands and its command-line command — delivered by other tasks of this release.
- Any pre-flight connectivity probe, 'test connection' action or validation of the key/endpoint pair before a real model call.
- Changing retry policy, transient-failure classification, liveness judging, or the stop used when the model service is unavailable.
- Rewording existing statements that mean 'no model key at all' on paths unrelated to an unusable address.
- Reclassifying a dropped or refused connection as a key/endpoint failure; its existing wording and outcome stay as they are.
- Rewriting documentation beyond the configuration state and the key/endpoint failure description; no automated check may read a documentation file.

## Risks

- Classifying too broadly would turn temporary model-service failures — rate limits, service-side errors, timeouts, dropped or refused connections — into key/endpoint failures and change existing retry behaviour.
- An unreachable address is ambiguous between a wrong address and a network outage; the classification must rest on the endpoint's own answer, or on a value that cannot be used as an address at all.
- Model failure text flows into many reports and answers, so the explanation must reach all of them without disturbing unrelated wording, and existing expectations on those texts may need bringing in line without weakening.
- The key could leak through the new explanation if it appears inside the address or inside the endpoint's own error text; redaction must hold for the new message too.
- The new explanation could be confused with the existing 'no model configured' path, making an unusable address look like an unconfigured engine; the two cases must stay distinguishable.
- A proof that fabricates the failure instead of making the request, or that asserts a recorded or canned answer, would not exercise the engine's request path and must not be accepted as the required evidence.
- The proof needs a locally reachable endpoint that really refuses the credential and a locally reachable address that really serves no model; an environment that cannot host them would block the task, and the proof may not be skipped.

## Open Questions

- None.

## Assumptions

- The configured-state report travels inside the configuration report produced by the settings operations of the earlier task in this release, so the client derives nothing on its own.
- The minimal data to set is the model key; the model address and the model name carry defaults and therefore never block configuration unless a stored value is unusable.
- The model address is not a secret and may appear in the explanation, while the model key value never appears in any answer.
- A broken pair is recognised from what the real model call itself produces — the endpoint refusing the credential or an address serving no model — and from the absence of a usable address for a key that is set; no extra probe call is introduced.
- A locally reachable endpoint that really answers with a credential refusal and a locally reachable address that really answers as serving no model are available to the test run; because the model provider is genuinely external to this product, standing in for it locally is permitted, and the engine's unaltered request path is exercised without a paid credential or network access.
- A remotely addressed engine reports the same configured state and the same failure explanation as a locally running one.
- Documentation changes stay limited to the configuration state and the model failure description and are checked by reading them.
- Wording that means 'no model key at all' on paths unrelated to an unusable address stays as it is, so unrelated reports and expectations are unaffected.

## Related Documents

- docs/engine-behaviour.md
- docs/daemon-api.md
- docs/install.md

## Revision History

- 1.0.0 — initial specification for the task that reports the configured engine state and explains a broken key/endpoint pair from a real model call.
- 1.1.0 — requirements and acceptance criteria grouped into work packages of at most four acceptance criteria; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — requirements and acceptance criteria restated as flat lists with explicit work-package index lists, and remaining implementation wording removed.
- 1.3.0 — every work package given an explicit title; requirements and acceptance kept flat with integer index membership.
- 1.4.0 — proof wording made consistent: the proof sends a real model request through the engine's unaltered request path to a locally reachable stand-in for the genuinely external model provider that really answers credential refusal and address-serving-no-model, which is permitted; a recorded answer, a canned response, a fabricated failure or a replaced request path stays forbidden as proof. Diagnosis rule unchanged (the endpoint's own answer, or an address absent or unusable); dropped and refused connections keep their existing wording and are never reclassified.
- 1.5.0 — work packages restated as objects carrying title, requirement indices and acceptance indices; implementation wording removed from constraints, risks, goals, user stories and assumptions.
