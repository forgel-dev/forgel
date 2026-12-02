# Agent Run: Release audit: The owner cannot see a short recorded observation of a fresh installed client in

- Task: `20261202071007_release-audit-the-owner-cannot-see-a-sho`
- Status: `done`
- Repository: `code`
- Steps: 27
- Finished: 2026-12-02T10:34:51+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The established home for the release observation is the release-in-progress materials directory, so the record is releases/0.4.0/observation.md.
- The installed engine's model readiness and empty project list are conditions blocking the observation, not client behaviour, so they are reported as conditions rather than as evidence of a session.
- The specification's fallback for an observation that cannot be made applies: the record says so plainly, claims no behaviour, and reports the gap instead of filling it from internal checks.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 27
- Estimated input tokens (all calls): 1303158
- Provider input/output tokens: 1841936 / 38855
- Provider cache hit/miss tokens: 1778432 / 63504
- Estimated prompt at the end: 67492 tokens
- State: not needed

## Specification (`docs/program/specs/20261202071007_release-audit-the-owner-cannot-see-a-sho.md`)

# Task Spec: Release audit: The owner cannot see a short recorded observation of a fresh installed client in

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The owner cannot see a short recorded observation of a fresh installed client in |
| Project | — |
| Task | `20261202071007_release-audit-the-owner-cannot-see-a-sho` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-02T10:10:14+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release audit found that nothing the owner can look at shows the delivered interactive client actually working. The behaviours the milestone is judged by — an answer arriving while typing remains possible, actions and diffs shown and decided inside the session, markdown rendered, and the same conversation continuing after a restart — exist only as claims inside internal checks and the engine's own gate. The owner has no short, honest record of one real session with an installed client, so the release cannot be judged on the behaviour it promises.

**Outcome:** One short, human-readable record of a single session exists where a freshly installed copy of the client was used in a working project against an engine that actually answered, and that record shows, in that one session, an answer arriving while the owner kept typing, the agent's actions in order, a file change as a diff decided inside the session, a markdown reply rendered as marked-up text, and the earlier conversation visible and continued after a client restart. The record states its conditions, claims nothing it did not observe, and is reachable from the materials of the release in progress. Client behaviour and the existing automated verification are unchanged.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, comparable to Claude Code at the 20/80 level, not a console wrapper around one ask-answer flow. The owner has repeatedly rejected deliverables that exist only as internal claims: the result must be something the owner can see and judge. The client stays a thin user interface; the engine remains the execution harness.

## User Experience

The owner opens the materials of the release in progress, follows one lead, and reads a few-minute record of one session. In it the owner sees a freshly installed client used in a real project with an engine answering: an answer appearing while the owner keeps typing and the typed message being taken, the actions the agent performed in order with what each acted on and how it ended, a file change shown as a diff and accepted or refused inside the session, a reply rendered as marked-up markdown, and, after the client is restarted, the earlier conversation still there and continued in the same context. Where something did not appear as expected, the record says so instead of smoothing it over.

## Roadmap

—

## Goals

- Give the owner one short, honest, readable observation of a freshly installed client working as an interactive agent environment in a real project.
- Demonstrate inside that single record: an answer arriving while typing remains possible, ordered actions with target and result, a diff decided inside the session, rendered markdown, and continuation of the same conversation after a restart.
- Close the release-audit finding that these behaviours were only inferred from internal checks.
- Leave client behaviour, the engine and the existing automated verification untouched.

## Non-Goals

- Changing client behaviour, adding or altering interactive features, or reworking the terminal interface.
- Changing the engine, its command surface, or its version compatibility behaviour.
- Publishing, tagging, releasing or deploying anything; version assignment and publication belong to the release process.
- A pixel-identical reproduction of another product's screen; the record shows behaviour, not visual cloning.
- Adding any automated check that reads documentation, or any assertion over documentation text.
- Removing, skipping or weakening existing automated verification.
- Reproducing the previously cancelled machine-readable-failures work.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Rework Forgel Code into a full interactive agent environment like Claude Code; the existing console utility with one input-output stream is explicitly rejected. | D-008 — owner: 'Сейчас `forgel-code` это просто консольная утилита с вводом. Это не то что планировалось изначально: должна быть полноценная интерактивная агентская среда по типу Claude Code.' |
| — | The 20/80 requirement means a real working slice of Claude Code functionality, not the roughly 1% delivered by earlier console iterations. | D-009 — owner: 'ИСХОДНОЕ ТРЕБОВАНИЕ БЫЛО ФУНКЦИОНАЛ CLAUDE CODE ПО ПАРЕТО-ПРИНЦИПУ 20/80 - НИ РАЗУ ОНО НЕ БЫЛО УДОВЛЕТВОРЕНО...' |
| — | The client must provide non-linear input and output, keyboard handling such as arrows, unlimited input length and markdown highlighting. | D-010 — owner statement recorded in the decision log |
| — | The agent dialog must show tool calls and actions, diffs, markdown-highlighted replies and context and history, and must not be a single-threaded input-output loop. | D-011 — owner statement recorded in the decision log |
| — | Forgel Code is a thin user interface over the Forgel engine; the parameterized engine surface remains and the chat mode is what gets replaced. | D-002 and D-012 — owner statements recorded in the decision log |
| — | The client lives alongside the engine, in the second public product of the same owner organisation. | D-005 and D-013 — owner statements recorded in the decision log |
| — | The blocked Forgel Code release must be replanned repeatedly if necessary rather than left as one oversized task. | D-016 — owner repeated 'Перепланируй релиз' |
| — | The Forgel engine may be changed in this release if required; it is not required for this task, so the engine is left alone. | D-017 — owner: 'Да можешь менять движок в этом релизе если это требуется' |
| — | The invented machine-readable-failures work is cancelled and is not part of this milestone. | D-015 — owner cancellation recorded in the decision log |

## Functional Requirements

- **FR-1**: The materials of the release in progress carry one short, human-readable record of a single observation session.
- **FR-2**: The observation is made with a copy of the client installed for ordinary use rather than a development copy, in a working project, in an ordinary terminal, against an engine that actually answers.
- **FR-3**: The record states the conditions of the observation — installed copy, working project, engine answering, ordinary terminal — and says nothing about the machine beyond what a reader needs to judge it.
- **FR-4**: The record is short enough to read in a few minutes and is organised so that each demonstrated behaviour is easy to locate.
- **FR-5**: The record shows an answer arriving while the input line remained usable, and a further message typed during that answer being accepted in the same session.
- **FR-6**: In the same session, the record shows the actions the agent performed in the order they occurred, each with what it acted on and how it ended.
- **FR-7**: In the same session, the record shows a file change as a diff whose added and removed content are distinguishable, and shows the decision to keep or refuse that change being taken inside the session.
- **FR-8**: In the same session, the record shows a reply rendered as marked-up text with a heading, a list, emphasis, inline code, a code block, a table and a quote, rather than as raw characters.
- **FR-9**: The record shows that after the client was restarted the earlier conversation was visible, and that a new message continued that same conversation with its earlier context.
- **FR-10**: The record reports what was observed and not what was expected: behaviour that did not appear or that deviated is stated explicitly, and no behaviour that failed is presented as working.
- **FR-11**: If the observation could not be made, the record says so plainly and claims no behaviour, and the gap is reported rather than filled from internal checks.
- **FR-12**: The owner-facing instructions for starting and using the client stay consistent with what the record shows; that text is settled by reading it.
- **FR-13**: The client's behaviour is unchanged, and no existing automated verification is removed, skipped or weakened.

## User Stories

- As the owner, I want one short record of a real session with an installed client so that I can see the promised interactive behaviour instead of being told about it.
- As the owner, I want that record to show, in one session, an answer arriving while I keep typing, the agent's actions and a change decided inside the session, a rendered markdown reply, and my conversation continuing after a restart, so that I can judge the 20/80 benchmark myself.
- As the owner, I want the record to say plainly what did not work, so that I am never again handed a claim that turns out to be inferred from internal checks.

## Acceptance Criteria

- **AC-1**: A reader of the materials of the release in progress finds one short record of a single session in which an installed copy of the client was used in a working project against an engine that actually answered, and the record states those conditions.
- **AC-2**: The whole record reads in a few minutes and each required behaviour is easy to locate within it.
- **AC-3**: The record shows an answer arriving while the input line stayed usable, and a message typed during that answer being accepted in the same session.
- **AC-4**: The record shows the agent's actions in the order they occurred, each with what it acted on and how it ended.
- **AC-5**: The record shows a file change as a diff with distinguishable additions and removals, and the decision on that change taken inside the session.
- **AC-6**: The record shows a reply rendered as marked-up text, and after a client restart the earlier conversation visible and continued in the same context.
- **AC-7**: Nothing in the record presents an unobserved or failed behaviour as working, and where the observation could not be made the record says so and claims no behaviour.
- **AC-8**: The owner-facing instructions for starting and using the client read consistently with the record, and no automated check that reads documentation was added.
- **AC-9**: All existing automated verification still passes, and none of it was removed, skipped or weakened.

## Work Packages

### 1. A recorded observation made with an installed client
- The materials of the release in progress carry one short, human-readable record of a single observation session.
- The observation is made with a copy of the client installed for ordinary use rather than a development copy, in a working project, in an ordinary terminal, against an engine that actually answers.
- The record states the conditions of the observation — installed copy, working project, engine answering, ordinary terminal — and says nothing about the machine beyond what a reader needs to judge it.
- The record is short enough to read in a few minutes and is organised so that each demonstrated behaviour is easy to locate.
- A reader of the materials of the release in progress finds one short record of a single session in which an installed copy of the client was used in a working project against an engine that actually answered, and the record states those conditions.
- The whole record reads in a few minutes and each required behaviour is easy to locate within it.

### 2. An answer that arrives while the owner keeps typing
- The record shows an answer arriving while the input line remained usable, and a further message typed during that answer being accepted in the same session.
- The record shows an answer arriving while the input line stayed usable, and a message typed during that answer being accepted in the same session.

### 3. Visible agent actions and in-session decisions on changes
- In the same session, the record shows the actions the agent performed in the order they occurred, each with what it acted on and how it ended.
- In the same session, the record shows a file change as a diff whose added and removed content are distinguishable, and shows the decision to keep or refuse that change being taken inside the session.
- The record shows the agent's actions in the order they occurred, each with what it acted on and how it ended.
- The record shows a file change as a diff with distinguishable additions and removals, and the decision on that change taken inside the session.

### 4. Marked-up replies and a conversation that survives a restart
- In the same session, the record shows a reply rendered as marked-up text with a heading, a list, emphasis, inline code, a code block, a table and a quote, rather than as raw characters.
- The record shows that after the client was restarted the earlier conversation was visible, and that a new message continued that same conversation with its earlier context.
- The record shows a reply rendered as marked-up text, and after a client restart the earlier conversation visible and continued in the same context.

### 5. Honest reporting, consistent instructions and untouched behaviour
- The record reports what was observed and not what was expected: behaviour that did not appear or that deviated is stated explicitly, and no behaviour that failed is presented as working.
- If the observation could not be made, the record says so plainly and claims no behaviour, and the gap is reported rather than filled from internal checks.
- The owner-facing instructions for starting and using the client stay consistent with what the record shows; that text is settled by reading it.
- The client's behaviour is unchanged, and no existing automated verification is removed, skipped or weakened.
- Nothing in the record presents an unobserved or failed behaviour as working, and where the observation could not be made the record says so and claims no behaviour.
- The owner-facing instructions for starting and using the client read consistently with the record, and no automated check that reads documentation was added.
- All existing automated verification still passes, and none of it was removed, skipped or weakened.

## Scope Boundaries

- One recorded observation of a single session with a freshly installed copy of the client used in a working project against an engine that answers.
- The record demonstrates, in that one session, streaming answers with typing still possible, ordered actions with target and result, a diff decided inside the session, rendered markdown, and continuation of the same conversation after a restart.
- The record states the conditions of the observation and reports honestly anything that did not appear or deviated.
- The record is short and reachable from the materials of the release in progress.
- Keeping the owner-facing instructions for starting and using the client consistent with the record, with that text judged by reading it.
- Changing client behaviour, adding or altering interactive features, or reworking the terminal interface.
- Changing the engine, its command surface, or its version compatibility behaviour.
- Publishing, tagging, releasing or deploying anything; version assignment and publication belong to the release process.
- A pixel-identical reproduction of another product's screen; the record shows behaviour, not visual cloning.
- Adding any automated check that reads documentation, or any assertion over documentation text.
- Removing, skipping or weakening existing automated verification.
- Reproducing the previously cancelled machine-readable-failures work.

## Risks

- The central risk is repeating the failure this task exists to fix: producing another internal claim, or a record assembled from expectations and internal checks instead of a session actually run.
- No engine may be reachable where the observation is made, in which case the honest result is a record stating the observation could not be made and the release-audit gap stays open; the record must never be filled with simulation.
- An interactive terminal session may be hard to drive where the work runs; substituting a non-interactive run would leave streaming, typing during an answer, in-session decisions and restart continuation undemonstrated.
- The record could grow long and detailed enough to re-create the earlier failure where judging evidence exhausted the inspection it was given; brevity is a requirement, not a preference.
- A record that truthfully shows one behaviour failing may still block the release; that is preferable to a fabricated pass but should be expected.
- Continuing the same conversation after a restart depends on the session state surviving restarts; if it does not, the record exposes a real defect that this task does not fix.
- Existing owner-facing instructions may already promise behaviour the record shows differently, which turns this into a correction of that text rather than only a recording task.
- A cancelled earlier release of the same product and old blocked audit work can keep the release process looping even after this record exists.

## Open Questions

- None.

## Assumptions

- The established release materials of the release in progress are the natural home for such an observation, so the record is placed there rather than in a new top-level area.
- An answering engine is available in the environment where the observation is made; if it is not, the honest 'could not be observed' record is the acceptable outcome and the gap is reported, not hidden.
- A short written walkthrough is enough to be 'recorded'; a video or images are neither required nor forbidden.
- Where a file change needs a decision, the engine's existing confirmation step is surfaced inside the session rather than duplicated by the client.
- The owner-facing instructions for starting and using the client are the only documentation that must stay consistent with the record.
- The record describes one session only; it is not a test plan and not a regression report.
- The record is judged by reading it, so it avoids detail a reader cannot settle from the text alone.

## Related Documents

- README.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for the release-audit finding that no visible observation of a freshly installed client exists.
- 1.1.0 — respec: grouped requirements and acceptance criteria into cohesive work packages capped at four acceptance criteria each, removed implementation and process detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions, and dropped the carried test command from acceptance.
- 1.2.0 — respec: gave every work package an explicit title and kept the remaining content unchanged.
- 1.3.0 — respec: removed remaining implementation wording from constraints (version-control and repository references) and restated the untouched-verification requirement in behaviour terms.


## Summary

Added one short observation record to the materials of the release in progress (releases/0.4.0/observation.md). I attempted the observation with the real installed path: installed the client for ordinary use with this repository's installer into the sandbox user prefix (client-only, profile untouched) and started it from a directory unrelated to the source tree, where it reported forgel-code 0.3.0 and minimum engine 0.1.0. The installed forgel engine 0.1.0 answers its version report and satisfies that minimum, but the engine lists no projects, refuses project-scoped work with "no project selected", and its readiness report says "model not configured; free text disabled", so it cannot answer a free-form request; the recorder also has no ordinary interactive terminal (its surface takes commands, not keystrokes, and cannot render the session faithfully). The observation therefore could not be made. Per the specification's explicit fallback, the record states the conditions, lists each required in-session behaviour as not observed, claims no behaviour, reports that the release-audit gap stays open, says nothing is taken from internal checks, and notes that the owner-facing instructions describe behaviour this record does not confirm and were not changed. No client code, engine, tests or owner-facing instructions were changed; no automated check that reads documentation was added. Evidence: python3 -m unittest discover -s tests ran the full gate twice, 588 tests OK both times.

## Files Changed

- `releases/0.4.0/observation.md`

## Commands

- `["ls", "-la", "releases", "tests/engine", "tests/stub_engine"]` → exit 0
- `["python3", "-c", "import shutil,os;print(shutil.which('forgel'));print(shutil.which('forgel-code'));print(os.environ.get('PATH'));print(os.path.expanduser('~/.local/bin'));print(sorted(os.listdir(os.path.expanduser('~/.local/bin'))) if os.path.isdir(os.path.expanduser('~/.local/bin')) else 'none')"]` → exit 0
- `["ls", "docs", "releases/0.2.0", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-c", "import importlib.util as u; print(u.find_spec('forgel')); print(u.find_spec('forgel_code'))"]` → exit 0
- `["python3", "-c", "import importlib.metadata as m;\nfor n in ('forgel','forgel-code'):\n try: print(n, m.version(n))\n except Exception as e: print(n, type(e).__name__)"]` → exit 0
- `["python3", "-c", "import os; print('HOME=', os.environ.get('HOME')); print('FORGEL_HOME=', os.environ.get('FORGEL_HOME')); print('FORGEL_ENGINE=', os.environ.get('FORGEL_ENGINE')); print('XDG_DATA_HOME=', os.environ.get('XDG_DATA_HOME')); print('TMPDIR=', os.environ.get('TMPDIR')); print('PWD=', os.getcwd())"]` → exit 0
- `["python3", "-c", "import sys,os; print('PYTHONPATH=', os.environ.get('PYTHONPATH')); print('\\n'.join(sys.path))"]` → exit 0
- `["python3", "-m", "forgel", "version", "--json"]` → exit 0
- `["python3", "-m", "forgel", "--help"]` → exit 0
- `["python3", "-m", "forgel", "status", "--json"]` → exit 1
- `["sh", "install.sh", "--help"]` → exit 0
- `["python3", "-c", "import subprocess,os; env=dict(os.environ, FORGEL_CODE_SOURCE=os.getcwd(), FORGEL_CODE_NO_MODIFY_PATH='1'); r=subprocess.run(['sh','install.sh','--client-only'],env=env,text=True,capture_output=True); print(r.returncode); print(r.stdout); print(r.stderr)"]` → exit 0
- `["python3", "-m", "forgel", "list", "--json"]` → exit 2
- `["python3", "-m", "forgel", "session", "--help"]` → exit 0
- `["python3", "-m", "forgel", "say", "--help"]` → exit 0
- `["python3", "-m", "forgel", "list"]` → exit 0
- `["python3", "-c", "import os; print(sorted(k for k in os.environ if any(t in k.upper() for t in ('API','KEY','OPENAI','ANTHROPIC','PROVIDER','MODEL','FORGEL'))))"]` → exit 0
- `["python3", "-m", "forgel", "init", "--help"]` → exit 0
- `["python3", "-m", "forgel", "config", "--help"]` → exit 0
- `["python3", "-m", "forgel", "doctor", "--json"]` → exit 2
- `["python3", "-m", "forgel", "adopt", "--help"]` → exit 0
- `["python3", "-m", "forgel", "doctor"]` → exit 1
- `["python3", "-c", "import subprocess,os; home=os.environ['HOME']; env=dict(os.environ, PATH=os.path.join(home,'.local','bin')+os.pathsep+os.environ['PATH']); launcher=os.path.join(home,'.local','bin','forgel-code');\nfor args in (['--version'],['status']):\n r=subprocess.run([launcher]+args,env=env,text=True,capture_output=True,timeout=120); print('$', ' '.join(args), '->', r.returncode); print(r.stdout); print(r.stderr)"]` → exit 0
- `["python3", "-c", "import subprocess,os,tempfile; home=os.environ['HOME']; env=dict(os.environ, PATH=os.path.join(home,'.local','bin')+os.pathsep+os.environ['PATH']); launcher=os.path.join(home,'.local','bin','forgel-code'); cwd=tempfile.mkdtemp(prefix='observation-place-');\nfor args in (['--version'],['status']):\n r=subprocess.run([launcher]+args,env=env,text=True,capture_output=True,timeout=120,cwd=cwd); print('$',' '.join(args),'->',r.returncode); print(r.stdout); print(r.stderr)"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
............................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 588 tests in 403.121s

OK

```

## Actions

- run: ['ls', '-la', 'releases', 'tests/engine', 'tests/stub_engine'] — Inspect release materials and test engine stubs to understand where the record belongs
- read_file: README.md — Owner-facing instructions must stay consistent with the record
- read_files: 4 file(s) — Understand release-material conventions and any related existing verification
- run: ['bash', '-lc', "which forgel; which forgel-code; python3 --version; ls ~/.local/bin 2>/dev/null | head; echo '---'; forgel --version 2>&1 | head -3"] — Check whether an installed client and an answering engine exist in this environment
- run: ['python3', '-c', "import shutil,os;print(shutil.which('forgel'));print(shutil.which('forgel-code'));print(os.environ.get('PATH'));print(os.path.expanduser('~/.local/bin'));print(sorted(os.listdir(os.path.expanduser('~/.local/bin'))) if os.path.isdir(os.path.expanduser('~/.local/bin')) else 'none')"] — Determine whether a real installed client and engine are available for the observation
- run: ['ls', 'docs', 'releases/0.2.0', 'tests'] — Inspect documentation and release material layout
- run: ['/Users/okalistratov/.local/bin/forgel', 'version', '--json'] — Check whether the installed engine actually answers
- run: ['/Users/okalistratov/.local/bin/forgel-code', '--version'] — Check the installed client version
- search_files: observ|recorded session|freshly installed|installed copy @ . *.md — Look for any existing observation record or related release material
- search_files: 0\.4\.0|Unreleased|release in progress @ . *.md — Find materials that belong to the release in progress
- read_file: docs/engine-contract.md — Establish the authoritative engine contract the observation would rely on
- read_file: tests/stream_engine.py — See what a stand-in answering engine provides for interactive scenarios
- search_files: releases/|release\.md|plan\.md @ . *.py — Find whether anything in the repository defines where release materials live
- search_files: observation|walkthrough|transcript|session record @ . *.py — Check for existing observation-related tooling or conventions
- read_files: 3 file(s) — Match the established shape and language of release materials
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Establish the repository test gate before and after the documentation change
- search_files: README|\.md\b @ tests *.py — Confirm no existing automated check reads documentation
- write_file: releases/0.4.0/observation.md — Record the honest outcome of the attempted observation in the release-in-progress materials
- run: ['python3', '-c', "import importlib.util as u; print(u.find_spec('forgel')); print(u.find_spec('forgel_code'))"] — Determine whether the real engine is available as an importable installed program
- run: ['python3', '-c', "import importlib.metadata as m;\nfor n in ('forgel','forgel-code'):\n try: print(n, m.version(n))\n except Exception as e: print(n, type(e).__name__)"] — Check installed package versions for the client and engine
- read_files: 3 file(s) — Know the client version, install entry point and what a fresh install would produce
- run: ['python3', '-c', "import os; print('HOME=', os.environ.get('HOME')); print('FORGEL_HOME=', os.environ.get('FORGEL_HOME')); print('FORGEL_ENGINE=', os.environ.get('FORGEL_ENGINE')); print('XDG_DATA_HOME=', os.environ.get('XDG_DATA_HOME')); print('TMPDIR=', os.environ.get('TMPDIR')); print('PWD=', os.getcwd())"] — Understand the writable home and engine configuration available for an observation
- run: ['python3', '-c', "import sys,os; print('PYTHONPATH=', os.environ.get('PYTHONPATH')); print('\\n'.join(sys.path))"] — See how the installed engine package is reachable
- run: ['python3', '-m', 'forgel', 'version', '--json'] — Test whether the installed engine actually answers its version report
- run: ['python3', '-m', 'forgel', '--help'] — Learn the installed engine's command surface before driving a session
- run: ['python3', '-m', 'forgel', 'status', '--json'] — Check whether the engine has a working project configured
- run: ['sh', 'install.sh', '--help'] — Confirm the repository installer runs in this environment
- run: ['python3', '-c', "import subprocess,os; env=dict(os.environ, FORGEL_CODE_SOURCE=os.getcwd(), FORGEL_CODE_NO_MODIFY_PATH='1'); r=subprocess.run(['sh','install.sh','--client-only'],env=env,text=True,capture_output=True); print(r.returncode); print(r.stdout); print(r.stderr)"] — Install the current client into the sandbox home for the observation
- run: ['python3', '-m', 'forgel', 'list', '--json'] — See whether the engine has any working project available for the observation
- run: ['python3', '-m', 'forgel', 'session', '--help'] — Check how the installed engine selects a project
- run: ['python3', '-m', 'forgel', 'say', '--help'] — Check whether the installed engine implements the client's request command
- run: ['python3', '-m', 'forgel', 'list'] — List the projects the engine knows about
- run: ['python3', '-c', "import os; print(sorted(k for k in os.environ if any(t in k.upper() for t in ('API','KEY','OPENAI','ANTHROPIC','PROVIDER','MODEL','FORGEL'))))"] — Learn, without values, whether a model provider is configured for the engine
- run: ['python3', '-m', 'forgel', 'init', '--help'] — See what creating a working project requires
- run: ['python3', '-m', 'forgel', 'config', '--help'] — See the engine configuration surface
- run: ['python3', '-m', 'forgel', 'doctor', '--json'] — Learn whether the engine has a usable model provider and project setup
- run: ['python3', '-m', 'forgel', 'adopt', '--help'] — See whether a working project can be created without a model
- run: ['python3', '-m', 'forgel', 'doctor'] — Check the engine's reported readiness, including any model provider
- run: ['python3', '-c', "import subprocess,os; home=os.environ['HOME']; env=dict(os.environ, PATH=os.path.join(home,'.local','bin')+os.pathsep+os.environ['PATH']); launcher=os.path.join(home,'.local','bin','forgel-code');\nfor args in (['--version'],['status']):\n r=subprocess.run([launcher]+args,env=env,text=True,capture_output=True,timeout=120); print('$', ' '.join(args), '->', r.returncode); print(r.stdout); print(r.stderr)"] — Run the freshly installed client against the installed engine
- run: ['python3', '-c', "import subprocess,os,tempfile; home=os.environ['HOME']; env=dict(os.environ, PATH=os.path.join(home,'.local','bin')+os.pathsep+os.environ['PATH']); launcher=os.path.join(home,'.local','bin','forgel-code'); cwd=tempfile.mkdtemp(prefix='observation-place-');\nfor args in (['--version'],['status']):\n r=subprocess.run([launcher]+args,env=env,text=True,capture_output=True,timeout=120,cwd=cwd); print('$',' '.join(args),'->',r.returncode); print(r.stdout); print(r.stderr)"] — Run the installed copy from a directory unrelated to the source tree
- write_file: releases/0.4.0/observation.md — Replace the draft with the record of what was actually found and attempted
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Confirm the documentation-only change leaves all existing verification passing
- edit_file: releases/0.4.0/observation.md — State the install conditions precisely so the record does not overclaim a default install
- read_file: _build_backend.py — Confirm the install did not write generated files into the repository
- read_file: releases/0.4.0/observation.md — Verify the final record reads cleanly and claims nothing unobserved
