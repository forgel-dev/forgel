# Release audit 20261207103830172322_make-the-forgel-code-terminal-client-choose-its-

- Round: 1
- Verdict: fail
- At: 2026-12-09T14:04:31+00:00

## Summary

The three owner capabilities are present and exercised: the installed client resolves its project from the startup folder or inherits the engine's project, shows the running work and release stage in its two-row work-state section, and walks the caret over the drawn rows of a long wrapped message; the full declared real-terminal client e2e and the engine, session, control and self-hosting e2e all ran green. The release cannot pass as delivered: the client repository's unit suite exits nonzero (806 tests, 2 failures) on the installer's fresh-login-shell check, because the client's install.sh still abandons that check after one second and reports the timeout instead of the step's own outcome. Several product changes in the change set are also attributed to no reviewed task: escalated-file routing with the removal of the milestone stop and its configuration option (D-113/D-114), the pause-hold/handover-resume runtime behaviour specified by task 8 whose change set is documentation only, and the client terminal left-guard and request-handover code. The supplied coverage matrix was stale (it named tasks 0/1/5 for the project-resolution work); the matrix below is corrected against the actual task list and the audit-run evidence. Runtime suites failed: python3 -m unittest discover -s tests (exit 1); python3 -m unittest discover -s tests (exit 1); python3 -m unittest discover -s tests (exit 1).

## Findings

- [major] [code_defect] code: The client repository's unit suite exits nonzero with two failures in the installer's fresh-login-shell check, because the client's install.sh still abandons that check after one second and reports a timeout instead of the step's own outcome. — Make the client's fresh-login-shell verification wait for the shell's own answer and decide only by it, with a reached bound counted as a failure and the step's own exit status preserved; keep the client repository's test suite green.
- [major] [process_defect] main: A large runtime product change — escalated-file routing and the removal of the milestone stop and its configuration option — is committed without any reviewed task covering it. — Create a task that specifies and reviews the delivered runtime behaviour (routed escalated files, no blocked plan notes, stopped tasks no longer halting their milestone) so the change is attributed to a reviewed task.
- [minor] [process_defect] main: The pause-hold and handover-resume runtime behaviour is delivered outside the task that specifies it, which changed only documentation and had QA skipped. — Attribute the pause and handover-resume implementation and its tests to the task that specifies them, or give that behaviour its own reviewed task, so the delivered runtime behaviour is covered by a review.
- [minor] [process_defect] code: Client product changes keeping the terminal clean after it is given back and handing a request's next work over from its own thread are in the change set but attributed to no reviewed task. — Attach the terminal left-guard and request-handover behaviour to a reviewed task, or give it its own task so the change and its added tests are covered by an independent review.
- [major] [code_defect] —: the unit suite command 'python3 -m unittest discover -s tests' exited 1: mpleted
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] awaiting staging approval (pending)
- [major] [code_defect] —: the unit suite command 'python3 -m unittest discover -s tests' exited 1: mpleted
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] awaiting staging approval (pending)
- [major] [code_defect] —: the unit suite command 'python3 -m unittest discover -s tests' exited 1: l-code\ninstall.sh: PATH block written:\n# >>> forgel-code >>>\ncase ":$PATH:" in\n    *":/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-hx3u2usu/bin:"*) ;;\n    *) PATH="/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-hx3u2usu/bin:$PATH" ;;\nesac\nexport PATH\n# <<< forgel-code <<<\ninstall.sh: PATH in the fresh shell: <empty>\ninstall.sh: forgel-code resolves to: <not found>\ninstall.sh: check that /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-hx3u2usu/stubs/bash reads /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-hx3u2usu/home/.bash_profile when it starts a login session\n'

----------------------------------------------------------------------
Ran 806 tests in 1259.874s

FAILED (failures=2)
