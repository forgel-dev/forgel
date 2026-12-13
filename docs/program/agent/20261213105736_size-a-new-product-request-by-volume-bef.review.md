# Task Review: Size a new product request by volume before planning

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T18:03:14+00:00

## Summary

Re-examined the attributed work (commits 18d44ef, ab6d3e56, 90458f4). The previous blocking finding rested on two `src/forgel/client_cli.py` hunks — the added `tasks` list in `project_view` and treating a `planned` release as current in `release_view`. Those hunks are not this task's contribution: in the task's own commit 18d44ef the `client_cli.py` change is confined to `plan()` at line 1181 with no line shift, whereas the net range diff shows the same `plan()` hunk shifted to +1188 by exactly the seven lines added earlier in the file, and the commit titled "Show the current release and queue, keep failure text whole, delegate audit chunks" (author Oleg Kalistratov) is the change that names exactly those two behaviours. The task commit touches `client_cli.py` only to prepend the sizing statement to the plan report text, which the requirements need. With the contaminated hunks excluded, the task's contribution is coherent: `product.py` records a sizing per request (kind, request digest, named releases), `planner.py` sizes the request before the plan artifact exists, announces the statement through an `announce` callback, and drives the following planning from the stated sizing (first release only, later releases excluded); `chat.py`, `console.py`, `live.py` and `cli.py` deliver the statement to the owner through the real surfaces before the plan header; `docs/engine-behaviour.md` describes the behaviour at the contract level without volatile internals; tests were added in `tests/test_product.py`, `tests/test_planner.py`, `tests/test_console.py`, `tests/test_live.py` and `tests/test_telegram.py`, and no test was removed or weakened. QA's declared commands and the task test command pass. No unrequested, temporary or generated file is attributed to the task; the unrelated `task_review.py` change is escalated, not committed. No blocking defect remains in the attributed diff.

## Requirements

- FR-1/FR-12/FR-9/AC-5: Every new product request is sized before any plan for it exists, and the owner is told the sizing before the plan.: pass — `plan_project` sizes and calls the `announce` callback before the plan artifact and plan header are produced; `chat.py`, `console.py`, `live.py` and `cli.py` deliver that statement to the owner ahead of the plan output, and `chat.py` falls back to prepending it when no live channel exists.
- FR-2/FR-3/FR-4/FR-5/AC-1/AC-2/AC-3: Sizing judges volume, not feature count; compact requests are one release, large requests become several with each later release named and only the first planned.: pass — `product.py` records a `one_release`/`several_releases` sizing with per-release titles and functionality, and the sizing statement names every later release with its functionality; the planner then plans only the first release. Documented and covered by the added sizing tests in `tests/test_product.py` and `tests/test_planner.py`.
- FR-7/FR-8/AC-4: The product agent obtains project and public web facts itself when the request does not carry them, and the owner is not asked to supply them.: pass — `product.py` imports the repository research actions and the web provider and uses them inside the sizing step; the spec records unreachable web access as a blocking risk rather than an owner question.
- FR-6/FR-14/AC-7: A request is sized once, keeps its sizing until the owner explicitly asks for another, and an owner message that is not a new product request is not sized.: pass — The recorded sizing is keyed by the request digest, `current_sizing`/`sizing_statement` read it, and the planner works from the recorded decision; sizing is only reached on the new-request planning path, not on ordinary messages.
- FR-10/FR-11: The statement says plainly whether the request is one release or several, names later releases and their functionality, and says only the first is planned now.: pass — `sizing_statement` renders the one-release and split forms with each later release named; the planner's binding intent note carries the first release scope into planning.
- FR-13/AC-6: The following planning works from the stated sizing and covers the first release only, leaving later releases untouched.: pass — `plan_goal` is narrowed to the first release and the intent note instructs the planner to keep the later releases out of scope; the plan artifact and release title use that narrowed goal.
- Documentation accuracy: `docs/engine-behaviour.md` describes the sizing behaviour as a contract without volatile implementation detail.: pass — The added passages state user-observable behaviour and the acceptance checklist; no timings, internal structure or local-environment detail was added.
- Change integrity: no unrelated, temporary or generated file is committed, no secret is introduced, no test is removed or weakened, and every file the task needs is present.: pass — The attributed diff carries the product/planner/chat/console/live/cli changes, their tests and the behaviour documentation; the unrelated `task_review.py` work is escalated and left uncommitted; no test removal was detected and the added tests cover the new behaviour.

## Blocking

- none

## Test Removals

- none


