# Agent Context and File Writes

**Status:** statement of the product's behaviour for what the agent that works a
task is shown and what it may write, and for what every role that reads command
output receives of it. It states the delivered behaviour, and every limit it
gives is one the engine applies. Judged by reading.

## What this statement covers

The engine runs one agent to work one task in one repository. This statement
says, for that agent, whether each of five areas is bounded and what the agent
experiences when a boundary is reached:

1. the instructions it receives;
2. its conversation history;
3. the file content it reads;
4. the command output it observes;
5. its file writes.

For command output the statement also says what every other role that reads it
receives: independent QA, the reviewer, the release auditor and the builders of
a failure context.

Where the engine shortens what the agent is shown, the agent learns it in the
same turn: in the result of the call that was shortened, or in the first message
of the session that continues its work. Command output is never shortened by
character count: it is delivered complete, or page by page with every page
including the tail reachable. The behaviour is deterministic: the same input,
the same repository state and the same deployment give the agent the same view
and the same write outcome on every run.

The engine's other roles — the planner, the requirements writer, independent QA,
the reviewer, the release auditor and the product agent — receive their own
material and are outside this statement, except for the command output each of
them reads, which is stated in section 4.

## The five areas at a glance

| Area | Bounded | What the agent experiences at the boundary |
|---|---|---|
| Instructions | No size limit on the instruction text | Delivered whole; the bounded lists the prompt carries say so where they are cut |
| Conversation history | Yes — by the model's context window | A new session starts from durable state and the agent is told the previous session ran out of context and what the state leaves out |
| File content read | Yes — per call | The result states the lines it covers out of the file's total, how to read on, and marks a line it had to cut |
| Command output | No — never cut at a character count | Delivered complete, or page by page with every page including the tail reachable; the exit code is always reported, and a failed command's complete output is kept and can be read in full or part by part |
| File writes | No — a write is accepted at any size | The whole content is applied and the byte count reported; a write the engine cannot apply fails and names the cause |

## 1. Instructions the agent receives

The instruction an agent works from has no size limit. Every turn carries the
standing role description, the task's requirements or, when the task has one,
its specification, the project and repository instruction files, the recorded
product decisions, the runtime process model, the repository and its test
commands, the carry-over of a superseded task, and the feedback of a previous
attempt. All of it is delivered whole; nothing in it is shortened without
saying so.

Three lists travel inside the prompt. Each is bounded, and each says so where it
is cut, in the same prompt:

- the repository file listing stops after 200 entries and ends with
  `... [list truncated]`;
- the index of earlier steps lists the last 200 steps and, when more exist,
  opens with a line naming how many earlier steps are not listed and pointing at
  the transcript and the `recall` action that reads them;
- the previous attempt's context shows at most 5 blocking defects, 5 failed
  acceptance criteria, 5 feedback items and 20 changed files, and a line names
  how many more there are.

## 2. Conversation history

Within a session the conversation is kept whole: the agent's own turns, the
actions it took and every result it received stay in the prompt, and nothing is
dropped from it.

The history is bounded by the model's context window. When the estimated prompt
reaches the usable part of the window — the window less the room kept for the
answer, 1,000,000 tokens with 200,000 held back by default — the engine writes
durable state, starts a new session from it, and the first message of that
session tells the agent that a previous session ran out of context and that the
state below is what carries over. The agent therefore knows that the earlier
conversation is no longer in front of it instead of assuming the view is
complete.

That durable state is a summary, and it names what it leaves out:

- it carries the last 20 actions, the last 10 commands and the last 3
  observations, and each list that omits entries ends with a line naming how
  many earlier entries it omits and that the run record keeps them;
- every observation it carries arrives whole, with no character cut; an
  observation the state does not carry stays complete in the run record, where
  the transcript and the `recall` action read it whole;
- when the state itself must be shorter still, it states that it was compacted
  to the context budget and that the run record keeps the observations it
  leaves out.

The full conversation of every step stays readable to the agent through the
transcript of its run and the `recall` action, which returns at most 20 steps per
call and says when it returned fewer than were asked for. There is no cap on the
number of sessions: the handoff repeats until the task finishes.

## 3. File content read

A read is bounded per call. It returns a page of lines: the first 2,000 lines by
default, at most 5,000 lines, and the numbered lines of one result stop at
200,000 characters.

Every result states which lines of the file it covers and how many the file has,
for example `lines 1-2000 of 2500`, and when more lines remain it ends with the
offset to continue from. A line that does not fit the result's character budget
is cut and marked `... [line truncated]`. A result whose file content is
unchanged is identical on every call, and it carries the file's digest.

Related inspection results are bounded too, and each says so where it is cut:
reading several files in one action returns at most 20, a repository listing
stops after 200 entries, and a search returns at most 100 matches.

## 4. Command output

Command output is never cut at a character count, and the exit code is always
reported.

- A command the engine runs — whether the engine runs it itself or the project's
  sandbox runs it — delivers its complete output: every part of it, from the
  first character to the tail.
- Where an output longer than one page is presented page by page, the first page
  starts at the beginning, the last page carries the tail, and every page can be
  requested without running the command again.
- The complete output of a command that fails — a non-zero exit code, a command
  the liveness judge stopped, or a command the sandbox refused — is retained as
  an artifact of the project, independent of the run and of the process that ran
  it. The retained output can be read complete or part by part, including its
  end.

The same command on the same repository state gives the agent the same output on
every run.

Every role that reads command output receives it on these terms:

- the working agent receives the complete output and the exit code of every
  command it runs, and a failed command's complete output stays available to it;
- independent QA records every command it runs with its exit code and its
  complete output, and a failed command's complete output is retained;
- the reviewer receives the QA report and command outputs and the agent's
  recorded actions and command output as complete material, presented page by
  page where long with the first page and the tail shown and every remaining
  page reachable;
- the release auditor receives the unit suite results and the program
  end-to-end results with their exit codes and complete outputs on those same
  terms, so the tail of a failed command reaches it;
- the builders of a failure context carry every observation whole, with no
  character cut, and name the record that keeps an observation they do not
  carry, so its remainder is reachable.

## 5. File writes

A write has no size limit. A write may reach any size the file system can store:
the engine applies the whole content and reports how many bytes it wrote and the
file's new digest. No write is refused because of its size, and an edit of a file
is subject to no size limit either. There is no size the product does not accept,
so a size the product does not accept does not exist; what the product does not
accept is the following.

The product does not accept a write in the following cases, and in each the
agent is told in the same turn that the write failed and why, with the file left
as it was:

- the path is outside the repository, or inside the repository's `.git` or
  `.forgel` directory;
- the file name looks like a secret;
- an existing file no longer holds the content the agent read, so the write is
  refused as a conflict and the agent is asked to read the file again;
- the file system itself cannot complete the write.

The same content on the same repository state gives the agent the same outcome
on every run.

## Keeping this statement and the engine in agreement

The five areas above are the whole of what this statement declares, together
with the command-output terms it states for every role that reads command
output. The text is kept in agreement with the engine by reading it against the
delivered behaviour: an agent whose view is cut is told so in the same turn, the
same input produces the same view, command output reaches every reading role
complete or with every page including the tail reachable while a failed
command's complete output stays retained, and a write is applied whole at every
size while a write that cannot be applied fails with its cause.
