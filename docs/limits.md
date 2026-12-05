# Runtime Limits

A limit is a crash guard, never a work budget. It exists to stop a hung
process from blocking the runtime forever. Every limit is configured, has a
reason, is visible to the controlling agent, and can be raised at runtime.

## Principles

- A limit is justified by a real measurement or a stated bound, not a guess.
- It is configurable (environment, project override or the runtime command).
- The controlling agent and the chat agent know the limits and the command
  that raises them.
- When a limit is reached the failure names it, and the controller can raise
  it at the same place and continue the work.

## Project limits

Defaults are one hour (the release audit's model call is 30 minutes): they
guard against a hung process, not against a slow but legitimate run.

| Limit | Default | Meaning |
|---|---|---|
| `command_timeout` | 3600 s | one repository command (build, test suite, probe) |
| `audit_timeout` | 1800 s | the whole-change-set release audit's model call |
| `github_check_timeout` | 3600 s | waiting for a commit's CI checks |
| `sandbox_timeout` | 3600 s | one command inside the sandbox |
| `git_timeout` | 3600 s | one git operation (clone, fetch, push, diff) |
| `clone_timeout` | 3600 s | cloning an adopted repository |

Acceptance checks have no wall-clock limit of their own: a check that runs
longer than the liveness watchdog's threshold is judged for liveness and
stopped only when it cannot finish, so a slow but live suite or environment
gate keeps running.

Configure per project with `docs/program/limits.json`, for example
`{"command_timeout": 7200}`, or with the command:

```bash
forgel limit <project-id>                      # effective values
forgel limit <project-id> command_timeout 7200 # raise one
```

The `set_limit` runtime operation with
`{"name": "command_timeout", "seconds": <n>}` does the same and is available
to the controlling agent and to the chat agent through `runtime`. Raising a
limit also puts the stopped task back to work.

## Model and release budgets

These are separate bounds with their own configuration; they are listed here
so no limit is hidden:

| Limit | Default | Configure | Why |
|---|---|---|---|
| model request timeout | 600 s | `FORGEL_MODEL_TIMEOUT` | one request cannot hang forever |
| model call total | 3600 s | `FORGEL_MODEL_TOTAL_TIMEOUT` | retries under one deadline |
| model retries | 5 | `FORGEL_MODEL_RETRIES` | transient provider failures |
| audit deadline | 1800 s | `audit_timeout` project limit | a whole-change-set audit is one long call |
| audit model errors | 15 | `MAX_AUDIT_ERRORS` in code | repeated provider failure stops with a clear message |
| review verdict retries | 10 | `MAX_REVIEW_RETRIES` in code | malformed reviewer output |
| spec retries | 5 | `MAX_SPEC_RETRIES` in code | malformed writer output |
| controller steps | 10 | `MAX_CONTROLLER_STEPS` in code | a controller that never reaches a terminal state |
| repeated action corrections | 5 | `MAX_REPEAT_CORRECTIONS` in code | a loop that makes no progress |

The controller knows the operation set and receives the current limits in its
context, so reaching one produces an explanation and a next step rather than
a silent stop.

## Liveness judgement of a long call

A call that has not returned says nothing about whether it can still finish.
The runtime watches every command an agent runs and every model call it makes.
When a call has been running for ten minutes, a dedicated judging agent is
asked whether the call can finish by itself or must be stopped; while it keeps
running, the judge is asked again every ten minutes.

The judge receives the runtime's own record of the call: what it is, who
started it, the invocation, the working directory, the output it has produced
and the state of the process that carries it. Where the model client supports
tool calls, the judge can also read more of the captured output, the process
tree, a stack sample and the open files.

The judge decides that one question and nothing else. A call judged able to
finish keeps running. A call judged hung is stopped with its process group,
and the caller receives a normal failure naming the judge's reason, so the
surrounding work reports a failed step instead of waiting forever.

The ten-minute threshold and interval can be changed for an environment with
`FORGEL_WATCHDOG_AFTER` and `FORGEL_WATCHDOG_INTERVAL` (seconds). A judge that
cannot answer within its own deadline is not a verdict: the call keeps running
and is judged again at the next interval.
