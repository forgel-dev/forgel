# Task QA: Report pending agent questions to an idle session and hand the owner's recorded answer to the asking agent

- Task: `20261211103307_report-pending-agent-questions-to-an-idl`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2026-12-11T10:55:31+00:00

## Checks

- environment e2e: fail (exit 1) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=question_pick,question_typed,question_multi,question_list env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-gh88k5oh/client/bin/forgel-code, which reports forgel-code 0.8.0-alpha.5 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.8.0-alpha.5' and the engine running in this stack reports '0.6.0-alpha.2']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-e6056026", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-e6056026) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-e6056026", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-e6056026', expected 'terminal-e2e-e6056026']
PASS session: the installed client draws its prompt on the terminal [0.8.0-alpha.5 Engine 0.6.0-alpha.2 ── state ─────────────────────────────────────────────────── project: terminal-e2e-e6056026 (from the startup folder) state: ready for the next message ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS question: the engine holds the single-select question for the asking agent [expected the question 'Which marker should the fixture summary carry?' to be pending for 'planner'; the pending questions are q-0fc50fc3e97b]
FAIL question: a single-select question shows its text, every option's label and description and offers an answer [ase: unknown state: ready for the next message in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
FAIL question: picking an option delivers exactly that option, with its label and description, to the asking agent [expected the answer to 'Which marker should the fixture summary carry?' to be {'label': 'basalt', 'description': 'the cool basalt marker'}; the record holds 'pending' with the choices none and the text '']
FAIL question: the picked answer reaches the asking agent [expected the answer to question 'q-0fc50fc3e97b' to be waiting for the agent that asked it; 0 answer(s) wait: none]
FAIL question: the asking agent receives the answer exactly once [expected the answer to be handed to the agent; the record holds None]
PASS question: the answered question leaves the screen and the session is usable again [ase: unknown state: ready for the next message in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
FAIL question: a single-select question offers a free-text answer beside its ready-made options [ase: unknown state: ready for the next message in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
FAIL question: typing the owner's own words delivers exactly that text and no predefined option [expected the answer to 'How should the summary open, in your own words?' to be the typed text 'Open with the sentence the owner typed.' and no option; the record holds the choices none and the text '']
FAIL question: the typed answer reaches the asking agent [expected the answer to question 'q-5a2ee406ba79' to be waiting for the agent that asked it; 0 answer(s) wait: none]
FAIL question: the typed answer is the one handed to the agent [expected the handed answer to carry 'Open with the sentence the owner typed.'; the record holds None]
FAIL question: a multi-select question shows a checkbox option with its label and description and its own free-text form [ase: unknown state: ready for the next message in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
FAIL question: a multi-select answer delivers exactly the checked options with the typed answer and nothing else [expected the checked options ['overview', 'notes'] together with "Mention the owner's decision too."; the record holds the choices [] and the text '']
FAIL question: the multi-select answer reaches the asking agent [expected the answer to question 'q-669524a75b54' to be waiting for the agent that asked it; 0 answer(s) wait: none]
FAIL question: the agent receives the combination the owner gave [expected the handed answer to carry the checked options and "Mention the owner's decision too."; the record holds None]
FAIL questions: several pending questions are presented together as one list [ase: unknown state: ready for the next message in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
FAIL questions: the list marks which question is being answered and how many remain after it [ase: unknown state: ready for the next message in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
FAIL questions: every answer is attributed to the question it answers and no answer is applied to another question [ase: unknown state: ready for the next message in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
FAIL questions: the asking agent receives every answer, and only after all of them are settled [expected no question to stay pending and the answers q-134a13529e20, q-71bb9dc51cb0, q-7dc37b9dd99d to wait for the agent together; 6 question(s) stay pending and the waiting answers are none]
FAIL questions: the agent's received answers are exactly the answers the owner gave [expected every answer to be handed to the agent; the records hold q-134a13529e20=None, q-7dc37b9dd99d=None, q-71bb9dc51cb0=None]
FAIL client terminal e2e is red: question: a single-select question shows its text, every option's label and description and offers an answer, question: picking an option delivers exactly that option, with its label and description, to the asking agent, question: the picked answer reaches the asking agent, question: the asking agent receives the answer exactly once, question: a single-select question offers a free-text answer beside its ready-made options, question: typing the owner's own words delivers exactly that text and no predefined option, question: the typed answer reaches the asking agent, question: the typed answer is the one handed to the agent, question: a multi-select question shows a checkbox option with its label and description and its own free-text form, question: a multi-select answer delivers exactly the checked options with the typed answer and nothing else, question: the multi-select answer reaches the asking agent, question: the agent receives the combination the owner gave, questions: several pending questions are presented together as one list, questions: the list marks which question is being answered and how many remain after it, questions: every answer is attributed to the question it answers and no answer is applied to another question, questions: the asking agent receives every answer, and only after all of them are settled, questions: the agent's received answers are exactly the answers the owner gave
$ python3 -m unittest tests.test_questions
# cwd: /Users/okalistratov/Documents/sites/metaharness
...............................
----------------------------------------------------------------------
Ran 31 tests in 3.777s

OK

```
