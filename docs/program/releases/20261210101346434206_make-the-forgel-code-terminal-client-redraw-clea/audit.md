# Release audit 20261210101346434206_make-the-forgel-code-terminal-client-redraw-clea

- Round: 5
- Verdict: pass
- At: 2026-12-13T07:12:07+00:00

## Summary

The audit read the whole change set against the owner's statement and the binding decisions. All five owner remarks are delivered and proven in a real terminal: repeated resizes leave no stray frame characters or misplaced text (resize and resize-cleanup steps PASS, exit 0); a pasted multi-line block lands whole in the input window and sends nothing until the owner's own Enter (all paste steps PASS); single- and multi-select agent questions with options, descriptions, free text, several pending questions as one list and delivery to exactly the asking agent are exercised through the engine's real question store (all question steps PASS); the two project modes behave as decided — folder- and command-set projects filter and attribute, no project shows every project's own state unfiltered, and the engine's project is never inherited (all project/no-inheritance/no-project steps PASS, correcting the stale red claim in the release record); and the slash suggestion list filters, moves with arrows, accepts with Enter, leaves hand-typing and ordinary arrows/Enter intact and never offers the free-text entry (all slash/hand-typed/ordinary-input steps PASS). The installed client (0.8.0-alpha.17) runs against the real engine (0.6.0-alpha.12) with only the external model answered through the file bridge, which satisfies the real-UI rule. The unit suites exit 0 on both repositories (main 1424 tests OK, code 1025 tests OK) and every declared program e2e command exits 0 (self-hosting, client, session, control, client terminal). The parallel work outside the owner's five remarks — pending-question reporting in the session state, accept/send-back without an acceptance stage (D-120), declared agent view/write bounds and the harness/installation hardening — is delivered, attributed to reviewed release tasks and kept. Internal alpha versions are present and no final version exists, as required before publication. No blocking or non-blocking finding remains; the only defect was the release record's stale coverage text, which this matrix corrects.

## Findings

- none
