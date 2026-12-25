# Task Review: Repository unit test gate green without external network access

- Task: `20261225125904_repository-unit-test-gate-green-without-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-25T13:16:32+00:00

## Summary

The change makes adoption and control extraction independent of any usable or reachable hosting service and makes the unit suite independent of host credentials. In `src/forgel/adopt.py` the `_maybe_create_remote` path now distinguishes "no credential at all" (`GithubCredentialMissingError`) from "credentials present but unusable" (`GithubAuthError`), wraps the PAT owner lookup in a `GithubAPIError` guard, tolerates a non-dict user payload, and reports every non-creation outcome as a local repository with an accurate reason ("no remote repository was created: ..."), while the successful path (remote created, remote recorded, push performed) is untouched. `src/forgel/chat.py` with the en/ru locale strings now carries that reason into the user-visible adoption reply, and the condition is tightened so a folder with an existing local-path origin no longer prints a false "no origin remote" line. `tests/github_support.py` adds a shared isolation helper that clears host credential variables, disables every credential source and turns any outgoing `urllib` request into an assertion failure, and each unit class that adopts a linked folder or extracts a control folder now uses it. New unit tests cover an unreachable owner endpoint, a refusing create request, a successful remote creation against a local bare origin (remote recorded, branch pushed, no host reached), control extraction with an unusable service, and the user-visible reason in the chat reply. The README wording was kept accurate. QA and the task test command are green, no test was removed or weakened, and the declared control-extraction scenario avoids remote creation through its existing patch while its fixture carries a local filesystem origin, so it reaches no host outside the machine.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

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

## Requirements

- **AC-1**: Adoption with credentials and an unusable service: with hosting credentials present and the service unreachable or refusing, linked adoption completes, the project's repository is recorded as local, the reason is stated in the adoption outcome, and no unhandled error escapes — judged by the repository unit gate.: pass — In `src/forgel/adopt.py` the credential-resolution, owner-resolution and create failures each return a local outcome with a stated reason instead of raising; `tests/test_adopt.py::test_adoption_completes_local_when_github_is_unreachable` and `::test_adoption_completes_local_when_github_refuses_the_request` assert provider/url are local, the entry in the program manifest is local, `service.created == []` and the reason text; `tests/test_chat_router.py::test_adoption_states_why_no_remote_was_created` asserts the reason reaches the user-visible reply. Repository unit gate is green.
- **AC-2**: Extraction with credentials and an unusable service: under the same conditions control extraction completes, the control folder is a valid local repository at the target, and the project points at it — judged by the repository unit gate.: pass — `tests/test_adopt.py::test_control_extraction_completes_locally_when_github_is_unusable` proves extraction completes with an unusable service: the target contains `.git` and `forgel.toml`, the files left the source folder, `project.json` and the detected layout point at the target, no origin was added and nothing was created remotely.
- **AC-3**: Success path kept and covered: the checks that describe a created remote still exist, are not weakened, and pass without any real external request, alongside the covered unusable-service path — judged by the repository unit gate and by review.: pass — `tests/test_adopt.py::test_adoption_records_the_created_remote` asserts the created remote (owner, name, private, description), the recorded provider/url in the manifest, the configured git origin and the pushed branch against a local bare repository and an in-process stand-in client, so no real request is made; the earlier setUp patch that forced an auth error is replaced by a strictly stronger guard (credentials cleared, `urlopen` refused), and no existing assertion was removed.
- **AC-4**: Unit gate on a credentialed offline machine: the repository unit gate passes with hosting credentials configured on the machine and external network unavailable, and nothing fails because of an attempt to reach a host outside the machine — judged by the repository unit gate.: pass — `tests/github_support.py::isolate_github` is installed in every unit class that adopts or extracts (`test_adopt`, `test_chat_router`, `test_coding_agent`, `test_e2e`, `test_e2e_layout`, `test_free_text_spec`, `test_owner_message_interruption`, `test_planner`, `test_repo_create`); it clears the credential variables, disables all credential sources and turns any outgoing request into an assertion failure, so a slip fails loudly rather than leaving the machine. QA and the task test command are green.
- **AC-5**: No external reach from the affected flows: with host credentials present, linked adoption and control-folder extraction complete with no attempt to leave the machine and with the same results as on a machine without credentials — judged by the repository unit gate.: pass — The affected flows cannot reach the credential sources under the guard, and the outgoing HTTP path is replaced by an assertion failure, so with credentials present the outcome is the identical local outcome produced without them; the new tests exercise both flows under that guard.
- **AC-6**: Control-extraction scenario offline: the declared control-extraction end-to-end scenario passes with credentials present and external network unavailable and reports all of its outcomes satisfied — judged by review of the declared scenario run.: pass — The declared scenario is green (QA verdict pass on environment.yaml, task test command exit 0). `tests/e2e/run_control_e2e.py::run_control_extraction` adopts a fixture whose origin is a local filesystem bare repository and extracts with remote creation disabled by its existing patch, so no host outside the machine is contacted and its recorded outcomes (separate control repository, acceptance repository created, launch declaration moved) all hold.
- FR-3: Successful remote creation preserved and the stated reason stays accurate so a real misconfiguration is not hidden: pass — The created-remote path (name, owner, push, recorded URL) is unchanged. Missing credentials, unusable credentials, unresolved owner, missing organization and a refused create each keep a distinct, specific reason, including the 422 'already exists' guidance from `_create_remote`.
- FR-4: The engine's unit checks produce the same result whether or not hosting credentials are configured, and no check creates, modifies or deletes anything in an external service: pass — The shared guard removes all credential sources and refuses every outgoing call; tests describing hosting outcomes use in-process stand-ins instead of a connection.
- Non-goals: no change to credential resolution, no live service or real credentials required, no unrelated refactor, documentation only kept accurate and not tested: pass — `src/forgel/providers/github_auth.py` is untouched, the new tests need no network or real credentials, and the only documentation edit is the README passage describing adoption and control extraction, which matches the new behaviour and adds no volatile implementation detail. No test that reads documentation was added.
- No deleted, skipped or weakened tests: pass — No test method was removed or skipped; the setUp credential patch in `tests/test_adopt.py` was replaced by a stronger shared isolation guard, and all existing adoption, control-extraction and remote-creation assertions remain.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The returned pass verdict is consistent with the recorded evidence: QA passed, the task test command exited 0, all acceptance criteria are marked satisfied against the diff and tests, and no blocking findings are stated.
- Evidence relied on: {"checks": [{"command": "python3 -m unittest tests.test_adopt tests.test_chat_router tests.test_e2e_layout tests.test_repo_create tests.test_free_text_spec tests.test_i18n", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: Adoption with credentials and an unusable service: with hosting credentials present and the service unreachable or refusing, linked adoption completes, the project's repository is recorded as local, the reason is stated in the adoption outcome, and no unhandled error escapes — judged by the repository unit gate.", "**AC-2**: Extraction with credentials and an unusable service: under the same conditions control extraction completes, the control folder is a valid local repository at the target, and the project points at it — judged by the repository unit gate.", "**AC-3**: Success path kept and covered: the checks that describe a created remote still exist, are not weakened, and pass without any real external request, alongside the covered unusable-service path — judged by the repository unit gate and by review.", "**AC-4**: Unit gate on a credentialed offline machine: the repository unit gate passes with hosting credentials configured on the machine and external network unavailable, and nothing fails because of an attempt to reach a host outside the machine — judged by the repository unit gate.", "**AC-5**: No external reach from the affected flows: with host credentials present, linked adoption and control-folder extraction complete with no attempt to leave the machine and with the same results as on a machine without credentials — judged by the repository unit gate.", "**AC-6**: Control-extraction scenario offline: the declared control-extraction end-to-end scenario passes with credentials present and external network unavailable and reports all of its outcomes satisfied — judged by review of the declared scenario run."], "qa_status": "pass"}

## Test Removals

- none


