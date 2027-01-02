# Agent Context and File Writes

**Status:** statement of the product's behaviour for what the agent that works a
task is shown and what it may write. It states the delivered behaviour, and
every limit it gives is one the engine applies. Judged by reading.

## What this statement covers

The engine runs one agent to work one task in one repository. This statement
says, for that agent, whether each of five areas is bounded and what the agent
experiences when a boundary is reached:

1. the instructions it receives;
2. its conversation history;
3. the file content it reads;
4. the observations of its steps — command output, file content and search
   results;
5. its file writes.

Where the engine bounds what the agent is shown, the agent learns it in the
same turn: in the result of the call, or in the first message of the session
that continues its work. Any single observation of one step — command output,
file content, repository listing or search results — that exceeds one page is
delivered page by page through the same standard pagination mechanism the
product uses for its other paged contexts: the prompt carries its first page
and its tail page together
with a manifest giving its full size, its page count and how to request any
page. Any page is requested through an action without running the command or the
step again, and the full observation stays stored in the run record and
reachable page by page. The behaviour is deterministic: the same input, the
same repository state and the same deployment give the agent the same view and
the same write outcome on every run.

The same complete or page-by-page inspection delivery applies to every role
that inspects a project, whether it carries out the work or inspects read-only:
planning, requirements writing, the product agent, the controlling agent,
review, dependency and adoption inspection, and the chat agent. An inspection
observation — the repository listing, search results and file content — is
delivered whole when it fits one page and otherwise page by page, with its
first page and its tail page and a manifest naming its full size, its page
count and how to request any page. Any requested page is served from the
stored observation without repeating the inspection, and the complete
observation stays available for the run, so every part including the end is
obtainable. No role receives an inspection observation reduced to a fixed
number of characters whose remainder cannot be requested.

The command output that reaches the release auditor and the task reviewer is
stated in section 6.

## The five areas at a glance

| Area | Bounded | What the agent experiences at the boundary |
|---|---|---|
| Instructions | No size limit on the instruction text | Delivered whole; the bounded lists the prompt carries say so where they are cut |
| Conversation history | Yes — by the model's context window | A new session starts from durable state and the agent is told the previous session ran out of context and what the state leaves out |
| File content read | Yes — per page | A file that fits one page arrives whole; a longer one arrives page by page, with the lines a page covers out of the file's total and the continuation to the next page. No line is cut: a line longer than a page spans pages and every character, including its end, is obtainable; a file-content observation longer than one page is also paged under section 4 |
| Step observations — command output, file content, repository listing, search results | Yes — per observation, by pages | A single observation longer than one page arrives as its first page and its tail page with a manifest naming its full size, its page count and how to request any page; any page is requested through an action without running the command again, and the full output stays stored and reachable page by page. The exit code is always reported, and a failed command's complete output is kept and is readable page by page |
| File writes | No — a write is accepted at any size | The whole content is applied and the byte count reported; a write the engine cannot apply fails and names the cause |

## 1. Instructions the agent receives

The instruction an agent works from has no size limit. Every turn carries the
standing role description, the task's requirements or, when the task has one,
its specification, the project and repository instruction files, the recorded
product decisions, the runtime process model, the repository and its test
commands, the carry-over of a superseded task, and the feedback of a previous
attempt. The carry-over of a superseded task arrives as the summary described
in section 7. Everything else is delivered whole; nothing in it is shortened
without saying so.

Three lists travel inside the prompt. Each says where it is bounded, in the
same prompt:

- the repository file listing returns every entry in the inspected scope:
  control process records, secret-like files and generated or binary
  directories are excluded as a matter of scope, and no other entry is dropped.
  A listing larger than one page is delivered page by page with its first
  page, its tail page and a manifest naming its full size, its page count and
  how to request any page, so its last entries remain obtainable;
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
- the state never carries an observation that exceeds the context budget: an
  observation within one page is carried as itself, while a longer one is
  carried only as a bounded reference giving its full size, its page count and
  how to request any page, and the full observation stays in the run record,
  reachable page by page; an output larger than the context window therefore
  never causes an endless handoff;
- when the state itself must be shorter still, it is compacted to the context
  budget, keeps the references to the observations it leaves out, and states
  that it was compacted and that the run record keeps the observations it leaves
  out.

The full conversation of every step stays readable to the agent through the
transcript of its run and the `recall` action. Recall selects steps by step
count, saying when it returns fewer steps than were asked for, and reads the
stored observations page by page by character range, not only by step count: a
range that spans more than one page returns the range's first page and tail page
with a manifest giving the
full size of the selected steps, the page count and the character range to
request next. There is no cap on the number of sessions: the handoff repeats
until the task finishes, and an output larger than the context window cannot
keep the task handing over because the state carries only a bounded reference to
it.

## 3. File content read

A file that fits one page is delivered whole. A file that does not fit is
delivered page by page: a page read stays bounded to one page of content, states
the lines it covers out of the file's total, and carries the continuation that
requests the next page. Following that continuation repeatedly makes every
character of the file obtainable. A page boundary may fall inside a line, and
the part delivered keeps the line's number and the correct stated extent, so a
line longer than a page is delivered across pages and every character from its
first to its last, including its end, is obtainable. No line is cut and no
marker hides a remainder that cannot be requested.

A line range is read page by page: the first 2,000 lines by default and at most
5,000 lines, stating the offset that continues when more lines remain. The same
complete, page-reachable delivery holds for every role that reads file content,
whether it is carrying out the work or inspecting the repository read-only. A
result whose file content is unchanged is identical on every call; the working
agent's file content result carries the file's digest, which identifies the
version of the file it read.

A file content result is the observation of its step, so a file-content
observation longer than one page is delivered to the working agent under
section 4 as its first page, its tail page and a summary naming its full size,
its page count and how to request any page, through the same standard pagination
mechanism the product uses for its other paged contexts. Any page is requested
without repeating the read, and all pages together equal the complete
observation.

A repository listing returns every entry in the inspected scope, and a search
returns every match in the inspected scope; neither stops after a fixed number
of entries or matches, and a matching line is not cut to a fixed number of
characters. A repository listing or a search result that exceeds one page is
delivered page by page under section 4, just as command output and file content
are: its material carries the first page and the tail page with a manifest
naming its full size, its page count and how to request any page, and any page
is served from the stored observation without repeating the inspection. All
pages together are the complete observation, so the last entry of a listing
and the last character of a matching line longer than one page remain
obtainable.

## 4. Step observations: command output, file content, repository listing and search results

Any single observation of one step — the command output, file content,
repository listing or search results a step produces — that exceeds one page is
delivered to the working agent page by page through the same standard
pagination mechanism the product uses for its other paged contexts.

- The prompt carries the observation's first page and its tail page, together
  with a manifest giving its full size, its page count and how to request any
  page.
- Any page is requested through an action, without running the command or the
  step again.
- The full observation stays stored in the run record and is reachable page by
  page, both while the session continues and later through the transcript.
- Nothing is cut at a character count: an observation within one page arrives
  whole, and a longer one arrives with its first page, its tail page and the
  manifest, with every remaining page reachable.

The exit code of every command is always reported.

- A command the engine runs — whether the engine runs it itself or the project's
  sandbox runs it — delivers its complete output: every part of it, from the
  first character to the tail, either whole when it fits one page or page by
  page with the first page, the tail page and the manifest.
- The complete output of a command that fails — a non-zero exit code, a command
  the liveness judge stopped, or a command the sandbox refused — is retained as
  an artifact of the project, independent of the run and of the process that ran
  it. The retained output can be read complete or part by part, including its
  end.
- The same command on the same repository state gives the agent the same output
  on every run.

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

## 6. Long command output in the release auditor's and task reviewer's material

The release auditor's material and the task reviewer's material carry the
complete output of a command recorded for the audit or of a task's failed check
when that output fits one page. When the output is longer, the role receives it
page by page: its first page, its tail page, and a statement of the output's
full size, its page count and how to request any page. An output longer than one
page is never presented to either role as one undivided block.

Every part of the output, including the closing failure summary at its end, is
obtainable by requesting pages. For a failing command recorded in the release
audit's material, the record of that command points to the page carrying the
end of its output, so the auditor reaches the failure without paging through the
whole output first. Reading a page never runs the command again: the page is
served from the retained complete output. The complete output of a failed
command stays retained after the run, so a later audit pass over the same change
set and a later review attempt of the same task still reach its tail without
running the command again.

When the tail of a long failed command's output is withheld from the release
audit's material or from the task reviewer's material, the outcome is not
treated as verified: it is reported as failed and the report names the missing
tail instead of passing or skipping. This behaviour never depends on cutting
command output at a character count or on losing its end; such a loss is a
reported failure, never normal behaviour.

## 7. Every model request fits the model's context window

Before any role sends a model request, the engine measures it against the
context window of the model it addresses and keeps room for the reply. A request
that fits is sent as built. Material larger than the window is condensed before
the request is sent: the earlier progress of a long session is compacted into
one summary that keeps the role's instructions, the task or request it works
on, the decisions and constraints in force, the progress reached and the work
still outstanding, and an oversized part — a diff, command output, transcript,
observation or specification — is shortened to its head and its tail with a
statement of its full size, its page count and where its full text stays.

Nothing condensed away is lost: the full text stays stored and any part of it,
including the end of a long text, is read with the `context_page` action, and
reading a page never repeats the step that produced it. This holds for every
role that uses a model. Fitting is not a gate: it never blocks, pauses, cancels
or reworks work, and the role continues from the condensed material until it
reaches its result. A request that cannot be fitted at all fails naming the
oversized part and its measured size instead of the model service's rejection.

A task that continues work carried over from superseded tasks reaches the role
with a usable summary of that work, produced when the request is built: it names
which earlier tasks were superseded, the files carried into the task's change
set, the state reached, the actions taken and the work that remains. A record
too large to show whole is summarised instead of pasting the earlier
specification, recorded state and diff whole; a record short enough to show as
it was recorded stays as recorded. Material left out of the summary stays
stored in full and is readable page by page, tail included.

## Keeping this statement and the engine in agreement

The five areas above describe what the agent that works a task is shown and may
write, and section 7 states how every model request of every role fits the
model's context window. The text is kept in agreement with the engine by reading
it against the delivered behaviour:
an agent whose view is bounded is told so in the same turn, the same input
produces the same view, any single observation of a step that exceeds one page
reaches the working agent page by page through the standard pagination
mechanism with its first page, its tail page and its manifest while the full
observation stays stored and reachable page by page,
a failed command's complete output stays retained, the handoff state never
carries an observation that exceeds the context budget so an output larger than
the context window never causes an endless handoff, recall reads observations
page by page by character range, a long command output reaches the release
auditor and the task reviewer whole or page by page with every part reachable
and a withheld tail reported as failed naming it, and a write is applied whole
at every size while a write that cannot be applied fails with its cause.
