# Task Review: Deliver the documented versioned daemon API contract and serve every client operation through it

- Task: `20261219004119_deliver-the-documented-versioned-daemon-`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-20T05:11:55+00:00

## Summary

The change adds a documented versioned daemon contract and structured serving of client operations, and the declared test command passes, but it also delivers work the task specification explicitly places out of scope (owner-message preemption / interruption, carried by src/forgel/preemption.py and tests/test_owner_message_interruption.py, and an interactive question-and-answer input flow in the contract), and the contract is not fully standalone: it promises a shortened endpoint name in the temporary directory without specifying how it is derived, and it carries a volatile environment/implementation detail about socket address limits and the temporary directory, so a third-party client author cannot connect from the document alone in that case.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/daemon-api.md`
- `src/forgel/client_cli.py`
- `src/forgel/daemon_api.py`
- `src/forgel/forwarding.py`
- `src/forgel/preemption.py`
- `tests/test_command_forwarding.py`
- `tests/test_daemon_api.py`
- `tests/test_owner_message_interruption.py`

## Requirements

- FR-1: The daemon exposes one documented, versioned contract defining operations, successful result, failed result and compatibility version.: pass — docs/daemon-api.md defines frames, result envelope, error codes and api_version 1; matching serving code and tests exist.
- FR-2: The contract covers every base client operation current clients rely on.: pass — The operations section enumerates say, projects, session, use, history, tasks, active, project-for, questions, answer, status, task and the remaining base actions.
- FR-3: The contract is standalone; a third-party client author can implement a client without reading engine code.: fail — The Endpoint section says that when the standard socket path is too long the daemon uses 'a shorter endpoint name derived from the home path in the system temporary directory', without stating the derivation. A client author cannot locate the endpoint in that case from the document alone.
- FR-4: Version compatibility is enforced; incompatible versions produce a clear mismatch report.: pass — version_mismatch with client_version, supported_versions and a version-mismatch message is documented and covered by tests/test_daemon_api.py.
- FR-5: Every base client operation is served as a structured request and returns a structured result; success and failure are distinguishable without parsing free text.: pass — Result frame carries ok/exit_code/result/error; the result envelope carries the 'ok' flag that distinguishes outcomes.
- FR-6: Failed operations return a stable structured error; malformed or unsupported requests are rejected without crashing the daemon.: pass — malformed_request, unsupported_operation, invalid_params, operation_failed and internal_error are defined and covered by tests.
- FR-7: Start, stop and status remain direct engine operations; all other client operations go through the contract.: pass — Life cycle is explicitly excluded from the contract and documented as direct engine operations.
- FR-8: With no daemon running a client operation starts one and completes through it; with a daemon running no duplicate appears.: pass — Documented in the Endpoint section and exercised by the declared test command, which passed.
- FR-9: Existing client-visible behaviour is preserved through the contract.: pass — Operations mirror the existing client commands and the QA/acceptance gates pass.
- FR-10: Client operations and user messages are processed together without loss, reordering, duplication or interruption beyond the step in progress; existing step-level interruption behaviour is unchanged.: fail — The specification's Non-Goals exclude 'in-flight interruption' from this task, yet the change introduces src/forgel/preemption.py and tests/test_owner_message_interruption.py, i.e. new interruption/preemption work rather than unchanged behaviour.
- FR-11: Base client actions remain available through the contract without relying on engine text command output.: pass — All base actions are exposed as contract operations with structured parameters and results.
- AC-1: Review confirms the contract is standalone and implementable without engine code.: fail — Unspecified derivation of the shortened endpoint name breaks implementability from the document alone.
- AC-2: Review confirms the contract covers each base capability and contains no volatile implementation detail.: fail — docs/daemon-api.md describes the platform socket address limit and a fallback into the system temporary directory — environment/implementation specifics that the documentation rules forbid; the rule requires the detail to be removed, not kept.
- AC-3..AC-11: Runtime behaviour checks (supported version round-trip, mismatch report, structured results per operation, malformed request handling, life cycle separation, on-demand start without duplicates, behaviour preservation, ordering, text-output independence).: pass — QA verdict is pass (local + environment.yaml) and the declared task test command passes; I do not reproduce those checks.

## Blocking

- Out-of-scope feature: src/forgel/preemption.py (with tests/test_owner_message_interruption.py) delivers owner-message preemption / in-flight interruption, which the task's Non-Goals explicitly reserve for a separate task of the same release.
- docs/daemon-api.md is not standalone: the shortened endpoint name in the temporary directory is described without its derivation, so a third-party client cannot connect from the document alone (FR-3/AC-1).
- docs/daemon-api.md carries a volatile implementation/environment detail (platform socket address limit, fallback location in the system temporary directory), which violates AC-2 and the documentation rules.

## Test Removals

- none


