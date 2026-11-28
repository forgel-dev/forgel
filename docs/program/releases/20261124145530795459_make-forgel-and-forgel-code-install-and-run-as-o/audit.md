# Release audit 20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o

- Round: 1
- Verdict: fail
- At: 2026-11-28T12:57:26+00:00

## Summary

The release does not deliver its headline behaviour: one command producing a working Forgel + Forgel Code pair. The Forgel Code installer's engine phase invokes a `forgel-install --source ... --available-version` / `--install VERSION` interface that the engine repository never publishes (it ships only `install.sh` with `--resolve`/`--uninstall` and `FORGEL_SOURCE`/`FORGEL_REF` inputs), so the documented default combined install fails at the engine version query on any real machine. The combined-install acceptance is verified only against a stand-in that encodes the assumed interface, not the real engine, and the engine repository also carries substantial src/forgel runtime changes that no release task lists or reviews. Blocking on the cross-repository contract defect.

## Findings

- [critical] [code_defect] code: The client installer's engine phase calls a `forgel-install` command with `--available-version`/`--install` that the engine repository does not provide, so the default combined install cannot query or install the engine. — The documented one-command install must obtain the engine through the engine's actual published installer so a fresh machine ends with a usable client and a supported engine; reconcile the client installer and its instructions with the engine's real install/version contract.
- [major] [process_defect] code: The combined-install acceptance is verified only against a local stand-in that encodes the assumed cross-repository contract; no test or review exercises the real engine installer or the real engine version report. — Verify the combined install against the engine repository's real installer and real version report, so the pair and the keep/replace behaviour are demonstrated against the shipped contract, not a stand-in.
- [major] [process_defect] main: The main repository release diff contains product-code changes to many src/forgel modules and tests that no active task lists in files_changed and no task review covers; the audit task that flagged part of this was cancelled. — Attribute every changed engine source file to a reviewed task that justifies and verifies the behaviour it delivers, or exclude it from the release.
