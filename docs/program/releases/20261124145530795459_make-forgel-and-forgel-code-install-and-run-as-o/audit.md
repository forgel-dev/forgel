# Release audit 20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o

- Round: 1
- Verdict: fail
- At: 2026-11-28T23:40:52+00:00

## Summary

The release's two headline behaviours are delivered by the tasks and their passing QA: the engine gains its own one-command installer (main install.sh + docs) and the Forgel Code installer gains a default combined mode that resolves the offered engine version, keeps/replaces only on a strictly newer version, and enforces the client's declared minimum, plus a startup compatibility check with actionable messages. However, two findings from earlier audit rounds remain unresolved because their owning tasks were cancelled: (1) the main repository ships substantial product-code changes (daemon, agent, controller, release-train, runtime-model and their tests) that no task specifies or reviews; (2) the combined install and the engine↔client version contract are verified only against a hand-written stub and a local engine source, never against the real engine installer or the documented default remote source. Both are process defects that route to the requirements writer; neither is asserted to break the product on the evidence shown, so per the release policy the train is not held, but they must be carried into the audit report and covered by tasks.

## Findings

- [major] [process_defect] main: The main repository change set commits large product-code changes that no release task lists, specifies or reviews. — Return to the requirements writer to create a task that specifies and reviews these product changes for the release, or remove them from the shipped change set.
- [major] [process_defect] code: The combined install and the engine↔client version contract are verified only against a hand-written stub and a local engine source; the documented default remote source and the real engine installer are never exercised. — Return to the requirements writer for a task that verifies the documented default combined install against the real engine installer and its published version contract, or explicitly scope the release as stub-verified before publishing.
