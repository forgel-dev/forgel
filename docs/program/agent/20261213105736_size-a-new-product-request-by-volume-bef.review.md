# Task Review: Size a new product request by volume before planning

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T17:33:49+00:00

## Summary

The attributed change implements volume sizing before planning: `product.py` adds a persisted sizing record, a digest that ties a sizing to its request, a model-driven `size` step that can call the project's own research tools instead of asking the owner, and an owner-facing statement. `planner.py` obtains the sizing before the plan, announces it, feeds a binding one-release/several-releases note into planning, and restricts planning to the first release's title when the request is sized as several. The statement is delivered on every owner surface (chat reply, live stream, console, `forgel plan` CLI and the client-facing command), and `docs/engine-behaviour.md` documents the behaviour in stable, non-volatile terms with a matching acceptance list. Tests were added across product, planner, live, console, telegram and client command handling; no test was removed and no unrelated or temporary product file is in the committed set (the review-diff changes are properly escalated and left uncommitted). This task does not touch the end-to-end surface, so unit tests are the correct proof and no e2e run is claimed. The change is coherent and satisfies the functional requirements and review-only documentation criterion.

## Requirements

- FR-1/FR-2: Every new product request is sized before any plan exists, by volume of work rather than feature count.: pass — planner.plan_project obtains the sizing before building the plan and passes a binding sizing note into the model; product.size provides a volume prompt that explicitly says not to split by feature count.
- FR-3/FR-4/FR-5: Compact or bundled-but-small requests become one release; requests needing several large iterations become several releases, each with its functionality, with the first planned now.: pass — The sizing prompt encodes the volume rule and the one-release carve-out for bundled compact features; the statement names each release with its functionality and the first plan uses the first release title.
- FR-7/FR-8: The product agent obtains missing facts itself from project material and the public web instead of asking the owner.: pass — product.size exposes the existing repository research actions and web provider as tool schemas and loops on tool results before accepting a sizing, so research is performed by the step and the prompt states not to ask the owner.
- FR-9/FR-10/FR-11/FR-12: The owner is told the sizing before any plan exists, plainly one vs several, naming later releases and stating only the first is planned.: pass — sizing_statement produces the explicit 'one release' or 'several releases' text naming each release and that only the first is planned now; it is announced through the chat/live/console/CLI/client surfaces ahead of the plan output.
- FR-13: The stated sizing governs planning, which covers the first release only for a split request.: pass — A several-releases sizing replaces the plan goal with the first release title and adds a binding note that later releases are out of scope and must not become tasks; the same plan_goal feeds spec writing and release review.
- FR-6/FR-14: Sizing happens once per new request, non-new messages are not sized, and a stated sizing changes only on an explicit owner request and is then restated.: pass — Sizing is keyed to the request by a content digest, current_sizing returns only a matching sizing, and the planner reads the recorded sizing before deciding; a different request text yields a fresh sizing and restatement.
- Documentation is text and is judged by review; it must state behaviour and stable interfaces without volatile implementation detail (D-106/D-109).: pass — The added section in docs/engine-behaviour.md describes observable sizing behaviour, the owner statement and the planning consequence, with no files, timings, internal structure or test detail, and its acceptance bullet matches the described behaviour.
- The change is coherent: every needed file is present, no unrelated/temporary/generated product file is committed, and no test is removed or weakened.: pass — The wired code, tests and documentation are internally consistent; the only uncommitted product edits (task_review.py and its test) are correctly escalated as unrelated, and no test removal was detected.
- Proof scope: the task does not touch the end-to-end surface, so unit tests are the correct proof.: pass — The specification's End-to-end Scope is empty and the change is engine-internal sizing/planning, so unit tests are the applicable proof per the project's rule for non-e2e tasks.

## Blocking

- none

## Test Removals

- none


