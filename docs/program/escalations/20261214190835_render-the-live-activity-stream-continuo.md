# Escalated changes

- Task: `20261214190835_render-the-live-activity-stream-continuo`
- Title: Render the live activity stream continuously in the client

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `tests/test_release_audit_session.py` | Unrelated to rendering the live activity stream: it adjusts a test helper to skip the in-flight action indicator row, which belongs to the separate in-flight indicator task of this release. |
