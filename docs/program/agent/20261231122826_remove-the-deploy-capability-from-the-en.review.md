# Task Review: Remove the deploy capability from the engine

- Task: `20261231122826_remove-the-deploy-capability-from-the-en`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-31T12:52:31+00:00

## Summary

The attributed change removes the engine's remote deployment capability completely and coherently. `src/forgel/deploy.py` and the whole `forgel deploy` surface (CLI subparser, handler, and the `cli_deploy_created` string in both locale files) are gone, so a deploy request is now rejected as an unknown choice and the operation list no longer offers it. Deploy-only material (`.env.deploy.example`, `deploy/compose.yaml`, the deploy-only entrypoint location, `.github/workflows/image.yml`, `docs/deploy.md`) is removed while the engine's own image keeps working from `docker/entrypoint.sh` with the same chown-then-unprivileged-drop startup and the root `compose.yaml` demo is unchanged. The recorded forwarded-command baseline lost exactly the deploy entries (11-line deletion matching the removed coverage entry, operations line, outcome-comparison line, probe mapping and `deploy-failure` probe), with every other recorded outcome byte-identical. The image build-input check is re-pointed to the repository's own Dockerfile and `.dockerignore` with its negative case retained, and the entrypoint and local-compose checks are replaced by named tests in `tests/test_image_sqlite.py`. Documentation is aligned (README, `brand/README.md`, PLAN delivery paragraph and D-070 path, doctor help text, the e2e operator note) while process descriptions of deployment as a human approval gate, release-approval messages and `deploy_key` git auth keep their wording. The deliberately deferred console `/deploy` entry and agent action vocabulary are left for the later task, exactly as the non-goals require. All removed tests are either deploy-only with the allowed "removed" justification or have replacements present in this change, no remaining test is skipped or weakened, and  both declared checks passed.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `.env.deploy.example`
- `.env.example`
- `.github/workflows/image.yml`
- `Dockerfile`
- `PLAN.md`
- `README.md`
- `brand/README.md`
- `deploy/compose.yaml`
- `deploy/entrypoint.sh`
- `docker/entrypoint.sh`
- `docs/deploy.md`
- `src/forgel/cli.py`
- `src/forgel/deploy.py`
- `src/forgel/local_env.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/templates/env.local.example`
- `tests/e2e/README.md`
- `tests/fixtures/daemon_command_baseline.json`
- `tests/test_agent.py`
- `tests/test_cli_entry.py`
- `tests/test_coding_agent.py`
- `tests/test_command_forwarding.py`
- `tests/test_deploy.py`
- `tests/test_git_ops.py`
- `tests/test_image_sqlite.py`

## Requirements

- **AC-1**: A1: Asking the engine to deploy fails as an unknown request and the engine's help offers no deployment operation or sub-action.: pass — `src/forgel/deploy.py` is deleted and the `deploy` subparser and `cmd_deploy` handler are gone from `src/forgel/cli.py`; `tests/test_cli_entry.py` asserts that `deploy` is absent from the listed operations and that `forgel deploy status` fails with an invalid choice and is never forwarded. No sub-action or option of the removed operation survives.
- **AC-2**: A2: No message or default that existed only for the removed capability is produced any more, while the release-approval messages are unchanged.: pass — `cli_deploy_created` is removed from `src/forgel/locales/en.json` and `ru.json` and no code references it; no remaining code path reaches a remote host. The production-approval strings `chat_approval_production_manual` and `cli_decision_production` and the approval wording in `orchestrator.py` are untouched, and the recorded doctor and approval outputs in the baseline fixture are unchanged.
- **AC-3**: A3: The forwarded-command comparison passes for every remaining command with its recorded outcome unchanged and with no deployment entry present.: pass — `tests/fixtures/daemon_command_baseline.json` loses exactly the deploy operation coverage entry, the operations-list entry, the outcome-comparison entry, the probe-mapping entry and the five-line `deploy-failure` probe (11 lines, matching its 742→731 line delta); all other recorded outcomes are identical, and `tests/test_command_forwarding.py` lost only its `deploy-failure` probe. The task test command passed.
- **AC-4**: A4: The declared real-terminal command-surface scenario passes against the installed engine in the declared end-to-end run for this task, its recorded expectations name only commands that exist after the removal, every command it exercises keeps its recorded outcome, and no other check of that scenario was removed or weakened.: pass — `tests/e2e/run_release_session_e2e.py` and `tests/test_daemon_command_surface_gate.py` contain no deploy reference and were left unchanged, so the scenario's checks and signature are intact; the declared environment end-to-end run passed (exit 0). The fixture's recorded outcomes it compares against are byte-identical apart from the removed deploy probe.
- **AC-5**: A5: The image definition copies only sources present in the repository and not excluded from its build input, and keeps the same startup sequence and unprivileged account as before.: pass — `Dockerfile` now copies `docker/entrypoint.sh`, which exists in the repository and is not excluded by `.dockerignore`; it still chowns `/data` to 10001:10001 and drops to UID/GID 10001 with `setpriv`/`runuser` before `exec forgel "$@"`. `ImageBuildContextTest` verifies every non-stage COPY source is present and not excluded.
- **AC-6**: A6: The repository contains no remote production deployment definition, no deployment-only startup material, no deployment settings example and no automated image publication step, while the engine's image definition and its local container demo remain and describe the same runtime layout.: pass — `deploy/compose.yaml`, `deploy/entrypoint.sh`, `.env.deploy.example` and `.github/workflows/image.yml` are deleted (the `deploy/` and `.github/workflows/` directories are now empty of them); `Dockerfile` and the root `compose.yaml` remain and share the same image, `/data` volume and entrypoint layout, asserted by `ImageEntrypointTest.test_the_image_and_local_compose_share_the_runtime_layout`.
- **AC-7**: A7: The build-input check runs as part of the suite, fails when a copied source is missing or excluded from the build input, and covers the same sources as before.: pass — `ImageBuildContextTest.test_the_image_build_context_carries_every_image_copy_source` reads the real `Dockerfile` and `.dockerignore` and explicitly asserts `environment/sqlite_version.py`, `environment/build_sqlite.sh` and `docker/entrypoint.sh`; `test_a_missing_or_excluded_copy_source_is_reported` keeps the negative coverage (missing file and excluded path both reported). The replaced deploy-context test is named in the recorded justification.
- **AC-8**: A8: Review of the repository documentation confirms that none of it advertises or instructs the removed deployment capability, that the deployment guide is gone, and that the local container image, the local container demo and any corrected operator notes are described accurately.: pass — Reading the documents: `docs/deploy.md` is deleted; `README.md` drops the one-command remote deploy section, the `.env.deploy` note and the deploy link and now describes the local image run and doctor without pointing at the guide; `brand/README.md` drops the deploy claim and the `deployment` topic; `PLAN.md` removes the `forgel deploy up` delivery paragraph and repoints D-070 at the existing `docker/entrypoint.sh` while leaving the historical D-069 record; `tests/e2e/README.md` points at the existing root `compose.yaml` sandbox profile instead of the deleted `deploy/compose.yaml`; `src/forgel/cli.py` doctor help no longer promises deployment prerequisites. Remaining mentions describe the human approval gate or git `deploy_key` auth and keep their meaning.
- **AC-9**: A9: Release approval for staging and production, the compliance acknowledgement, reconciliation decisions and file-proposal decisions behave exactly as before this change.: pass — No file carrying those behaviours was touched: `approvals.py`, `orchestrator.py`, `jurisdiction.py`, `proposals.py`, `runtime_model.py` and the git-auth code are outside the diff, and the recorded approval-related baseline outcomes are unchanged.
- **AC-10**: A10: The full suite passes, no remaining test was removed, skipped or weakened, and the deployment-only tests no longer exist.: pass — `tests/test_deploy.py` is deleted entirely; each removal carries an allowed justification — 'removed' for deploy-only behaviour, 'replaced' for the two entrypoint tests and the build-context test, whose named replacements exist in `tests/test_image_sqlite.py` of this same change. Remaining test edits only rename sample paths (`.env.deploy.example` → `.env.local.example`/`.env.test.example`) and add assertions; no `skip` was introduced. The task test command and the environment end-to-end check both passed.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The pass is consistent with the recorded evidence: QA status is pass with both the environment e2e and task test commands exiting 0, and the returned verdict's per-criterion notes match the attributed change (deploy module/CLI surface deleted, locale string removed, deploy-only files deleted, Dockerfile re-pointed to docker/entrypoint.sh, docs updated) with no blocking findings.
- Evidence relied on: {"checks": [{"command": "env FORGEL_E2E_SCENARIOS=daemon_command_surface python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py", "criterion": "environment e2e", "exit_code": 0, "verdict": "pass"}, {"command": "python3 -m unittest tests.test_image_sqlite tests.test_cli_entry tests.test_command_forwarding tests.test_local_env tests.test_i18n tests.test_agent tests.test_git_ops tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: A1: Asking the engine to deploy fails as an unknown request and the engine's help offers no deployment operation or sub-action.", "**AC-2**: A2: No message or default that existed only for the removed capability is produced any more, while the release-approval messages are unchanged.", "**AC-3**: A3: The forwarded-command comparison passes for every remaining command with its recorded outcome unchanged and with no deployment entry present.", "**AC-4**: A4: The declared real-terminal command-surface scenario passes against the installed engine in the declared end-to-end run for this task, its recorded expectations name only commands that exist after the removal, every command it exercises keeps its recorded outcome, and no other check of that scenario was removed or weakened.", "**AC-5**: A5: The image definition copies only sources present in the repository and not excluded from its build input, and keeps the same startup sequence and unprivileged account as before.", "**AC-6**: A6: The repository contains no remote production deployment definition, no deployment-only startup material, no deployment settings example and no automated image publication step, while the engine's image definition and its local container demo remain and describe the same runtime layout.", "**AC-7**: A7: The build-input check runs as part of the suite, fails when a copied source is missing or excluded from the build input, and covers the same sources as before.", "**AC-8**: A8: Review of the repository documentation confirms that none of it advertises or instructs the removed deployment capability, that the deployment guide is gone, and that the local container image, the local container demo and any corrected operator notes are described accurately.", "**AC-9**: A9: Release approval for staging and production, the compliance acknowledgement, reconciliation decisions and file-proposal decisions behave exactly as before this change.", "**AC-10**: A10: The full suite passes, no remaining test was removed, skipped or weakened, and the deployment-only tests no longer exist."], "qa_status": "pass"}

## Test Removals

- file:tests/test_deploy.py
- line:def test_installs_docker_with_consent(self) -> None:
- line:def test_refuses_without_privileges(self) -> None:
- line:def test_requires_consent_without_a_tty(self) -> None:
- line:def test_uses_sudo_for_docker_access(self) -> None:
- line:def test_installs_compose_only(self) -> None:
- line:def test_parse_filters_deploy_keys(self) -> None:
- line:def test_ssh_user_port_and_key_are_optional(self) -> None:
- line:def test_invalid_values(self) -> None:
- line:def test_remote_build_uploads_context_and_starts(self) -> None:
- line:def test_local_build_pushes_and_pulls(self) -> None:
- line:def test_local_build_requires_push(self) -> None:
- line:def test_init_and_backup(self) -> None:
- line:def test_deployment_definitions_launch_the_daemon_not_a_bot(self) -> None:
- line:def test_the_deploy_build_context_carries_every_image_copy_source(

- tests.test_deploy.EnvironmentTest.test_installs_docker_with_consent: removed -> deployment capability removed
- tests.test_deploy.EnvironmentTest.test_refuses_without_privileges: removed -> deployment capability removed
- tests.test_deploy.EnvironmentTest.test_requires_consent_without_a_tty: removed -> deployment capability removed
- tests.test_deploy.EnvironmentTest.test_uses_sudo_for_docker_access: removed -> deployment capability removed
- tests.test_deploy.EnvironmentTest.test_installs_compose_only: removed -> deployment capability removed
- tests.test_deploy.DeployConfigTest.test_parse_filters_deploy_keys: removed -> deployment capability removed
- tests.test_deploy.DeployConfigTest.test_ssh_user_port_and_key_are_optional: removed -> deployment capability removed
- tests.test_deploy.DeployConfigTest.test_invalid_values: removed -> deployment capability removed
- tests.test_deploy.DeployFlowTest.test_remote_build_uploads_context_and_starts: removed -> deployment capability removed
- tests.test_deploy.DeployFlowTest.test_local_build_pushes_and_pulls: removed -> deployment capability removed
- tests.test_deploy.DeployFlowTest.test_local_build_requires_push: removed -> deployment capability removed
- tests.test_deploy.DeployFlowTest.test_init_and_backup: removed -> deployment capability removed
- tests.test_deploy.EntrypointTest.test_container_arguments_are_forgel_subcommands: replaced -> tests.test_image_sqlite.ImageEntrypointTest.test_container_arguments_are_forgel_subcommands
- tests.test_deploy.EntrypointTest.test_deployment_definitions_launch_the_daemon_not_a_bot: replaced -> tests.test_image_sqlite.ImageEntrypointTest.test_the_image_and_local_compose_share_the_runtime_layout
- tests.test_image_sqlite.DeployContextTest.test_the_deploy_build_context_carries_every_image_copy_source: replaced -> tests.test_image_sqlite.ImageBuildContextTest.test_the_image_build_context_carries_every_image_copy_source
