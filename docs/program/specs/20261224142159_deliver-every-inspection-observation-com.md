# Task Spec: Deliver every inspection observation completely or page by page to the read-only roles

## Document Information

| Field | Value |
|-------|-------|
| Feature | Deliver every inspection observation completely or page by page to the read-only roles |
| Project | — |
| Task | `20261224142159_deliver-every-inspection-observation-com` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-24T15:07:55+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A role that looks at a project read-only — planning, requirements writing, product, controlling, review, dependency and adoption inspection, chat — receives a repository listing that stops after a fixed number of entries and search results that stop after a fixed number of matches with each matching line cut to a fixed number of characters. The remainder, including the last entries and the end of a match, cannot be requested at all, so a role reasons about a partial view of the project without being able to reach the rest. Some roles also reduce the inspection observation they receive to a fixed number of characters, and the project documentation presents a bounded listing and a bounded search as normal behaviour.

**Outcome:** Every observation a role receives from inspecting a project — the repository listing, search results and file content — is delivered whole when it fits one page and otherwise page by page through the same standard pagination the product uses for its other paged material: the material a role receives carries the observation's first page and its tail page with a manifest naming its full size, its page count and how to request any page, and any page is obtainable on request without repeating the inspection. No fixed number of entries or matches and no fixed character cut leaves any part, including the end, unreachable for any role that inspects a project, whether it is carrying out the work or inspecting read-only. The project documentation describes this complete or page-by-page delivery instead of stating a fixed stop for a listing or a search.

## Product Intent

Forgel reaches its decisions from the evidence of the real project, and its stated behaviour is honest about what a role is shown. The evidence a role inspects must therefore be complete or fully page-reachable, never silently bounded, in the same way the product already treats long command output and the other paged material.

## User Experience

A role inspecting a project sees a small listing or a small search result whole. When the listing or the search result is larger than one page, the role receives its first page and its tail page together with a manifest naming the full size, the page count and how to request any page, and asking for any page returns exactly that part of the same observation without doing the inspection again; the last entry of the listing and the last character of the last match are reachable. The complete observation stays available page by page for the rest of the run. A reader of the project documentation finds there that a listing, a search and file content are delivered whole or page by page with the end obtainable, and finds no statement that a listing or a search stops after a fixed number of entries or matches as normal behaviour.

## Roadmap

—

## Goals

- Deliver every inspection observation to every role that inspects a project whole when it fits one page and otherwise page by page, with every part including the end obtainable without repeating the inspection.
- Remove the fixed entry count from the repository listing and the fixed match count and per-match character cut from the search, so no remainder is unreachable.
- Keep the complete observation available page by page for the run.
- Make the project documentation describe the complete or page-by-page delivery and drop any statement that a listing or a search stops after a fixed number of entries or matches.

## Non-Goals

- Command output of commands run in a project and the retained records of failed commands — these belong to the command-output requirement of the same release and are not re-designed here.
- Web search and web fetch results, whose count comes from an outside provider.
- Redesign of the working agent's already delivered pagination of its own step observations; it stays as it is and is only required to keep holding.
- The Forgel Code client, an SDK, a Telegram bot and a web interface — separate future releases.
- Migration of the daemon API to a network-facing HTTP REST service and parallel work on several projects in one daemon — separate later releases recorded on the roadmap.
- Any automated check, guard or assertion that reads a documentation text.
- Introducing any new fixed character or count limit that again leaves a remainder of a listing or a search unreachable.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Hard character cuts of command output are removed: the full output reaches every reading role whole or page by page with the tail reachable, tests verify the tail reaches audit, QA and context instead of fixing the cut, documentation does not describe truncation as normal, and other places where a cut hides the tail are checked and fixed too. | User decision log D-155 (owner's message adding the no-truncation requirement to the replanned release) |
| — | Tail truncation of failure contexts is removed so full text reaches prompts, and long-context tests must verify the tail reaches the prompt. | User decision log D-080 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log D-123, D-143 |
| — | End-to-end rules are binding: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | User decision log D-142 |
| — | The engine may be changed where that is required to achieve the goal. | User decision log D-141 (earlier D-121) |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | User decision log D-085, D-087 |

## Functional Requirements

- **FR-1**: A1: Every observation a role receives from inspecting a project — the repository listing, search results and file content — is delivered whole when it fits one page and otherwise page by page through the same standard pagination the product uses for its other paged material: the material carries the observation's first page and its tail page together with a manifest naming its full size, its page count and how to request any page.
- **FR-2**: A2: Any page of a paged inspection observation is obtainable on request and returns exactly that part of the stored observation without repeating the inspection that produced it; the complete observation stays available for the run, so all pages together are the complete observation, and file content keeps every character, including the end of a line longer than a page, obtainable.
- **FR-3**: A3: The same complete or page-by-page delivery holds for every role that inspects a project, both the role carrying out the work and the roles inspecting read-only (planning, requirements writing, product, controlling, review, dependency and adoption inspection, chat), and no role receives an inspection observation reduced to a fixed number of characters whose remainder cannot be requested.
- **FR-4**: B1: A repository listing returns every entry in the inspected scope; no fixed number of entries stops the listing, and a listing larger than one page is obtainable in full page by page, including its last entries.
- **FR-5**: B2: A repository listing ends with no marker hiding entries that cannot be requested; where paths are excluded from inspection as a matter of scope (control process records, secret-like files, generated and binary directories), those paths are excluded and no other entry is dropped.
- **FR-6**: C1: A search returns every match in the inspected scope; no fixed number of matches stops the search, and a search result larger than one page is obtainable in full page by page, including its last match.
- **FR-7**: C2: Every character of each match is reachable: a matching line is not cut to a fixed number of characters, and a matching line longer than one page is delivered across pages with every character from its first to its last obtainable.
- **FR-8**: C3: Obtaining further pages of a search result does not run the search again; the stored result is served page by page and the search happens once.
- **FR-9**: D1: The project documentation describes inspection observations — repository listing, search results and file content — as delivered whole when they fit one page and otherwise page by page with every part, including the end, obtainable; no documentation passage presents a repository listing or a search that stops after a fixed number of entries or matches as normal behaviour.

## User Stories

- As the planner deciding a release, I want the whole repository listing and every search match, including their end, so that I plan against the real project and not its first page.
- As the requirements writer, I want a large listing or search result delivered page by page with any page reachable, so that no part of the repository evidence is hidden from the specification.
- As the reviewer or the release auditor inspecting read-only, I want an inspection observation larger than one page delivered as its first page, its tail page and a manifest, and any page obtainable without repeating the inspection, so that my verdict never rests on a partial view.
- As the owner reading the project documentation, I want it to describe complete or page-by-page delivery instead of presenting a bounded listing or search as normal behaviour.

## Acceptance Criteria

- **AC-1**: A-1: An inspection observation larger than one page reaches a read-only role as its first page and its tail page with a manifest naming its full size, its page count and how to request any page, and a requested page returns exactly that part of the observation, including its end, while the inspection happens once — judged by the repository's own gate.
- **AC-2**: A-2: No role that inspects a project receives an inspection observation reduced to a fixed number of characters whose remainder cannot be requested — judged by the repository's own gate.
- **AC-3**: B-1: A repository listing larger than one page is obtainable in full page by page, including its last entries, by every role that inspects a project — judged by the repository's own gate.
- **AC-4**: B-2: A repository listing larger than the previous fixed entry count contains every entry in the inspected scope and ends with no marker hiding entries that cannot be requested — judged by the repository's own gate.
- **AC-5**: C-1: A search with more matches than one page returns every match, with every character of each match reachable, page by page and without repeating the search — judged by the repository's own gate.
- **AC-6**: C-2: A match on a line longer than one page, and a search result whose last match lies beyond the previous fixed match count, are both obtainable in full across pages with no fixed character cut hiding the end — judged by the repository's own gate.
- **AC-7**: D-1: No documentation passage states that a repository listing or a search stops after a fixed number of entries or matches as normal behaviour, and the documentation describes complete or page-by-page delivery with the end obtainable — judged by review of the documentation text.

## Work Packages

### 1. Complete or page-by-page inspection observations for every inspecting role
- A1: Every observation a role receives from inspecting a project — the repository listing, search results and file content — is delivered whole when it fits one page and otherwise page by page through the same standard pagination the product uses for its other paged material: the material carries the observation's first page and its tail page together with a manifest naming its full size, its page count and how to request any page.
- A2: Any page of a paged inspection observation is obtainable on request and returns exactly that part of the stored observation without repeating the inspection that produced it; the complete observation stays available for the run, so all pages together are the complete observation, and file content keeps every character, including the end of a line longer than a page, obtainable.
- A3: The same complete or page-by-page delivery holds for every role that inspects a project, both the role carrying out the work and the roles inspecting read-only (planning, requirements writing, product, controlling, review, dependency and adoption inspection, chat), and no role receives an inspection observation reduced to a fixed number of characters whose remainder cannot be requested.
- A-1: An inspection observation larger than one page reaches a read-only role as its first page and its tail page with a manifest naming its full size, its page count and how to request any page, and a requested page returns exactly that part of the observation, including its end, while the inspection happens once — judged by the repository's own gate.
- A-2: No role that inspects a project receives an inspection observation reduced to a fixed number of characters whose remainder cannot be requested — judged by the repository's own gate.

### 2. Repository listing without a fixed entry bound
- B1: A repository listing returns every entry in the inspected scope; no fixed number of entries stops the listing, and a listing larger than one page is obtainable in full page by page, including its last entries.
- B2: A repository listing ends with no marker hiding entries that cannot be requested; where paths are excluded from inspection as a matter of scope (control process records, secret-like files, generated and binary directories), those paths are excluded and no other entry is dropped.
- B-1: A repository listing larger than one page is obtainable in full page by page, including its last entries, by every role that inspects a project — judged by the repository's own gate.
- B-2: A repository listing larger than the previous fixed entry count contains every entry in the inspected scope and ends with no marker hiding entries that cannot be requested — judged by the repository's own gate.

### 3. Search without a fixed match bound and with full match text
- C1: A search returns every match in the inspected scope; no fixed number of matches stops the search, and a search result larger than one page is obtainable in full page by page, including its last match.
- C2: Every character of each match is reachable: a matching line is not cut to a fixed number of characters, and a matching line longer than one page is delivered across pages with every character from its first to its last obtainable.
- C3: Obtaining further pages of a search result does not run the search again; the stored result is served page by page and the search happens once.
- C-1: A search with more matches than one page returns every match, with every character of each match reachable, page by page and without repeating the search — judged by the repository's own gate.
- C-2: A match on a line longer than one page, and a search result whose last match lies beyond the previous fixed match count, are both obtainable in full across pages with no fixed character cut hiding the end — judged by the repository's own gate.

### 4. Documentation states complete or page-by-page inspection delivery
- D1: The project documentation describes inspection observations — repository listing, search results and file content — as delivered whole when they fit one page and otherwise page by page with every part, including the end, obtainable; no documentation passage presents a repository listing or a search that stops after a fixed number of entries or matches as normal behaviour.
- D-1: No documentation passage states that a repository listing or a search stops after a fixed number of entries or matches as normal behaviour, and the documentation describes complete or page-by-page delivery with the end obtainable — judged by review of the documentation text.

## End-to-end Scope

—

## Scope Boundaries

- Delivery of read-only project inspection observations — the repository listing, search results and file content — to every role that inspects a project, both the role carrying out the work and the roles inspecting read-only.
- Removal of the fixed entry count that stops a repository listing and of the fixed match count and per-match character cut that stop a search result, so every part of the result including its end is obtainable.
- Page-by-page delivery of an inspection observation larger than one page to the roles that inspect read-only, with any page obtainable without repeating the inspection, and retention of the complete observation.
- Correction of the project documentation passages that describe a bounded listing or search as normal behaviour.
- Command output of commands run in a project and the retained records of failed commands — these belong to the command-output requirement of the same release and are not re-designed here.
- Web search and web fetch results, whose count comes from an outside provider.
- Redesign of the working agent's already delivered pagination of its own step observations; it stays as it is and is only required to keep holding.
- The Forgel Code client, an SDK, a Telegram bot and a web interface — separate future releases.
- Migration of the daemon API to a network-facing HTTP REST service and parallel work on several projects in one daemon — separate later releases recorded on the roadmap.
- Any automated check, guard or assertion that reads a documentation text.
- Introducing any new fixed character or count limit that again leaves a remainder of a listing or a search unreachable.

## Risks

- A role that can receive pages but has no way to ask for one still sees only the first page and the manifest; missing that for one role leaves that role's view partial.
- Some roles reduce an inspection observation to a fixed number of characters before it reaches them; fixing only the inspection itself would leave the end hidden on those paths.
- Removing the fixed bounds lets a very large listing or search result through; the material a role receives must stay bounded by paging rather than by dropping the remainder.
- A single matching line may be as large as the file it sits in; paging must carry such a line across pages with every character reachable.
- Existing assertions may treat the bounded listing or search as expected behaviour; rewriting them must not weaken the coverage of the excluded scope or of the rest of the inspection behaviour.
- Several documentation passages state the old bound; missing one leaves documentation that presents a bounded listing or search as normal behaviour, which review would reject.
- A regression in how a read-only role receives its material would be caught later than this task, in the release-wide real run over the whole declared set.

## Open Questions

- None.

## Assumptions

- A page is the product's existing paginated unit: the same size its other paged material uses, with a manifest naming full size, page count and how to request any page.
- An inspection observation is the result of a read-only look at the project — the repository listing, search results and file content — and not the output of a command run in the project.
- The complete observation stays available with the run's other stored observations, and asking for a page reads that stored text rather than repeating the inspection.
- Roles that look at the project read-only have the same way of asking for a page that the product already offers wherever paged material is delivered, and asking for a page returns an inspection observation the same way it returns other paged material.
- Scope exclusions stay as they are: control process records, secret-like files, and generated or binary directories remain outside inspection; this task is about entries and matches dropped by a fixed bound or a fixed character cut.
- The corrected documentation covers the project's statement of what a role is shown and every other passage that names a fixed bound on a listing or a search.
- A listing or a search larger than one page reaching a read-only role is proven by the repository's own gate; the release-wide real run over the whole declared set catches a regression in how a role receives its material.

## Related Documents

- docs/agent-context.md
- docs/engine-behaviour.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification for the task: complete or page-by-page delivery of repository listing, search results and file content to every role that inspects a project, removal of the fixed entry and match limits and of the per-match character cut, and correction of the documentation that presents them as normal.
- 1.1.0 — requirements and acceptance grouped into four cohesive work packages of at most four acceptance criteria each; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — each work package carries an explicit title.
