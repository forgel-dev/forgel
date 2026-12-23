# Task Spec: Stop cutting command output by character limit and keep full output of a failed command

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stop cutting command output by character limit and keep full output of a failed command |
| Project | — |
| Task | `20261223163325_stop-cutting-command-output-by-character` |
| Plan | `20261223162001_user-messages-handled-inside-the-daemon-` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-23T19:48:07+00:00 |
| Source | Plan `20261223162001_user-messages-handled-inside-the-daemon-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine kept only a shortened part of a command's output: a fixed character budget cut what a caller received, and text captured beyond it was discarded when the run ended. A long run such as a full test suite therefore lost its tail — the part holding the failure summary — so the roles that read command output could not see why a command failed, and the rest of the text no longer existed anywhere. Only failed commands left anything behind; the long output of a successful command existed nowhere after the run.

**Outcome:** The engine keeps the complete output of every command it runs, with no fixed character budget dropping any part of it. The complete output of any command — successful or failed — whose text is longer than one page is kept as a durable project record that outlives the run and the process that ran it, and is reachable page by page through the engine, including the last page that carries the tail, without running the command again. A reader is told the size of the complete output, how many pages it takes and how to request any page. The preservation of a failed command's complete output that already exists stays in place.

## Product Intent

The owner's added requirement for this release: a long single-step observation is never delivered into a model's context as one unbounded whole chunk; it is delivered page by page through the same standard pagination mechanism used for the other contexts — the first page, the tail page and a manifest of full size, page count and how to request any page — so that the tail always reaches the roles that read it. This task supplies the layer beneath that requirement: the complete output of every command is kept, and any command's output longer than one page stays stored and page-reachable without running the command again. Prompt delivery, character-range recall and a bounded handoff state belong to the other tasks of this release.

## User Experience

When a long command runs — and especially when it fails — the end of its output is still there. The owner and every role that reads command output can page to any part of it, including the last page holding the failure summary, and the reader is told how large the output is, how many pages it takes and how to ask for any page. Nothing requires the command to be run again to see the rest, and the complete output of a failed command can be opened later as a preserved record instead of having been discarded when the run ended.

## Roadmap

—

## Goals

- Keep the complete output of every command the engine runs, on every execution path, with no character budget that drops any part of it.
- Store the complete output of any command whose text exceeds one page — successful or failed — as a durable project record that outlives the run and the process.
- Make stored output reachable page by page, including the last page carrying the tail, without running the command again.
- Tell a reader how much output exists, how many pages there are and how to request any page; never present output as ended before the tail can be reached.
- Keep the existing preservation of a failed command's complete output, readable page by page by the roles that read command output.

## Non-Goals

- Assembling prompts for the working agent, reading observations by character range instead of only by step count, and keeping the handoff state within the context budget — those belong to the other tasks of this release.
- Wording of documentation about cutting or paging output — handled by the later documentation task of this release; nothing here adds an automated check that reads documentation.
- Cuts outside command execution: file-read previews, search and listing results, fetched web pages, repository-adoption and product-summary text.
- Changing the bounded sample of a running command's output that informs the judgement of whether the command is still alive; that sample is input to a decision, not output delivered to a reader.
- Timeouts, retry counters or any other hard limit that interrupts the development loop.
- Any change to the interactive terminal client, or to the release, planning and review process.
- Running a command again to recover output that was not kept.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current release is replanned with every existing requirement and task unchanged; one requirement is added — remove hard character-based truncation of command output so the complete output reaches the reading roles in full or page by page with access to any part including the tail. | Owner replan message recorded in the request (D-154, D-155). |
| — | Hard character truncation of command output is removed: the complete output reaches every reading role in full or page by page including the tail; the complete output of a failed command is preserved as an artifact; no hard character truncation remains in command output or observations; checks verify the tail reaches audit, quality check and failure context and must not lock in truncation; documentation must not describe truncation as normal behaviour. | Owner replan message, new requirement added to the replanned release (D-155). |
| — | The option of delivering one long single-step observation (command output, file content, search results) into a model's context as one whole chunk is rejected. Such an observation is delivered page by page through the standard pagination mechanism used for the other contexts: the prompt receives the first and the tail page plus a manifest of full size, page count and how to request any page; any page is requested by an action without re-running the command; the full output stays stored and reachable page by page; recall reads observations page by page by character range, not only by step count; the handoff state never carries an observation exceeding the context budget; an output larger than the context window never causes an endless handoff. | Owner's respec message recorded in this request. |
| — | Tail truncation of failure contexts (quality-check output, failed test output, respec text) is removed so full text reaches prompts, and long-context checks verify the tail reaches the prompt. | Owner's earlier message, item 5d (D-080). |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by reviewing its text. | Owner's earlier messages on the rule prohibiting documentation tests (D-023, D-143). |
| — | Every end-to-end scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Owner's earlier message on binding end-to-end rules (D-122). |
| — | The engine may be changed where that is required to reach the goal. | Owner's earlier messages allowing engine changes (D-121, D-141). |

## Functional Requirements

- **FR-1**: {'package': 'Package 0 — Complete command output with no character cut', 'indices': [0, 1, 2], 'items': [{'index': 0, 'text': "Every command the engine runs — locally, inside the project sandbox, or as a test command through the project's test-running path — keeps its complete captured output; no fixed character budget cuts the captured text down to a leading or a trailing part, and no step of running a command discards captured text before a reader can reach it."}, {'index': 1, 'text': 'A command that exits with a non-zero code, a command stopped because it was judged hung, and a command the sandbox refuses to start each retain their complete captured output alongside any diagnostic text about the failure; the diagnostic text never stands in the place of the command output.'}, {'index': 2, 'text': 'An output spanning many pages keeps its beginning, its middle and its end; no part of it is dropped between the running command and what a reader can obtain.'}]}
- **FR-2**: {'package': 'Package 1 — Stored, page-reachable output of any command', 'indices': [3, 4, 5, 6], 'items': [{'index': 3, 'text': 'The complete output of any command whose text is longer than one page — whether the command succeeded or failed — is kept as a durable project record that outlives the command run and the process that ran it, with no limit that hides any part of it.'}, {'index': 4, 'text': 'Stored command output is reachable page by page through the engine: the first page begins the text, the last page carries the tail, and all pages taken together equal the complete output; any page, including the last one, can be requested without running the command again.'}, {'index': 5, 'text': "Requesting a page of a command's output is answered from the stored record and never re-executes the command."}, {'index': 6, 'text': "A reader shown part of a command's output is told that more output exists, together with the size of the complete output, the number of pages and the way to request any page; output is never presented as ended before the tail can be reached."}]}
- **FR-3**: {'package': 'Package 2 — Preserved output of a failed command, retained', 'indices': [7, 8], 'items': [{'index': 7, 'text': "The existing preservation of a failed command's complete output is kept: a command that exits non-zero, a command stopped because it was judged hung, and a command the sandbox refuses to start each store their complete output as a durable project record independent of the run and of the process that ran it."}, {'index': 8, 'text': 'The preserved record of a failed command is readable through the engine page by page by every role that reads command output, so the tail of the failed command is reachable from it.'}]}

## User Stories

- As the owner reading why a long command failed, I want the end of its output to be available without running the command again, so that the failure summary is not lost.
- As a role that reads command output, I want any page of a command's output, including the tail, to be reachable through the engine, so that I judge the real cause instead of guessing from the first lines.
- As a role that reads command output, I want to be told how large the output is, how many pages it has and how to request any page, so that I never mistake a shortened view for the end of the output.

## Acceptance Criteria

- **AC-1**: {'package': 'Package 0 — Complete command output with no character cut', 'indices': [0, 1, 2], 'checks': [{'index': 0, 'criterion': 'A command whose output spans many pages retains its full text with identifying markers at the beginning, the middle and the end all present, on every execution path the engine offers.', 'check': 'repository test gate'}, {'index': 1, 'criterion': 'A command stopped because it was judged hung and a command the sandbox refuses to start each retain the complete output captured up to that point, not only its leading part.', 'check': 'repository test gate'}, {'index': 2, 'criterion': 'Review finds no fixed character budget applied to command output, no captured text discarded before a reader can reach it, and no check in the repository suite that asserts a cut command output as expected behaviour.', 'check': 'review'}]}
- **AC-2**: {'package': 'Package 1 — Stored, page-reachable output of any command', 'indices': [3, 4, 5], 'checks': [{'index': 3, 'criterion': 'After a successful command and after a failed command that each produce output longer than one page, a durable record exists independently of the run and holds the complete text including the tail.', 'check': 'repository test gate'}, {'index': 4, 'criterion': 'For such output, the last page requested through the engine carries the tail, all pages taken together equal the complete output, and the command is not run again.', 'check': 'repository test gate'}, {'index': 5, 'criterion': "Review confirms every page of a command's output is served from the stored record rather than by re-running the command, and that a reader is told the complete size, the page count and the way to reach any page.", 'check': 'review'}]}
- **AC-3**: {'package': 'Package 2 — Preserved output of a failed command, retained', 'indices': [6, 7], 'checks': [{'index': 6, 'criterion': 'A failing command that produced very long output leaves a durable record holding the complete output including the tail, existing independently of the run.', 'check': 'repository test gate'}, {'index': 7, 'criterion': 'The preserved record of a failed command can be read through the engine far enough to reach the tail, on every execution path the engine offers.', 'check': 'repository test gate'}]}

## Work Packages

### 1. All requirements
- {'package': 'Package 0 — Complete command output with no character cut', 'indices': [0, 1, 2], 'items': [{'index': 0, 'text': "Every command the engine runs — locally, inside the project sandbox, or as a test command through the project's test-running path — keeps its complete captured output; no fixed character budget cuts the captured text down to a leading or a trailing part, and no step of running a command discards captured text before a reader can reach it."}, {'index': 1, 'text': 'A command that exits with a non-zero code, a command stopped because it was judged hung, and a command the sandbox refuses to start each retain their complete captured output alongside any diagnostic text about the failure; the diagnostic text never stands in the place of the command output.'}, {'index': 2, 'text': 'An output spanning many pages keeps its beginning, its middle and its end; no part of it is dropped between the running command and what a reader can obtain.'}]}
- {'package': 'Package 1 — Stored, page-reachable output of any command', 'indices': [3, 4, 5, 6], 'items': [{'index': 3, 'text': 'The complete output of any command whose text is longer than one page — whether the command succeeded or failed — is kept as a durable project record that outlives the command run and the process that ran it, with no limit that hides any part of it.'}, {'index': 4, 'text': 'Stored command output is reachable page by page through the engine: the first page begins the text, the last page carries the tail, and all pages taken together equal the complete output; any page, including the last one, can be requested without running the command again.'}, {'index': 5, 'text': "Requesting a page of a command's output is answered from the stored record and never re-executes the command."}, {'index': 6, 'text': "A reader shown part of a command's output is told that more output exists, together with the size of the complete output, the number of pages and the way to request any page; output is never presented as ended before the tail can be reached."}]}
- {'package': 'Package 2 — Preserved output of a failed command, retained', 'indices': [7, 8], 'items': [{'index': 7, 'text': "The existing preservation of a failed command's complete output is kept: a command that exits non-zero, a command stopped because it was judged hung, and a command the sandbox refuses to start each store their complete output as a durable project record independent of the run and of the process that ran it."}, {'index': 8, 'text': 'The preserved record of a failed command is readable through the engine page by page by every role that reads command output, so the tail of the failed command is reachable from it.'}]}
- {'package': 'Package 0 — Complete command output with no character cut', 'indices': [0, 1, 2], 'checks': [{'index': 0, 'criterion': 'A command whose output spans many pages retains its full text with identifying markers at the beginning, the middle and the end all present, on every execution path the engine offers.', 'check': 'repository test gate'}, {'index': 1, 'criterion': 'A command stopped because it was judged hung and a command the sandbox refuses to start each retain the complete output captured up to that point, not only its leading part.', 'check': 'repository test gate'}, {'index': 2, 'criterion': 'Review finds no fixed character budget applied to command output, no captured text discarded before a reader can reach it, and no check in the repository suite that asserts a cut command output as expected behaviour.', 'check': 'review'}]}
- {'package': 'Package 1 — Stored, page-reachable output of any command', 'indices': [3, 4, 5], 'checks': [{'index': 3, 'criterion': 'After a successful command and after a failed command that each produce output longer than one page, a durable record exists independently of the run and holds the complete text including the tail.', 'check': 'repository test gate'}, {'index': 4, 'criterion': 'For such output, the last page requested through the engine carries the tail, all pages taken together equal the complete output, and the command is not run again.', 'check': 'repository test gate'}, {'index': 5, 'criterion': "Review confirms every page of a command's output is served from the stored record rather than by re-running the command, and that a reader is told the complete size, the page count and the way to reach any page.", 'check': 'review'}]}
- {'package': 'Package 2 — Preserved output of a failed command, retained', 'indices': [6, 7], 'checks': [{'index': 6, 'criterion': 'A failing command that produced very long output leaves a durable record holding the complete output including the tail, existing independently of the run.', 'check': 'repository test gate'}, {'index': 7, 'criterion': 'The preserved record of a failed command can be read through the engine far enough to reach the tail, on every execution path the engine offers.', 'check': 'repository test gate'}]}

## End-to-end Scope

—

## Scope Boundaries

- Complete captured output kept for every command the engine runs: locally, inside the project sandbox, and as a test command through the project's test-running path.
- Complete output retained for a command that exits non-zero, a command stopped because it was judged hung, and a command the sandbox refuses to start, alongside the diagnostic text about the failure.
- Durable project record of the complete output of any command — successful or failed — whose text is longer than one page, independent of the run and of the process that ran it.
- Page-by-page reachability of stored output through the engine: the first page begins the text, the last page carries the tail, all pages together equal the complete text, and any page is requested without running the command again.
- A manifest to the reader: the size of the complete output, the number of pages and the way to request any page; output never presented as ended before the tail can be reached.
- Retention of the existing preservation of a failed command's complete output, readable page by page by the roles that read command output.
- Assembling prompts for the working agent, reading observations by character range instead of only by step count, and keeping the handoff state within the context budget — those belong to the other tasks of this release.
- Wording of documentation about cutting or paging output — handled by the later documentation task of this release; nothing here adds an automated check that reads documentation.
- Cuts outside command execution: file-read previews, search and listing results, fetched web pages, repository-adoption and product-summary text.
- Changing the bounded sample of a running command's output that informs the judgement of whether the command is still alive; that sample is input to a decision, not output delivered to a reader.
- Timeouts, retry counters or any other hard limit that interrupts the development loop.
- Any change to the interactive terminal client, or to the release, planning and review process.
- Running a command again to recover output that was not kept.

## Risks

- Removing the character limit can make very large output reach a model's context; it must be resolved by pagination and stored records, never by reintroducing a hidden character cut.
- Repository checks that still assert a cut command output must be rewritten to assert the complete output and the tail, not weakened or deleted.
- Storing the long output of every command increases stored data; retention needs a policy that does not hide a command's output while a reader still needs it.
- If a stored record is written but the engine's page access does not serve it, the tail stays unreachable for the reading roles even though the record exists.
- Another task of this release must deliver paginated prompt delivery, reading observations by character range and a bounded handoff state; a partial delivery across tasks leaves a role still reading cut text.
- Documentation may still describe cutting as normal until the later documentation task of this release republishes it, so review of this task must not treat existing documentation text as evidence about the change.
- A reviewer may read the bounded sample that informs the liveness judgement as a surviving cut; that sample is input to a decision, not delivered output, and the complete output stays reachable through the stored record.

## Open Questions

- None.

## Assumptions

- The standard pagination mechanism the shared requirement names is the engine's existing page-by-page access to oversized material; this task extends that same mechanism rather than introducing a second scheme, and the page unit it uses is the unit already in force for that mechanism.
- Stored records may live where the project already keeps its generated records; placement, page size and retention are implementation choices.
- A failed command keeps its current meaning: a non-zero exit, a command stopped because it was judged hung, and a command refused by the sandbox.
- The declared real end-to-end scenario for this release-level requirement is defined and extended by another task of the same release; this task is proven by the repository test gate and by review.
- Every role that reads command output already has a way to ask the engine for it, so making stored output page-reachable at the execution layer is enough for the consumer task to deliver the tail to the audit, the quality check and the failure contexts.
- The recorded owner decisions settle every policy question this task touches; no owner question is needed and none is asked.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/prompts.md

## Revision History

- 1.0.0 — initial specification for the execution-layer task of the requirement on removing hard character truncation of command output.
- 1.1.0 — requirements and acceptance grouped into cohesive work packages; implementation wording removed.
- 1.2.0 — every work package given a title; indices kept as whole numbers, each appearing once.
- 1.3.0 — a risk reworded without implementation vocabulary.
- 2.0.0 — respecified per the owner's respec: the option of delivering a long single-step observation in one whole chunk into a model's context is removed; the task keeps the storage and page reachability of the complete output of any command (successful or failed) longer than one page without re-running the command, plus the existing preservation of a failed command's output; requirements the owner did not restate are dropped.
- 2.1.0 — requirements and acceptance grouped into three cohesive work packages with whole-number indices; each package covers at most four acceptance criteria and every index appears exactly once; documentation remains verified by review only.
