# Requirement coverage 20261213103725905113_size-a-large-product-request-by-volume-into-a-li

- Goal: Size a large product request by volume into a living roadmap of releases, plan only the first release, and keep the chat agent able to answer about and act on the running work in real time
- Verdict: pass

## Coverage

| Owner requirement | Tasks | Acceptance | Evidence |
|---|---|---|---|
| D-053 — before planning, the product agent estimates the volume of work and decides one release or several (milestone item 1) | 0 | A compact request produces a one-release statement, and no later release is named for it.; A request that bundles several unrelated but compact features produces a one-release statement instead of a split. | Task 0 change in main proven by the repository's unit test gate over its sizing acceptance checks; no e2e surface touched. |
| D-054 — the product agent has repository-reading tools plus web search and fetch for the estimate | 0 | A request whose volume cannot be judged from its own text is sized after the product agent has read the project material or the public web source it needed, and the owner was not asked to supply that material. | Task 0 unit test gate over the research-driven sizing acceptance case. |
| D-055 — the split follows volume, not the number of independent work streams | 0 | A request that bundles several unrelated but compact features produces a one-release statement instead of a split. | Task 0 unit test gate; constraint restated in spec 0. |
| D-056 — only the first release goes to the planner; later releases are recorded on the roadmap with their functionality | 0, 1 | A request that needs several large iterations produces a statement that names each later release and the functionality it covers, with only the first release going on to planning.; For a request sized as several releases, the planning that follows covers the first release only and leaves the later releases untouched. | Task 0 sizing statement plus task 1 roadmap recording, both proven by the repository unit test gate. |
| D-057 — planner and auditor account for the bounded volume of one release and the roadmap instead of the full request | 2 | Planner and auditor work from the bounded release scope and the roadmap; the audit judges the planned release against the roadmap rather than the owner's full request. | Task 2 unit test gate over planner/auditor scoping behaviour; release audit keeps judging the planned release against the roadmap. |
| D-058 / D-064 — the roadmap is living: the owner can add, remove, change items and move them between releases, including later-release plans | 5 | Owner requests to add, remove, change and move roadmap items are carried out or routed, with the answer stating which. | Task 5 unit test gate over the roadmap editing actions. |
| D-059 — the chat agent has the roadmap as an operative working tool | 5, 3 | The chat agent answers about and acts on roadmap contents. | Task 5 access/editing proof and task 3 live-state proof, both by the repository unit test gate. |
| D-060 — at any moment during a release the owner can ask for status and request changes | 4, 6 | An owner message arriving while an iteration runs is taken up on the next main-loop iteration and answered. | Task 4 non-interrupting delivery proof plus task 6 action proof, by the repository unit test gate. |
| D-061 — an owner message is handled on the nearest main-loop iteration without interrupting the iteration in progress | 4 | The running iteration is never cut short and the message is processed on the next iteration. | Task 4 unit test gate over delivery timing and non-interruption. |
| D-062 — the chat agent knows the roadmap, current release and its stage, current task and its stage, and the runtime control flow, and answers any question about them | 3 | Status questions about release stage, task stage and control order receive a true answer. | Task 3 unit test gate over live-state answers. |
| D-063 — the chat agent determines the needed action and calls it or hands control to the owning agent | 3, 5, 6 | Each owner request is either performed by the chat agent or handed to the owning agent, and the answer states which. | Task 3 state/control access plus tasks 5 and 6 action sets, proven by the repository unit test gate. |
| D-065 — cancel a task, change a task's requirements, replan a release, stop a release, update the roadmap | 5, 6 | Cancel, requirement change, replan and stop are performed or routed as requested. | Task 6 running-work action proof and task 5 roadmap update proof, by the repository unit test gate. |
| Milestone item 8 — the whole behaviour is proven in a real interactive session against the real engine | 7 | A real interactive Forgel Code session against the real engine shows the sizing statement, status answers and each owner action being carried out or routed, without interrupting the running iteration. | Task 7 real-terminal interactive-session e2e proof on the full stack (real Forgel Code client plus real engine), reviewed as the release's real end-to-end evidence; the release audit runs the declared e2e set once. |

## Findings

- none
