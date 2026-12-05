# Call lifetimes

There are no runtime limits on commands. A build, a test suite, an
environment gate or a sandbox command runs until it ends; what can stop it is
the liveness judge, never a clock of its own.

Transport timeouts of a single network or git operation remain socket-level
guards of that operation.

## Liveness judgement of a long call

A call that has not returned says nothing about whether it can still finish.
The runtime watches every command an agent, QA, the controller or the
orchestrator runs — including commands and image builds inside the docker
sandbox — and every model call that is not a stream. When a call has been
running for ten minutes, a dedicated judging agent is asked whether the call
can finish by itself or must be stopped; while it keeps running, the judge is
asked again every ten minutes.

The judge receives the runtime's own record of the call: what it is, who
started it, the invocation, the working directory, and the call's whole
process tree sampled over time. Every sample carries each process's state,
CPU time and CPU delta since the previous sample, its wait channel and file
and socket counts where the platform reports them, its read and written bytes
where the platform reports them, the processes that appeared or exited, and
the call's output growth. Where the model client supports tool calls, the
judge can also read more of the captured output, request the tree history, a
stack sample of any process in it and that process's open files.

Progress is a change in those facts, not a line a test printed. The call is
alive while anything in its tree changes — CPU grows, a process appears or
exits, I/O or output grows — or while a process waits on a live child, socket
or bounded timer. It is hung when the whole tree is unchanged across samples
and no wait in it can end by itself. Output alone is not progress, and a
silent process is not a hang by itself.

The judge decides that one question and nothing else. A call judged able to
finish keeps running. A call judged hung is stopped with its process group,
and the caller receives a normal failure naming the judge's reason, so the
surrounding work reports a failed step instead of waiting forever.

The judge's own call may not outlive the interval: a judge call that has not
answered when the next verdict is due is terminated, and a fresh judge is
asked. A judge that cannot answer is not a verdict, and the call under it
keeps running.

The ten-minute threshold and interval can be changed for an environment with
`FORGEL_WATCHDOG_AFTER` and `FORGEL_WATCHDOG_INTERVAL` (seconds).

## Model call budget

A model call has a sixty-minute budget that the judge renews after every
verdict. While the judge keeps answering, the call has no deadline of its own;
the budget only ends a call that no verdict has reached for sixty minutes —
when the call and every liveness check in that window got no answer from the
same unresponsive endpoint. A stream renews its budget on every piece it
produces.

A verdict that stops one call as hung is a normal step failure: the runtime
records it and carries on with the next step. Only the absence of any verdict
for the whole budget means the model is unavailable, and then the runtime
stops the process with that reason instead of turning it into a failed step
for the next step to retry.
