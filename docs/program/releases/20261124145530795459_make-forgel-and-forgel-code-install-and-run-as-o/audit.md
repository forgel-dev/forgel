# Release audit 20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o

- Round: 2
- Verdict: fail
- At: 2026-11-29T18:07:58+00:00

## Summary

The release delivers the three requested pieces (engine installer, combined default install mode, minimum-engine-version startup check), but the central promise — one documented command yields a working client-and-engine pair — is still only verified against a hand-written stand-in installer, never the engine's real published installer, leaving the release's key check unverified. The main repository also ships very large engine product-code changes that no reviewed task attributes to an implementation or acceptance, and the combined installer acquires its engine installer from the moving default branch rather than the release to be installed.

## Findings

- [major] [requirement_gap] code: The release's central promise is not demonstrated against the engine's real installer; the task created to demonstrate it instead changed version output. — Demonstrate the default installation producing a working pair with the engine's actual published installer and version report before publishing.
- [major] [process_defect] main: The release ships large engine product-code changes that no task attributes to a reviewed implementation. — Open or point a task that implements and reviews these task-run, unattended, model and release-advance behaviours, rather than only describing them after the fact.
- [major] [code_defect] code: install.sh obtains the engine installer from the default-branch archive rather than the release to be installed, so the offered and installed engine may be unreleased code. — Acquire the engine installer and the engine itself from the configured release reference, not the default branch.
- [minor] [code_defect] code: The download/extraction directory uses a predictable name in a shared temp location. — Create the temporary directory with a securely generated unique name before downloading and extracting.
