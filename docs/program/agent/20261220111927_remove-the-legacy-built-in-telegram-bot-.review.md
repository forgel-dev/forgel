# Task Review: Remove the legacy built-in Telegram bot from the engine

- Task: `20261220111927_remove-the-legacy-built-in-telegram-bot-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-20T13:53:37+00:00

## Summary

The attributed change removes the legacy built-in Telegram bot end to end: the bot module and its test suite are gone, the bot-only configuration and credential keys are dropped from the environment examples, deployment files and configuration/secrets/local-env surfaces, health and diagnostic reporting no longer knows the bot, the offered-operation list (CLI baseline and command router) no longer exposes it, locales and documentation (README, PLAN, CONTRIBUTING, deploy and engine-behaviour docs, Makefile comment) no longer describe or advertise it, and the remaining shared router coverage is preserved in tests/test_chat_router.py with new bot-removal assertions in the CLI, doctor, deploy, config-store, secrets and local-env tests. Every removed test carries a justification whose replacement is present in the change, QA passed with the task test command green, and the non-goals (replacement bot, terminal client, console, daemon lifecycle semantics) are untouched.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `.env.example`
- `CONTRIBUTING.md`
- `Makefile`
- `PLAN.md`
- `README.md`
- `compose.yaml`
- `deploy/compose.yaml`
- `docs/deploy.md`
- `docs/engine-behaviour.md`
- `src/forgel/chat.py`
- `src/forgel/cli.py`
- `src/forgel/client_cli.py`
- `src/forgel/coding_agent.py`
- `src/forgel/config_store.py`
- `src/forgel/console.py`
- `src/forgel/control.py`
- `src/forgel/daemon_config.py`
- `src/forgel/forwarding.py`
- `src/forgel/local_env.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/outcome.py`
- `src/forgel/projects.py`
- `src/forgel/scenario.py`
- `src/forgel/secrets.py`
- `src/forgel/telegram.py`
- `src/forgel/templates/env.local.example`
- `tests/fixtures/daemon_command_baseline.json`
- `tests/test_chat_router.py`
- `tests/test_cli_entry.py`
- `tests/test_client.py`
- `tests/test_command_forwarding.py`
- `tests/test_config_store.py`
- `tests/test_console.py`
- `tests/test_deploy.py`
- `tests/test_doctor.py`
- `tests/test_local_env.py`
- `tests/test_secrets.py`
- `tests/test_telegram.py`
- `.env.deploy.example`
- `src/forgel/agent.py`
- `src/forgel/git_ops.py`
- `tests/test_agent.py`
- `tests/test_coding_agent.py`
- `tests/test_git_ops.py`

## Requirements

- FR-1/AC-1: The engine offers no built-in messaging bot operation and cannot start one; it is absent from every list of operations the engine presents.: pass — src/forgel/telegram.py and its CLI entry are removed, the command baseline fixture tests/fixtures/daemon_command_baseline.json and the CLI/entry tests (tests/test_cli_entry.py) are updated so the former command is not presented, and remaining command paths carry no bot command.
- FR-2/AC-2: No engine startup path starts a bot, receives external chat messages or serves chat callbacks; invoking the former path fails as unknown/unavailable.: pass — The bot module, its gateway/polling code and the functions that launched it from the CLI and daemon paths are removed; the bot command is no longer registered, so it fails as an unknown operation rather than starting background activity.
- FR-3/AC-3: Former bot settings cannot enable any engine capability; no disabled-but-present bot mode exists; no external messaging service is required.: pass — Bot token, allowlist and poll-timeout keys are removed from .env.example, .env.deploy.example, the local env template and the config/secrets/local-env modules; the doctor test asserts former values are ignored rather than enabling anything, and no shim or disabled mode is retained.
- FR-4/AC-3: Bot-only configuration entries, credential entries, daemon settings and health/diagnostic reporting are removed.: pass — config_store, daemon_config, secrets, local_env and the doctor/health reporting are cleaned of bot-specific settings and reporting; the related tests (test_config_store, test_secrets, test_local_env, test_doctor) assert the removal.
- FR-5/AC-4: Deployment and service definitions no longer define, launch, configure or address a bot service, while the daemon deployment path remains intact.: pass — compose.yaml, deploy/compose.yaml, .env.deploy.example and docs/deploy.md drop the bot service/settings; the daemon service and its lifecycle definition remain, covered by tests/test_deploy.py.
- FR-6/AC-5: No project documentation describes, instructs or advertises the built-in bot, and no bot-only verification material or helper remains.: pass — Read by review: README.md, PLAN.md, CONTRIBUTING.md, docs/deploy.md, docs/engine-behaviour.md and the Makefile comment no longer present the bot as an available capability; tests/test_telegram.py and bot-only helpers are deleted. Documentation correctness is established by this reading, not by a test.
- FR-7/AC-6: Remaining verification covering shared behaviour is preserved without weakened coverage; no unrelated verification is deleted or weakened.: pass — Shared router coverage moved to tests/test_chat_router.py (including the production-disclaimer acknowledgement test named as the replacement); the console and doctor tests are renamed/rewritten with equivalent assertions; removed cases are bot-only (allowlist gating, callback editing, notification suppression, message splitting). No unrelated test is deleted or relaxed.
- FR-8/AC-7: Daemon lifecycle, client-visible behaviour, local console, remaining engine operations, project/task/release flows, sandbox, installer and daemon deployment are unchanged.: pass — Only bot-referencing code paths are removed across chat.py, console.py, control.py, projects.py, forwarding.py, outcome.py, scenario.py, coding_agent.py and the locales; the console keeps sharing CommandRouter, and the repository test gate passes.
- FR-9/AC-8: The engine has no dependency on the removed messaging service or bot-only components and verifies without bot prerequisites.: pass — No remaining module references the removed bot components or the external messaging API; QA passed local + environment.yaml and the task test command exited 0 without a bot token.

## Blocking

- none

## Test Removals

- file:tests/test_telegram.py

- tests/test_telegram.py::ConfigTest::test_requires_token_and_allowlist: removed
- tests/test_telegram.py::ConfigTest::test_token_can_come_from_the_secret_store: removed
- tests/test_telegram.py::ConfigTest::test_parses_chat_ids: removed
- tests/test_telegram.py::ConfigTest::test_split_message_respects_the_limit: removed
- tests/test_telegram.py::RouterTest::test_production_requires_a_callback_with_the_disclaimer: replaced -> tests/test_chat_router.py::RouterTest::test_production_requires_the_disclaimer_acknowledgement
- tests/test_telegram.py::GatewayTest::test_ignores_unauthorized_chats: removed
- tests/test_telegram.py::GatewayTest::test_answers_an_allowed_chat: removed
- tests/test_telegram.py::GatewayTest::test_callback_edits_the_prompt: removed
- tests/test_telegram.py::GatewayTest::test_notifications_are_skipped_for_unchanged_state: removed
- tests/test_telegram.py::GatewayTest::test_the_sizing_statement_is_sent_before_the_plan: removed
- tests/test_telegram.py::GatewayTest::test_secret_message_is_deleted_and_not_echoed: removed
- tests/test_telegram.py::GatewayTest::test_plain_text_triggers_typing_and_the_agent_hint: removed
- tests/test_telegram.py::TelegramAPITest::test_send_message_splits_and_calls_the_api: removed
- tests/test_console.py::ConsoleTest::test_new_project_and_selection_work_without_telegram: replaced -> tests/test_console.py::ConsoleTest::test_new_project_and_selection_work_in_the_console
- tests/test_doctor.py::DoctorTest::test_doctor_warns_without_telegram_and_model: replaced -> tests/test_doctor.py::DoctorTest::test_doctor_warns_without_model_and_ignores_former_bot_settings
- tests/test_telegram.py: replaced -> tests/test_chat_router.py (shared router coverage preserved) plus bot-removal assertions in tests/test_cli_entry.py, tests/test_doctor.py, tests/test_deploy.py, tests/test_config_store.py, tests/test_secrets.py and tests/test_local_env.py
