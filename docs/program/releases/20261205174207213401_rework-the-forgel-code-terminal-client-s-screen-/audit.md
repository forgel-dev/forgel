# Release audit 20261205174207213401_rework-the-forgel-code-terminal-client-s-screen-

- Round: 1
- Verdict: fail
- At: 2026-12-06T13:33:20+00:00

## Summary

All owner-visible screen behaviours are delivered and verified: tasks 7/8/9 implement the four colour-distinct regions with a framed input window, the startup identity block with the engine and Forgel Code versions, and the compact project-scoped two-row work state; tasks 5/6 extend the installed client's real-terminal end-to-end run with startup-identity, region-colour, work-state, work-movement, other-project and no-project steps while keeping the repeated-status, lost-selection and delayed-keystroke guards. Every program e2e command the runtime ran exited 0. Two findings remain: the main-repository range carries substantive engine/runtime product changes that no release task specifies, reviews or accepts, and the client's resume command fails with 'invalid arguments' once a project is selected — discovered by the release's own real-terminal verification and routed around instead of fixed. The coverage matrix supplied with the release was stale (it cited the cancelled tasks 0–4 and claimed no findings); it is corrected here to the tasks that actually delivered the behaviour.

## Findings

- [major] [process_defect] main: The main-repository change set contains substantive engine/runtime product changes that no release task specifies, reviews or accepts. — Attribute these behaviour changes to a task that specifies, reviews and verifies them, or revert them from the release range.
- [major] [code_defect] code: Once a project is selected, the delivered client's `resume` command fails with 'invalid arguments'; the release's own real-terminal verification found this and routed its command step around it instead of fixing it. — Make the project-selected command path work and give it a covering task and real-terminal verification, so the release's command step exercises the client in the selected-project session the feature targets.
