# Task Review: Document the daemon command surface and lifecycle operations

- Task: `20261218143701_document-the-daemon-command-surface-and-`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-18T16:49:44+00:00

## Summary

The task is a documentation-only change touching README.md, docs/engine-behaviour.md and docs/install.md, and it removes volatile detail (lease timings) and rewrites the daemon sections to describe start, status and stop as direct operations and forwarded commands as executing inside the daemon. However, the central claim it introduces — that every engine operation invoked from the command line other than the daemon lifecycle operations is executed inside the running daemon — does not match the delivered engine: the forwarding layer keeps `version`, `cost`, `chat`, `telegram`, `serve` and `live` direct in the invoking process, and the engine's own test suite asserts exactly that. The new public text therefore misstates which operations are served by the daemon and contradicts statements elsewhere in the same public documents (for example that `forgel version` writes nothing and needs no setup, and that `forgel live` holds a long-lived streaming session). The wording follows the contract as written in the specification, but as public documentation it states a behaviour the product does not have, so the accuracy requirement for a documentation task is not met.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `README.md`
- `docs/engine-behaviour.md`
- `docs/install.md`

## Requirements

- FR-1: public documentation states that every CLI operation other than daemon lifecycle operations runs inside the daemon and that the CLI only forwards and relays: pass — README.md and docs/engine-behaviour.md both state this contract explicitly.
- FR-2: documentation states the caller receives the daemon's outcome unchanged, failures reported as failures with reason, whether or not a daemon was running: pass — Stated in README engine-entry-point bullets and in docs/engine-behaviour.md 'Where a command runs'.
- FR-3: documentation states a forwarded command arriving with no daemon running starts one first and completes through it: pass — Stated in both README places and in docs/engine-behaviour.md.
- FR-4: documentation names starting, stopping and reporting on the daemon as direct operations and gives the reason: pass — README and docs/engine-behaviour.md both give the reason (they control the daemon rather than being served by it).
- FR-5: documentation states what reporting answers and what stopping ends: pass — Status answers whether a daemon runs and which installed engine copy it runs from; stop ends the engine's own daemon so one serves the project.
- FR-6: no public engine document still presents starting a daemon as its only operation: pass — The earlier '--ensure ... Forgel Code asks for it' phrasing and the lock/heartbeat-only description were replaced; the command list now shows --ensure|--status|--stop.
- FR-7: text is behaviour and stable contracts only, free of volatile internals: pass — The five-minute heartbeat and ten-minute stale window were removed from README; no timings, bounds or local-environment specifics were added.
- FR-8: every public engine document stating the daemon command surface agrees, with no contradiction and no leftover earlier statement: fail — The new blanket statement in README.md and docs/engine-behaviour.md contradicts the delivered engine and the rest of the same documents: src/forgel/forwarding.py keeps `version`, `cost`, `chat`, `telegram`, `serve` and `live` direct, while README and docs/install.md say `forgel version` writes nothing and needs no setup, and README describes `forgel live` as an open streaming session.
- FR-9: a reader of the public documentation alone can determine which operations are direct, which are served by the daemon, what a caller receives and what happens with no daemon running: fail — The reader is told only daemon lifecycle operations stay direct, so operations the engine in fact carries out directly (version, cost, chat, telegram, serve, live) are documented as served by the daemon; the documented answer is wrong for those operations.
- FR-10: the change is documentation text only: pass — The attributed commit changes only README.md, docs/engine-behaviour.md and docs/install.md; no code, arguments or outputs changed.

## Blocking

- README.md and docs/engine-behaviour.md state that every engine operation invoked from the command line other than the daemon lifecycle operations is executed inside the running daemon, but the shipped engine (src/forgel/forwarding.py DIRECT_COMMANDS and tests/test_command_forwarding.py DIRECT_OPERATIONS) keeps `version`, `cost`, `chat`, `telegram`, `serve` and `live` direct in the invoking process. The public documentation therefore contracts for a behaviour the product does not deliver and contradicts the same documents' own statements that `forgel version` writes nothing and needs no setup and that `forgel live` holds a long-lived streaming session.

## Test Removals

- none


