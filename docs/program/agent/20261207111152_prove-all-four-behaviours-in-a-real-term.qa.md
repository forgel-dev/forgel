# Task QA: Prove all four behaviours in a real terminal session

- Task: `20261207111152_prove-all-four-behaviours-in-a-real-term`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-08T16:01:47+00:00

## Checks

- environment test: pass (exit 0) [environment project @ /Users/okalistratov/Documents/sites/metaharness]
- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest discover -s tests
# cwd: /Users/okalistratov/Documents/sites/metaharness
......................................................................................error: The session could not be continued: unknown project 'missing-project'
.error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmphnub7do5/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmphnub7do5/model-script.json does not exist
.......[spec] task 1/1: writing
[plan] client-f125659a: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
......................................................................................................................................................................................................[agent] 20261208155243_inspect-and-finish: context handoff to session 2 (~8924/3072 tokens)
[agent] 20261208155249_record-the-handoff: context handoff to session 2 (~5168/3072 tokens)
[agent] 20261208155249_record-the-handoff: context handoff to session 3 (~9443/3072 tokens)
....................................................................................................................................................................................................................................................................................................................................................................................................................................error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpz64b3wqm/no-such-folder does not exist or cannot be read: [Errno 2] No such file or directory: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpz64b3wqm/no-such-folder'
....error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp64x92krx/private cannot be read: [Errno 13] Permission denied: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp64x92krx/private'
.................................[spec] task 1/1: writing
[plan] proposals-1fc3cde3: 1 task(s) recorded and queued
................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 1219 tests in 292.449s

OK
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
[github] demo-23a3f395: no API credentials (no usable GitHub credentials; GitHub App is not configured; no PAT; no GitHub CLI session); pushing the branch without a pull request
$ env FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project,edit_line,edit_multi_line,multi_line env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-seci1b9j/client/bin/forgel-code, which reports forgel-code 0.7.0-alpha.2 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.7.0-alpha.2' and the engine running in this stack reports '0.5.0-alpha.4']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-eccbe83a", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-eccbe83a) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-eccbe83a", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-eccbe83a', expected 'terminal-e2e-eccbe83a']
PASS session: the installed client draws its prompt on the terminal [0.7.0-alpha.2 Engine 0.5.0-alpha.4 ── state ─────────────────────────────────────────────────── project: terminal-e2e-eccbe83a (from the startup folder) state: ready for the next message ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS work state: the selected project's work is drawn in an area of at most two rows [expected the work of 'terminal e2e' in no more than two rows above the input line; the terminal drew 2 row(s) naming a task of a fixture project, above the input line: True: 14: in progress: 20260101000104_tern-task tern | 15: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: the area names the task in progress, the last completed task and the next queued task with their counts [expected kite, tern, wren, with 3 completed and 3 still queued; the area names kite, tern, wren and states the numbers 20260101000103, 20260101000104, 20260101000105, 3: 14: in progress: 20260101000104_tern-task tern | 15: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: the project's completed tasks are not printed as one continuous list [expected no listing of the finished tasks on the first screen; the screen names the tasks kite, tern, wren in 2 row(s) and names no task outside the area: 14: in progress: 20260101000104_tern-task tern | 15: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: a selection over the area stays put and copies it [l pointer drag over the area selected the tasks kite, tern, wren; after the pointer moved over the screen the terminal still owned the selection: True and it still held it unchanged; the copy holds 'p folder) release: unknown state: ready for the next message in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite']
PASS work movement: the same area now names the new task in progress, the task that has just finished and the next queued task with their counts [task finished and the next queued task started while the session stayed open; expected kite, lark, tern, with 4 completed and 2 still queued; the area names kite, lark, tern and states the numbers 2, 20260101000104, 20260101000105, 20260101000106, 4: 28: in progress: 20260101000105_kite-task kite | 29: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS work movement: the area moved in place without a new line per change or a reprinted history block [expected the area in the same place, its 2 row(s) holding the moved work and nothing of the finished history; the rows naming a task sat at [-3, -2] before the work moved and [-3, -2] after it, and the screen names the tasks kite, lark, tern: 28: in progress: 20260101000105_kite-task kite | 29: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS work state: a session on another project names that project's task in progress, last completed task and next queued task with their counts [expected finch, plover, snipe, with 1 completed and 1 still queued, for 'terminal e2e second'; the area names finch, plover, snipe and states the numbers 1, 20260101000201, 20260101000202, 20260101000203: 14: in progress: 20260101000202_finch-task finch | 15: completed 1, last: 20260101000201_plover-task plover · queued 1, next: 20260101000203_snipe-task sn…]
PASS work state: the session of the other project names no task or count of the first project [expected no task and none of the counts 3 of 'terminal e2e'; the screen of 'terminal e2e second' names no task of the other project and states the numbers 1, 20260101000201, 20260101000202, 20260101000203: 14: in progress: 20260101000202_finch-task finch | 15: completed 1, last: 20260101000201_plover-task plover · queued 1, next: 20260101000203_snipe-task sn…]
PASS work state: a session with no project selected states plainly that none is selected [pha.4 | ── state ─────────────────────────────────────────────────── | project: none (neither the startup folder nor the engine names a project) | state: ready for the next message | ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ | │ forgel> │ | └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS work state: a session with no project selected names no task of any project [expected no task on the screen of the session with no project; 0 row(s) name a task of a fixture project: no such row]
PASS multi-line input: the message is written over the rows of the input window before it is sent [expected the 49-character message over 3 rows of the input window exactly as typed, with nothing added or lost: 0: Summarize the fixture | 1: in two lines | 2: for the owner.; the window held: 0: Summarize the fixture | 1: in two lines | 2: for the owner.]
PASS multi-line input: a message of several lines reaches the engine whole [ase: unknown state: ready for the next message in progress: 20260101000105_kite-task kite completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS editing: text is corrected in place inside the line and arrives exactly as edited [ase: unknown state: ready for the next message in progress: 20260101000105_kite-task kite completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS editing: a message written over several lines is edited on more than one line and arrives whole [ase: unknown state: ready for the next message in progress: 20260101000105_kite-task kite completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS client terminal e2e is green

```
