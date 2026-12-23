# Task QA: Record unrelated requests on the roadmap whenever a release is current

- Task: `20261223135007_record-unrelated-requests-on-the-roadmap`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-23T15:05:02+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=owner_message_roadmap_request,owner_message_new_request python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_release_session_e2e.py::owner_message_roadmap_request ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_roadmap_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_roadmap_request ... passed in 3.767s
FORGEL_TEST_EVENT {"duration": 3.766821, "status": "passed", "test": "run_release_session_e2e.py::owner_message_roadmap_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_new_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_new_request ... started
SCENARIO run_release_session_e2e.py::owner_message_new_request ... passed in 2.042s
SCENARIO run_release_session_e2e.py::owner_message_new_request ... started
FORGEL_TEST_EVENT {"duration": 2.04152, "status": "passed", "test": "run_release_session_e2e.py::owner_message_new_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_new_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_new_request ... passed in 2.024s
SCENARIO run_release_session_e2e.py::owner_message_roadmap_request ... started
FORGEL_TEST_EVENT {"duration": 2.024058, "status": "passed", "test": "run_release_session_e2e.py::owner_message_new_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_roadmap_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_roadmap_request ... passed in 3.951s
FORGEL_TEST_EVENT {"duration": 3.951233, "status": "passed", "test": "run_release_session_e2e.py::owner_message_roadmap_request", "type": "test_finish"}
=== RELEASE SESSION E2E ===
PASS a new request unrelated to the active release is recorded on the roadmap while the task resumes and completes, without sizing, planning or starting it [every checked fact holds; roadmap [{'title': 'Existing later release', 'status': 'recorded later release', 'release': '', 'functionality': 'Existing later functionality.', 'request_digest': ''}, {'title': 'Add billing exports', 'status': 'recorded later release', 'release': '', 'functionality': 'Add billing exports to a later release.', 'request_digest': ''}]; roles ['coding', 'classify', 'agent', 'narrate', 'coding', 'completion', 'review', 'verdict_gate']]
PASS with no release active, a new owner request is handed immediately to sizing and planning instead of being recorded on the roadmap [every checked fact holds; roles ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate']; releases 1; tasks 1; roadmap []]
PASS owner_message_roadmap_request: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the active release is unchanged apart from the resumed task': True, 'the task resumed and completed': True}, 'roadmap_titles': ['Existing later release', 'Add billing exports'], 'roadmap_added': 1, 'sizing_prompts': 0, 'planner_prompts': 0, 'task_status': 'done'}; repeated run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the active release is unchanged apart from the resumed task': True, 'the task resumed and completed': True}, 'roadmap_titles': ['Existing later release', 'Add billing exports'], 'roadmap_added': 1, 'sizing_prompts': 0, 'planner_prompts': 0, 'task_status': 'done'}]
PASS owner_message_new_request: repeated in another order gives the same outcome [first run: {'facts': {'the new request reached the daemon with no release active': True, 'sizing ran immediately from the request': True, 'planning ran immediately and produced a release with a task': True, 'the request was not recorded on the roadmap instead': True, 'no coding work ran before the observation': True}, 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_kind': 'one_release', 'release_count': 1, 'task_count': 1, 'roadmap_count': 0, 'answer_present': True}; repeated run: {'facts': {'the new request reached the daemon with no release active': True, 'sizing ran immediately from the request': True, 'planning ran immediately and produced a release with a task': True, 'the request was not recorded on the roadmap instead': True, 'no coding work ran before the observation': True}, 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_kind': 'one_release', 'release_count': 1, 'task_count': 1, 'roadmap_count': 0, 'answer_present': True}]
PASS state reset: every scenario starts from a fresh project state and the reset stays proportionate [the scenarios ran 2 time(s) in two orders taking 11.8s and their fresh-state reset took 1.56s (limit 8.84s)]
PASS release session e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 4, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_current_release_roadmap_routing
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_free_text_request_is_recorded_and_routed_by_the_studio
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_free_text_request_is_recorded_and_routed_by_the_studio", "type": "test_start"}
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_free_text_request_is_recorded_and_routed_by_the_studio (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053162, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_free_text_request_is_recorded_and_routed_by_the_studio", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_kept_message_taken_up_at_a_boundary_is_recorded", "type": "test_start"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_kept_message_taken_up_at_a_boundary_is_recorded
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_kept_message_taken_up_at_a_boundary_is_recorded (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051793, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_kept_message_taken_up_at_a_boundary_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_records_the_request", "type": "test_start"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_records_the_request
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_records_the_request (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016813, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_records_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_stays_a_selection_candidate", "type": "test_start"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_stays_a_selection_candidate
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_stays_a_selection_candidate (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014922, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_planned_not_started_release_stays_a_selection_candidate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_recorded_request_is_an_unplanned_roadmap_candidate", "type": "test_start"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_recorded_request_is_an_unplanned_roadmap_candidate
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_recorded_request_is_an_unplanned_roadmap_candidate (0.014s)
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_refused_duplicate_recording_neither_plans_nor_changes_anything
FORGEL_TEST_EVENT {"duration": 0.014282, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_recorded_request_is_an_unplanned_roadmap_candidate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_refused_duplicate_recording_neither_plans_nor_changes_anything", "type": "test_start"}
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_refused_duplicate_recording_neither_plans_nor_changes_anything (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015103, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_a_refused_duplicate_recording_neither_plans_nor_changes_anything", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_running_between_tasks_and_paused_releases_record_the_request", "type": "test_start"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_running_between_tasks_and_paused_releases_record_the_request
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_running_between_tasks_and_paused_releases_record_the_request (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066765, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_running_between_tasks_and_paused_releases_record_the_request", "type": "test_finish"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_selection_chooses_nothing_when_no_candidate_exists
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_selection_chooses_nothing_when_no_candidate_exists", "type": "test_start"}
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_selection_chooses_nothing_when_no_candidate_exists (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009706, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_selection_chooses_nothing_when_no_candidate_exists", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_no_release_at_all_the_request_starts_planning", "type": "test_start"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_no_release_at_all_the_request_starts_planning
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_no_release_at_all_the_request_starts_planning (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010193, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_no_release_at_all_the_request_starts_planning", "type": "test_finish"}
running tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_only_finished_or_stopped_releases_the_request_starts_planning
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_only_finished_or_stopped_releases_the_request_starts_planning", "type": "test_start"}
passed tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_only_finished_or_stopped_releases_the_request_starts_planning (0.036s)
FORGEL_TEST_EVENT {"duration": 0.03579, "status": "passed", "test": "tests.test_current_release_roadmap_routing.CurrentReleaseRoadmapRoutingTest.test_with_only_finished_or_stopped_releases_the_request_starts_planning", "type": "test_finish"}

----------------------------------------------------------------------
Ran 10 tests in 0.289s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 10, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
