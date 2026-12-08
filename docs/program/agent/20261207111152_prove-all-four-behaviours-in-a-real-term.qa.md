# Task QA: Prove all four behaviours in a real terminal session

- Task: `20261207111152_prove-all-four-behaviours-in-a-real-term`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2026-12-08T11:15:37+00:00

## Checks

- environment test: fail (exit 1) [environment project @ /Users/okalistratov/Documents/sites/metaharness]
- environment e2e: fail (exit 1) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest discover -s tests
# cwd: /Users/okalistratov/Documents/sites/metaharness
......................................................................................error: The session could not be continued: unknown project 'missing-project'
.error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpm5ceweyh/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpm5ceweyh/model-script.json does not exist
.......[spec] task 1/1: writing
[plan] client-55f2b1ba: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
................................................................................................................................................................................................[agent] 20261208110632_inspect-and-finish: context handoff to session 2 (~8921/3072 tokens)
[agent] 20261208110639_record-the-handoff: context handoff to session 2 (~5165/3072 tokens)
[agent] 20261208110639_record-the-handoff: context handoff to session 3 (~9440/3072 tokens)
..........................................................F.........................................................................................................................................................................................................................................................................................................................................................................error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp5njcldmi/no-such-folder does not exist or cannot be read: [Errno 2] No such file or directory: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp5njcldmi/no-such-folder'
....error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpf0lm_68v/private cannot be read: [Errno 13] Permission denied: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpf0lm_68v/private'
.................................[spec] task 1/1: writing
[plan] proposals-f8a03b51: 1 task(s) recorded and queued
..............................................................................................................................................................................................................................................................................................................F................................................................................................................................................................
======================================================================
FAIL: test_a_paused_task_holds_its_project_queue (test_daemon.DaemonTest.test_a_paused_task_holds_its_project_queue)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/tests/test_daemon.py", line 913, in test_a_paused_task_holds_its_project_queue
    run_task.assert_not_called()
    ~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/usr/local/Cellar/python@3.13/3.13.3/Frameworks/Python.framework/Versions/3.13/lib/python3.13/unittest/mock.py", line 940, in assert_not_called
    raise AssertionError(msg)
AssertionError: Expected '_run_task' to not have been called. Called 1 times.
Calls: [call(Settings(home=PosixPath('/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp7wu8wu_r'), registry_path=PosixPath('/Users/okalistratov/Documents/sites/metaharness/registry/recipes.json'), templates_path=PosixPath('/Users/okalistratov/Documents/sites/metaharness/src/forgel/templates'), jurisdiction_path=PosixPath('/Users/okalistratov/Documents/sites/metaharness/jurisdiction'), qa_runtime='local', sandbox='local', sandbox_host='', sandbox_image='', sandbox_projects_root='', sandbox_network='none', sandbox_cpus='2', sandbox_memory='2g', sandbox_pids=512, sandbox_images=(), sandbox_require_digest=False, sandbox_read_only=True, context_window=1000000, model_input_price=0.28, model_cache_input_price=0.0, model_output_price=0.42, peak_policy='always', peak_hours='1-4,6-10', timezone='', task_qa=False, task_review=False, free_text_spec=False, task_accept='auto', retry_backoff=(1, 5, 15, 30, 60), plan_on_failure='continue'), <forgel.ledger.Ledger object at 0x108a52350>, {'id': 'hold-demo-2f8fc05d', 'name': 'Hold demo', 'brief': 'A demo brief.', 'recipe_id': None, 'workspace': '/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp7wu8wu_r/projects/hold-demo-2f8fc05d', 'generation': 1, 'created_at': '2026-12-08T11:07:08+00:00'}, ProjectLayout(root=PosixPath('/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp7wu8wu_r/projects/hold-demo-2f8fc05d'), kind='container'), {'id': '20260101000002_waiting', 'title': 'The next task', 'spec': '', 'summary': '', 'requirements': ['Do it'], 'acceptance': ['It is done'], 'work_packages': [], 'constraints': [], 'repo_id': 'main', 'test_command': [], 'assumptions': [], 'plan_id': '', 'plan_goal': '', 'release_id': '', 'release_class': '', 'order': 0, 'external_dependencies': [], 'e2e': [], 'language': '', 'carry_over': {}, 'status': 'pending', 'state_history': [{'status': 'pending', 'at': '2026-12-08T11:07:08+00:00'}], 'created_at': '2026-12-08T11:07:08+00:00', 'started_at': '', 'finished_at': '', 'result': {}}, None, <built-in method append of list object at 0x10863bd40>),
 call().__bool__()].

======================================================================
FAIL: test_a_paused_task_holds_its_project_queue (test_tasks.TasksTest.test_a_paused_task_holds_its_project_queue)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/tests/test_tasks.py", line 625, in test_a_paused_task_holds_its_project_queue
    self.assertIsNone(eligible_pending_task(self.layout))
    ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: {'id': '20260101000001_waits', 'title': 'Waits behind the pause', 'spec': '', 'summary': '', 'requirements': ['a'], 'acceptance': ['b'], 'work_packages': [], 'constraints': [], 'repo_id': 'main', 'test_command': [], 'assumptions': [], 'plan_id': '', 'plan_goal': '', 'release_id': '', 'release_class': '', 'order': 0, 'external_dependencies': [], 'e2e': [], 'language': '', 'carry_over': {}, 'status': 'pending', 'state_history': [{'status': 'pending', 'at': '2026-12-08T11:10:04+00:00'}], 'created_at': '2026-12-08T11:10:04+00:00', 'started_at': '', 'finished_at': '', 'result': {}} is not None

----------------------------------------------------------------------
Ran 1212 tests in 300.979s

FAILED (failures=2)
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
[github] GitHub API is unreachable; the branch is pushed without pull-request checks
[github] demo-82867668: no API credentials (no usable GitHub credentials; GitHub App is not configured; no PAT; no GitHub CLI session); pushing the branch without a pull request
$ env FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project,edit_line,edit_multi_line,multi_line env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-ybzx5c2k/client/bin/forgel-code, which reports forgel-code 0.7.0-alpha.2 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.7.0-alpha.2' and the engine running in this stack reports '0.5.0-alpha.3']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-2d976cb4", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-2d976cb4) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-2d976cb4", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-2d976cb4', expected 'terminal-e2e-2d976cb4']
PASS session: the installed client draws its prompt on the terminal [0.7.0-alpha.2 Engine 0.5.0-alpha.3 ── state ─────────────────────────────────────────────────── project: terminal-e2e-2d976cb4 (from the startup folder) state: ready for the next message ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS work state: the selected project's work is drawn in an area of at most two rows [expected the work of 'terminal e2e' in no more than two rows above the input line; the terminal drew 2 row(s) naming a task of a fixture project, above the input line: True: 14: in progress: 20260101000104_tern-task tern | 15: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: the area names the task in progress, the last completed task and the next queued task with their counts [expected kite, tern, wren, with 3 completed and 3 still queued; the area names kite, tern, wren and states the numbers 20260101000103, 20260101000104, 20260101000105, 3: 14: in progress: 20260101000104_tern-task tern | 15: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: the project's completed tasks are not printed as one continuous list [expected no listing of the finished tasks on the first screen; the screen names the tasks kite, tern, wren in 2 row(s) and names no task outside the area: 14: in progress: 20260101000104_tern-task tern | 15: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: a selection over the area stays put and copies it [l pointer drag over the area selected the tasks kite, tern, wren; after the pointer moved over the screen the terminal still owned the selection: True and it still held it unchanged; the copy holds 'p folder) release: unknown state: ready for the next message in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite']
PASS work movement: the same area now names the new task in progress, the task that has just finished and the next queued task with their counts [task finished and the next queued task started while the session stayed open; expected kite, lark, tern, with 4 completed and 2 still queued; the area names kite, lark, tern and states the numbers 2, 20260101000104, 20260101000105, 20260101000106, 4: 28: in progress: 20260101000105_kite-task kite | 29: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS work movement: the area moved in place without a new line per change or a reprinted history block [expected the area in the same place, its 2 row(s) holding the moved work and nothing of the finished history; the rows naming a task sat at [-3, -2] before the work moved and [-3, -2] after it, and the screen names the tasks kite, lark, tern: 28: in progress: 20260101000105_kite-task kite | 29: completed 4, las
... [truncated, 23315 chars]
```
