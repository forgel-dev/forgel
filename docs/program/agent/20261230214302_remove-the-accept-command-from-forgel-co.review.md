# Task Review: Remove the accept command from Forgel Code and keep rework

- Task: `20261230214302_remove-the-accept-command-from-forgel-co`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-30T23:49:49+00:00

## Summary

The change removes task acceptance from the Forgel Code client on every path and keeps rework intact. forgel_code/cli.py drops the accept subcommand, its entry in COMMANDS, its TASK_ACTIONS entry and its request branch, so a command-line attempt to accept a task is refused by the client's own argument parsing with a non-zero status, names the offered commands and sends nothing to the engine or daemon; with --json it prints exactly one structured failure carrying the explanation, and the refusal is identical for a local and a remote target because it is decided before any engine or remote resolution. forgel_code/commands.py drops the accept intent while the interactive suggestion list, derived from FORWARDED which never contained accept, shows no entry for /accept, displays the statement that no offered command matches, keeps the typed text in the input window and sends nothing; rework with remarks, its remarks requirement and its project attribution are unchanged. README's user-facing command documentation no longer presents task acceptance as something the client can do, still describes rework with remarks, and the free-text paragraph that says text mentioning accepting a task is forwarded as a model request is untouched. Tests were updated rather than weakened: the removed accept tests are replaced by explicit refusal tests (plain, JSON, remote parity) and rework-based missing-command/error tests, the exact command-set check is brought to the new set with negative accept assertions, and the interactive prompt tests cover /accept. The attributed diff contains only accept and rework related changes, no unrelated, temporary or generated files, and the QA and declared e2e checks pass.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `README.md`
- `forgel_code/cli.py`
- `forgel_code/commands.py`
- `tests/fake_daemon.py`
- `tests/test_cli.py`
- `tests/test_slash.py`
- `tests/test_stub_contract.py`

## Requirements

- **AC-1**: A1. The client's offered command list, its command help and the commands it can hand to the engine contain no acceptance command and no acceptance action, while rework is present and behaves unchanged; by review of the text, the user-facing command documentation no longer presents task acceptance as something the client can do and still describes rework with remarks.: pass — cli.py drops accept from COMMANDS, from build_parser and from operation_request, and cli/commands TASK_ACTIONS keep only rework (and retry in the interactive table) mapping to the task reject action with notes and project. README's command table and command section no longer list accept, describe rework with remarks, and state that the client offers no way to accept a task; no user-facing doc still presents task acceptance as a capability.
- **AC-2**: A2. A command-line attempt to accept a task ends with a failure status, tells the owner that the client does not offer that command and names the commands that are offered, and produces no request on the engine or daemon side.: pass — With the subparser removed, `forgel-code accept ...` fails in the client's own argument parsing with exit 2, prints the invalid choice together with the offered commands, and returns before any engine, remote or daemon call. AcceptRefusalTest::test_accept_is_refused_and_reaches_no_engine asserts the failure status, the offered commands in stderr, no engine argv file and no daemon requests.
- **AC-3**: A3. With the client's machine-readable answer requested, that attempt yields exactly one structured failure carrying the explanation and never a success; the refusal is the same when the client is configured for a remote engine.: pass — The parse-error path calls _report_failure with as_json and prints a single JSON object with ok:false and the explanation under error. test_accept_with_json_emits_one_structured_failure and test_the_refusal_is_the_same_for_a_remote_engine confirm the single structured failure and that the local and remote refusals are byte-identical and leak no token.
- **AC-4**: A4. The acceptance command typed as a command at the interactive prompt shows no suggestion entry for it, displays the statement that no offered command matches, leaves the typed text in the input window, and nothing reaches the engine.: pass — Slash suggestions come from commands.FORWARDED, which contains no accept entry; tests/test_slash.py asserts /accept yields no entry, the suggest_none statement is drawn, Enter keeps '/accept t-1' in the composer and nothing is forwarded to the engine.
- **AC-5**: A5. Confirming while no offered command matches sends nothing and changes nothing, the suggestion list holds no acceptance entry, and rework typed or picked in the session still reaches the engine with its remarks and the active project.: pass — test_a_text_matching_nothing_sends_nothing_and_stays and test_the_accept_command_shows_no_entry_and_sends_nothing cover the no-match confirmation; test_interactive.py and test_project.py show 'rework t-2 ...' and plain text mentioning accept still travel to the engine with the active project's key, and AcceptReworkTest/ReworkTest show CLI rework sends the reject action with notes and the project.
- **AC-6**: A6. On a real terminal the declared scenario that asks the installed client to accept a task passes with the request refused by the client and no acceptance recorded, and the rework scenario of the same declared run passes unchanged.: pass — The declared environment e2e check passed with exit 0, and the client behaviour it exercises (local refusal of the acceptance attempt, unchanged rework) is present in this diff.
- **AC-7**: A7. The repository's checks pass, every check of a remaining behaviour is still present and unweakened, and only checks that asserted the removed acceptance path are gone or rewritten to assert the refusal.: pass — The task test command and QA pass. The four removed tests are replaced by refusal or rework tests that exist in the diff (AcceptRefusalTest, ReworkTest, rework-based MissingEngineCommandTest cases), or, for the engine-without-accept-action case, justified as a scenario the client can no longer reach; the exact command-set check is updated to the new set with negative accept assertions, and free-text, proposal-acceptance and project-attribution tests remain untouched.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The pass verdict matches the recorded evidence: all seven acceptance criteria are addressed by the diff, QA and both declared checks passed, and the verdict carries no blocking findings to reassess.
- Evidence relied on: {"checks": [{"command": "env FORGEL_E2E_SCENARIOS=task_accept,task_send_back python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py", "criterion": "environment e2e", "exit_code": 0, "verdict": "pass"}, {"command": "python3 -m unittest tests.test_cli tests.test_stub_contract tests.test_slash", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: A1. The client's offered command list, its command help and the commands it can hand to the engine contain no acceptance command and no acceptance action, while rework is present and behaves unchanged; by review of the text, the user-facing command documentation no longer presents task acceptance as something the client can do and still describes rework with remarks.", "**AC-2**: A2. A command-line attempt to accept a task ends with a failure status, tells the owner that the client does not offer that command and names the commands that are offered, and produces no request on the engine or daemon side.", "**AC-3**: A3. With the client's machine-readable answer requested, that attempt yields exactly one structured failure carrying the explanation and never a success; the refusal is the same when the client is configured for a remote engine.", "**AC-4**: A4. The acceptance command typed as a command at the interactive prompt shows no suggestion entry for it, displays the statement that no offered command matches, leaves the typed text in the input window, and nothing reaches the engine.", "**AC-5**: A5. Confirming while no offered command matches sends nothing and changes nothing, the suggestion list holds no acceptance entry, and rework typed or picked in the session still reaches the engine with its remarks and the active project.", "**AC-6**: A6. On a real terminal the declared scenario that asks the installed client to accept a task passes with the request refused by the client and no acceptance recorded, and the rework scenario of the same declared run passes unchanged.", "**AC-7**: A7. The repository's checks pass, every check of a remaining behaviour is still present and unweakened, and only checks that asserted the removed acceptance path are gone or rewritten to assert the refusal."], "qa_status": "pass"}

## Test Removals

- line:def test_accept_reaches_the_engine(self) -> None:
- line:def test_accept_and_rework_report_engine_errors(self) -> None:
- line:def test_accept_reports_a_missing_engine_command(self) -> None:
- line:def test_accept_reports_a_missing_accept_action(self) -> None:

- tests/test_cli.py::AcceptReworkTest::test_accept_reaches_the_engine: replaced -> tests/test_cli.py::AcceptRefusalTest::test_accept_is_refused_and_reaches_no_engine and test_accept_with_json_emits_one_structured_failure
- tests/test_cli.py::MissingEngineCommandTest::test_accept_reports_a_missing_engine_command: replaced -> tests/test_cli.py::MissingEngineCommandTest::test_rework_reports_a_missing_engine_command (the client no longer sends an accept action; missing-command detection is covered on rework)
- tests/test_cli.py::MissingEngineCommandTest::test_accept_reports_a_missing_accept_action: removed -> The scenario (an engine lacking the accept action) no longer exists for the client because no client path requests an accept action; rework keeps the missing-action coverage.
- tests/test_cli.py::AcceptReworkTest::test_accept_and_rework_report_engine_errors: replaced -> tests/test_cli.py::ReworkTest::test_rework_reports_the_engine_error
