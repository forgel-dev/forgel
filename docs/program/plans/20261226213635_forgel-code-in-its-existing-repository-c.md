# Plan: Forgel Code in its existing repository `code` stops calling the engine CLI as a subprocess and parsing its output, and performs all client operations through the Python SDK over the daemon HTTP REST API while keeping the user-visible behaviour unchanged: messages, streaming replies, agent questions and answers, request interruption, project handling, slash commands with suggestions, and the terminal interface. Forgel Code can additionally connect to a remote daemon by an explicit address and access token. The Forgel Code installer ships the SDK. The SDK does not pull in the engine, and the engine CLI remains the engine's own interface. Unit tests and the real-terminal end-to-end verification are updated to prove the same behaviour on the new path.

- Plan: `20261226213635_forgel-code-in-its-existing-repository-c`
- Project: `forgel-1d2bf685`
- Created: 2026-12-26T22:37:42+00:00
- Tasks: 7

## Notes

Owner decisions on your questions (binding):
{
  "question": "q-f651bc460810",
  "agent": "planner",
  "prompt": "By what signals should the selection agent judge the three ranking criteria — dependency, direct continuation of the previous work, and importance of the affected functionality — when several candidates exist?",
  "multi_select": false,
  "declined": false,
  "choices": [
    {
      "label": "Only what is already recorded (fall back when unrecorded)",
      "description": "The criteria use only the dependencies, continuation and importance information that releases and roadmap entries already carry. A criterion that cannot be evaluated from that recorded information does not decide, and the next criterion in the order decides; if none applies, the existing queue order decides."
    }
  ],
  "text": "",
  "own_text": false
}

{
  "question": "q-24b0d1eda298",
  "agent": "planner",
  "prompt": "After the switch, Forgel Code performs every client operation through the SDK over the daemon HTTP API. Two things sit outside the daemon API and the SDK: starting a local daemon when none is running, and obtaining the engine version that the startup block shows (the daemon API reports only its protocol version and instance identity). May the client still run the engine binary for these two direct engine operations, or must it never run the engine binary at all?",
  "multi_select": false,
  "declined": false,
  "choices": [
    {
      "label": "Engine binary stays for life-cycle and version only",
      "description": "The client may run the engine's direct life-cycle command to start a local daemon when none is running, and read the engine's version report for the startup block; every client operation goes through the SDK over the HTTP API and nothing else uses the engine command line."
    }
  ],
  "text": "",
  "own_text": false
}

For every ambiguity these answers settle, cite the recorded question and the owner's own recorded answer in the plan notes; never present such a resolution as your own assumption. Do not ask these questions again.

This release covers the first roadmap entry, "Forgel Code rewritten on the Python SDK for the HTTP REST daemon API", and needs no new repository: it changes the existing `code` client and the existing real-terminal end-to-end run in `main`. The SDK repository `sdk` needs no work — its already released surface (every daemon operation with structured results and structured errors, streamed output of a running request with answer input, the live work-event feed with reconnection and snapshot, request interruption, local automatic access with an auto-issued local credential, remote access by explicit https address and token, protocol version checking and incompatibility errors, dependency-free offline packaging) is exactly what the client requires; this was verified in the SDK repository. The client repository now depends on the existing SDK repository, while the SDK still never pulls in the engine. The recurring question of whether Forgel Code may run the engine binary at all was settled by the recorded owner question q-24b0d1eda298: the owner answered "Engine binary stays for life-cycle and version only" — the client may run the engine's direct life-cycle command for the local daemon's life cycle (starting a local daemon when none is running, stopping it and reporting its state) and read the engine's version report for the startup block, and every client operation goes through the SDK over the HTTP API with nothing else using the engine command line; tasks 1, 2 and 5 carry that same boundary. The recorded answers q-136e7a969092 (loopback HTTP with an auto-issued per-user local credential) and q-054640e167b9 (network access only behind a TLS-terminating reverse proxy) settle that same-machine access needs no configuration and that a remote target is an explicit protected https address plus an access token, which task 3 and task 7 rely on. Assumption recorded here: the owner supplies the remote address and token as explicit settings of the client invocation, in line with the client's existing explicit engine-path setting; the exact form is a reversible detail for the requirements writer. Ordering: the client's operation channel first, then the streamed reply, questions, interruption and live progress on that same channel, then the remote target, then the installer that ships the SDK, then the client's documentation; the two tasks in `main` come last because the declared real-terminal end-to-end run lives in `main`'s end-to-end folder, its installation step must install both the client and the real SDK once the installer ships the SDK, and the remote-daemon scenario extends that same run. Client tasks are proven by their repository's unit tests plus review (the client's own end-to-end surface is the run in `main`), and the two `main` tasks prove the real user experience in the real terminal.

## Release review findings

task 0 [coverage]: The owner requirement that the client's messages keep working on the new path — i.e. that the text the owner types is submitted to the daemon and starts the request through the SDK — is delivered by no task. Correction: give that operation to one of the two client tasks and state it there as a requirement and an acceptance criterion (the message the owner types reaches the daemon through the SDK, starts the request there, and the client neither starts the engine nor reads engine output for it); the non-goal text in both tasks must stop contradicting each other.

## Release review findings

task 5 [completeness]: The set leaves an identified piece of work in `main` unowned — the scripted client gate that asserts the older command-line contract between client and engine. Correction: give that gate's update to one of the two `main` tasks, with the scenario/command it affects named in that task's e2e list, or record that the gate is unaffected and remove the contradiction between the risk and the non-goal.; task 0 [defect]: Task 0's specification lists "User decisions: - none". Correction: cite the recorded question and the owner's own recorded answer in task 0's User decisions (the engine binary stays for the daemon's life-cycle operations and the engine version report only, and nothing else uses the engine command line).

## Release review findings

task 4 [contradiction]: Task 4 narrowed the engine command line's use by the client to starting a local daemon and obtaining the engine version only. Correction: restate task 4's R9, AC9 and outcome so the documentation records the engine's command line as used by the client for the local daemon's life cycle (starting a local daemon when none is running, and stopping it or reporting its state — which the client's installation and update flow uses) and for the engine version report, and nothing else; task 0 [contradiction]: Task 0 stated the engine version gate unconditionally, opposing task 2's remote-target rule. Correction: scope task 0's engine-version requirement and acceptance to the same-machine run, leaving a remote run to task 2's protocol-version rule.

## Release review findings

task 0 [contradiction]: Task 0 stated the engine-executable boundary in mutually exclusive ways. Correction: restate task 0's outcome and that requirement so the engine executable serves the local daemon's life cycle (starting a local daemon when none is running, stopping it and reporting its state, as the installation and update flow uses) and the engine's own version report, and nothing else; task 0 [contradiction]: Task 0's requirement and acceptance asserted "installing the client provides the SDK", which the task leaves to the installer task. Correction: restate the requirement and acceptance criterion to what this task delivers — the client declares the SDK as its one new runtime requirement, adds no other third-party runtime requirement and contains no engine code — and leave "installing the client provides the SDK" to the installer task's own acceptance.

## Release review findings

task 0 [contradiction]: Task 0's Summary still stated the narrow two-item boundary. Correction: restated below to name the local daemon's whole life cycle — starting a local daemon when none is running, stopping it and reporting its state — plus the engine's own version report, and nothing else, matching R6, R11, AC6 and the recorded owner answer.; task 2 [contradiction]: Task 2's Assumptions narrowed the engine boundary to two uses. Correction: restated below without the exclusive two-item claim — the startup block still takes the engine version from the engine's own version report, while the client's other use of the engine binary is the local daemon's life cycle (starting it when none runs, stopping it and reporting its state); task 4 [contradiction]: Task 4's Summary still claimed the narrower boundary. Correction: restated below so the documented engine command line covers the local daemon's whole life cycle — starting a local daemon when none is running, stopping it and reporting its state — and the engine version report, and nothing else.

## Release review findings

task 6 [contradiction]: Task 6 forbids every local engine process during the remote session, while task 2 requires the engine's own version report on a remote run. Task 6 requirement 6 states "no local daemon and no local engine process is started for the session" and acceptance 5 states "No local daemon and no local engine process is started while the remote session runs" (and acceptance 11 repeats it for refused attempts). Task 2 requirement states the opposite for a remote run: "the engine's version report for the startup identity is the only direct use of the engine" with a remote target, and "the startup identity block still shows the logo, the client version and the engine version, where that engine version is the one the engine's own version report names when it can be read"; the recorded owner answer q-24b0d1eda298 keeps the engine version report for the startup block. Since the scenario's own engine is installed locally, a correct client reads its version report at startup, so the acceptance as written goes red on a correct client. Correction: restate task 6 requirement 6, requirement 12, acceptance 5 and acceptance 11 so that what is forbidden for a remote target is the local daemon and the engine's life-cycle operations or any local engine work serving the session, while the engine's own version report for the startup identity (q-24b0d1eda298, task 2) stays permitted.; task 6 [defect]: Task 6 lists "User decisions: - none", although its requirements restate binding recorded owner answers and decisions: remote access only behind a TLS-terminating reverse proxy with an explicit address and token (recorded owner answer q-054640e167b9, which requirement 5 and acceptance 4 encode: "the daemon itself terminates no encrypted connection"), the engine binary's boundary (recorded owner answer q-24b0d1eda298, encoded in "no local daemon and no local engine process is started" / "no local access record"), and the mandatory, non-stubbed real-terminal verification with deterministic outcomes and full reset (D-019, D-020, D-051, D-071, D-122, D-142). Correction: cite those recorded questions with the owner's own recorded answers and those decisions in task 6's User decisions, as the sibling real-terminal task does, instead of "none".

## Release review

The release review found the set sufficient. Covered requirements: 14.

## Repositories

- none

## Backlog

1. `20261226223742_perform-every-client-operation-over-the-` Perform every client operation over the daemon HTTP API through the SDK
   - repo: code
   - spec: `docs/program/specs/20261226223742_perform-every-client-operation-over-the-.md`
   - summary: The installed Forgel Code client stops starting the engine command line for its work and stops reading its printed output: status, task list and task detail, task decisions (accept, send back, retry), plan, pause and resume, project list, session selection and history, folder-to-project resolution and forwarded slash commands all reach a running daemon through the Python SDK over the HTTP REST API and produce the results and the clear, structured failures the owner saw before. The engine binary is kept only for the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state, as the client's own installation and update flow uses — and for the engine's own version report, and nothing else, so a same-machine caller still needs no separate start step and an unavailable daemon is handled as before. The client's unit tests are rebuilt to prove the same behaviour through the SDK path instead of a stand-in engine command line, without dropping or weakening any existing behaviour coverage.

2. `20261226223742_stream-replies-agent-questions-interrupt` Stream replies, agent questions, interruption and live progress through the SDK
   - repo: code
   - spec: `docs/program/specs/20261226223742_stream-replies-agent-questions-interrupt.md`
   - summary: While a request runs, the client shows the answer text as it arrives, the agent's questions with their offered options and free-text and multi-select answers, the owner's interruption of the running request and the live progress of the work, all delivered by the SDK's streaming output, answer input and live work-event feed instead of an engine process whose output is parsed. Everything the owner sees in the terminal stays as it is today — partial text, in-flight display, questions and their answers, interruption and the outcome it leaves, progress of the running work, and the same reporting when a stream fails or ends early. Unit tests prove these behaviours on the new channel without removing any existing coverage.

3. `20261226223742_connect-the-client-to-a-remote-daemon-by` Connect the client to a remote daemon by explicit address and access token
   - repo: code
   - spec: `docs/program/specs/20261226223742_connect-the-client-to-a-remote-daemon-by.md`
   - summary: Forgel Code can be pointed at a daemon on another machine by an explicit protected address and access token and performs the same operations there, while a same-machine start with no address still reaches the local daemon with nothing configured by the owner. A remote target missing either its address or its token, or given an unusable one, fails with a message naming what is missing before anything is started locally, and a remote target never starts a local daemon. Refusals and failures from the daemon — a wrong or revoked token, an unprotected channel, an unreachable daemon, an incompatible protocol version — reach the owner as clear statements; the startup identity block keeps showing the engine version and the client version. The engine version shown at startup continues to come from the engine's own version report, while the client's other use of the engine binary is the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and nothing else.

4. `20261226223742_ship-the-sdk-with-the-forgel-code-instal` Ship the SDK with the Forgel Code installer
   - repo: code
   - spec: `docs/program/specs/20261226223742_ship-the-sdk-with-the-forgel-code-instal.md`
   - summary: The Forgel Code installer installs the client together with the Python SDK it now depends on, into the isolated dependency environment the installation owns, so one installation step leaves a working client with no manual package or environment step and it starts from a new terminal after install. The SDK pulls in no engine and the client installer installs no engine beyond the existing paired-install option; repeated installation, uninstall, PATH handling and restarting a running daemon stay exactly as they are. Unit tests prove that the installed client runs with the SDK present and that the installation remains self-contained.

5. `20261226223742_describe-the-sdk-based-client-in-its-doc` Describe the SDK-based client in its documentation
   - repo: code
   - spec: `docs/program/specs/20261226223742_describe-the-sdk-based-client-in-its-doc.md`
   - summary: The client's documentation presents Forgel Code as a terminal client that performs its operations through the Python SDK over the daemon HTTP API, explains how a remote daemon is addressed with an address and an access token, states what the installer brings with it, and records that the engine's command line remains only for the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and for reporting the engine version the client shows, and nothing else. The description of the client as a reader of the engine's command-line output is removed so nothing presents the replaced path as current. Documentation only: correctness is judged by reading the text.

6. `20261226223742_prove-the-installed-client-on-the-sdk-pa` Prove the installed client on the SDK path in the real-terminal end-to-end run
   - repo: main
   - spec: `docs/program/specs/20261226223742_prove-the-installed-client-on-the-sdk-pa.md`
   - summary: The declared real-terminal end-to-end run installs the client together with the project's real SDK repository and drives the installed client on a real terminal against a real running daemon over the HTTP REST API. Every existing real-terminal scenario keeps proving the same behaviour as before — messages, streamed replies, agent questions and answers, interruption, project modes, slash commands with suggestions, screen regions, work state, history and resize behaviour — while the recorded engine invocations show the client used the engine binary only for the local daemon life-cycle (starting it when none is running, stopping it and reporting its state) and the engine version report. The run fails when a client operation falls back to running the engine command line or when behaviour on the new path regresses, and every scenario keeps a deterministic outcome and freshly reset state.

7. `20261226223742_prove-remote-daemon-connection-from-the-` Prove remote-daemon connection from the real terminal client end-to-end
   - repo: main
   - spec: `docs/program/specs/20261226223742_prove-remote-daemon-connection-from-the-.md`
   - summary: A declared real-terminal end-to-end scenario starts the installed client with an explicit remote address and access token, connects through the owner's TLS-terminating reverse proxy to a real daemon, and proves in the real terminal that the same work is performed there. The same scenario proves that a remote target missing its address or its token fails clearly naming the missing piece without starting anything locally, and that a wrong or revoked token is refused clearly. Each scenario starts from freshly reset state and has a deterministic, verifiable outcome.

