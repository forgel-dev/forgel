# Task QA: Remove the deploy capability from the engine

- Task: `20261231122826_remove-the-deploy-capability-from-the-en`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-31T12:47:32+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=daemon_command_surface python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_release_session_e2e.py::daemon_command_surface ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::daemon_command_surface", "type": "test_start"}
SCENARIO run_release_session_e2e.py::daemon_command_surface ... passed in 37.788s
SCENARIO run_release_session_e2e.py::daemon_command_surface ... started
FORGEL_TEST_EVENT {"duration": 37.787598, "status": "passed", "test": "run_release_session_e2e.py::daemon_command_surface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::daemon_command_surface", "type": "test_start"}
SCENARIO run_release_session_e2e.py::daemon_command_surface ... passed in 37.579s
FORGEL_TEST_EVENT {"duration": 37.579132, "status": "passed", "test": "run_release_session_e2e.py::daemon_command_surface", "type": "test_finish"}
=== RELEASE SESSION E2E ===
PASS the installed engine and the delivered client installation keep the daemon command surface behaviour in a real terminal run [terminal: True; installed engine 0.25.0 at /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-daemon-surface-daemon_command_surface-1uzir4p2/home/.local/share/forgel/versions/0.25.0-3809; daemon counts 0/1/1/1/1/0/1/0; daemon pids 4016/4602; client installation exit 0 with Worker: running worker replaced on engine 0.25.0.; every checked fact holds]
PASS daemon_command_surface: repeated in another order gives the same outcome [first run: {'facts': {'the installed engine runs the commands from a real interactive terminal session': True, 'reporting with no daemon runs directly and starts no daemon': True, 'the first command with no daemon starts exactly one daemon and completes through it': True, 'a later command is answered by the same daemon without starting another': True, 'a failing command keeps its baseline outcome and leaves the daemon running and usable': True, 'the command surface waits for the running daemon instead of completing outside it': True, "the delivered client installation reports the worker state, stops the engine's own worker and starts a worker": True, "reporting and stopping stay direct lifecycle operations and stop only the engine's own daemon": True, 'starting yields one daemon and stopping it leaves no daemon running': True}, 'client_returncode': 0, 'daemon_counts': [0, 1, 1, 1, 1, 0, 1, 0], 'terminal_ok': True}; repeated run: {'facts': {'the installed engine runs the commands from a real interactive terminal session': True, 'reporting with no daemon runs directly and starts no daemon': True, 'the first command with no daemon starts exactly one daemon and completes through it': True, 'a later command is answered by the same daemon without starting another': True, 'a failing command keeps its baseline outcome and leaves the daemon running and usable': True, 'the command surface waits for the running daemon instead of completing outside it': True, "the delivered client installation reports the worker state, stops the engine's own worker and starts a worker": True, "reporting and stopping stay direct lifecycle operations and stop only the engine's own daemon": True, 'starting yields one daemon and stopping it leaves no daemon running': True}, 'client_returncode': 0, 'daemon_counts': [0, 1, 1, 1, 1, 0, 1, 0], 'terminal_ok': True}]
PASS state reset: every scenario starts from a fresh project state and the reset stays proportionate [the scenarios ran 1 time(s) in two orders taking 75.4s and their fresh-state reset took 1.77s (limit 56.52s)]
PASS release session e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 2, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_image_sqlite tests.test_cli_entry tests.test_command_forwarding tests.test_local_env tests.test_i18n tests.test_agent tests.test_git_ops tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_image_sqlite.BuildScriptDigestTest.test_each_build_stops_when_the_downloaded_archive_does_not_match
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.BuildScriptDigestTest.test_each_build_stops_when_the_downloaded_archive_does_not_match", "type": "test_start"}
passed tests.test_image_sqlite.BuildScriptDigestTest.test_each_build_stops_when_the_downloaded_archive_does_not_match (1.156s)
FORGEL_TEST_EVENT {"duration": 1.155952, "status": "passed", "test": "tests.test_image_sqlite.BuildScriptDigestTest.test_each_build_stops_when_the_downloaded_archive_does_not_match", "type": "test_finish"}
running tests.test_image_sqlite.ImageBuildContextTest.test_a_missing_or_excluded_copy_source_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageBuildContextTest.test_a_missing_or_excluded_copy_source_is_reported", "type": "test_start"}
passed tests.test_image_sqlite.ImageBuildContextTest.test_a_missing_or_excluded_copy_source_is_reported (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004094, "status": "passed", "test": "tests.test_image_sqlite.ImageBuildContextTest.test_a_missing_or_excluded_copy_source_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageBuildContextTest.test_the_image_build_context_carries_every_image_copy_source", "type": "test_start"}
running tests.test_image_sqlite.ImageBuildContextTest.test_the_image_build_context_carries_every_image_copy_source
passed tests.test_image_sqlite.ImageBuildContextTest.test_the_image_build_context_carries_every_image_copy_source (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002764, "status": "passed", "test": "tests.test_image_sqlite.ImageBuildContextTest.test_the_image_build_context_carries_every_image_copy_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000785, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000579, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00043, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000459, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime
passed tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000418, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000486, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release", "type": "test_finish"}
running tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000406, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_verifies_each_archive_before_extracting", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_verifies_each_archive_before_extracting
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_verifies_each_archive_before_extracting (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000395, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_verifies_each_archive_before_extracting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000591, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000425, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library", "type": "test_finish"}
running tests.test_image_sqlite.ImageEntrypointTest.test_container_arguments_are_forgel_subcommands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageEntrypointTest.test_container_arguments_are_forgel_subcommands", "type": "test_start"}
passed tests.test_image_sqlite.ImageEntrypointTest.test_container_arguments_are_forgel_subcommands (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00016, "status": "passed", "test": "tests.test_image_sqlite.ImageEntrypointTest.test_container_arguments_are_forgel_subcommands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageEntrypointTest.test_the_image_and_local_compose_share_the_runtime_layout", "type": "test_start"}
running tests.test_image_sqlite.ImageEntrypointTest.test_the_image_and_local_compose_share_the_runtime_layout
passed tests.test_image_sqlite.ImageEntrypointTest.test_the_image_and_local_compose_share_the_runtime_layout (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000218, "status": "passed", "test": "tests.test_image_sqlite.ImageEntrypointTest.test_the_image_and_local_compose_share_the_runtime_layout", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version (0.071s)
FORGEL_TEST_EVENT {"duration": 0.070728, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_downloaded_archive_with_another_digest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_downloaded_archive_with_another_digest", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_downloaded_archive_with_another_digest (0.160s)
FORGEL_TEST_EVENT {"duration": 0.160035, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_downloaded_archive_with_another_digest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three (0.180s)
FORGEL_TEST_EVENT {"duration": 0.179605, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version (0.292s)
FORGEL_TEST_EVENT {"duration": 0.291822, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile (0.114s)
FORGEL_TEST_EVENT {"duration": 0.114185, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_recorded_archive_digests", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_recorded_archive_digests
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_recorded_archive_digests (0.117s)
FORGEL_TEST_EVENT {"duration": 0.117264, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_recorded_archive_digests", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected (0.001s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected
FORGEL_TEST_EVENT {"duration": 0.000588, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000276, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected (0.000s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected
FORGEL_TEST_EVENT {"duration": 0.00025, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000326, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected (0.000s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_each_source_archive_has_a_recorded_digest
FORGEL_TEST_EVENT {"duration": 0.00025, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_each_source_archive_has_a_recorded_digest", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_each_source_archive_has_a_recorded_digest (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000493, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_each_source_archive_has_a_recorded_digest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_digest_decision_accepts_only_the_recorded_digest", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_digest_decision_accepts_only_the_recorded_digest
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_digest_decision_accepts_only_the_recorded_digest (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000248, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_digest_decision_accepts_only_the_recorded_digest", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000242, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000254, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000327, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000247, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000229, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00026, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_verify_archive_reads_the_downloaded_file", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_verify_archive_reads_the_downloaded_file
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_verify_archive_reads_the_downloaded_file (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001411, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_verify_archive_reads_the_downloaded_file", "type": "test_finish"}
running tests.test_cli_entry.NoRequestLaunchTest.test_a_launch_with_no_request_lists_operations_and_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_a_launch_with_no_request_lists_operations_and_fails", "type": "test_start"}
passed tests.test_cli_entry.NoRequestLaunchTest.test_a_launch_with_no_request_lists_operations_and_fails (0.018s)
running tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.01794, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_a_launch_with_no_request_lists_operations_and_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal", "type": "test_start"}
passed tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal (0.408s)
FORGEL_TEST_EVENT {"duration": 0.407867, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_an_invalid_parameter_fails_without_a_session", "type": "test_start"}
running tests.test_cli_entry.NoRequestLaunchTest.test_an_invalid_parameter_fails_without_a_session
passed tests.test_cli_entry.NoRequestLaunchTest.test_an_invalid_parameter_fails_without_a_session (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053929, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_an_invalid_parameter_fails_without_a_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_an_unrecognised_operation_fails_without_a_session", "type": "test_start"}
running tests.test_cli_entry.NoRequestLaunchTest.test_an_unrecognised_operation_fails_without_a_session
passed tests.test_cli_entry.NoRequestLaunchTest.test_an_unrecognised_operation_fails_without_a_session (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027597, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_an_unrecognised_operation_fails_without_a_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_no_launch_path_starts_the_console", "type": "test_start"}
running tests.test_cli_entry.NoRequestLaunchTest.test_no_launch_path_starts_the_console
passed tests.test_cli_entry.NoRequestLaunchTest.test_no_launch_path_starts_the_console (0.034s)
running tests.test_cli_entry.NoRequestLaunchTest.test_the_description_names_only_offered_operations
FORGEL_TEST_EVENT {"duration": 0.03449, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_no_launch_path_starts_the_console", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_description_names_only_offered_operations", "type": "test_start"}
passed tests.test_cli_entry.NoRequestLaunchTest.test_the_description_names_only_offered_operations (0.026s)
running tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_bot_operation_fails_as_unknown
FORGEL_TEST_EVENT {"duration": 0.025874, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_description_names_only_offered_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_bot_operation_fails_as_unknown", "type": "test_start"}
passed tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_bot_operation_fails_as_unknown (0.017s)
running tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_deploy_operation_fails_as_unknown
FORGEL_TEST_EVENT {"duration": 0.017447, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_bot_operation_fails_as_unknown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_deploy_operation_fails_as_unknown", "type": "test_start"}
passed tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_deploy_operation_fails_as_unknown (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019345, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_deploy_operation_fails_as_unknown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon (1.535s)
FORGEL_TEST_EVENT {"duration": 1.534915, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine (2.671s)
FORGEL_TEST_EVENT {"duration": 2.670952, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged (1.731s)
FORGEL_TEST_EVENT {"duration": 1.731493, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input (4.230s)
FORGEL_TEST_EVENT {"duration": 4.230216, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it (2.000s)
FORGEL_TEST_EVENT {"duration": 2.000057, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it (4.054s)
FORGEL_TEST_EVENT {"duration": 4.054209, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (40.638s)
FORGEL_TEST_EVENT {"duration": 40.63761, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen
passed tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen (3.365s)
FORGEL_TEST_EVENT {"duration": 3.36486, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged (0.002s)
running tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing
FORGEL_TEST_EVENT {"duration": 0.001543, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing (0.690s)
FORGEL_TEST_EVENT {"duration": 0.689684, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged (0.603s)
FORGEL_TEST_EVENT {"duration": 0.603365, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon (0.316s)
FORGEL_TEST_EVENT {"duration": 0.316345, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure
passed tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure (2.892s)
FORGEL_TEST_EVENT {"duration": 2.891836, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060824, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message
passed tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012039, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request (0.034s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state
FORGEL_TEST_EVENT {"duration": 0.033901, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state (2.418s)
FORGEL_TEST_EVENT {"duration": 2.418274, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once (0.113s)
FORGEL_TEST_EVENT {"duration": 0.11292, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop (4.330s)
FORGEL_TEST_EVENT {"duration": 4.330468, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order (0.237s)
FORGEL_TEST_EVENT {"duration": 0.237055, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps (0.110s)
FORGEL_TEST_EVENT {"duration": 0.109918, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon
passed tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037989, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs
passed tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017455, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one (0.410s)
FORGEL_TEST_EVENT {"duration": 0.409528, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_finish"}
running tests.test_local_env.InitEnvTest.test_creates_a_local_file_and_ignores_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.InitEnvTest.test_creates_a_local_file_and_ignores_it", "type": "test_start"}
passed tests.test_local_env.InitEnvTest.test_creates_a_local_file_and_ignores_it (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003658, "status": "passed", "test": "tests.test_local_env.InitEnvTest.test_creates_a_local_file_and_ignores_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.LoadEnvTest.test_local_file_wins_over_plain_env", "type": "test_start"}
running tests.test_local_env.LoadEnvTest.test_local_file_wins_over_plain_env
passed tests.test_local_env.LoadEnvTest.test_local_file_wins_over_plain_env (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00198, "status": "passed", "test": "tests.test_local_env.LoadEnvTest.test_local_file_wins_over_plain_env", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.LoadEnvTest.test_process_environment_wins", "type": "test_start"}
running tests.test_local_env.LoadEnvTest.test_process_environment_wins
passed tests.test_local_env.LoadEnvTest.test_process_environment_wins (0.001s)
running tests.test_local_env.LoadEnvTest.test_unrelated_keys_are_not_loaded
FORGEL_TEST_EVENT {"duration": 0.001367, "status": "passed", "test": "tests.test_local_env.LoadEnvTest.test_process_environment_wins", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.LoadEnvTest.test_unrelated_keys_are_not_loaded", "type": "test_start"}
passed tests.test_local_env.LoadEnvTest.test_unrelated_keys_are_not_loaded (0.001s)
running tests.test_local_env.ParseEnvFileTest.test_a_malformed_line_is_reported
FORGEL_TEST_EVENT {"duration": 0.001176, "status": "passed", "test": "tests.test_local_env.LoadEnvTest.test_unrelated_keys_are_not_loaded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.ParseEnvFileTest.test_a_malformed_line_is_reported", "type": "test_start"}
passed tests.test_local_env.ParseEnvFileTest.test_a_malformed_line_is_reported (0.001s)
running tests.test_local_env.ParseEnvFileTest.test_comments_export_and_quotes
FORGEL_TEST_EVENT {"duration": 0.000865, "status": "passed", "test": "tests.test_local_env.ParseEnvFileTest.test_a_malformed_line_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.ParseEnvFileTest.test_comments_export_and_quotes", "type": "test_start"}
passed tests.test_local_env.ParseEnvFileTest.test_comments_export_and_quotes (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001421, "status": "passed", "test": "tests.test_local_env.ParseEnvFileTest.test_comments_export_and_quotes", "type": "test_finish"}
running tests.test_i18n.LocalizationTest.test_locale_files_have_the_same_keys
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_i18n.LocalizationTest.test_locale_files_have_the_same_keys", "type": "test_start"}
passed tests.test_i18n.LocalizationTest.test_locale_files_have_the_same_keys (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003089, "status": "passed", "test": "tests.test_i18n.LocalizationTest.test_locale_files_have_the_same_keys", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_i18n.LocalizationTest.test_russian_and_english_lookup", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000143, "status": "passed", "test": "tests.test_i18n.LocalizationTest.test_russian_and_english_lookup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_i18n.LocalizationTest.test_unknown_language_and_missing_key_fall_back", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_i18n.LocalizationTest.test_unknown_language_and_missing_key_fall_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_start"}
running tests.test_i18n.LocalizationTest.test_russian_and_english_lookup
passed tests.test_i18n.LocalizationTest.test_russian_and_english_lookup (0.000s)
running tests.test_i18n.LocalizationTest.test_unknown_language_and_missing_key_fall_back
passed tests.test_i18n.LocalizationTest.test_unknown_language_and_missing_key_fall_back (0.000s)
running tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run
passed tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068881, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled
passed tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071057, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned
passed tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059771, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan
passed tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057709, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context
passed tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context (0.157s)
FORGEL_TEST_EVENT {"duration": 0.157221, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer
passed tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer (0.051s)
FORGEL_TEST_EVENT {"duration": 0.050503, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer
passed tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer (0.047s)
FORGEL_TEST_EVENT {"duration": 0.04677, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it
passed tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it (0.086s)
running tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded
FORGEL_TEST_EVENT {"duration": 0.085934, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded (6.068s)
FORGEL_TEST_EVENT {"duration": 6.067912, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action
passed tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action (0.083s)
FORGEL_TEST_EVENT {"duration": 0.083095, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057824, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact
passed tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059382, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open
passed tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014839, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer
passed tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056074, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work
passed tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067392, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_finish"}
running tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011139, "status": "passed", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
running tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_start"}
passed tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056753, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_start"}
running tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering
passed tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059808, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_start"}
running tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued
passed tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019296, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer
passed tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer (0.050s)
FORGEL_TEST_EVENT {"duration": 0.050359, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_start"}
running tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt
passed tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt (0.061s)
running tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop
FORGEL_TEST_EVENT {"duration": 0.060767, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_start"}
passed tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop (0.119s)
FORGEL_TEST_EVENT {"duration": 0.118843, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_start"}
running tests.test_agent.AgentTest.test_broken_json_is_not_dumped
passed tests.test_agent.AgentTest.test_broken_json_is_not_dumped (6.070s)
FORGEL_TEST_EVENT {"duration": 6.069978, "status": "passed", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects
passed tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects (0.041s)
FORGEL_TEST_EVENT {"duration": 0.04095, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions
passed tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063891, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_finish"}
running tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024963, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_reads_only_tracked_documents
passed tests.test_agent.AgentTest.test_context_reads_only_tracked_documents (0.257s)
FORGEL_TEST_EVENT {"duration": 0.25738, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_finish"}
running tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping (0.029s)
FORGEL_TEST_EVENT {"duration": 0.028859, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_start"}
running tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden
passed tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden (0.016s)
FORGEL_TEST_EVENT {"duration": 0.01551, "status": "passed", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_finish"}
running tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_start"}
passed tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback (0.022s)
FORGEL_TEST_EVENT {"duration": 0.02242, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_start"}
running tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation
passed tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation (0.018s)
FORGEL_TEST_EVENT {"duration": 0.01771, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_finish"}
running tests.test_agent.AgentTest.test_failure_is_explained_to_the_user
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_start"}
passed tests.test_agent.AgentTest.test_failure_is_explained_to_the_user (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017942, "status": "passed", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_start"}
running tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped
passed tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped (6.060s)
FORGEL_TEST_EVENT {"duration": 6.060205, "status": "passed", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_start"}
running tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash
passed tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash (6.047s)
FORGEL_TEST_EVENT {"duration": 6.046646, "status": "passed", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_start"}
running tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order
passed tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008429, "status": "passed", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_finish"}
running tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_start"}
passed tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008462, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_finish"}
running tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_start"}
passed tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback (0.010s)
running tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump
FORGEL_TEST_EVENT {"duration": 0.010022, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_start"}
passed tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump (6.081s)
running tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text
FORGEL_TEST_EVENT {"duration": 6.081283, "status": "passed", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_start"}
passed tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065703, "status": "passed", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_start"}
running tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary
passed tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086529, "status": "passed", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_finish"}
running tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_start"}
passed tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025921, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_start"}
running tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json
passed tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013984, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_start"}
running tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed
passed tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041114, "status": "passed", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_start"}
running tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts
passed tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts (0.011s)
FORGEL_TEST_EVENT {"duration": 0.01069, "status": "passed", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_start"}
running tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns
passed tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns (0.233s)
FORGEL_TEST_EVENT {"duration": 0.232784, "status": "passed", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_start"}
running tests.test_agent.AgentTest.test_structured_reply_aliases_are_read
passed tests.test_agent.AgentTest.test_structured_reply_aliases_are_read (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018917, "status": "passed", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_finish"}
running tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_start"}
passed tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions (0.235s)
FORGEL_TEST_EVENT {"duration": 0.234788, "status": "passed", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake
passed tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023507, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_finish"}
running tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository (0.113s)
FORGEL_TEST_EVENT {"duration": 0.113, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_finish"}
running tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan (0.159s)
FORGEL_TEST_EVENT {"duration": 0.159028, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_finish"}
running tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023556, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule", "type": "test_finish"}
running tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020865, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup
passed tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup (0.092s)
FORGEL_TEST_EVENT {"duration": 0.091946, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase
passed tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029555, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_start"}
running tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user
passed tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user (0.020s)
FORGEL_TEST_EVENT {"duration": 0.02045, "status": "passed", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_finish"}
running tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_start"}
passed tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status (0.105s)
FORGEL_TEST_EVENT {"duration": 0.10545, "status": "passed", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_a_failed_https_push_falls_back_to_ssh
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_a_failed_https_push_falls_back_to_ssh", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_a_failed_https_push_falls_back_to_ssh (0.466s)
FORGEL_TEST_EVENT {"duration": 0.465734, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_a_failed_https_push_falls_back_to_ssh", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_a_failed_token_falls_back_to_host_credentials
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_a_failed_token_falls_back_to_host_credentials", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_a_failed_token_falls_back_to_host_credentials (1.192s)
FORGEL_TEST_EVENT {"duration": 1.192388, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_a_failed_token_falls_back_to_host_credentials", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_auth_env_does_not_contain_the_raw_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_auth_env_does_not_contain_the_raw_token", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_auth_env_does_not_contain_the_raw_token (0.249s)
FORGEL_TEST_EVENT {"duration": 0.249473, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_auth_env_does_not_contain_the_raw_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_branch_commit_push_and_basics", "type": "test_start"}
running tests.test_git_ops.GitOpsTest.test_branch_commit_push_and_basics
passed tests.test_git_ops.GitOpsTest.test_branch_commit_push_and_basics (0.764s)
FORGEL_TEST_EVENT {"duration": 0.763689, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_branch_commit_push_and_basics", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_commit_paths_ignores_a_deleted_untracked_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_commit_paths_ignores_a_deleted_untracked_file", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_commit_paths_ignores_a_deleted_untracked_file (0.427s)
FORGEL_TEST_EVENT {"duration": 0.427467, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_commit_paths_ignores_a_deleted_untracked_file", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_commit_paths_stages_a_tracked_deletion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_commit_paths_stages_a_tracked_deletion", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_commit_paths_stages_a_tracked_deletion (0.453s)
FORGEL_TEST_EVENT {"duration": 0.453366, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_commit_paths_stages_a_tracked_deletion", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_committing_unchanged_paths_is_not_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_committing_unchanged_paths_is_not_an_error", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_committing_unchanged_paths_is_not_an_error (0.391s)
FORGEL_TEST_EVENT {"duration": 0.39053, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_committing_unchanged_paths_is_not_an_error", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_diff_can_exclude_a_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_diff_can_exclude_a_path", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_diff_can_exclude_a_path (0.449s)
FORGEL_TEST_EVENT {"duration": 0.448521, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_diff_can_exclude_a_path", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_example_env_templates_are_committed_but_real_env_files_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_example_env_templates_are_committed_but_real_env_files_refused", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_example_env_templates_are_committed_but_real_env_files_refused (0.479s)
FORGEL_TEST_EVENT {"duration": 0.478785, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_example_env_templates_are_committed_but_real_env_files_refused", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_existing_branch_is_not_recreated
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_existing_branch_is_not_recreated", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_existing_branch_is_not_recreated (0.352s)
FORGEL_TEST_EVENT {"duration": 0.352032, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_existing_branch_is_not_recreated", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_remote_mismatch_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_remote_mismatch_is_rejected", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_remote_mismatch_is_rejected (0.302s)
FORGEL_TEST_EVENT {"duration": 0.3022, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_remote_mismatch_is_rejected", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_secret_files_are_not_committed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_secret_files_are_not_committed", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_secret_files_are_not_committed (0.348s)
FORGEL_TEST_EVENT {"duration": 0.348105, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_secret_files_are_not_committed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable (0.551s)
FORGEL_TEST_EVENT {"duration": 0.551125, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_finish"}

----------------------------------------------------------------------
Ran 145 tests in 115.158s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 145, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
