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
where the platform reports them, its transfer counters and open connection
count where the platform reports them, the processes that appeared or exited,
and the call's output growth. For a watched model call the record also carries
that call's own transfer counters: the bytes its transport read and wrote, how
long since either changed, and whether the transport reports them at all.
Where the model client supports tool calls, the judge can also read more of the
captured output, request the tree history, a stack sample of any process in it
and that process's open files.

When the watched call is a test run started through the test wrapper, the
record also carries its live structured test progress: the tests that started
and finished while the call is still running, their status and duration, and
the summary once the run ends.

Progress is a change in those facts, not a line a test printed. The call is
alive while anything in its tree changes — CPU grows, a process appears or
exits, I/O or output grows, a watched call's transfer counters grow — or while
a process waits on a live child, a connection that is moving bytes, or a
bounded timer. It is hung when the whole tree is unchanged across samples and
no wait in it can end by itself. A wait on a connection is not progress by
itself: a watched call whose bytes stop growing for the whole time the runtime
watched it is frozen and is hung. Bytes that belong to a connection the
platform reports without an owning process are not credited to any process,
and traffic from the judge's own request is not evidence about the call under
it. Output alone is not progress, and a silent process is not a hang by
itself.

The judge decides that one question and nothing else. A call judged able to
finish keeps running. A call judged hung is stopped with its process group,
and the caller receives a normal failure naming the judge's reason, so the
surrounding work reports a failed step instead of waiting forever.

An answer from the judge that carries no usable verdict — malformed content,
a missing or unrecognised verdict, or prose or markup instead of a verdict — is
not a verdict: the runtime asks the judge again after the same interval, with a
fresh record of the call, and never counts that answer. The call under it keeps
running meanwhile, and asking repeats until a valid verdict arrives; no limit
or retry counter exists for answers without a verdict.

A judge call that receives no answer at all — the model is unavailable, the
call fails, or it does not answer before its own bounded lifetime ends — is
counted as one call without an answer. The call under it keeps running until
five consecutive judge calls receive no answer; a valid verdict before the
fifth clears the count, and an answer without a valid verdict breaks the run
without being counted. After five consecutive calls without any answer the
runtime stops the call and reports the model as unavailable, not as a hung
call. The command path and the model path apply the same rule.

The judge's own call may not outlive the interval: a judge call that has not
answered when the next verdict is due is terminated, and a fresh judge is
asked. Each fresh ask is bounded by the interval in the same way.

The ten-minute threshold and interval can be changed for an environment with
`FORGEL_WATCHDOG_AFTER` and `FORGEL_WATCHDOG_INTERVAL` (seconds).

## Model call budget

A model call has a sixty-minute budget that the watchdog renews at every judge
check, so a missing or invalid verdict never ends the call; a stream renews its
budget on every piece it produces. While the watchdog keeps checking, the call
has no deadline of its own; unavailability is decided by the five consecutive
judge calls without any answer described above, identically to a command.

A verdict that stops one call as hung is a normal step failure: the runtime
records it and carries on with the next step. Only the absence of five
consecutive judge answers means the model is unavailable, and then the runtime
stops the process with that reason instead of turning it into a failed step
for the next step to retry.
