# Escalated changes

- Task: `20261220111927_verify-the-daemon-api-contract-and-test-`
- Title: Verify the daemon API contract and test-progress reporting in a real end-to-end run

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `.env.deploy.example` | Unrelated change removing legacy Telegram settings; belongs to the legacy Telegram bot removal work, not this daemon API verification task. |
| `src/forgel/agent.py` | Unrelated change to .env.*.example visibility handling; not required for the daemon API end-to-end verification. |
| `src/forgel/git_ops.py` | Unrelated change to .env.*.example secret filtering; not required for the daemon API end-to-end verification. |
| `tests/test_agent.py` | Test for the unrelated .env.*.example visibility change; not part of this verification task. |
| `tests/test_coding_agent.py` | Test for the unrelated .env.deploy.example handling change; not part of this verification task. |
| `tests/test_git_ops.py` | Test for the unrelated .env.*.example secret-filtering change; not part of this verification task. |
