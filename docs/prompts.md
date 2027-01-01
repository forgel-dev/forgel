# Prompt Discipline

A prompt carries only **role, state, task, constraints and the provenance of
its context**. Nothing else. This is a project rule, not a style preference.

## Non-Negotiables

1. **No concrete scenarios.** A prompt never contains a failure example, an
   incident, a bug, a named provider, tool, credential, environment or a
   sequence of steps.
2. **No prompt patches.** Never encode a fix for one observed case as prompt
   prose. Fix the context construction, the role boundary or the runtime.
3. **Capabilities are structured state.** An agent receives its own
   capabilities as data. It does not infer them from another agent's report,
   from an artifact, or from earlier conversation.
4. **Context is scoped by producer.** A run, report or artifact describes the
   agent and environment that produced it, not the current agent.
5. **History has producers.** The conversation stores the user's dialogue,
   this agent's own turns and the user-visible reports, each labeled by
   producer. A report is never relabeled as this agent's own state.
6. **A rule must stand without an example.** If it cannot be stated without
   one, it is not a rule yet: design the data and the boundary.
7. **Review rejects scenario prose.** A prompt change that adds a scenario,
   incident, named provider/tool/credential/environment or step-by-step
   script does not pass review.

## Context Model

Different roles are different agents. They may run in different processes,
sandboxes, homes, network namespaces and permission sets. The only safe model
is:

- every agent gets **its own** capabilities and its own artifacts;
- every context block names its producer and the run it belongs to;
- shared conversation is the user's dialogue plus this agent's own turns plus
  user-visible reports, each with its producer;
- a failure or a permission of one run is evidence about that run only.

When an agent needs to know what it can do, the runtime passes that as
structured state. It is not written in prose and it is not recovered from
history.

## Runtime Process Model

Every agent role receives a code-owned runtime process model on every
prompt. It covers the pipeline, the owner of each stage, the role's own
boundary, the control handoffs, the requirement rules, the end-to-end
verification rules, the human gates, the release policy and the current
releases. A prompt without this block is incomplete. The end-to-end rules
define the real user experience on the full product stack and forbid a stub,
fake screen, recorded transcript or simulated input in place of it; every
role that plans, specifies, implements, verifies, reviews or audits receives
them, and the runtime fails a skipped real e2e instead of recording it as a
pass. The same rules require every scenario's end-to-end outcome to be
deterministic and reliably verifiable — changing the criterion, or removing
the scenario with a recorded justification when that is impossible — and
state to be fully reset between scenarios or related groups at a cost
proportionate to the goal. It forbids introducing any duration or time budget
or limit anywhere — in requirements, acceptance criteria, specifications,
checks, gates or code — because duration protection is already provided by the
runtime's existing liveness supervision and any new duration limit is redundant
and harmful. The block also states the project's `e2e.enabled`
setting: it is on by default, is turned off only by an explicit owner command
or an explicit owner decision in chat, and when it is off the e2e step is
skipped and the process works without it.

The same block carries the test progress rules: a test environment is brought
onto the single test wrapper by first creating an adapter that translates that
environment's own reporting into the structured progress event stream, and the
adapter is the single place where that environment's output is translated;
tests run through the wrapper expose progress as it happens, without
accumulated buffering; and no ready-made per-environment adapters or presets
are offered, so when no ready test environment exists a task is created to
build one in the required form.

The map also states, for the receiving role, where it is, whom it hands
control to and under which outcome, and which stage hands control back to it.
An agent passes only the instruction for the next owner; the next owner reads
the same map and decides its own handoff. A new handoff in the code adds its
row to `HANDOFFS` in the same change.

The model lives in `src/forgel/runtime_model.py`, is rendered for each role,
and is tested: every handoff names a known actor, every role is reachable from
the entry points, and the release audit has one edge per finding kind. It
changes together with the runtime: when a stage, an owner, a gate, a handoff
or the release policy changes, update the model and its tests in the same
change. The same module holds the deterministic requirement gate, so the
rules an agent reads and the rules the runtime enforces are one source.

The release audit returns work; it does not stop the train. A blocking
finding becomes a task written by the requirements writer, or returns its
owning task to implementation with review feedback, and the release keeps
running. A finding that names no task and no behaviour is the only case the
runtime leaves for the owner.

A long-running coding attempt reaches a progress checkpoint and hands control
to the controlling agent. The controller may continue the same attempt from
the same place — the checkpoint counter then starts again — or choose another
runtime operation. The task keeps its status until the controller changes it:
the checkpoint is neither a failure nor a work limit, and it repeats until the
task finishes or the controller stops it.

The controller always receives the full task context: the record, the
specification, the agent's reports, its current state, its recent actions and
observations, the committed change and the uncommitted working diff. It also
has read-only tools on every decision — list, read, search and run inspection
or test commands — so it can verify the situation itself instead of trusting a
summary. A decision made without that evidence is not a decision.

The agent answers questions about how work moves from this map, not from
memory. Without the map it invents a process.

## What To Do Instead

- Change the context builder so the right structured state reaches the agent.
- Change the role boundary so one agent's environment does not leak into
  another's context.
- Change the runtime capability provider so an agent learns its own
  capabilities.
- Pass structured evidence — status, fields, references — and let the model
  reason from it.

## Applying the Rule

This applies to every prompt: project agent, planner, spec writer, coder,
reviewer, QA, release audit, outcome explainer and conversation compaction.
It also applies to generated project instruction files.

The canonical summaries are in [AGENTS.md](../AGENTS.md) **Prompt Rules** and
[FORGEL.md](../FORGEL.md) **Prompts**.
