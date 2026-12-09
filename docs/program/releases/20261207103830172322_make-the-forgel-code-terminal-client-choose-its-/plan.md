# Release plan 20261207103830172322_make-the-forgel-code-terminal-client-choose-its-

- Project: `forgel-1d2bf685`
- Request: Make the Forgel Code terminal client choose its active project automatically from the working folder or inherit the engine's current project, show live progress of the running task or release while work happens, and make Up/Down navigation reach the ends of long wrapped input lines
- Class: minor
- Status: running
- Created: 2026-12-07T11:11:52+00:00
- Plan: `20261207103924_make-the-forgel-code-terminal-client-cho`

## Request

Make the Forgel Code terminal client choose its active project automatically from the working folder or inherit the engine's current project, show live progress of the running task or release while work happens, and make Up/Down navigation reach the ends of long wrapped input lines

## Repositories

- `code` — pending, preset python, base 0.6.0, planned 0.7.0
- `main` — pending, preset python, base 0.4.0, planned 0.5.0

## Tasks

- `20261207111152_move-the-caret-across-wrapped-long-lines` — Move the caret across wrapped long lines with Up and Down (code, done)
- `20261207111152_prove-all-four-behaviours-in-a-real-term` — Prove all four behaviours in a real terminal session (main, done)
- `20261207111152_report-the-active-project-and-the-projec` — Report the active project and the project that owns a folder from the engine (main, done)
- `20261207111152_resolve-the-client-s-active-project-auto` — Resolve the client's active project automatically at startup (code, done)
- `20261207111152_show-the-running-work-and-its-progress-l` — Show the running work and its progress live in the client (code, done)
- `20261207111152_stream-the-live-progress-of-the-running-` — Stream the live progress of the running task and release from the engine (main, done)
- `20261207235245_make-the-test-suite-terminate-and-the-re` — Make the test suite terminate and the real-terminal run able to drive a terminal (main, done)
- `20261208111733_end-a-decision-when-the-model-client-can` — End a decision when the model client cannot answer (main, done)
- `20261208193411_make-an-engine-pause-hold-only-the-task-` — Make an engine pause hold only the task it pauses (main, done)
- `20261208205852_stop-the-pipeline-from-repeating-itself-` — Stop the pipeline from repeating itself at the approval gate (main, done)
- `20261208232442_make-the-installer-s-fresh-login-shell-p` — Make the installer's fresh-login-shell PATH check complete and pass (main, done)
- `20261209140432_release-audit-escalated-files-outside-a-` — Release audit: Escalated files outside a task's change set are routed to the task whose recorde (main, done)
- `20261209140432_release-audit-the-unit-suite-command-pyt` — Release audit: the unit suite command 'python3 -m unittest discover -s tests' exited 1: l-code\ (main, done)
- `20261209140835_make-the-client-installer-s-fresh-login-` — Make the client installer's fresh-login-shell check wait for and report the shell's own answer (code, done)
- `20261209161049_release-audit-starting-the-client-in-a-f` — Release audit: Starting the client in a folder that lies in no repository attached to a project (main, pending)
- `20261209161049_release-audit-the-program-e2e-command-en` — Release audit: the program e2e command 'env PYTHONPATH=src python tests/e2e/run_client_terminal (main, pending)

## Audit

- Rounds: 2
- Verdict: fail
- Report: `docs/program/releases/20261207103830172322_make-the-forgel-code-terminal-client-choose-its-/audit.md`
