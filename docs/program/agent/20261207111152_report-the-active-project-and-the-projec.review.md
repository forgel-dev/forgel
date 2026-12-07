# Task Review: Report the active project and the project that owns a folder from the engine

- Task: `20261207111152_report-the-active-project-and-the-projec`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-07T11:44:34+00:00

## Summary

The task attributes a coherent engine-side change: a new project_resolution module that answers (a) which project holds the engine's active work (running/review tasks, else the project whose queued work the engine would advance next, else a definite none) and (b) which project owns a folder (innermost attached repository containing it, else a definite no-match, with a missing/unreadable folder raised as a distinct error), wired to two new parameterized client commands ('active', 'project-for') through the existing JSON envelope, small CLI/unwrap changes, locale strings, a README paragraph describing both questions, both plain no-answer outcomes and a session's recorded choice standing until released, and a unit-test module covering the same. No test removals are reported, no unrelated or generated files are in the attributed set, and the deterministic gate/QA reported pass. I found no requirement violation or quality defect: the resolution logic is deterministic and settles innermost ties with a stable secondary key, the empty/absent answers are success-shaped rather than failures, the folder error is separated from no-match, and the session/release behaviour is documented as behaviour rather than implementation. A minor documentation nit is that the README command table does not repeat 'active', 'project-for' and 'session --release' that the prose paragraph introduces, but the required behaviour is present for a reader and the omission is not a requirement violation.

## Requirements

- FR-1/AC-1: ask which project holds the engine's active work; one successful answer naming that project by the existing identity and name.: pass — active_project returns the ledger project record for a project with a running/review task; the client envelope exposes {id, name} as the test asserts.
- FR-2/AC-2: when nothing is in progress and nothing is waiting, the answer is a successful plain 'none'; a project waiting to be advanced is the answer.: pass — The implementation returns None rather than failing when no active or eligible pending work exists, and falls back to the first project whose queued work the release train would advance; the test asserts ok=true, project null and the plain text.
- FR-3/AC-3: the answer reflects state at the moment of asking, without extra action by the asker.: pass — Each call re-reads the ledger and the project task files; nothing is cached between calls.
- FR-4/AC-4: ask which project owns a folder; one successful answer naming the project whose attached repository contains the root or any nested folder.: pass — project_for_folder resolves the folder and tests containment against layout.control and every manifest-attached repository root for every project.
- FR-5: the folder answer holds for every folder inside an attached repository, whatever arrangement a project keeps its repositories in.: pass — Roots come from the project's own layout metadata (container and linked arrangements via ProjectLayout and program_manifest entries), and containment uses resolved paths and parents rather than a name convention.
- FR-6/AC-5: a folder inside no attached repository is a successful plain no-match naming no project.: pass — The candidate list is empty in that case and None is returned, which the client reports as a success with no project rather than an error.
- FR-7/AC-7: a folder that is missing or unreadable is reported as a failure saying so, distinguishable from the successful no-match.: pass — A dedicated FolderError is raised for missing, non-directory or unreadable paths with the reason, so failure and success-shaped no-match are separate outcomes.
- FR-8/AC-6: where several attached repositories contain the folder, the innermost decides, exactly one project is named, and repeating gives the same answer.: pass — Candidates are ordered by descending path depth with a stable project-id tiebreak and exactly one is returned, so the answer is deterministic and innermost.
- FR-9/AC-8: each conversation is held against at most one chosen project, and never reports two at once.: pass — The session store keeps a single project id per session key and the read view exposes a single project field; the new client wiring reuses that store throughout.
- FR-10/AC-9: a recorded choice is never silently replaced and keeps being reported until the owner changes or releases it.: pass — The choice is only written by the explicit use/session set operations and reported verbatim on read; folder/active answers do not overwrite it, and release clears it to a plain none.
- FR-11: releasing a conversation's choice leaves it plainly with none, after which the asking program's resolution applies again.: pass — The release path clears the stored project and the resulting view reports no project; the README documents the same outcome.
- FR-12/AC-10: each question receives exactly one answer; a failure carries its reason and no success result, a success carries its result and no failure.: pass — Results are returned through the existing envelope with mutually exclusive ok/error fields; a FolderError-only path is treated as the failure shape, other cases as success with project or null.
- FR-13: asking either question or recording/changing/releasing a choice changes nothing else (project advanced, other conversations, project data).: pass — Both questions are read-only over the ledger and project artifacts; session writes touch only the addressed session row.
- FR-14/AC-11: every existing engine question keeps exactly the same answer, outcome and side effects.: pass — The legacy CLI parser is preserved and the new commands are additive (client.py dispatches 'active' and 'project-for' only, extending CLIENT_COMMANDS without altering existing entries).
- FR-15/AC-12 (review-only, judged by reading): public documentation describes both questions, both plain no-answer outcomes and the standing of an owner's recorded choice as behaviour, with no volatile implementation detail.: pass — The README Scripted Client paragraph names 'forgel active' and 'forgel project-for <folder>', states that each names one project or says plainly it names none, states that neither changes work or any session's choice, describes the session selection as durable and switched by use/session, and documents 'session --release' reporting plainly no project. The command table does not repeat the new subcommands, a non-blocking documentation inconsistency only.
- No weakened or deleted tests; the new behaviour is covered by the repository's unit tests.: pass — No test removals were reported, and the attributed test module tests the running/review active answer, the plain no-active answer, folder root/nested ownership, innermost settling, missing/unreadable folder failure as distinct from no-match, and the recorded/released session choice; the deterministic gate reported pass.
- The change as a whole includes every needed file and excludes unrelated, temporary or generated files.: pass — The attributed files (README, client, client_cli, en/ru locales, project_resolution, tests) form a self-consistent set; the only uncommitted entries are runtime bookkeeping under docs/program, which are not attributed to this task.

## Blocking

- none

## Test Removals

- none


