# Requirement coverage 20261218040346283490_split-oversized-audit-diffs-among-reviewer-subag

- Updated by release audit round 2
- At: 2026-12-18T10:00:32+00:00

## Coverage

| Owner requirement | Tasks | Acceptance | Evidence |
|---|---|---|---|
| Split oversized audit diffs among reviewer subagents with stated chunk scopes | — | Oversized audit diffs are divided into chunks whose scope is stated, and reviewer subagents examine exactly their chunk | src/forgel/release_train.py (+486 lines); tests/test_release_train.py (+601 lines); python3 -m unittest discover -s tests -> Ran 1825 tests, OK |
| Aggregate subagent reviewer findings and re-verify every concrete finding against the full diff | — | Each concrete subagent finding is re-checked against the complete diff before the audit verdict is formed | src/forgel/release_train.py chunking/aggregation and re-verification paths; tests/test_release_train.py; unit suite green |
| Request ambiguities must be resolved through recorded owner questions and answers, checked by planning and release audit | — | Planning and release audit detect an unresolved ambiguity, record an owner question, and block on the recorded answer | src/forgel/questions.py, src/forgel/planner.py, src/forgel/release_train.py; tests/test_questions.py (+152), tests/test_planner.py (+99), tests/test_release_train.py; unit suite green |
| Paused plans surface the owner's questions in the user-facing interactive paths | — | A plan that waits for an owner answer reports the reason and the recorded questions with their options in chat, CLI and client | src/forgel/chat.py (+17), src/forgel/cli.py (+14), src/forgel/client_cli.py (+23); tests/test_console.py (+92); unit suite green |
| Remove tail truncation from QA, test and respec failure contexts so complete text reaches prompts | — | Failure context text is passed to prompts without tail truncation for QA reports, test output and specification respec failures | src/forgel/console.py (removal of _tail_text and caps on qa report, final_test_output and last_error), src/forgel/coding_agent.py (test_output no longer capped), src/forgel/task_qa.py, src/forgel/specs.py; tests/test_task_qa.py (+38), tests/test_console.py, tests/test_confined_replan.py; unit suite green |
| Long-context tests proving the tail of long failure text arrives in prompts | — | A long failure context is passed through and its final characters are present in the prompt | tests/test_task_qa.py (+38), tests/test_console.py (+92), tests/test_planner.py (+99); python3 -m unittest discover -s tests -> OK (long-context tests inside) |
| End-to-end verification of the product after the change set | — | The program e2e scenarios run on the full stack and finish green | tests/e2e/run_self_hosting_e2e.py exit 0 (self-hosting gate green: every stage once, then settled); tests/e2e/run_client_e2e.py exit 0; tests/e2e/run_session_e2e.py exit 0 |
