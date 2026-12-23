# Task QA: Prove in a declared real end-to-end scenario that long command output reaches the reading roles

- Task: `20261223163325_prove-in-a-declared-real-end-to-end-scen`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-23T22:01:17+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=long_output_reaches_reading_roles python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_control_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_control_e2e.py::long_output_reaches_reading_roles ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_control_e2e.py::long_output_reaches_reading_roles", "type": "test_start"}
SCENARIO run_control_e2e.py::long_output_reaches_reading_roles ... passed in 0.416s
[agent] 20261223220056_run-a-long-failing-check: context handoff to session 2 (~37492/36864 tokens)
FORGEL_TEST_EVENT {"duration": 0.415572, "status": "passed", "test": "run_control_e2e.py::long_output_reaches_reading_roles", "type": "test_finish"}
TMP /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-long_output_reaches_reading_roles-ep46o_w5
=== CONTROL REPOSITORY E2E ===
PASS the single step produced output larger than the context window [output 406591 chars, 135531 tokens > window 49152; command executions=1]
PASS no observation larger than one page was handed whole to the model [the middle text stayed outside every prompt]
PASS the prompt after the long step carried the first page, the tail page and the manifest [first page 8000 chars, tail page 6591 chars, manifest 406591 chars, 51 page(s), key obs-1; prompt 13743/36864 tokens]
PASS the recorded end text the model received is exact and distinguishable from shortened output [exact end line received: 'LONG-OUTPUT-FAILURE-SUMMARY: the failing check reports its cause at the end of the output']
PASS every model prompt stayed within the context budget [largest prompt 34779/36864 tokens over 12 request(s)]
PASS the tail page was obtained by asking for it without running the command again [requested obs-1 page 51 of 51; received end line 'LONG-OUTPUT-FAILURE-SUMMARY: the failing check reports its cause at the end of the output'; command executions=1]
PASS reading the earlier step back returned its pages and the requested character range including its end [paged read-back of 406604 chars; requested characters 406205..406604 of 406604; exact end line received: 'LONG-OUTPUT-FAILURE-SUMMARY: the failing check reports its cause at the end of the output'; command executions=1]
PASS the complete output stayed kept and reachable page by page [kept observation 406591 chars exact=True; verified pages [2, 3, 4, 5, 6, 51] of 51; mismatched pages []]
PASS the state handed to the next session carried no observation larger than the context budget and kept the observation reachable [handoff prompt 28668 chars, 9565/36864 tokens; output text carried=False; observation reference present=True; next session reached the end through it=True]
PASS the run continued past the oversized observation without a second handoff [session handoff prompts=1, sessions=2, compactions=1, status=done, terminal done=True]
PASS control repository gate is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 1, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_e2e tests.test_e2e_layout tests.test_project_test_environment
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present", "type": "test_start"}
passed tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001848, "status": "passed", "test": "tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_pipeline_reaches_done", "type": "test_start"}
running tests.test_e2e.EndToEndTest.test_pipeline_reaches_done
passed tests.test_e2e.EndToEndTest.test_pipeline_reaches_done (1.109s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
running tests.test_e2e.EndToEndTest.test_resume_is_idempotent
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.109041, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_pipeline_reaches_done", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_resume_is_idempotent", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_resume_is_idempotent (1.138s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
running tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.13789, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_resume_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change (2.390s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
running tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 2.390034, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit (2.269s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 2.269383, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_a_repeated_handoff_fails_named_property", "type": "test_start"}
running tests.test_e2e.LongOutputScenarioJudgementTest.test_a_repeated_handoff_fails_named_property
passed tests.test_e2e.LongOutputScenarioJudgementTest.test_a_repeated_handoff_fails_named_property (0.204s)
running tests.test_e2e.LongOutputScenarioJudgementTest.test_handing_the_observation_whole_fails_named_property
FORGEL_TEST_EVENT {"duration": 0.203701, "status": "passed", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_a_repeated_handoff_fails_named_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_handing_the_observation_whole_fails_named_property", "type": "test_start"}
passed tests.test_e2e.LongOutputScenarioJudgementTest.test_handing_the_observation_whole_fails_named_property (0.061s)
running tests.test_e2e.LongOutputScenarioJudgementTest.test_oversized_handoff_state_fails_named_property
FORGEL_TEST_EVENT {"duration": 0.060769, "status": "passed", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_handing_the_observation_whole_fails_named_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_oversized_handoff_state_fails_named_property", "type": "test_start"}
passed tests.test_e2e.LongOutputScenarioJudgementTest.test_oversized_handoff_state_fails_named_property (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063556, "status": "passed", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_oversized_handoff_state_fails_named_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_the_valid_recorded_run_passes_every_property", "type": "test_start"}
running tests.test_e2e.LongOutputScenarioJudgementTest.test_the_valid_recorded_run_passes_every_property
passed tests.test_e2e.LongOutputScenarioJudgementTest.test_the_valid_recorded_run_passes_every_property (0.035s)
FORGEL_TEST_EVENT {"duration": 0.034812, "status": "passed", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_the_valid_recorded_run_passes_every_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_withholding_the_end_of_the_output_fails_named_property", "type": "test_start"}
running tests.test_e2e.LongOutputScenarioJudgementTest.test_withholding_the_end_of_the_output_fails_named_property
passed tests.test_e2e.LongOutputScenarioJudgementTest.test_withholding_the_end_of_the_output_fails_named_property (0.033s)
FORGEL_TEST_EVENT {"duration": 0.032624, "status": "passed", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_withholding_the_end_of_the_output_fails_named_property", "type": "test_finish"}
running tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003619, "status": "passed", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract", "type": "test_start"}
running tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract
passed tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract (0.001s)
running tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps
FORGEL_TEST_EVENT {"duration": 0.001064, "status": "passed", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps", "type": "test_start"}
passed tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps (0.166s)
FORGEL_TEST_EVENT {"duration": 0.16629, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order", "type": "test_start"}
running tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order
passed tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order (0.001s)
running tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps
FORGEL_TEST_EVENT {"duration": 0.001321, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps", "type": "test_start"}
passed tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps (0.087s)
FORGEL_TEST_EVENT {"duration": 0.087405, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps", "type": "test_finish"}
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001296, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed", "type": "test_finish"}
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000885, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step", "type": "test_start"}
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000707, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step", "type": "test_finish"}
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000512, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed", "type": "test_finish"}
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000499, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed", "type": "test_start"}
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000448, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step", "type": "test_start"}
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000485, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy (0.353s)
FORGEL_TEST_EVENT {"duration": 0.353462, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy", "type": "test_start"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy (0.174s)
FORGEL_TEST_EVENT {"duration": 0.174459, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting", "type": "test_start"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting (0.176s)
FORGEL_TEST_EVENT {"duration": 0.17621, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00262, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00199, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionPlanTest.test_the_owner_message_bridge_answers_the_review_verdict_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_owner_message_bridge_answers_the_review_verdict_gate", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_owner_message_bridge_answers_the_review_verdict_gate (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002389, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_owner_message_bridge_answers_the_review_verdict_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen", "type": "test_start"}
running tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002551, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion", "type": "test_start"}
running tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002154, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_gate_agrees_with_the_returned_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_gate_agrees_with_the_returned_verdict", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_gate_agrees_with_the_returned_verdict (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002007, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_gate_agrees_with_the_returned_verdict", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001979, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014298, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed", "type": "test_start"}
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.001786, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001693, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out
FORGEL_TEST_EVENT {"duration": 0.001695, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report
FORGEL_TEST_EVENT {"duration": 0.001702, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red
FORGEL_TEST_EVENT {"duration": 0.001648, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red (0.002s)
running tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first
FORGEL_TEST_EVENT {"duration": 0.001779, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first (0.002s)
running tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold
FORGEL_TEST_EVENT {"duration": 0.001968, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold (0.005s)
running tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold
FORGEL_TEST_EVENT {"duration": 0.004921, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001797, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit", "type": "test_start"}
running tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit
passed tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit (0.002s)
running tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it
FORGEL_TEST_EVENT {"duration": 0.001673, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00337, "status": "passed", "test": "tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072738, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration (0.072s)
FORGEL_TEST_EVENT {"duration": 0.071677, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069725, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used (0.073s)
FORGEL_TEST_EVENT {"duration": 0.073453, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified (0.146s)
FORGEL_TEST_EVENT {"duration": 0.145936, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010008, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance
passed tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance (0.089s)
FORGEL_TEST_EVENT {"duration": 0.088946, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration (0.301s)
FORGEL_TEST_EVENT {"duration": 0.301176, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076269, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository (0.240s)
FORGEL_TEST_EVENT {"duration": 0.240226, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source (0.088s)
FORGEL_TEST_EVENT {"duration": 0.088331, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails
passed tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails (0.090s)
FORGEL_TEST_EVENT {"duration": 0.090217, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration (0.489s)
FORGEL_TEST_EVENT {"duration": 0.489184, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder (0.299s)
FORGEL_TEST_EVENT {"duration": 0.299282, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository (0.506s)
FORGEL_TEST_EVENT {"duration": 0.505619, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location
passed tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067989, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration (0.305s)
FORGEL_TEST_EVENT {"duration": 0.305448, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration (0.517s)
FORGEL_TEST_EVENT {"duration": 0.516629, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios (0.007s)
running tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified
FORGEL_TEST_EVENT {"duration": 0.007274, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006089, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified", "type": "test_finish"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000228, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_start"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058803, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_finish"}
running tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000141, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_finish"}
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_start"}
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic (0.011s)
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network
FORGEL_TEST_EVENT {"duration": 0.010682, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_start"}
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004476, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_start"}
running tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter
passed tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter (0.002s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.002206, "status": "passed", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper (0.329s)
FORGEL_TEST_EVENT {"duration": 0.329214, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper (1.119s)
FORGEL_TEST_EVENT {"duration": 1.11925, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation (0.000s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.000293, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end (1.938s)
FORGEL_TEST_EVENT {"duration": 1.93794, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated (0.117s)
FORGEL_TEST_EVENT {"duration": 0.116946, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none (1.640s)
FORGEL_TEST_EVENT {"duration": 1.640419, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events (0.920s)
FORGEL_TEST_EVENT {"duration": 0.919624, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario
FORGEL_TEST_EVENT {"duration": 0.002323, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario (0.002s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay (0.000s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own
FORGEL_TEST_EVENT {"duration": 0.000286, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own (0.116s)
FORGEL_TEST_EVENT {"duration": 0.115502, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail (0.176s)
FORGEL_TEST_EVENT {"duration": 0.176377, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress (0.972s)
FORGEL_TEST_EVENT {"duration": 0.972375, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner (0.169s)
FORGEL_TEST_EVENT {"duration": 0.168724, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary (0.965s)
FORGEL_TEST_EVENT {"duration": 0.964536, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result (0.176s)
FORGEL_TEST_EVENT {"duration": 0.175868, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_finish"}

----------------------------------------------------------------------
Ran 85 tests in 20.577s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 85, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
