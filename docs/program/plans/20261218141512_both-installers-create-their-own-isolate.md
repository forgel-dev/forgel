# Plan: Both installers create their own isolated virtual environment, install every runtime dependency there (including the GitHub integration and token counting) and switch all installed executables and launchers — engine, client and daemon — to it, so nothing relies on system Python or globally installed packages; install and update are one self-contained action with no manual pip/venv steps that works immediately after install, including from a newly started terminal, and a running daemon is restarted on the newly installed copy.

- Plan: `20261218141512_both-installers-create-their-own-isolate`
- Project: `forgel-1d2bf685`
- Created: 2026-12-18T14:37:01+00:00
- Tasks: 4

## Notes

Owner decisions that settle this plan have both been recorded; both are cited here so neither is re-asked or re-resolved by assumption. Recorded question q-8399274988fb (asked by planner) and the owner's recorded answer 'Start a daemon, lifecycle stays direct': a forwarded command always runs inside the daemon's loop, and when none is running the engine starts one first and the command completes through it, while starting, stopping and reporting on the daemon process itself remain direct CLI operations because they control the loop rather than being served by it. That recorded answer, together with the recorded decision D-109 (all command processing lives inside one loop in the daemon while the CLI only forwards) and D-106 (the client installer expects daemon status and stop operations that the real engine does not implement), drives this plan; nothing here is a planner assumption. The recorded question q-f651bc460810 and the owner's recorded answer 'Only what is already recorded (fall back when unrecorded)' settle the selection-agent ranking criteria for the later next-release selection work and are not touched by this plan.

Per the release requirements review the two layer-split tasks are merged: D-109 is one change - the daemon executes every non-lifecycle command in its single loop and the CLI only forwards and relays, with the per-command parity proof in the same task - so no intermediate task can pass while the requested command surface is unchanged. The end-to-end task now compares each operation's outcome against the documented or recorded outcome of the previous direct path (the baseline the forwarding task captures), because the delivered release leaves no live directly processed path to compare against, and it declares only the named scenarios it adds or changes inside the declared commands rather than whole commands. This plan delivers Release 1 of the current sizing only; Release 2 (user-message preemption and chat-agent routing) stays on the roadmap and is not planned here. All work is in the engine repository; the client already calls these commands and is not changed. Order: the missing daemon status and stop operations first (fixes the shipped installer), then the merged daemon-loop execution with CLI forwarding, then the real end-to-end run, then a text-only documentation task judged by review.

## Release review findings

task 2 [coverage]: The recorded request requires that the shipped client installer itself be proven against the real engine, and no task delivers or verifies that. Request FR-2: "The delivered client installer and its checks work against the real engine for the daemon worker operations instead of relying on a stand-in that implements operations the engine lacks"; request Goals: "the client's checks pass against it"; request AC-7: "The client installer, run against the real installed engine, reports the worker state, stops a running worker determined to be the engine's own, and starts a worker, without failing on unknown operations"; D-106: "this is a bug to fix so the shipped installer works with the real engine". Task 0 explicitly defers it (Assumptions: "Verification of the shipped client against the installed real engine is a later step assigned by the plan"), and task 2 narrows it to engine-side capability only (Requirements: "The daemon reporting, stopping and starting capabilities the delivered client installation relies on work against the real installed engine"; Risks: "The expectations of the delivered installation live with the client; this task verifies only the engine's side"). The declared scenario daemon_command_surface drives the engine from a terminal session and never runs the shipped installer or its installation checks, so tasks 0-2 can pass while the installer fails on the exact operations and result shape it calls. The plan needs a task whose real end-to-end verification runs the shipped client installer and its checks against the real installed engine (the client repositories being an integral part of the product stack, not an external dependency), or an explicit owner decision narrowing that recorded scenario.

## Release review

The release review found the set sufficient. Covered requirements: 8.

## Repositories

- none

## Backlog

1. `20261218143701_add-daemon-worker-status-and-stop-operat` Add daemon worker status and stop operations to the engine
   - repo: main
   - spec: `docs/program/specs/20261218143701_add-daemon-worker-status-and-stop-operat.md`
   - summary: The engine can report whether a background daemon worker is running and stop it reliably, including when none is running, so the shipped Forgel Code installer's expectations are met by the real engine instead of only by a stub. These are lifecycle operations performed directly by the command-line entry point, because they control the loop rather than being served by it; status gives a clear running/not-running answer and stop terminates the worker and reports the outcome. Unit tests cover both operations with and without a running worker; no documentation is changed and no test reading documentation is added.

2. `20261218143701_process-every-engine-command-inside-the-` Process every engine command inside the daemon main loop with the CLI forwarding it
   - repo: main
   - spec: `docs/program/specs/20261218143701_process-every-engine-command-inside-the-.md`
   - summary: One cohesive change delivering the single command surface: the daemon accepts and executes every non-lifecycle engine command inside its single main-loop thread, at iteration boundaries so forwarded work is serialized with background work instead of running beside it, and returns the outcome or error in the documented machine-readable envelope; the command-line entry point no longer performs a command's work itself but forwards every non-lifecycle command to the daemon, starting one first when none is running, and relays the result or error unchanged including human text, the single JSON object and exit codes. Daemon start, stop and status stay direct lifecycle operations that control the loop rather than being served by it. Tests prove for every command that it is executed by the daemon loop, that concurrent forwarded calls are processed one at a time without corrupting state, and that the relayed outcome matches the outcome the command produced when processed directly, recorded as the parity baseline; errors keep their documented envelopes and non-zero exit codes. The task declares only the named end-to-end scenarios it actually adds or changes inside the declared end-to-end commands, never a whole command that covers other scenarios.

3. `20261218143701_verify-the-daemon-single-command-surface` Verify the daemon single command surface in a real end-to-end run
   - repo: main
   - spec: `docs/program/specs/20261218143701_verify-the-daemon-single-command-surface.md`
   - summary: A declared real end-to-end scenario exercises the installed engine from a real terminal session: commands are answered by a running daemon (one is started when none runs), daemon status and stop behave as direct lifecycle operations, and machine-readable results keep their documented shape. For each operation the scenario compares the outcome obtained through the running daemon with the documented or recorded outcome of the previous direct path — the parity baseline produced by the forwarding change — and not with a live directly processed execution, which no longer exists in this release. The scenario has a deterministic, reliably verifiable outcome, resets state between scenarios, and fails on regression; the task declares that one new or changed scenario by name and no other scenario of the declared end-to-end commands, and records it in the declared end-to-end set with its justification.

4. `20261218143701_document-the-daemon-command-surface-and-` Document the daemon command surface and lifecycle operations
   - repo: main
   - spec: `docs/program/specs/20261218143701_document-the-daemon-command-surface-and-.md`
   - summary: Public engine documentation states the contract: commands are processed by the daemon's main loop, the command-line interface forwards calls and relays results, daemon start, stop and status are direct lifecycle operations, and a forwarded command starts a daemon when none is running. The text describes behavior and stable contracts only, never volatile internals. Text-only change verified by review, with no test or guard that reads a documentation file.

