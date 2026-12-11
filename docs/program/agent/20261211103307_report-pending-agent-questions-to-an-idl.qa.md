# Task QA: Report pending agent questions to an idle session and hand the owner's recorded answer to the asking agent

- Task: `20261211103307_report-pending-agent-questions-to-an-idl`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-11T13:48:14+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=question_pick,question_typed,question_multi,question_list env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-nhp4bxhq/client/bin/forgel-code, which reports forgel-code 0.8.0-alpha.5 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.8.0-alpha.5' and the engine running in this stack reports '0.6.0-alpha.2']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-71e19870", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-71e19870) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-71e19870", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-71e19870', expected 'terminal-e2e-71e19870']
PASS session: the installed client draws its prompt on the terminal [0.8.0-alpha.5 Engine 0.6.0-alpha.2 ── state ─────────────────────────────────────────────────── project: terminal-e2e-71e19870 (from the startup folder) state: ready for the next message ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS question: the engine holds the single-select question for the asking agent [expected the question 'Which marker should the fixture summary carry?' to be pending for 'planner'; the pending questions are q-7c71a9f71ef2]
PASS question: a single-select question shows its text, every option's label and description and offers an answer [carry? ❯ amber — the warm amber marker basalt — the cool basalt marker cedar — the green cedar marker your own answer: (type it here) ↑/↓ choose · enter confirm · esc leave it unanswered ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS question: picking an option delivers exactly that option, with its label and description, to the asking agent [expected the answer to 'Which marker should the fixture summary carry?' to be {'label': 'basalt', 'description': 'the cool basalt marker'}; the record holds 'answered' with the choices [{'label': 'basalt', 'description': 'the cool basalt marker'}] and the text '']
PASS question: the picked answer reaches the asking agent [expected the answer to question 'q-7c71a9f71ef2' to be waiting for the agent that asked it; 1 answer(s) wait: q-7c71a9f71ef2]
PASS question: the asking agent receives the answer exactly once [expected the answer to be handed to the agent; the record holds {'choices': [{'label': 'basalt', 'description': 'the cool basalt marker'}], 'text': '', 'own_text': False, 'declined': False, 'at': '2026-12-11T13:48:00.963549+00:00', 'actor': 'owner', 'delivery': ['q-7c71a9f71ef2'], 'delivered_at': '2026-12-11T13:48:01.050285+00:00'}]
PASS question: the answered question stops being shown as waiting and the session is usable again [ase: unknown state: ready for the next message in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS question: a single-select question offers a free-text answer beside its ready-made options [ords? ❯ with the identity — open with the product identity with the work — open with the running work your own answer: (type it here) ↑/↓ choose · enter confirm · esc leave it unanswered ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS question: typing the owner's own words delivers exactly that text and no predefined option [expected the answer to 'How should the summary open, in your own words?' to be the typed text 'Open with the sentence the owner typed.' and no option; the record holds the choices none and the text 'Open with the sentence the owner typed.']
PASS question: the typed answer reaches the asking agent [expected the answer to question 'q-0fd0ff447736' to be waiting for the agent that asked it; 1 answer(s) wait: q-0fd0ff447736]
PASS question: the typed answer is the one handed to the agent [expected the handed answer to carry 'Open with the sentence the owner typed.'; the record holds {'choices': [], 'text': 'Open with the sentence the owner typed.', 'own_text': True, 'declined': False, 'at': '2026-12-11T13:48:04.252022+00:00', 'actor': 'owner', 'delivery': ['q-0fd0ff447736'], 'delivered_at': '2026-12-11T13:48:04.352774+00:00'}]
PASS question: a multi-select question shows a checkbox option with its label and description and its own free-text form [rview — the whole repository [ ] module — the greeting module [ ] notes — the fixture notes your own answer: (type it here) ↑/↓ move · tab check · enter confirm · esc leave it unanswered ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS question: a multi-select answer delivers exactly the checked options with the typed answer and nothing else [expected the checked options ['overview', 'notes'] together with "Mention the owner's decision too."; the record holds the choices ['overview', 'notes'] and the text "Mention the owner's decision too."]
PASS question: the multi-select answer reaches the asking agent [expected the answer to question 'q-bc0d3b321e23' to be waiting for the agent that asked it; 1 answer(s) wait: q-bc0d3b321e23]
PASS question: the agent receives the combination the owner gave [e owner's decision too."; the record holds {'choices': [{'label': 'overview', 'description': 'the whole repository'}, {'label': 'notes', 'description': 'the fixture notes'}], 'text': "Mention the owner's decision too.", 'own_text': True, 'declined': False, 'at': '2026-12-11T13:48:07.353905+00:00', 'actor': 'owner', 'delivery': ['q-bc0d3b321e23'], 'delivered_at': '2026-12-11T13:48:07.414503+00:00'}]
PASS questions: several pending questions are presented together as one list [ta — the beta order your own answer: (type it here) Which order should the third list answer be? third-alpha — the alpha order third-beta — the beta order your own answer: (type it here) ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS questions: the list marks which question is being answered and how many remain after it [ta — the beta order your own answer: (type it here) Which order should the third list answer be? third-alpha — the alpha order third-beta — the beta order your own answer: (type it here) ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS questions: every answer is attributed to the question it answers and no answer is applied to another question [ase: unknown state: ready for the next message in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS questions: the asking agent receives every answer, and only after all of them are settled [expected no question to stay pending and the answers q-083217ebc865, q-67aace65e9cd, q-944eaf593229 to wait for the agent together; 0 question(s) stay pending and the waiting answers are q-083217ebc865, q-944eaf593229, q-67aace65e9cd]
PASS questions: the agent's received answers are exactly the answers the owner gave [tor': 'owner', 'delivery': ['q-944eaf593229', 'q-67aace65e9cd'], 'delivered_at': '2026-12-11T13:48:10.191213+00:00'}, q-67aace65e9cd={'choices': [{'label': 'third-alpha', 'description': 'the alpha order'}], 'text': '', 'own_text': False, 'declined': False, 'at': '2026-12-11T13:48:10.001373+00:00', 'actor': 'owner', 'delivery': ['q-67aace65e9cd'], 'delivered_at': '2026-12-11T13:48:10.191213+00:00'}]
PASS client terminal e2e is green
$ python3 -m unittest tests.test_questions
# cwd: /Users/okalistratov/Documents/sites/metaharness
...............................
----------------------------------------------------------------------
Ran 31 tests in 3.785s

OK

```
