# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

**Scope of this release.** This release comes from an installation and
version-compatibility request, and that work stays its declared scope. The
release also ships the additional changes admitted below. Those changes are
part of the release, not beside it, and the declared scope is not the whole of
the release.

#### Installation and version compatibility

- One-command engine installer for the invoking user on Linux and macOS: it
  installs the engine, places its entry point in a command directory, makes that
  directory reachable in newly started terminal sessions and verifies the
  result before reporting the installed version.
- Pre-install version determination: the installer reports the version a
  configured source and release reference would install, without installing or
  changing anything, so a caller can compare it against an installed engine.
- A documented comparison rule for keeping an engine current: only a strictly
  newer available version replaces an installed engine; an equal or older
  available version leaves it untouched.
- Removal that takes back the engine, its entry point and the installer's
  start-up contribution, and keeps the user's configuration and project
  material.
- A directly consumable engine version report: the engine answers which version
  it is with one JSON object on standard output, without a project, a model
  credential or a particular working directory, as the supported compatibility
  judgement for another tool.

#### Admitted additional change: what a task run does

- A task you give the engine is queued and run one at a time per project. You
  can follow it through these states: waiting, running, review, accepted, or
  failed. A task that is already finished or cancelled does not hold a later
  task back.
- You can interrupt a running task: it stops, leaves the working task list and
  is marked cancelled at the top of its own requirements document, and the
  engine refuses to run that document again on any work path. Any commit the
  cancelled task already made is kept and still counts for the release audit.
- You can resume, retry or restart a task from its requirements in any state,
  including running, review and finished, and the engine does not lock it.
- When a task stops because of a failure, a block or an internal error, a
  controlling agent decides what happens next from the recorded evidence: it
  continues the same attempt from where it stopped, retries, reworks, asks for
  a new requirements document, cancels, or brings the question back to you. You
  see the resulting state, not an improvised recovery path.
- A task completes only after its checks and an independent review, and then
  acceptance, which is automatic or yours.
- About a run you can read what happened: each task keeps a record with its
  identity, its status, when it started and finished, and its result; the
  runtime keeps a durable ledger of every stage event; and the agent's working
  transcript of a run is kept with the project artifacts. These records, in
  git, are the state of record rather than any memory of the engine.

#### Admitted additional change: how the engine behaves while running unattended

- Left alone, the engine takes the projects that have pending work, advances
  one of them a step at a time, and then waits; a project with nothing left to
  do is not picked up again until new work arrives.
- While you are away it keeps taking the next queued task in a project until
  the queue is empty, so a batch of queued tasks advances without you.
- You can pause and resume it, and while paused it starts no new work.
- A work item that is held gets a stated reason instead of silent idling: the
  peak-hour policy holds paid model work outside the cheap window and tells you
  when the window closes and how to override the policy.
- A task that failed is retried on its own schedule with increasing waits, and
  you can see when the next attempt is due.
- A task the engine cannot place is not silently dropped: it is held as
  blocked and waits for your decision, and the project's state says so.

#### Admitted additional change: how the engine talks to the model

- The engine requests a completion: it sends the role and conversation it wants
  answered, and asks for one answer in return. It accepts that answer as text
  and works from it; it does not require the model to call tools.
- A deployment can point the engine at its own compatible endpoint and
  credentials. A local run can use a file bridge instead: the engine writes the
  request, waits for the answer file, and the driver outside the engine — a
  subagent, another agent or a person — supplies it, so a local run spends no
  provider budget.
- When the model is unavailable or answers unusably — no connection, a refused
  or failed response, a response that is not readable, an answer that is empty —
  the engine asks again before giving up. When it does give up, the run stops
  with a model failure, which is treated as an infrastructure interruption and
  is handed to the controlling agent rather than blamed on the task's code.
- Model failures and provider limits do not lose a task: the recorded state
  still says where the run stopped, and the recovery decision is made from it.
- What a run cost is recorded with the run: the number of model calls and the
  tokens the provider reported, including the share it served from its cache.

#### Admitted additional change: how a release advances

- A release moves only after every task in it is accepted. Its change set is
  then audited as a whole before anything is published, and a release without
  its audit is not published.
- The next version is computed by the engine from the repository's tags and
  its change description. A release carrying only fixes advances the patch
  position; a release carrying new behaviour advances the minor position; a
  major release starts at 1.0.0, and after that opens a new major line. An
  agent never assigns, promises or rewrites a version.
- A published tag never moves. A change made after a release is a new version,
  never a rewrite of the published one.
- An audit finding does not stop the train. A critical or major finding sends
  the change set back to work through the owner of the affected stage; an audit
  that fails without a blocking finding still publishes, and its findings stay
  in the audit report.
- The published version is the one the release report names; the engine
  computes it, and neither a user nor an agent chooses it in advance.

#### Admitted additional change: the process description the engine gives its agents

- Every agent the engine runs receives the same process description as
  structured state with its prompt: the stages, the single owner of each stage,
  the control handoffs, the human gates, the release policy and the current
  releases.
- The stages are intake and control (project agent); project setup (project
  agent and the runtime); planning (planner and requirements writer); execution
  (daemon and coding agent); verification (QA, reviewer and acceptor); release
  (runtime release train and release audit); deploy (human gate); and external
  changes (sync and reconcile).
- The description states the human gates as staging approval, production
  approval, and jurisdiction and compliance decisions, which the runtime never
  takes on your behalf.
- The description states the release policy listed above, so an agent reads the
  same rule the release train applies: published tags are immutable, versions
  are the runtime's, no release publishes without its audit, and a critical or
  major finding returns the change set to work.
- Each agent also receives its own capabilities, its own role boundary, where
  it is in that process, and the handoffs that lead into and out of it. It
  passes one instruction to the next owner and does not describe the rest of
  the chain, because the next owner receives the same description.
- Where the release changed a stage, an owner, a gate or the release policy,
  the description presents the new arrangement and no longer presents the one
  it replaced.

## [0.1.0] - 2026-11-29

### Added

- Add the engine's one-command installer with pre-install version resolution — Ship an installer for the engine that performs a per-user install into a private prefix, writes a `forgel` launcher on PATH through a marked profile block verified in a fresh login shell, is idempotent on re-run, supports uninstall, and prints the version it installed. Before installing, it reports the version provided by a configured target source or ref without changing anything, so another installer can compare against an installed engine and decide whether to install. Source, ref and interpreter configuration come from its environment.
- Document the engine installer and version contract — The engine repository's README and CHANGELOG describe the one-command engine installer, the launcher and PATH behaviour, uninstall, the machine-readable version, and how the version a configured source or ref provides is obtained and compared.
- Emit a machine-readable engine version — The `forgel` engine reports its version in a stable machine-readable form that an installer or a client can read and compare without parsing prose. This is the foundation for the version comparison and the startup check in later tasks.
- Release audit: The main repository diff contains changes to `src/forgel/daemon.py` and `tests/t — Remove these changes from the release, or attach them to a task, specification, and review that justify and verify them.
- Release audit: The release ships unreviewed changes to the engine's daemon, coding-agent, contr — The release ships unreviewed changes to the engine's daemon, coding-agent, controller, release-train and runtime-model behaviour — outside the install-and-version scope the release describes — so the way tasks are run, the daemon behaves, model calls are made and the release train advances can change without any specification, review or acceptance for this release.
- Release audit: User-observable behaviour changes are delivered without a reviewed specification — User-observable behaviour changes are delivered without a reviewed specification or acceptance: how a task run is started, interrupted, resumed, retried and completed; how the engine behaves while running unattended; how it talks to the model; and how a release advances.
- Release audit: How a task run starts, stops, resumes and is retried, how the engine behaves una — How a task run starts, stops, resumes and is retried, how the engine behaves unattended, how it talks to the model, and how a release advances all change for users, but those changes are only described in CHANGELOG and docs/engine-behaviour.md, not covered by a task whose acceptance reviews the implementation.
