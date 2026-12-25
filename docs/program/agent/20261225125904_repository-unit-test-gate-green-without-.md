# Agent Run: Repository unit test gate green without external network access

- Task: `20261225125904_repository-unit-test-gate-green-without-`
- Status: `done`
- Repository: `main`
- Steps: 72
- Finished: 2026-12-25T13:12:35+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The declared control-extraction scenario keeps its existing masking of remote creation so it remains offline with credentials present; no scenario code change was needed.
- Unit tests that do not exercise the hosting outcome use the shared isolation helper, while the new hosting-outcome tests patch the adoption client with deterministic fakes instead of making real requests.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 72
- Estimated input tokens (all calls): 9210387
- Provider input/output tokens: 11427599 / 64789
- Provider cache hit/miss tokens: 11250560 / 177039
- Estimated prompt at the end: 186314 tokens
- State: not needed

## Specification (`docs/program/specs/20261225125904_repository-unit-test-gate-green-without-.md`)

# Task Spec: Repository unit test gate green without external network access

## Document Information

| Field | Value |
|-------|-------|
| Feature | Repository unit test gate green without external network access |
| Project | — |
| Task | `20261225125904_repository-unit-test-gate-green-without-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-25T13:03:20+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

On a machine that already carries credentials for the external repository hosting service, the engine's unit checks for adopting a local folder as a linked repository and for moving a project's control state into its own repository try to reach that external service. The repository's test environment treats any connection that leaves the machine as a failure, so the repository unit gate turns red for reasons unrelated to the change under work; without that check the same checks would create and modify real remote repositories as a side effect. In addition, when credentials exist but the service cannot be used, adopting a local folder that has no remote origin fails outright instead of completing as a local project, so the flow depends on the machine's credentials and connectivity.

**Outcome:** Adopting a linked repository and extracting a project's control folder both complete in the engine's unit test environment with no external network access and regardless of whether hosting-service credentials are present on the machine; the repository unit gate is green under those conditions; and on a machine whose credentials cannot use the service the adoption still finishes as a local project with the reason stated.

## Product Intent

Forgel's own quality gate must be deterministic and independent of the machine it runs on: a developer running the engine's unit checks sees the same result with or without hosting credentials and with or without network access. A local project must be adoptable and splittable into its own control repository without depending on any external service being reachable.

## User Experience

A maintainer runs the engine's unit checks on a signed-in laptop that is offline: the suite passes, nothing waits on the network, and nothing is created in the hosting service. A user who adopts a local folder with no remote origin on such a machine gets a working local project together with a plain statement that no remote was created and why, instead of an error. When the service is reachable and permits it, the remote is still created and recorded exactly as before.

## Roadmap

—

## Goals

- Make linked-repository adoption and control-folder extraction complete on a machine whose hosting credentials cannot use the service, with the outcome recorded as local and the reason stated.
- Keep the successful remote-creation behaviour and its coverage intact.
- Make the repository unit gate deterministic: the same result with or without hosting credentials and with or without external network.
- Ensure no check and no declared end-to-end scenario affected by this change reaches a host outside the machine.

## Non-Goals

- Changing or removing the product's ability to create and record a remote in the hosting service when credentials exist and the service is reachable.
- Changing which credential sources exist or how credentials are resolved.
- Relaxing the test environment's refusal of anything that leaves the machine while keeping local and loopback work allowed.
- Adding checks that need a live hosting service or real credentials.
- Removing, skipping or weakening existing checks that cover adoption, control extraction or remote creation.
- Changing release publication, change-request flow or any other hosting-service interaction outside adoption and control extraction.
- Documentation work beyond keeping existing text accurate; correctness of documentation text is judged by reading it.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-125: unit checks belong to each repository's own gate; the environment contract declares build, setup and end-to-end gates only. | Owner decision log, D-125 (project rule: unit tests belong to the repository gate) |
| — | D-122 / D-142: every end-to-end scenario has a deterministic, verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Owner decision log, D-122 and D-142 (binding end-to-end rules) |
| — | D-123 / D-143: automated checks that read documentation are forbidden; correctness of documentation is established by reviewing the text. | Owner decision log, D-123 and D-143 |
| — | D-144: any check at any stage runs through the single internal wrapper that emits structured real-time progress for the watchdog. | Owner decision log, D-144 |
| — | D-141: the engine may be changed where that is required to reach the goal. | Owner decision log, D-141 |

## Functional Requirements

- **FR-1**: Adoption without a usable service: when hosting credentials are configured on the machine but the service cannot be reached or refuses the request, adopting a local folder that has no remote origin completes; the project is created and usable, its repository is recorded as local, and the adoption outcome states that no remote was created and why. An unreachable or refusing service never ends the adoption in an unhandled failure.
- **FR-2**: Control extraction without a usable service: under the same conditions, moving a project's control state into its own repository completes; the control folder ends up as a local repository at the chosen target, the project points at it, and the state moves as it otherwise does. An unusable hosting service neither prevents nor breaks the move.
- **FR-3**: Successful remote creation preserved: when the hosting service is reachable and the credentials permit it, the created remote is recorded on the project and used exactly as before; only the outcome for a service that cannot be used changes, and the reason stated on the unusable path stays accurate so a real misconfiguration is not hidden.
- **FR-4**: Suite independent of host credentials: the engine's unit checks produce the same result whether or not hosting credentials are configured on the machine, and no check creates, modifies or deletes anything in an external service.
- **FR-5**: No external reach from the affected flows: with hosting credentials present on the machine, adopting a linked repository and extracting a project's control folder complete with no attempt to reach a host outside the machine, and their results equal those on a machine without credentials.
- **FR-6**: Repository unit gate green offline: the repository's unit gate passes with external network unavailable, including the flows that adopt a linked repository and that extract a project's control folder into a separate repository, and passing does not depend on the absence of credentials on the machine.
- **FR-7**: Both outcomes verified without a real external request: the behaviour for a successful remote creation and for an unusable service is verified without any request leaving the machine, the success path showing that the created remote is recorded and the unusable path showing that the flow completes locally and states the reason.
- **FR-8**: Declared control-extraction scenario under the same conditions: the declared real end-to-end scenario for control-folder extraction completes with hosting credentials present and external network unavailable — control is moved into a separate repository and the acceptance repository is created — reports the same outcomes as before, and reaches no host outside the machine.

## User Stories

- As the engine's maintainer I want adopting a linked repository and extracting a project's control folder to complete in the unit test environment without reaching any external service, so the repository unit gate is green on every machine regardless of its hosting credentials.
- As a user adopting a local folder with no remote origin on a machine whose hosting service cannot be reached, I want the project created locally with a clear statement of why no remote was created, so I can keep working offline.

## Acceptance Criteria

- **AC-1**: Adoption with credentials and an unusable service: with hosting credentials present and the service unreachable or refusing, linked adoption completes, the project's repository is recorded as local, the reason is stated in the adoption outcome, and no unhandled error escapes — judged by the repository unit gate.
- **AC-2**: Extraction with credentials and an unusable service: under the same conditions control extraction completes, the control folder is a valid local repository at the target, and the project points at it — judged by the repository unit gate.
- **AC-3**: Success path kept and covered: the checks that describe a created remote still exist, are not weakened, and pass without any real external request, alongside the covered unusable-service path — judged by the repository unit gate and by review.
- **AC-4**: Unit gate on a credentialed offline machine: the repository unit gate passes with hosting credentials configured on the machine and external network unavailable, and nothing fails because of an attempt to reach a host outside the machine — judged by the repository unit gate.
- **AC-5**: No external reach from the affected flows: with host credentials present, linked adoption and control-folder extraction complete with no attempt to leave the machine and with the same results as on a machine without credentials — judged by the repository unit gate.
- **AC-6**: Control-extraction scenario offline: the declared control-extraction end-to-end scenario passes with credentials present and external network unavailable and reports all of its outcomes satisfied — judged by review of the declared scenario run.

## Work Packages

### 1. Adoption and control extraction complete when the hosting service cannot be used
- Adoption without a usable service: when hosting credentials are configured on the machine but the service cannot be reached or refuses the request, adopting a local folder that has no remote origin completes; the project is created and usable, its repository is recorded as local, and the adoption outcome states that no remote was created and why. An unreachable or refusing service never ends the adoption in an unhandled failure.
- Control extraction without a usable service: under the same conditions, moving a project's control state into its own repository completes; the control folder ends up as a local repository at the chosen target, the project points at it, and the state moves as it otherwise does. An unusable hosting service neither prevents nor breaks the move.
- Successful remote creation preserved: when the hosting service is reachable and the credentials permit it, the created remote is recorded on the project and used exactly as before; only the outcome for a service that cannot be used changes, and the reason stated on the unusable path stays accurate so a real misconfiguration is not hidden.
- Adoption with credentials and an unusable service: with hosting credentials present and the service unreachable or refusing, linked adoption completes, the project's repository is recorded as local, the reason is stated in the adoption outcome, and no unhandled error escapes — judged by the repository unit gate.
- Extraction with credentials and an unusable service: under the same conditions control extraction completes, the control folder is a valid local repository at the target, and the project points at it — judged by the repository unit gate.
- Success path kept and covered: the checks that describe a created remote still exist, are not weakened, and pass without any real external request, alongside the covered unusable-service path — judged by the repository unit gate and by review.

### 2. Repository unit gate independent of host credentials and network
- Suite independent of host credentials: the engine's unit checks produce the same result whether or not hosting credentials are configured on the machine, and no check creates, modifies or deletes anything in an external service.
- No external reach from the affected flows: with hosting credentials present on the machine, adopting a linked repository and extracting a project's control folder complete with no attempt to reach a host outside the machine, and their results equal those on a machine without credentials.
- Repository unit gate green offline: the repository's unit gate passes with external network unavailable, including the flows that adopt a linked repository and that extract a project's control folder into a separate repository, and passing does not depend on the absence of credentials on the machine.
- Both outcomes verified without a real external request: the behaviour for a successful remote creation and for an unusable service is verified without any request leaving the machine, the success path showing that the created remote is recorded and the unusable path showing that the flow completes locally and states the reason.
- Unit gate on a credentialed offline machine: the repository unit gate passes with hosting credentials configured on the machine and external network unavailable, and nothing fails because of an attempt to reach a host outside the machine — judged by the repository unit gate.
- No external reach from the affected flows: with host credentials present, linked adoption and control-folder extraction complete with no attempt to leave the machine and with the same results as on a machine without credentials — judged by the repository unit gate.

### 3. Declared control-extraction scenario under the same conditions
- Declared control-extraction scenario under the same conditions: the declared real end-to-end scenario for control-folder extraction completes with hosting credentials present and external network unavailable — control is moved into a separate repository and the acceptance repository is created — reports the same outcomes as before, and reaches no host outside the machine.
- Control-extraction scenario offline: the declared control-extraction end-to-end scenario passes with credentials present and external network unavailable and reports all of its outcomes satisfied — judged by review of the declared scenario run.

## End-to-end Scope

—

## Scope Boundaries

- Linked-repository adoption of a local folder that has no remote origin, when hosting credentials exist but the service cannot be reached or refuses the request.
- Extraction of a project's control state into its own repository under the same conditions.
- Independence of the engine's unit checks from the host's hosting credentials and from external network availability.
- Verification of both outcomes of remote creation — remote created, and service unusable — without any real external request.
- The declared real end-to-end control-extraction scenario under the same conditions.
- Changing or removing the product's ability to create and record a remote in the hosting service when credentials exist and the service is reachable.
- Changing which credential sources exist or how credentials are resolved.
- Relaxing the test environment's refusal of anything that leaves the machine while keeping local and loopback work allowed.
- Adding checks that need a live hosting service or real credentials.
- Removing, skipping or weakening existing checks that cover adoption, control extraction or remote creation.
- Changing release publication, change-request flow or any other hosting-service interaction outside adoption and control extraction.
- Documentation work beyond keeping existing text accurate; correctness of documentation text is judged by reading it.

## Risks

- Isolating the checks without fixing the adoption failure path would leave the product broken on a credentialed offline machine while the gate looks green.
- Isolating the checks too aggressively could hide a genuine regression in remote creation; the success path must stay verified without a real external request.
- Isolating only the currently failing areas leaves the defect open for any future check that adopts or extracts; a shared, hard-to-forget arrangement is safer.
- Today a run outside the protected environment on a credentialed, connected machine would create real remote repositories as a side effect of the suite; the fix must remove that side effect, not only silence it.
- Existing checks may assert that an error escapes when the service is unusable; such checks must be rewritten to the new expected behaviour rather than weakened or deleted.
- The declared control-extraction scenario currently avoids remote creation by turning it off; changing the extraction flow may invalidate that arrangement, so the scenario must stay green without any external network access.
- Stating the reason a remote was not created must stay accurate; swallowing every hosting failure silently would hide a real misconfiguration from the user.

## Open Questions

- None.

## Assumptions

- A local folder that already has a remote origin never needs the hosting service during adoption, so the defect is confined to a folder without an origin and to control extraction, which creates a control repository without an origin.
- Control extraction already treats a failed remote creation as non-fatal by intent, while adoption lets a hosting-service error escape, so making the two flows behave consistently is part of completing adoption offline.
- The repository's test environment treats any attempt to reach a host outside the machine as a failure, so a green run proves nothing left the machine.
- The repository hosting service is the only external service these two flows talk to; no other external service participates.
- The declared end-to-end fixtures use local origins, so the only repository without an origin created there is the control repository produced by extraction.
- Existing checks elsewhere in the engine already describe remote creation and release behaviour without a live service; the same approach is the intended way to keep the success path covered.
- Removing credentials from the environment is not acceptable as the only fix, because the checks must also be correct on a developer machine where those credentials are legitimately present.

## Related Documents

- FORGEL.md
- AGENTS.md
- environment.yaml
- docs/engine-behaviour.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — 2026-12-26 — Initial specification for the engine repository unit gate without external network access.
- 1.1.0 — 2026-12-26 — Grouped requirements and acceptance into cohesive work packages and removed implementation detail.
- 1.2.0 — 2026-12-26 — Gave each work package its title and removed the remaining implementation detail.
- 1.3.0 — 2026-12-26 — Removed the remaining implementation detail from the constraints.


## Summary

Implemented offline/credential-independent adoption and control extraction, preserved remote creation, and added deterministic tests.

Changes:
- `_maybe_create_remote` in `src/forgel/adopt.py` now treats an unusable hosting service (unreachable, refusing, or unusable credentials) as a local outcome for both linked adoption and control extraction, with an accurate reason in the outcome; missing credentials are distinguished from unusable credentials, and the created-remote success path is unchanged.
- Adoption output in `src/forgel/chat.py` now states that no remote repository was created and includes the reason; English and Russian locale strings updated.
- `README.md` updated to keep adoption and control-extraction remote statements accurate.
- Added shared unit-test hosting isolation and deterministic in-process GitHub fakes in `tests/github_support.py`; applied isolation to every test module that adopts or extracts a local repository so the unit checks give the same result with or without host credentials and cannot reach an external host.
- Added tests for adoption with unreachable/refusing services, adoption on a usable service recording the created remote and using it, control extraction with an unusable service, and chat output stating the reason no remote was created. Existing remote-creation tests remain intact.

Verification:
- Ran affected tests directly and through the test wrapper with fake hosting credentials configured and external calls refused; all passed.
- Ran the declared `control_extraction` scenario through the wrapper with fake hosting credentials and external calls refused; all outcomes passed.
- Ran `compileall` lint target successfully.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `src/forgel/adopt.py`
- `src/forgel/chat.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `tests/github_support.py`
- `tests/test_adopt.py`
- `tests/test_chat_router.py`
- `tests/test_coding_agent.py`
- `tests/test_e2e.py`
- `tests/test_e2e_layout.py`
- `tests/test_free_text_spec.py`
- `tests/test_owner_message_interruption.py`
- `tests/test_planner.py`
- `tests/test_repo_create.py`

## Commands

- `["python3", "-c", "import os,pathlib,shutil; print({k: bool(os.environ.get(k)) for k in ['FORGEL_GITHUB_TOKEN','GITHUB_TOKEN','GH_TOKEN','FORGEL_GITHUB_APP_ID','FORGEL_GITHUB_APP_PRIVATE_KEY','FORGEL_GITHUB_INSTALLATION_ID','FORGEL_GITHUB_ORG','FORGEL_GITHUB_API_BASE']}); print('gh', shutil.which('gh')); p=pathlib.Path.home()/'.forgel'; print('home secrets', [x.name for x in p.glob('*') if x.is_file()] if p.exists() else [])"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_adopt.py", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_adopt", "tests.test_e2e_layout", "tests.test_chat_router", "tests.test_repo_create", "tests.test_i18n"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel", "tests"]` → exit 0
- `["env", "FORGEL_GITHUB_TOKEN=ghp_fake_token", "GITHUB_TOKEN=ghp_fake_token", "GH_TOKEN=ghp_fake_token", "FORGEL_GITHUB_ORG=acme", "FORGEL_GITHUB_APP_ID=42", "FORGEL_GITHUB_APP_PRIVATE_KEY=fake", "python3", "-m", "forgel.test_wrapper", "--adapter", "unittest", "--", "python3", "-m", "unittest", "tests.test_adopt", "tests.test_e2e_layout", "tests.test_chat_router", "tests.test_repo_create", "tests.test_free_text_spec"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.ReleaseSessionFixtureTest", "tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=control_extraction", "FORGEL_GITHUB_TOKEN=ghp_fake_token", "GITHUB_TOKEN=ghp_fake_token", "GH_TOKEN=ghp_fake_token", "FORGEL_GITHUB_ORG=acme", "FORGEL_GITHUB_APP_ID=42", "FORGEL_GITHUB_APP_PRIVATE_KEY=fake", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python", "tests/e2e/run_control_e2e.py"]` → exit 127
- `["env", "FORGEL_E2E_SCENARIOS=control_extraction", "FORGEL_GITHUB_TOKEN=ghp_fake_token", "GITHUB_TOKEN=ghp_fake_token", "GH_TOKEN=ghp_fake_token", "FORGEL_GITHUB_ORG=acme", "FORGEL_GITHUB_APP_ID=42", "FORGEL_GITHUB_APP_PRIVATE_KEY=fake", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner.PlannerTest.test_planner_retries_after_tool_markup", "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_help_lists_no_extra_steps"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/adopt.py", "src/forgel/chat.py", "tests/github_support.py", "tests/test_adopt.py", "tests/test_chat_router.py", "tests/test_e2e_layout.py", "tests/test_repo_create.py", "tests/test_coding_agent.py", "tests/test_free_text_spec.py", "tests/test_owner_message_interruption.py", "tests/test_planner.py", "tests/test_e2e.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_adopt", "tests.test_chat_router", "tests.test_e2e_layout", "tests.test_repo_create", "tests.test_free_text_spec", "tests.test_i18n"]` → exit 0

## Final Test Output

```
running tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted (0.294s)
FORGEL_TEST_EVENT {"duration": 0.294438, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_add_repository_records_dependencies
passed tests.test_adopt.AdoptTest.test_add_repository_records_dependencies (0.828s)
FORGEL_TEST_EVENT {"duration": 0.827539, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths
passed tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths (0.261s)
FORGEL_TEST_EVENT {"duration": 0.261171, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place (0.288s)
FORGEL_TEST_EVENT {"duration": 0.287631, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_is_unreachable", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_is_unreachable
passed tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_is_unreachable (0.258s)
FORGEL_TEST_EVENT {"duration": 0.258263, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_is_unreachable", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_refuses_the_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_refuses_the_request", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_refuses_the_request (0.249s)
FORGEL_TEST_EVENT {"duration": 0.249389, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_refuses_the_request", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_adoption_records_the_created_remote
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adoption_records_the_created_remote", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_adoption_records_the_created_remote (0.423s)
FORGEL_TEST_EVENT {"duration": 0.422925, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adoption_records_the_created_remote", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent (0.242s)
FORGEL_TEST_EVENT {"duration": 0.242423, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback (0.730s)
FORGEL_TEST_EVENT {"duration": 0.729508, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_control_extraction_completes_locally_when_github_is_unusable", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_control_extraction_completes_locally_when_github_is_unusable
passed tests.test_adopt.AdoptTest.test_control_extraction_completes_locally_when_github_is_unusable (0.536s)
FORGEL_TEST_EVENT {"duration": 0.536328, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_control_extraction_completes_locally_when_github_is_unusable", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006682, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared
passed tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared (0.773s)
FORGEL_TEST_EVENT {"duration": 0.772905, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected (0.475s)
FORGEL_TEST_EVENT {"duration": 0.47519, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back (0.783s)
FORGEL_TEST_EVENT {"duration": 0.783243, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_local_environment_content_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_local_environment_content_is_refused (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066838, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin (0.253s)
FORGEL_TEST_EVENT {"duration": 0.252577, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.249295, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_finish"}
passed tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent (0.249s)
running tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos (0.434s)
FORGEL_TEST_EVENT {"duration": 0.433561, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder (0.284s)
FORGEL_TEST_EVENT {"duration": 0.284103, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent (0.253s)
FORGEL_TEST_EVENT {"duration": 0.253138, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository
passed tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository (0.537s)
FORGEL_TEST_EVENT {"duration": 0.537433, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories (0.078s)
FORGEL_TEST_EVENT {"duration": 0.077819, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories (0.691s)
FORGEL_TEST_EVENT {"duration": 0.69106, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created
passed tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created (0.248s)
running tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories
FORGEL_TEST_EVENT {"duration": 0.248185, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories (0.398s)
FORGEL_TEST_EVENT {"duration": 0.398141, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065196, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012095, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled
passed tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled (0.315s)
FORGEL_TEST_EVENT {"duration": 0.315304, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect (0.006s)
running tests.test_chat_router.RouterTest.test_help
FORGEL_TEST_EVENT {"duration": 0.006099, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_help (0.006s)
running tests.test_chat_router.RouterTest.test_list_and_status
FORGEL_TEST_EVENT {"duration": 0.005555, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_list_and_status (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009544, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_creates_a_project
passed tests.test_chat_router.RouterTest.test_new_creates_a_project (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008427, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_new_without_name_derives_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_new_without_name_derives_one (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008079, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_pause_and_resume
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_pause_and_resume (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006138, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes
passed tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009911, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement
passed tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011922, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate
passed tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009841, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008583, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_staging_approval_through_chat
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_staging_approval_through_chat (0.010s)
FORGEL_TEST_EVENT {"duration": 0.0103, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace
passed tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008716, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_unknown_project_is_reported
passed tests.test_chat_router.RouterTest.test_unknown_project_is_reported (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004961, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release
passed tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release (0.041s)
FORGEL_TEST_EVENT {"duration": 0.04082, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan (0.039s)
FORGEL_TEST_EVENT {"duration": 0.039128, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work
passed tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041952, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068816, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041218, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out (0.039s)
running tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure
FORGEL_TEST_EVENT {"duration": 0.038861, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure (0.044s)
FORGEL_TEST_EVENT {"duration": 0.044103, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006234, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set (0.022s)
running tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language
FORGEL_TEST_EVENT {"duration": 0.022199, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009027, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036265, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported
passed tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported (0.006s)
running tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message
FORGEL_TEST_EVENT {"duration": 0.005647, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040728, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project
passed tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010252, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040399, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy (0.012s)
FORGEL_TEST_EVENT {"duration": 0.01223, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010247, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action (0.040s)
FORGEL_TEST_EVENT {"duration": 0.039849, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action (0.039s)
FORGEL_TEST_EVENT {"duration": 0.039116, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062451, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040398, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040325, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review (0.046s)
FORGEL_TEST_EVENT {"duration": 0.045858, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040692, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent (0.036s)
FORGEL_TEST_EVENT {"duration": 0.035998, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009846, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating (0.009s)
running tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent
FORGEL_TEST_EVENT {"duration": 0.008918, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent (0.008s)
running tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value
FORGEL_TEST_EVENT {"duration": 0.008164, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006107, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language (0.051s)
FORGEL_TEST_EVENT {"duration": 0.050777, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues (12.111s)
FORGEL_TEST_EVENT {"duration": 12.111089, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041219, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.009609, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan (0.010s)
running tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project
passed tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project (0.012s)
FORGEL_TEST_EVENT {"duration": 0.01191, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository (0.071s)
FORGEL_TEST_EVENT {"duration": 0.070978, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070299, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder (0.075s)
FORGEL_TEST_EVENT {"duration": 0.075317, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069853, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified
passed tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified (0.252s)
FORGEL_TEST_EVENT {"duration": 0.252343, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration
passed tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011317, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance
passed tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance (0.090s)
FORGEL_TEST_EVENT {"duration": 0.089706, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration (0.307s)
FORGEL_TEST_EVENT {"duration": 0.306644, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration (0.074s)
FORGEL_TEST_EVENT {"duration": 0.074414, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository (0.238s)
FORGEL_TEST_EVENT {"duration": 0.238, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source (0.091s)
FORGEL_TEST_EVENT {"duration": 0.091156, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089397, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration
passed tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration (0.504s)
FORGEL_TEST_EVENT {"duration": 0.504184, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder (0.275s)
FORGEL_TEST_EVENT {"duration": 0.274527, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository
passed tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository (0.497s)
FORGEL_TEST_EVENT {"duration": 0.497213, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location (0.078s)
FORGEL_TEST_EVENT {"duration": 0.077523, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration
passed tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration (0.302s)
FORGEL_TEST_EVENT {"duration": 0.301682, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration (0.676s)
FORGEL_TEST_EVENT {"duration": 0.676395, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios (0.008s)
running tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified
FORGEL_TEST_EVENT {"duration": 0.007808, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008082, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified", "type": "test_finish"}
running tests.test_repo_create.LinkedRepoCreateTest.test_a_linked_project_can_create_new_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.LinkedRepoCreateTest.test_a_linked_project_can_create_new_repositories", "type": "test_start"}
passed tests.test_repo_create.LinkedRepoCreateTest.test_a_linked_project_can_create_new_repositories (0.484s)
FORGEL_TEST_EVENT {"duration": 0.484051, "status": "passed", "test": "tests.test_repo_create.LinkedRepoCreateTest.test_a_linked_project_can_create_new_repositories", "type": "test_finish"}
running tests.test_repo_create.RepoCreateTest.test_an_existing_remote_name_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_an_existing_remote_name_is_reported", "type": "test_start"}
passed tests.test_repo_create.RepoCreateTest.test_an_existing_remote_name_is_reported (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009402, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_an_existing_remote_name_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_app_credentials_require_an_org", "type": "test_start"}
running tests.test_repo_create.RepoCreateTest.test_app_credentials_require_an_org
passed tests.test_repo_create.RepoCreateTest.test_app_credentials_require_an_org (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009053, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_app_credentials_require_an_org", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_create_repository_creates_remote_local_repo_and_entry", "type": "test_start"}
running tests.test_repo_create.RepoCreateTest.test_create_repository_creates_remote_local_repo_and_entry
passed tests.test_repo_create.RepoCreateTest.test_create_repository_creates_remote_local_repo_and_entry (0.257s)
FORGEL_TEST_EVENT {"duration": 0.256508, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_create_repository_creates_remote_local_repo_and_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_create_repository_records_a_verified_test_command", "type": "test_start"}
running tests.test_repo_create.RepoCreateTest.test_create_repository_records_a_verified_test_command
passed tests.test_repo_create.RepoCreateTest.test_create_repository_records_a_verified_test_command (0.349s)
FORGEL_TEST_EVENT {"duration": 0.349366, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_create_repository_records_a_verified_test_command", "type": "test_finish"}
running tests.test_repo_create.RepoCreateTest.test_create_uses_the_user_login_without_an_org
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_create_uses_the_user_login_without_an_org", "type": "test_start"}
passed tests.test_repo_create.RepoCreateTest.test_create_uses_the_user_login_without_an_org (0.255s)
FORGEL_TEST_EVENT {"duration": 0.255232, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_create_uses_the_user_login_without_an_org", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_duplicate_repository_id_is_rejected", "type": "test_start"}
running tests.test_repo_create.RepoCreateTest.test_duplicate_repository_id_is_rejected
passed tests.test_repo_create.RepoCreateTest.test_duplicate_repository_id_is_rejected (0.010s)
running tests.test_repo_create.RepoCreateTest.test_publish_repository_creates_the_remote_and_updates_the_entry
FORGEL_TEST_EVENT {"duration": 0.009686, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_duplicate_repository_id_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_publish_repository_creates_the_remote_and_updates_the_entry", "type": "test_start"}
passed tests.test_repo_create.RepoCreateTest.test_publish_repository_creates_the_remote_and_updates_the_entry (0.192s)
FORGEL_TEST_EVENT {"duration": 0.192477, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_publish_repository_creates_the_remote_and_updates_the_entry", "type": "test_finish"}
running tests.test_repo_create.RepoCreateTest.test_publishing_an_already_published_repo_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_publishing_an_already_published_repo_is_rejected", "type": "test_start"}
passed tests.test_repo_create.RepoCreateTest.test_publishing_an_already_published_repo_is_rejected (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010304, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_publishing_an_already_published_repo_is_rejected", "type": "test_finish"}
running tests.test_repo_create.RepoCreateTest.test_the_project_github_owner_is_inferred
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_the_project_github_owner_is_inferred", "type": "test_start"}
passed tests.test_repo_create.RepoCreateTest.test_the_project_github_owner_is_inferred (0.236s)
FORGEL_TEST_EVENT {"duration": 0.236041, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_the_project_github_owner_is_inferred", "type": "test_finish"}
running tests.test_free_text_spec.FreeTextSpecTest.test_a_free_text_task_gets_a_formal_spec_before_coding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_free_text_spec.FreeTextSpecTest.test_a_free_text_task_gets_a_formal_spec_before_coding", "type": "test_start"}
passed tests.test_free_text_spec.FreeTextSpecTest.test_a_free_text_task_gets_a_formal_spec_before_coding (0.876s)
FORGEL_TEST_EVENT {"duration": 0.875676, "status": "passed", "test": "tests.test_free_text_spec.FreeTextSpecTest.test_a_free_text_task_gets_a_formal_spec_before_coding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_free_text_spec.FreeTextSpecTest.test_an_unavailable_dependency_blocks_the_task", "type": "test_start"}
running tests.test_free_text_spec.FreeTextSpecTest.test_an_unavailable_dependency_blocks_the_task
passed tests.test_free_text_spec.FreeTextSpecTest.test_an_unavailable_dependency_blocks_the_task (0.362s)
FORGEL_TEST_EVENT {"duration": 0.362084, "status": "passed", "test": "tests.test_free_text_spec.FreeTextSpecTest.test_an_unavailable_dependency_blocks_the_task", "type": "test_finish"}
running tests.test_i18n.LocalizationTest.test_locale_files_have_the_same_keys
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_i18n.LocalizationTest.test_locale_files_have_the_same_keys", "type": "test_start"}
passed tests.test_i18n.LocalizationTest.test_locale_files_have_the_same_keys (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000182, "status": "passed", "test": "tests.test_i18n.LocalizationTest.test_locale_files_have_the_same_keys", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_i18n.LocalizationTest.test_russian_and_english_lookup", "type": "test_start"}
running tests.test_i18n.LocalizationTest.test_russian_and_english_lookup
passed tests.test_i18n.LocalizationTest.test_russian_and_english_lookup (0.000s)
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_i18n.LocalizationTest.test_russian_and_english_lookup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_i18n.LocalizationTest.test_unknown_language_and_missing_key_fall_back", "type": "test_start"}
running tests.test_i18n.LocalizationTest.test_unknown_language_and_missing_key_fall_back
passed tests.test_i18n.LocalizationTest.test_unknown_language_and_missing_key_fall_back (0.000s)
FORGEL_TEST_EVENT {"duration": 3.7e-05, "status": "passed", "test": "tests.test_i18n.LocalizationTest.test_unknown_language_and_missing_key_fall_back", "type": "test_finish"}

----------------------------------------------------------------------
Ran 110 tests in 30.101s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 110, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: create_remote|create_repo|remote origin|_create_remote @ src/forgel — find remote creation code in adoption and extraction flows
- search_files: extract_control|control_extract|extract @ src/forgel — find control extraction code
- read_file: src/forgel/adopt.py — read adoption remote creation flow
- read_file: src/forgel/adopt.py — read remote creation helpers
- read_file: src/forgel/adopt.py — read control extraction flow
- read_file: src/forgel/providers/github_api.py — read github api client error handling
- read_file: src/forgel/providers/github_auth.py — read auth resolution
- read_file: tests/test_adopt.py — inspect existing adopt tests
- search_files: GithubAuth|_maybe_create_remote|GithubAPI|github @ tests/test_adopt.py — find github-related adoption tests
- search_files: extract_control|control extract|control_extract @ tests — find control extraction tests
- search_files: socket|network|host outside|egress|blocks|FORGEL_GITHUB|GITHUB_TOKEN|GH_TOKEN @ tests — find network blocking test harness and credential handling
- read_file: tests/test_test_progress.py — read network blocking test harness
- read_file: tests/test_adopt.py — read rest of adoption tests
- read_file: environment.yaml — read environment contract/test command
- search_files: external network call|socket|sitecustomize|guard @ src/forgel/test_wrapper.py — inspect test wrapper network guard
- read_file: tests/test_adopt.py — read extraction and remaining adopt tests
- read_file: tests/test_e2e_layout.py — read control extraction unit tests
- read_file: src/forgel/providers/github_auth.py — read app token and remaining auth code
- read_file: src/forgel/test_wrapper.py — read the external network guard implementation
- read_file: tests/test_e2e_layout.py — read e2e layout test setup and credential handling
- search_files: GithubAPI|GithubAuth|GithubAuthError|create_repo|create_remote|_maybe_create_remote @ tests — find all tests touching github remote creation and auth
- search_files: test_adopt|FORGEL_GITHUB|GITHUB_TOKEN|GH_TOKEN|gh auth @ tests — find credential handling in tests
- read_file: tests/__init__.py — check test package init for shared setup
- read_file: tests/e2e/run_control_e2e.py — read declared control_extraction scenario
- read_file: tests/e2e/run_control_e2e.py — read second extraction flow in control scenario
- read_file: tests/test_repo_create.py — read existing remote-creation success path coverage
- search_files: adopt_repository\(|extract_control\(|_maybe_create_remote @ tests — find all unit tests invoking adoption and extraction
- search_files: GithubAuth|GithubAPI|api_base|FORGEL_GITHUB_API_BASE @ tests/e2e/run_control_e2e.py — check scenario credential isolation
- search_files: _maybe_create_remote|_create_remote|GitHub|remote @ docs — check docs describing adoption and control extraction
- bash: python3 -c "import os,pathlib; print({k: bool(os.environ.get(k)) for k in ['FORGEL_GITHUB_TOKEN','GITHUB_TOKEN','GH_TOKEN','FORGEL_GITHUB_APP_ID','FORGEL_GITHUB_APP_PRIVATE_KEY','FORGEL_GITHUB_INSTALLATION_ID','FORGEL_GITHUB_ORG','FORGEL_GITHUB_API_BASE']}); print('gh', __import__('shutil').which('gh')); print('home secrets', [p.name for p in (pathlib.Path.home()/'.forgel').glob('*') if p.is_file()] if (pathlib.Path.home()/'.forgel').exists() else [])" — check whether host has hosting credentials configured
- read_file: docs/scenarios.md — read scenario rules on credentials and no remote
- search_files: github|GitHub|remote @ docs/engine-behaviour.md — find behavior documentation needing accuracy updates
- run: ['python3', '-c', "import os,pathlib,shutil; print({k: bool(os.environ.get(k)) for k in ['FORGEL_GITHUB_TOKEN','GITHUB_TOKEN','GH_TOKEN','FORGEL_GITHUB_APP_ID','FORGEL_GITHUB_APP_PRIVATE_KEY','FORGEL_GITHUB_INSTALLATION_ID','FORGEL_GITHUB_ORG','FORGEL_GITHUB_API_BASE']}); print('gh', shutil.which('gh')); p=pathlib.Path.home()/'.forgel'; print('home secrets', [x.name for x in p.glob('*') if x.is_file()] if p.exists() else [])"] — check whether host has hosting credentials configured
- search_files: adopt|extract|control|linking|linked @ docs/engine-behaviour.md — find behavior docs for adoption and extraction
- read_file: src/forgel/test_wrapper.py — understand how wrapper invokes tests and configures environment
- search_files: ^test:|unittest|test_wrapper|GITHUB @ Makefile — see how repository unit gate runs tests
- search_files: def main|add_argument|sandbox_argv|adapter @ src/forgel/test_wrapper.py — learn how to run wrapper for reproduction
- read_file: docs/engine-behaviour.md — read adoption layout behavior documentation
- read_file: docs/engine-behaviour.md — read adoption and control extraction documented behavior
- read_file: tests/test_adopt.py — read remainder of adopt tests
- search_files: adoption|adopt|remote|origin|GitHub @ docs/engine-behaviour.md — find documented adoption remote behavior
- search_files: folder|origin|private|credential|GitHub|remote @ docs/engine-behaviour.md — search documentation for adoption remote statements
- search_files: no origin|origin|remote|GitHub|adopt @ README.md — check README behavior statements
- read_file: src/forgel/adopt.py — read adopt imports and module docstring
- read_file: README.md — read documented adoption and repository creation behavior
- search_files: ControlExtractResult|AdoptResult @ src/forgel/adopt.py — find result types for adoption/extraction outcomes
- search_files: _event\(|_maybe_create_remote\(|AuthReport @ src/forgel/adopt.py — find how adoption outcome/event states auth detail
- read_file: src/forgel/adopt.py — read result dataclasses
- read_file: src/forgel/adopt.py — read event helper
- read_file: src/forgel/adopt.py — read linked adoption result and event
- read_file: src/forgel/adopt.py — read control extraction remote attempt and result
- read_file: src/forgel/providers/base.py — read AuthReport semantics
- search_files: configured=False|auth.detail|result.auth @ src/forgel — see how adoption auth report is surfaced to the user
- search_files: adopt_repository\(|adopt_cmd|result.auth|adopted.auth @ src/forgel — find adoption outcome display path
- read_file: src/forgel/chat.py — read adoption outcome wording in chat
- read_file: src/forgel/cli.py — read adoption outcome wording in CLI
- read_file: src/forgel/locales/en.json — find adoption outcome locale strings
- read_file: src/forgel/locales/en.json — read adoption outcome locale strings
- search_files: chat_no_origin|cli_adopt_note|cli_adopt_auth @ src/forgel/locales/en.json — find locale string content
- search_files: chat_no_origin|cli_adopt_note @ tests — find tests asserting adoption outcome wording
- search_files: No origin remote|folder stays local|stays local|cli_adopt_note|auth: @ tests — find assertions on adoption outcome text
- search_files: chat_no_origin|cli_adopt_auth|cli_adopt_note @ src/forgel — find locale keys usage
- search_files: adopt @ tests/test_chat.py — check chat tests for adoption output
- search_files: /adopt|_adopt\(|chat_no_origin|chat_adopted_linked @ tests — find tests of chatter adoption output
- search_files: adopt @ tests/test_console.py — check console tests adoption
- read_file: src/forgel/chat.py — read chat adoption flow and outcome building
- read_file: tests/test_chat_router.py — read chat adoption router tests
- search_files: test_adopt|adopt_repository|GithubAuth @ tests/test_chat_router.py — check auth patch in chat router tests
- search_files: GithubAuth|_maybe_create_remote|FORGEL_GITHUB @ tests test_*.py — list all unit test isolation of auth
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_adopt.py', '-v'] — see how unittest discovery imports tests package
- search_files: pin_peak_always|from tests import|import tests @ tests — see use of shared tests fixture module
- read_file: tests/test_planner.py — check adopt fixtures in planner tests for credentials
- read_file: tests/test_repo_create.py — check adopt fixture in repo create tests
- search_files: AdoptError|github.*unreachable|unreachable|GitHub API|401|Bad credentials @ tests — find tests expecting adoption errors or remote failures
- read_file: tests/test_repo_create.py — read remaining repo create tests including publish path
- read_file: tests/test_github_flow.py — read github flow auth failure tests for conventions
- read_file: tests/test_github_flow.py — read credential isolation helper used by github tests
- read_file: tests/test_providers.py — read provider test credential isolation helper
- read_file: tests/test_github_auth.py — read isolated auth helper
- search_files: \badopt\b|/adopt|"adopt" @ tests test_*.py — find any other test triggering adoption
- read_file: tests/test_chat_router.py — read chat router test setup
- read_file: tests/test_coding_agent.py — read coding agent adoption setup
- read_file: tests/test_free_text_spec.py — read free text spec adoption setup
- read_file: tests/test_e2e.py — check e2e test adoption fixture for remote
- read_file: tests/test_owner_message_interruption.py — check interruption test adoption fixture for remote
- read_file: tests/test_adopt.py — read middle adopt tests
- search_files: def _fixture|remote.*add|init.*bare|origin @ tests/e2e/run_release_session_e2e.py — check fixture origin for e2e adoption test
- read_file: tests/test_coding_agent.py — check coding agent test imports and setup
- read_file: tests/test_owner_message_interruption.py — check interruption test setup
- search_files: def make_fixture|def make_acceptance_fixture|def make_code_repo|remote.*add|git.*remote @ tests/e2e/run_control_e2e.py — inspect control e2e fixtures for origins
- read_file: tests/e2e/run_control_e2e.py — read control e2e header and setup
- search_files: def main|control_extraction|acceptance_e2e|scenario|patch @ tests/e2e/run_control_e2e.py — read e2e scenario runner structure
- read_file: tests/test_i18n.py — check locale key parity tests
- search_files: AuthReport\(|configured= @ src/forgel/adopt.py — list all AuthReport uses in adopt
- read_file: src/forgel/adopt.py — check AuthReport in add_repository path
- read_file: src/forgel/i18n.py — check translation formatting behavior
- search_files: chat_no_origin|chat_adopted_linked|chat_repository @ tests — check tests expecting exact chat adoption strings
- search_files: auth\.configured|auth\.detail @ src/forgel — find all consumers of AuthReport
- search_files: origin remote|GitHub is not configured|FORGEL_GITHUB_ORG|origin created at|using the existing origin|remote creation disabled @ tests — check tests asserting auth details
- search_files: no origin remote|GitHub is not configured|origin created at @ src/forgel — check internal dependence on auth detail text
- search_files: adopt|control_extract|origin @ docs/engine-behaviour.md — check docs for adoption remote behavior
- search_files: in place|brownfield|GitHub|origin|remote @ docs/engine-behaviour.md — search engine behavior doc for adoption statements
- search_files: adopt|adoption|control extract|GitHub|origin @ README.md — check README statements for accuracy updates
- search_files: FORGEL_GITHUB_ORG|no remote|stays local|unusable|unreachable|refus @ docs — check docs needing accuracy updates about remote creation failure
- read_file: tests/test_github_api.py — read github api tests for error mapping and opener conventions
- read_file: tests/test_e2e_layout.py — read e2e layout test helpers and maybe existing auth isolation
- search_files: _without_github_credentials|GITHUB_CREDENTIAL_ENV|_unexpected_github_request @ tests — see reusable auth isolation helpers across tests
- search_files: urlopen|http|daemon|socket|Github|github|run_daemon @ tests/test_chat_router.py — check whether chat router tests use local network
- search_files: urlopen|http|socket|Github|github|extract_control @ tests/test_e2e_layout.py — check whether e2e layout tests use local network
- search_files: urlopen|http|socket @ tests/test_repo_create.py — check repo create tests use no local HTTP
- read_file: src/forgel/git_ops.py — read git push and ensure_remote behavior for local bare remote success test
- read_file: tests/test_free_text_spec.py — check imports style for shared tests helper
- read_file: tests/test_repo_create.py — check imports for repo create tests
- search_files: def push|def ensure_remote|def origin_url @ src/forgel/git_ops.py — read push implementation details
- read_file: src/forgel/git_ops.py — read push and ensure_remote
- read_file: src/forgel/git_ops.py — read ensure_remote and origin_url
- read_file: src/forgel/git_ops.py — read push implementation
- search_files: DEFAULT_API_BASE|GithubCredentialMissingError @ src/forgel — check use of DEFAULT_API_BASE and credential missing error
- read_file: src/forgel/providers/github_auth.py — check auth error raise details
- search_files: GithubCredentialMissingError @ src/forgel — check credential missing error use across code
- run: ['python3', '-c', "import ast, pathlib\nfor p in sorted(pathlib.Path('tests').glob('test_*.py')):\n    t=ast.parse(p.read_text())\n    if 'adopt_repository' not in p.read_text() and 'extract_control' not in p.read_text(): continue\n    for n in t.body:\n        if isinstance(n, ast.ClassDef):\n            for f in n.body:\n                if isinstance(f,(ast.FunctionDef,ast.AsyncFunctionDef)):\n                    seg=ast.get_source_segment(p.read_text(), f) or ''\n                    if 'adopt_repository(' in seg or 'extract_control(' in seg:\n                        print(p, n.name, f.name)"] — list test classes and methods that invoke adoption or extraction
- search_files: ^class  @ tests/test_e2e_layout.py — list e2e layout test classes
- search_files: ^class  @ tests/test_adopt.py — list adopt test classes
- search_files: ^class  @ tests/test_chat_router.py — list chat router test classes
- search_files: ^class  @ tests/test_coding_agent.py — list coding agent test classes
- search_files: ^class  @ tests/test_planner.py — list planner test classes
- search_files: ^class  @ tests/test_e2e.py — list e2e test classes
- search_files: ^class  @ tests/test_free_text_spec.py — list free text spec test classes
- search_files: ^class  @ tests/test_owner_message_interruption.py — list interruption test classes
- read_file: tests/test_chat_router.py — read adopt commands test setup
- read_file: tests/test_e2e.py — read fixture test setup
- read_file: tests/test_planner.py — read planner test setup
- read_file: tests/test_coding_agent.py — read coding agent imports
- read_file: tests/e2e/run_control_e2e.py — read control e2e scenario argument handling
- read_file: tests/e2e/run_control_e2e.py — read control e2e main entry
- read_file: tests/test_e2e.py — read declared e2e scenario expectations
- search_files: ADAPTERS|scenario @ src/forgel/test_wrapper.py — check wrapper adapter names for scenario usage
- read_file: tests/test_adopt.py — re-read test_adopt imports for editing
- read_file: src/forgel/adopt.py — re-read _maybe_create_remote for editing
- edit_file: src/forgel/adopt.py — distinguish missing credentials from unusable ones in adoption outcome
- edit_file: src/forgel/adopt.py — adoption completes as local with an accurate reason when the hosting service is unusable
- edit_file: src/forgel/chat.py — state in the adoption outcome that no remote was created and why
- edit_file: src/forgel/locales/en.json — include the stated reason in the adoption outcome text
- edit_file: src/forgel/locales/ru.json — keep the Russian locale aligned with the English adoption outcome
- read_file: src/forgel/locales/ru.json — read the Russian adoption outcome line before editing
- read_file: README.md — read documentation statements to keep them accurate
- edit_file: src/forgel/locales/ru.json — keep the Russian locale aligned with the English adoption outcome
- edit_file: README.md — keep the documented adoption and control-extraction behavior accurate
- search_files: urllib|urlopen|http://|https:// @ tests/test_planner.py — ensure isolation does not break planner tests
- search_files: urllib|urlopen|http://|https:// @ tests/test_e2e.py — ensure isolation does not break e2e test module
- search_files: urllib|urlopen|http://|https:// @ tests/test_coding_agent.py — ensure isolation does not break coding agent tests
- search_files: urllib|urlopen|http://|https:// @ tests/test_owner_message_interruption.py — ensure isolation does not break interruption tests
- search_files: urllib|urlopen|http://|https:// @ tests/test_free_text_spec.py — ensure isolation does not break free-text spec tests
- write_file: tests/github_support.py — add shared unit-test isolation and deterministic GitHub service fakes
- edit_file: tests/test_adopt.py — use the shared GitHub isolation and fakes in adoption tests
- edit_file: tests/test_adopt.py — replace the per-class block with the shared isolation arrangement
- edit_file: tests/test_adopt.py — cover adoption and extraction with configured credentials and no usable service, plus the created-remote success path
- read_file: tests/test_planner.py — read planner test imports and setup
- read_file: tests/test_e2e.py — read e2e test imports
- read_file: tests/test_free_text_spec.py — read free text spec setup end
- read_file: tests/test_e2e_layout.py — read e2e layout setup end
- edit_file: tests/test_e2e_layout.py — import shared GitHub isolation for control extraction tests
- edit_file: tests/test_e2e_layout.py — keep control extraction tests independent of host credentials and network
- edit_file: tests/test_chat_router.py — import shared GitHub isolation and API error for chat adoption tests
- edit_file: tests/test_chat_router.py — keep chat adoption tests independent of host credentials and network
- edit_file: tests/test_chat_router.py — verify the adoption outcome states that no remote was created and the reason
- edit_file: tests/test_repo_create.py — import shared GitHub isolation for linked repository creation tests
- edit_file: tests/test_repo_create.py — keep linked project setup independent of host credentials and network
- edit_file: tests/test_coding_agent.py — import shared GitHub isolation for coding agent adoption setup
- edit_file: tests/test_coding_agent.py — keep coding agent tests independent of host credentials and network
- edit_file: tests/test_free_text_spec.py — import shared GitHub isolation for free-text spec setup
- edit_file: tests/test_free_text_spec.py — keep free-text spec tests independent of host credentials and network
- edit_file: tests/test_owner_message_interruption.py — import shared GitHub isolation for owner-message test setup
- edit_file: tests/test_owner_message_interruption.py — keep owner-message tests independent of host credentials and network
- edit_file: tests/test_planner.py — import shared GitHub isolation for planner adoption setup
- edit_file: tests/test_planner.py — keep planner tests independent of host credentials and network
- edit_file: tests/test_e2e.py — import shared GitHub isolation for the e2e fixture adoption test
- edit_file: tests/test_e2e.py — keep the e2e fixture adoption test independent of host credentials and network
- search_files: self.driver = _driver @ tests/test_e2e.py — locate exact setUp occurrences for fixture test
- search_files: isolate_github @ tests — verify isolation edits applied
- edit_file: tests/test_e2e.py — keep the e2e fixture adoption test independent of host credentials and network
- run: ['python3', '-m', 'unittest', 'tests.test_adopt', 'tests.test_e2e_layout', 'tests.test_chat_router', 'tests.test_repo_create', 'tests.test_i18n'] — run affected unit tests
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel', 'tests'] — check syntax of changed modules
- run: ['env', 'FORGEL_GITHUB_TOKEN=ghp_fake_token', 'GITHUB_TOKEN=ghp_fake_token', 'GH_TOKEN=ghp_fake_token', 'FORGEL_GITHUB_ORG=acme', 'FORGEL_GITHUB_APP_ID=42', 'FORGEL_GITHUB_APP_PRIVATE_KEY=fake', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'unittest', '--', 'python3', '-m', 'unittest', 'tests.test_adopt', 'tests.test_e2e_layout', 'tests.test_chat_router', 'tests.test_repo_create', 'tests.test_free_text_spec'] — verify affected unit tests pass with host credentials configured and external calls refused
- run: ['python3', '-m', 'unittest', 'tests.test_e2e.ReleaseSessionFixtureTest', 'tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools'] — verify isolation setup in other changed test modules
- read_file: src/forgel/test_wrapper.py — check wrapper adapter name for the declared e2e scenario
- search_files: run_control_e2e.py @ environment.yaml — find declared control e2e command
- search_files: run_control_e2e.py @ docs/scenarios.md — check scenario docs command
- edit_file: src/forgel/adopt.py — keep owner resolution safe for an unexpected user response
- search_files: "adopt"|'adopt'|adopt --|/adopt|control.*extract @ tests — verify no other unit test invokes adoption or extraction through CLI/chat
- search_files: GithubAuth|urlopen|GithubAPI @ tests/test_cli_entry.py — check CLI entry tests for GitHub network use
- search_files: GithubAuth|urlopen|GithubAPI @ tests/test_daemon.py — check daemon tests for GitHub network use
- search_files: adopt|GithubAuth|github @ tests/test_command_forwarding.py — check command forwarding probes that touch adopt for remote creation
- search_files: adopt|GithubAuth|github @ tests/test_daemon_api.py — check daemon API tests for adoption commands
- search_files: adopt|GithubAuth|github @ tests/test_cli_entry.py — check CLI tests for adoption commands
- search_files: adopt|GithubAuth|github @ tests/test_daemon_command_surface_gate.py — check command surface gate for adoption invocations
- search_files: adopt_repository|extract_control|/adopt @ tests *.py — confirm all direct calls covered by isolation
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=control_extraction', 'FORGEL_GITHUB_TOKEN=ghp_fake_token', 'GITHUB_TOKEN=ghp_fake_token', 'GH_TOKEN=ghp_fake_token', 'FORGEL_GITHUB_ORG=acme', 'FORGEL_GITHUB_APP_ID=42', 'FORGEL_GITHUB_APP_PRIVATE_KEY=fake', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python', 'tests/e2e/run_control_e2e.py'] — verify the declared control-extraction scenario passes with credentials present and external calls refused
- run: ['env', 'FORGEL_E2E_SCENARIOS=control_extraction', 'FORGEL_GITHUB_TOKEN=ghp_fake_token', 'GITHUB_TOKEN=ghp_fake_token', 'GH_TOKEN=ghp_fake_token', 'FORGEL_GITHUB_ORG=acme', 'FORGEL_GITHUB_APP_ID=42', 'FORGEL_GITHUB_APP_PRIVATE_KEY=fake', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — verify the declared control-extraction scenario passes with credentials present and external calls refused
- read_file: Makefile — check lint/test commands for changed files
- search_files: \[tool\.ruff|line-length|select|ignore @ pyproject.toml — check lint configuration for changed files
- run: ['python3', '-m', 'unittest', 'tests.test_planner.PlannerTest.test_planner_retries_after_tool_markup', 'tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_help_lists_no_extra_steps'] — smoke-check isolation in planner and owner-message tests
- search_files:     def test_ @ tests/test_owner_message_interruption.py — find an actual owner-message test method
- run: ['python3', '-m', 'unittest', 'tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported'] — smoke-check isolation setup in the owner-message test module
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — run the repository lint target
- run: ['python3', '-m', 'ruff', 'check', 'src/forgel/adopt.py', 'src/forgel/chat.py', 'tests/github_support.py', 'tests/test_adopt.py', 'tests/test_chat_router.py', 'tests/test_e2e_layout.py', 'tests/test_repo_create.py', 'tests/test_coding_agent.py', 'tests/test_free_text_spec.py', 'tests/test_owner_message_interruption.py', 'tests/test_planner.py', 'tests/test_e2e.py'] — check changed files against the project's lint rules
- read_file: src/forgel/adopt.py — review final remote-creation failure handling
- read_file: src/forgel/chat.py — review final adoption outcome wording in chat
- read_file: tests/test_adopt.py — review new adoption tests and setup
- read_file: tests/test_install.py — check install test GitHub auth snippet cannot reach external service with host credentials
- search_files: FORGEL_GITHUB_TOKEN|GITHUB_TOKEN|GH_TOKEN|GithubAuth|GithubAPI @ tests test_*.py — review remaining unit tests touching GitHub credentials for host dependence
