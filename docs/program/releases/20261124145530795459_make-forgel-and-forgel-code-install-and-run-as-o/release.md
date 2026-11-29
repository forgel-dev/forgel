# Release 20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o

- Project: `forgel-1d2bf685`
- Request: Make Forgel and Forgel Code install and run as one working pair: give the engine `forgel` its own installer, add a mode of the Forgel Code installer that installs both binaries together (offered by default in the README, idempotent — when the engine is already present it compares versions and installs only a strictly newer one), and introduce a declared minimum supported engine version for Forgel Code, checked at startup, so a missing or too-old engine produces a clear actionable message instead of `engine forgel: executable not found: forgel`.
- Class: minor
- Status: partial
- Finalized: 2026-11-29T21:41:06+00:00

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
| `main` | python | — | 0.1.0 | — | — | — | uncommitted changes: docs/program/releases/20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o/audit.md, docs/program/releases/20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o/plan.md, docs/program/releases/20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o/release.json |
| `code` | python | 0.2.0 | 0.3.0 | v0.3.0 | 2d53242eb6f9801e56320913d0e15b1376ed3137 | https://github.com/forgel-dev/code/releases/tag/v0.3.0 | — |
