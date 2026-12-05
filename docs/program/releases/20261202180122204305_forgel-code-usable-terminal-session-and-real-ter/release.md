# Release 20261202180122204305_forgel-code-usable-terminal-session-and-real-ter

- Project: `forgel-1d2bf685`
- Request: The owner reports that the released Forgel Code client cannot be used in practice: almost any terminal action (scrolling, selecting text) makes the status message print again, a mouse selection immediately disappears so text cannot be copied, and typed characters appear with a visible delay of roughly half a second. The owner suspects the interactive behaviour was never exercised in a real terminal and asks for a full end-to-end verification that drives the real client in a real terminal (container-based or equivalent) through the main usage scenarios: typing text, entering commands, scrolling, selecting and copying, and the different answer formats such as diffs and markdown. The request is to make the client behave like a normal terminal application and to prove it with real-terminal end-to-end verification that fails when these basic behaviours regress.
- Class: minor
- Status: released
- Finalized: 2026-12-05T16:37:07+00:00

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
| `code` | python | 0.4.0 | 0.5.0 | v0.5.0 | 77842ebe2176abde83f7c682a0de39189491b016 | https://github.com/forgel-dev/code/releases/tag/v0.5.0 | — |
| `main` | python | 0.2.0 | 0.3.0 | v0.3.0 | 12fd6006c784f996e027935104955bf315ea78a9 | https://github.com/forgel-dev/forgel/releases/tag/v0.3.0 | — |
