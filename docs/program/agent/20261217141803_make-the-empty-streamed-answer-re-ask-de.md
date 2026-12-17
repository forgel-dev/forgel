# Agent Run: Make the empty-streamed-answer re-ask deterministic and the unit suite green

- Task: `20261217141803_make-the-empty-streamed-answer-re-ask-de`
- Status: `done`
- Repository: `main`
- Steps: 73
- Finished: 2026-12-17T14:55:33+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Bridge drivers may create a response file before finishing its content, so the bridge client waits for an unparseable response file's text to settle before treating it as an unusable answer; a settled invalid or empty answer keeps its existing re-ask behaviour.
- The empty-answer re-ask remains per answer (the existing unreadable-answer path and the bridge retry); no global attempt or retry counter was added.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 73
- Estimated input tokens (all calls): 13313048
- Provider input/output tokens: 11949681 / 49076
- Provider cache hit/miss tokens: 11730688 / 218993
- Estimated prompt at the end: 286009 tokens
- State: not needed

## Specification (`docs/program/specs/20261217141803_make-the-empty-streamed-answer-re-ask-de.md`)

# Task Spec: Make the empty-streamed-answer re-ask deterministic and the unit suite green

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the empty-streamed-answer re-ask deterministic and the unit suite green |
| Project | — |
| Task | `20261217141803_make-the-empty-streamed-answer-re-ask-de` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T14:37:51+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When the model service delivers an answer that carries no content, the engine's handling of it is not deterministic: the same empty answer can provoke more than one further request, or leave the work waiting with no request made at all, while the engine's own tests report failing cases that prevent the change from being trusted or accepted.

**Outcome:** An answer that arrives with no content makes the engine ask the model service again exactly once for that answer, the run's own record shows exactly that one further request and nothing extra, the work continues from the answer that comes back, no limit or counter interrupts the development loop, and the engine's own tests report no failing case.

## Product Intent

The process requires that work never ends on an answer that carried no usable content: the answer is asked again and the run goes on, without a counter that interrupts development. That re-ask has to be deterministic and truthfully recorded, so the report of a run shows what was asked and what was answered, and the engine's own test evidence must be green so later changes rest on a trustworthy baseline.

## User Experience

The owner sees a release move forward after a model answer arrives empty instead of the run ending or stalling, and the report of the run shows one further request for that answer rather than duplicated or missing requests. No new interruption appears in the course of a long release.

## Roadmap

—

## Goals

- An answer that arrives with no content is asked again exactly once and the work continues.
- The run's own record shows exactly one further request for that answer and nothing extra.
- Answers carrying content are unaffected and are never asked again.
- The engine's own test evidence reports no failing case, without anything being removed, skipped or weakened.
- No attempt limit or retry counter is introduced that interrupts the development loop.

## Non-Goals

- Changing the existing handling of answers that arrive as markup rather than as usable content.
- Changing how the engine talks to model services, or how other answers are interpreted.
- Introducing any attempt limit, retry counter or repeated-action counter that interrupts the development loop.
- Changing stages, stage ownership, gates, release policy or any agent's role boundary.
- Adding, removing or rewriting documentation, or adding any automated check that reads documentation text.
- Changing the interactive Forgel Code client.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner's message: «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.» |
| — | D-113: An unreleased release is always driven to completion; a markup-style answer is asked again; these rules are not reverted to an early decision stop, a controller backoff or a terminal pre-release state. | FORGEL.md (recorded owner decision) |
| — | D-125: Unit tests belong to the repository gate; the environment contract declares build, setup and end-to-end gates only, and the release audit runs each repository's unit suite once. | FORGEL.md (recorded owner decision) |

## Functional Requirements

- **FR-1**: When the model service delivers an answer that carries no content, the engine asks the model service again exactly once for that answer and continues the work from the answer obtained by that further request.
- **FR-2**: The run's own record of requests and answers contains exactly one further request for an empty answer: no second additional request is recorded for that same answer, and the accepted answer is recorded once.
- **FR-3**: An answer that carries no content never ends the run and never leaves the work waiting for a request that is not made: once the single further request has been answered, the work reaches its next step.
- **FR-4**: An answer that does carry content — a plain reply or a structured action — is not asked again, and the work proceeds with it as it did before this change.
- **FR-5**: The engine's own test evidence completes with no failing case, and no existing check is removed, skipped, weakened or replaced by a weaker assertion to reach that state.
- **FR-6**: No attempt limit, retry counter or repeated-action counter is introduced that ends the work early; work continues until a result is reached or an already accepted stopping cause applies, and an answer is asked again per answer, not against a global count.

## User Stories

- As the owner, I want an answer that arrives with no content to be asked again once, so that a release keeps moving instead of stopping on an empty answer.
- As the owner, I want the report of a run to show exactly one further request for that answer, so that the report can be trusted.
- As a maintainer, I want the engine's own checks to report no failing case without anything being weakened, so that later changes rest on a dependable baseline.

## Acceptance Criteria

- **AC-1**: A model service that returns an answer with no content causes the engine to ask again exactly once, and no further request beyond that one is made for that answer.
- **AC-2**: After the single further request is answered, the work reaches its next step; the run is neither ended nor left waiting.
- **AC-3**: An answer carrying content is not asked again, and the work proceeds with it as before.
- **AC-4**: The run's own record shows one further request for an empty answer, neither duplicated nor missing.
- **AC-5**: The engine's own test evidence reports no failing case.
- **AC-6**: No attempt limit, retry counter or repeated-action counter that interrupts the development loop is present in the delivered behaviour.
- **AC-7**: No existing check of the affected behaviour is removed, skipped or weakened.

## Work Packages

### 1. Ask an empty answer again exactly once and keep working
- When the model service delivers an answer that carries no content, the engine asks the model service again exactly once for that answer and continues the work from the answer obtained by that further request.
- An answer that carries no content never ends the run and never leaves the work waiting for a request that is not made: once the single further request has been answered, the work reaches its next step.
- An answer that does carry content — a plain reply or a structured action — is not asked again, and the work proceeds with it as it did before this change.
- A model service that returns an answer with no content causes the engine to ask again exactly once, and no further request beyond that one is made for that answer.
- After the single further request is answered, the work reaches its next step; the run is neither ended nor left waiting.
- An answer carrying content is not asked again, and the work proceeds with it as before.

### 2. The run's record shows exactly one further request
- The run's own record of requests and answers contains exactly one further request for an empty answer: no second additional request is recorded for that same answer, and the accepted answer is recorded once.
- The run's own record shows one further request for an empty answer, neither duplicated nor missing.

### 3. Test evidence is green and nothing is weakened
- The engine's own test evidence completes with no failing case, and no existing check is removed, skipped, weakened or replaced by a weaker assertion to reach that state.
- The engine's own test evidence reports no failing case.
- No existing check of the affected behaviour is removed, skipped or weakened.

### 4. No interruption counters are introduced
- No attempt limit, retry counter or repeated-action counter is introduced that ends the work early; work continues until a result is reached or an already accepted stopping cause applies, and an answer is asked again per answer, not against a global count.
- No attempt limit, retry counter or repeated-action counter that interrupts the development loop is present in the delivered behaviour.

## End-to-end Scope

—

## Scope Boundaries

- Handling of an answer that arrives with no content: asking the model service again and continuing the work from the answer obtained.
- Truthful recording, in the run's own record of requests and answers, of that single further request.
- Restoring the engine's test evidence so no case fails, without weakening anything.
- Changing the existing handling of answers that arrive as markup rather than as usable content.
- Changing how the engine talks to model services, or how other answers are interpreted.
- Introducing any attempt limit, retry counter or repeated-action counter that interrupts the development loop.
- Changing stages, stage ownership, gates, release policy or any agent's role boundary.
- Adding, removing or rewriting documentation, or adding any automated check that reads documentation text.
- Changing the interactive Forgel Code client.

## Risks

- A one-time re-ask per answer could be built as, or mistaken for, a global retry counter, which contradicts the recorded owner decision forbidding limits that interrupt the development loop.
- The further request could be recorded twice — once where the reply arrives in parts and once where the re-ask happens — breaking the criterion that no extra request is recorded.
- Accepting an empty answer as a valid empty result would make the evidence green while silently ending the work, breaking the continuation requirement.
- Failing cases unrelated to this change from earlier work in the release may remain; leaving them failing keeps the task unverified, while deleting them would violate the no-weakening constraint.
- The existing handling of markup answers could be altered inadvertently while changing the empty-answer path, which is out of scope.

## Open Questions

- None.

## Assumptions

- An answer counts as empty when the model service finishes the reply having delivered no content at all; this is distinct from an answer that carries markup or an unusable shape.
- The re-ask is meant per answer: each empty answer gets at most one further request, and the rule is not a global count of attempts.
- A model service that does not deliver a reply in parts uses another path; the empty-answer case concerns the reply that arrives in parts, which the checks exercise against a service that returns no content.
- Failing cases already present in the engine's own checks from earlier work in this release are part of what this change makes pass, by correcting the product or the premise of the check rather than by deletion or weakening.
- The run's own record is the authoritative account of how many requests were made for an answer.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification of the deterministic empty-answer re-ask and green engine test evidence.
- 1.1.0 — regrouped requirements and acceptance into four cohesive work packages, with no package covering more than four acceptance criteria, and removed implementation detail from the behavioural sections.
- 1.2.0 — titled each work package.


## Summary

Made the empty-streamed-answer re-ask deterministic and restored a green engine unit suite.

The release audit recorded `test_an_empty_streamed_answer_is_asked_again` failing with 3 bridge requests where 2 are expected. The cause was a race in `BridgeModelClient`: the engine read a bridge `.response.json` while the driver was still writing it, mistook the partial content for an invalid answer, and asked again — producing a second extra request. `_complete_once` had the same race.

Changes:
- `src/forgel/model.py`: added `BridgeModelClient._response_json`, used by both `_stream_once` and `_complete_once`. A response file that parses is used immediately; one that does not parse yet is re-read until its text settles (a short quiet window) before it is treated as an unusable answer. A genuinely invalid or empty answer is still asked again exactly once per answer, with no attempt limit, retry counter or repeated-action counter introduced.
- `tests/test_model.py`: added deterministic regression tests for a partly written streamed response and a partly written completed response, each asserting exactly one further request and the accepted answer, plus the existing empty-streamed-answer test unchanged.
- `tests/test_live.py`: added the task's in-process `StubModelService` and tests through the live session seam: an empty streamed answer is asked again exactly once (2 recorded requests), the work reaches its next step with the accepted answer recorded once in history, and streamed answers with content (plain answer and structured action) are not asked again (1 request each). No existing test was removed, skipped or weakened.

Verified by running the focused test modules (75 tests: `tests.test_model` and `tests.test_live`), 84 related agent/watchdog tests, repeated runs of the previously failing test (40 runs, 0 failures) and the new partial-write tests (20 runs, 0 failures), plus compileall on the changed files.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/model.py`
- `tests/test_live.py`
- `tests/test_model.py`

## Commands

- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_model", "tests.test_live", "-v"]` → exit 0
- `["find", "docs/program", "-name", "*20261217141803*"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261217141803_make-the-empty-streamed-answer-re-ask-de.transcript.jsonl"]` → exit 0
- `["ls", "-t", "docs/program/agent"]` → exit 0
- `["find", "docs/program", "-maxdepth", "2", "-type", "f", "-newer", "docs/program/agent/20261215165428_restore-the-no-project-real-terminal-sce.md"]` → exit 0
- `["ls", "docs/program/requests"]` → exit 0
- `["grep", "-rn", "-i", "-E", "fail|stream|empty answer", "docs/program/agent/20261216115814_verify-the-release-s-client-behaviour-in.qa.md", "docs/program/agent/20261216115814_verify-the-release-s-client-behaviour-in.review.md"]` → exit 0
- `["python3", "-c", "import json; from tests.test_live import _Base, _StreamingClient; t=_Base(); t.setUp();\ntry:\n    client=_StreamingClient([[], [json.dumps({'kind':'answer','reply':'Recovered.'})]])\n    events=t._run(client, 'do the work')\n    print('OUTCOME', t._outcomes(events)[-1].get('outcome'))\n    print('REQUESTS', len(client.requests))\n    print('ROUNDS_LEFT', len(client.rounds))\n    print('TEXT', t._texts(events))\nfinally:\n    t.doCleanups()"]` → exit 0
- `["python3", "-c", "import json; from tests.test_live import _Base, _StreamingClient; t=_Base(); t.setUp();\ntry:\n    for label, rounds in [('plain', [[], ['Recovered.']]), ('json', [[], [json.dumps({'kind':'answer','reply':'Recovered.'})]]), ('whitespace', [['   '], ['Recovered.']])]:\n        client=_StreamingClient([list(r) for r in rounds])\n        events=t._run(client, 'do the work')\n        print(label, 'OUTCOME', t._outcomes(events)[-1].get('outcome'), 'REQUESTS', len(client.requests), 'TEXT', repr(t._texts(events)))\nfinally:\n    t.doCleanups()"]` → exit 0
- `["python3", "-c", "import unittest, io\nfrom tests.test_live import LiveSessionTest as L\nfails=0\nfor i in range(10):\n    suite=unittest.TestSuite([L('test_an_unreadable_answer_is_asked_again'), L('test_dsml_markup_is_asked_again')])\n    res=unittest.TextTestRunner(stream=io.StringIO()).run(suite)\n    if not res.wasSuccessful():\n        fails+=1\n        print('FAIL', i, res.failures or res.errors)\nprint('fails', fails)"]` → exit 0
- `["find", "docs/program", "-maxdepth", "1", "-type", "f"]` → exit 0
- `["python3", "-c", "import json\nfrom tests.test_live import _Base\nfrom forgel.model import ModelMessage\nclass StubModelService:\n    def __init__(self, replies):\n        self._replies=[list(r) for r in replies]\n        self.requests=[]\n    def __call__(self, *args, **kwargs):\n        self.requests.append((args, kwargs))\n        if not self._replies:\n            raise AssertionError('unexpected extra model-service request')\n        yield from self._replies.pop(0)\nclass ServiceClient:\n    supports_stream=True\n    last_stream_whole=False\n    def __init__(self, service): self._service=service\n    def complete(self, messages, model=None):\n        return json.dumps({'kind':'question'})\n    def stream(self, messages, model=None):\n        return self._service(messages, model=model)\nt=_Base(); t.setUp()\ntry:\n    svc=StubModelService([[], [json.dumps({'kind':'answer','reply':'Recovered.'})]])\n    client=ServiceClient(svc)\n    events=t._run(client, 'do the work')\n    print('OUTCOME', t._outcomes(events)[-1].get('outcome'))\n    print('REQUESTS', len(svc.requests))\n    print('TEXT', repr(t._texts(events)))\nexcept Exception as exc:\n    import traceback; traceback.print_exc()\nfinally:\n    t.doCleanups()"]` → exit 0
- `["find", "docs", "-newer", "docs/program/plans/20261216102138_fix-immediate-forgel-code-and-release-au.md", "-type", "f"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_model", "tests.test_live", "-v"]` → exit 0
- `["python3", "-c", "import unittest, io\nfrom tests.test_model import AnnouncedModelBehaviourTest as A\nbad=0\nfor i in range(40):\n    r=unittest.TextTestRunner(stream=io.StringIO()).run(unittest.TestSuite([A('test_an_empty_streamed_answer_is_asked_again')]))\n    if not r.wasSuccessful():\n        bad+=1\nprint('bad', bad)"]` → exit 0
- `["python3", "-c", "import unittest, io\nfrom tests.test_model import AnnouncedModelBehaviourTest as A\nbad=0\nfor i in range(20):\n    r=unittest.TextTestRunner(stream=io.StringIO()).run(unittest.TestSuite([A('test_a_partly_written_streamed_answer_is_not_asked_again'), A('test_a_partly_written_answer_is_not_asked_again')]))\n    if not r.wasSuccessful():\n        bad+=1\nprint('bad', bad)"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src/forgel/model.py", "tests/test_model.py", "tests/test_live.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog", "tests.test_agent"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_model", "tests.test_live"]` → exit 0

## Final Test Output

```
.................../usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 503: 'Unavailable'>
  _warnings.warn(self.warn_message, ResourceWarning)
.../usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 401: 'Unauthorized'>
  _warnings.warn(self.warn_message, ResourceWarning)
.....................................................
----------------------------------------------------------------------
Ran 75 tests in 5.848s

OK

```

## Actions

- bash: ls src/forgel/ && git status --short | head -50 — See engine source layout and working tree state
- bash: python3 -m unittest discover -s tests 2>&1 | tail -60 — Check current failing test cases
- list_files — See engine source layout
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Check current failing test cases
- search_files: empty.*(stream|re-?ask|answer)|re-?ask|stream_?mode|streamed @ src/forgel — Locate empty-answer handling in the engine
- search_files: empty|reask|re_ask|stream @ tests *.py — Find tests covering empty-answer behavior
- read_file: src/forgel/model.py — Understand model client response handling
- read_file: src/forgel/model.py — Understand streaming and empty answer handling
- search_files: _record_answer|empty|stream @ tests/test_live.py — Find live session tests for empty answers
- read_file: src/forgel/live.py — Read live session answer recording and streaming logic
- read_file: src/forgel/live.py — Read live session answer handling
- search_files: stream\(|complete\(|ask again|asked again|_UnusableAnswer|empty answer @ src/forgel — Find where the engine asks the model again for empty answers
- read_file: src/forgel/agent.py — Read agent's model request flow including streaming and re-ask
- read_file: src/forgel/model.py — Read model client base class and script client
- search_files: empty|stream @ tests/test_model.py — Find model client tests around empty answers and streams
- read_file: tests/test_model.py — Read empty-answer retry tests
- read_file: tests/test_model.py — Read stream-related model tests
- read_file: src/forgel/model.py — Read BridgeModelClient stream and empty answer handling
- read_file: src/forgel/model.py — Read remaining model client wrappers
- run: ['python3', '-m', 'unittest', 'tests.test_model', 'tests.test_live', '-v'] — Run model and live tests verbosely to check current behavior
- run: ['find', 'docs/program', '-name', '*20261217141803*'] — List task artifacts for context
- search_files: asked again|ask_again|re-ask|retry_of|attempt= @ src/forgel — Find re-ask logic across engine
- read_file: docs/program/tasks/20261217141803_make-the-empty-streamed-answer-re-ask-de.json — Read task record for context on failures
- read_file: src/forgel/agent.py — Read agent's answer loop with re-ask logic around 2236
- search_files: model_service|model service|serve_stream|stream_service @ src/forgel — Locate the engine's model-service seam
- search_files: def _request|requests\.append|record.*request|request.*record @ src/forgel — Find where requests and answers are recorded in a run
- search_files: requests|record @ src/forgel/watchdog.py — Look for request/answer recording in watchdog
- search_files: class WatchedModelClient|def stream|def complete|requests\b @ src/forgel/watchdog.py — Read watched client streaming wrapper
- run: ['wc', '-l', 'docs/program/agent/20261217141803_make-the-empty-streamed-answer-re-ask-de.transcript.jsonl'] — Check transcript size for prior session context
- read_file: src/forgel/model.py — Read the rest of model.py helpers before 200
- read_file: src/forgel/agent.py — Read remainder of agent handle loop
- search_files: class _ReplyStream|def feed|def raw @ src/forgel/agent.py — Read the reply stream aggregator
- read_file: src/forgel/agent.py — Read _ReplyStream implementation
- search_files: empty stream|empty answer|stream.*empty|carries no content|no content @ docs/program/agent *.md — Search recent agent reports for the reported failure
- read_file: src/forgel/activity.py — Understand the run's record of actions and requests
- read_file: tests/test_live.py — Read test client in live tests
- read_file: tests/test_live.py — Read live streaming tests including re-ask cases
- search_files: asked_again|unreadable_answer|dsml_markup @ tests — Read existing re-ask tests in full
- read_file: tests/test_live.py — Read unreadable and markup re-ask tests
- read_file: tests/test_live.py — Read live test helpers
- search_files: stream|empty|re-ask|asked again @ src/forgel/coding_agent.py — Check whether the coding agent has empty-answer handling
- search_files: _answer_round|_reply_pieces|stream\( @ src/forgel — Locate every consumer of model streams in the engine
- read_file: src/forgel/watchdog.py — Read WatchedModelClient stream wrapper
- search_files: ^def parse_answer|^def json_objects|^UNFORMATTED_REPLY|def looks_like_tool_markup @ src/forgel — Read answer parsing for empty input
- read_file: src/forgel/agent.py — Read parse_answer implementation
- read_file: src/forgel/model_output.py — Read json_objects and markup detection
- run: ['ls', '-t', 'docs/program/agent'] — Find the most recent agent reports for context on failures
- search_files: empty.*(stream|answer)|streamed.*answer|FAiled|FAILED \(|failures= @ docs/program — Search program artifacts for reported failing tests
- run: ['find', 'docs/program', '-maxdepth', '2', '-type', 'f', '-newer', 'docs/program/agent/20261215165428_restore-the-no-project-real-terminal-sce.md'] — Find recent program artifacts including release audit and QA
- search_files: make-the-empty-streamed-answer|empty streamed|unit suite @ docs/program — Find where the task originated in the plan or request
- run: ['ls', 'docs/program/requests'] — List product requests
- run: ['grep', '-rn', '-i', '-E', 'fail|stream|empty answer', 'docs/program/agent/20261216115814_verify-the-release-s-client-behaviour-in.qa.md', 'docs/program/agent/20261216115814_verify-the-release-s-client-behaviour-in.review.md'] — Inspect the most recent task reports for test failures
- read_file: docs/program/plans/20261216102138_fix-immediate-forgel-code-and-release-au.md — Read plan for task context
- run: ["find", "docs/program/requests", "-type", "f", "-newer", "docs/program/plans/20261216102138_fix-immediate-forgel-code-and-release-au.md"] — Find the request that created this task
- run: ["grep", "-rn", "-i", "-E", "empty|stream|unit suite|re-ask|asked again", "docs/program/requests"] — Search requests for the reported empty-answer issue
- search_files: empty|stream|unit suite|re-ask|asked again @ docs/program/requests — Search requests for the reported empty-answer issue
- list_files — List pending requests
- list_files — List taken requests
- search_files: Callable\[\[.*\], Iterator\[str\]\]|Iterator\[str\]|stream_fn|answer_stream|service\( @ src/forgel — Find the model-service seam taking a callable returning an iterator
- search_files: WatchedModelClient|_watched_stream|guard_call @ tests — Find tests exercising watched stream seam
- search_files: FAIL: test_|FAILED \(failures|AssertionError @ docs/program *.md — Find recorded failing test cases from QA or audits
- search_files: unexpected extra model-service request|StubModelService @ . — Check whether a test using the stub already exists
- read_file: tests/test_model.py — Read the give-up test and remaining model tests
- read_file: tests/test_model.py — Read test_model helpers and setup
- read_file: docs/program/agent/20261217141803_make-the-empty-streamed-answer-re-ask-de.transcript.jsonl — Check whether an earlier attempt left evidence
- search_files: def handle_outcome|class CommandRouter|class Chat|def say @ src/forgel — Find the engine's model-service seam entry points
- read_file: src/forgel/agent.py — Read remaining parts of agent model call flow
- read_file: src/forgel/outcome.py — Read outcome handling seam
- read_file: src/forgel/chat.py — Read chat agent seam
- search_files: Iterator\[str\]|Iterable\[str\]|yield from @ src/forgel — Find any other engine seam consuming text parts
- search_files: _answer_round|_text_taken|on_text @ src/forgel — Find all producer/consumer seams of streamed text in the agent
- read_file: tests/test_agent.py — Read test_agent setup helpers
- search_files: class .*Stream|supports_stream|def stream @ tests/test_agent.py — Check for streaming tests in test_agent
- run: ['python3', '-c', "import json; from tests.test_live import _Base, _StreamingClient; t=_Base(); t.setUp();\ntry:\n    client=_StreamingClient([[], [json.dumps({'kind':'answer','reply':'Recovered.'})]])\n    events=t._run(client, 'do the work')\n    print('OUTCOME', t._outcomes(events)[-1].get('outcome'))\n    print('REQUESTS', len(client.requests))\n    print('ROUNDS_LEFT', len(client.rounds))\n    print('TEXT', t._texts(events))\nfinally:\n    t.doCleanups()"] — Observe current behavior for an empty streamed answer
- run: ['python3', '-c', "import json; from tests.test_live import _Base, _StreamingClient; t=_Base(); t.setUp();\ntry:\n    for label, rounds in [('plain', [[], ['Recovered.']]), ('json', [[], [json.dumps({'kind':'answer','reply':'Recovered.'})]]), ('whitespace', [['   '], ['Recovered.']])]:\n        client=_StreamingClient([list(r) for r in rounds])\n        events=t._run(client, 'do the work')\n        print(label, 'OUTCOME', t._outcomes(events)[-1].get('outcome'), 'REQUESTS', len(client.requests), 'TEXT', repr(t._texts(events)))\nfinally:\n    t.doCleanups()"] — Test empty and whitespace streamed answers through live session
- run: ['python3', '-c', "import unittest, sys\nfrom tests.test_model import AnnouncedModelBehaviourTest as A\nfails=0\nfor i in range(25):\n    suite=unittest.TestSuite([A('test_an_empty_streamed_answer_is_asked_again')])\n    res=unittest.TextTestRunner(stream=open('/dev/null','w')).run(suite)\n    if not res.wasSuccessful():\n        fails+=1\n        print('FAIL', i, res.failures or res.errors)\nprint('fails', fails)"] — Stress the empty streamed answer test for flakiness
- run: ['python3', '-c', "import unittest\nfrom tests.test_live import LiveSessionTest as L\nfails=0\nfor i in range(10):\n    suite=unittest.TestSuite([L('test_an_unreadable_answer_is_asked_again'), L('test_dsml_markup_is_asked_again')])\n    res=unittest.TextTestRunner(stream=open('/dev/null','w')).run(suite)\n    if not res.wasSuccessful():\n        fails+=1\n        print('FAIL', i, res.failures or res.errors)\nprint('fails', fails)"] — Stress the live re-ask tests for flakiness
- run: ["python3", "-c", "import unittest, io\nfrom tests.test_model import AnnouncedModelBehaviourTest as A\nfails=0\nfor i in range(25):\n    suite=unittest.TestSuite([A('test_an_empty_streamed_answer_is_asked_again')])\n    res=unittest.TextTestRunner(stream=io.StringIO()).run(suite)\n    if not res.wasSuccessful():\n        fails+=1\n        print('FAIL', i, res.failures or res.errors)\nprint('fails', fails)"] — Stress the empty streamed answer test for flakiness
- run: ['python3', '-c', "import unittest, io\nfrom tests.test_live import LiveSessionTest as L\nfails=0\nfor i in range(10):\n    suite=unittest.TestSuite([L('test_an_unreadable_answer_is_asked_again'), L('test_dsml_markup_is_asked_again')])\n    res=unittest.TextTestRunner(stream=io.StringIO()).run(suite)\n    if not res.wasSuccessful():\n        fails+=1\n        print('FAIL', i, res.failures or res.errors)\nprint('fails', fails)"] — Stress the live re-ask tests for flakiness
- read_file: .pytest_cache/v/cache/lastfailed — Check latest recorded failing tests
- read_file: .pytest_cache/v/cache/nodeids — See whether pytest cache indicates recently failing cases
- search_files: answer_retries|asked_again|unreadable|empty|stream @ tests/test_agent.py — Find tests about answer retries and loops in agent
- read_file: tests/test_agent.py — Read empty answer test in test_agent
- read_file: tests/test_agent.py — Read research loop retry test
- run: ['find', 'docs/program', '-maxdepth', '1', '-type', 'f'] — List top-level program artifacts for the running release
- search_files: empty|stream|unit|fail|20261217141803 @ docs/program/state.md — Check program state for the reason this task was created
- search_files: empty-streamed|empty streamed|test_an_empty_streamed|re-ask @ /Users/okalistratov/Documents/sites/metaharness — Search whole repo for references to this task's issue
- run: ['python3', '-c', "import json\nfrom tests.test_live import _Base\nfrom forgel.model import ModelMessage\nclass StubModelService:\n    def __init__(self, replies):\n        self._replies=[list(r) for r in replies]\n        self.requests=[]\n    def __call__(self, *args, **kwargs):\n        self.requests.append((args, kwargs))\n        if not self._replies:\n            raise AssertionError('unexpected extra model-service request')\n        yield from self._replies.pop(0)\nclass ServiceClient:\n    supports_stream=True\n    last_stream_whole=False\n    def __init__(self, service): self._service=service\n    def complete(self, messages, model=None):\n        return json.dumps({'kind':'question'})\n    def stream(self, messages, model=None):\n        return self._service(messages, model=model)\nt=_Base(); t.setUp()\ntry:\n    svc=StubModelService([[], [json.dumps({'kind':'answer','reply':'Recovered.'})]])\n    client=ServiceClient(svc)\n    events=t._run(client, 'do the work')\n    print('OUTCOME', t._outcomes(events)[-1].get('outcome'))\n    print('REQUESTS', len(svc.requests))\n    print('TEXT', repr(t._texts(events)))\nexcept Exception as exc:\n    import traceback; traceback.print_exc()\nfinally:\n    t.doCleanups()"] — Simulate the in-process stub model service against the live session seam
- search_files: def stream|supports_stream @ tests *.py — Find all streaming test doubles in the suite
- read_file: CHANGELOG.md — Read recent changelog entries for context on the empty-answer change
- search_files: empty|stream|asked @ CHANGELOG.md — Look for recent released behavior around empty answers
- read_file: src/forgel/agent.py — Read rest of _ReplyStream
- run: ['find', 'docs', '-newer', 'docs/program/plans/20261216102138_fix-immediate-forgel-code-and-release-au.md', '-type', 'f'] — Find the newest artifacts that created these tasks
- read_file: docs/program/releases/20261215162341502079_deliver-the-owner-s-new-work-items-fix-forgel-co/audit-units.txt — Read the audit's recorded unit suite output for failing cases
- read_file: docs/program/releases/20261215162341502079_deliver-the-owner-s-new-work-items-fix-forgel-co/audit.md — Read release audit findings that motivated this task
- search_files: response\.json|os\.replace|response\.tmp @ . — Check how real bridge drivers write response files
- read_file: tests/e2e/subagent_driver.py — Check how the real subagent driver writes response files
- read_file: internal/benchmark/claude_driver.py — Check the benchmark driver's response write
- edit_file: src/forgel/model.py
- edit_file: src/forgel/model.py
- edit_file: src/forgel/model.py
- read_file: src/forgel/model.py — Verify the bridge response reader edits
- read_file: src/forgel/model.py — Verify stream response reader edit
- read_file: tests/test_live.py — Read test_live imports and helpers
- search_files: def _answer|def _action|def _classifying|load_history @ tests/test_live.py — Locate helper definitions and history import in test_live
- search_files: def ledger_key|def load_history @ src/forgel — Find how live session answers are recorded in history
- read_file: tests/test_live.py — Read history assertions pattern in live tests
- read_file: src/forgel/session.py — Confirm the history session key for the local live session
- read_file: src/forgel/agent.py — Read load_history and append_history to check recorded turns
- search_files: RESEARCH_ACTIONS|AGENT_ACTIONS = @ src/forgel/agent.py — Check which actions are treated as research and final
- read_file: src/forgel/agent.py — Read AGENT_ACTIONS and confirm status action handling
- search_files: RESEARCH_ACTIONS @ src/forgel — Find RESEARCH_ACTIONS definition
- edit_file: tests/test_live.py
- edit_file: tests/test_live.py
- search_files: def _finish\b @ src/forgel/live.py — Check the outcome event fields
- read_file: src/forgel/live.py — Read _finish to verify outcome fields
- edit_file: tests/test_model.py
- run: ['python3', '-m', 'unittest', 'tests.test_model', 'tests.test_live', '-v'] — Run the new and affected tests
- run: ['python3', '-c', "import unittest, io\nfrom tests.test_model import AnnouncedModelBehaviourTest as A\nbad=0\nfor i in range(40):\n    r=unittest.TextTestRunner(stream=io.StringIO()).run(unittest.TestSuite([A('test_an_empty_streamed_answer_is_asked_again')]))\n    if not r.wasSuccessful():\n        bad+=1\nprint('bad', bad)"] — Stress the previously failing empty streamed answer test
- run: ['python3', '-c', "import unittest, io\nfrom tests.test_model import AnnouncedModelBehaviourTest as A\nbad=0\nfor i in range(20):\n    r=unittest.TextTestRunner(stream=io.StringIO()).run(unittest.TestSuite([A('test_a_partly_written_streamed_answer_is_not_asked_again'), A('test_a_partly_written_answer_is_not_asked_again')]))\n    if not r.wasSuccessful():\n        bad+=1\nprint('bad', bad)"] — Stress the new partly written response tests
- read_file: Makefile — Check the repository lint command
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src/forgel/model.py', 'tests/test_model.py', 'tests/test_live.py'] — Check the changed files compile
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog', 'tests.test_agent'] — Run related agent and watchdog tests
