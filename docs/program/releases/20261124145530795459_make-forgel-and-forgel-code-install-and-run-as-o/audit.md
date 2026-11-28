# Release audit 20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o

- Round: 2
- Verdict: fail
- At: 2026-11-28T12:37:26+00:00

## Summary

The release does not deliver its headline behaviour. The Forgel Code combined installer's engine phase calls a `forgel-install` command with `--source/--available-version/--install` flags that the engine repository does not provide — the `main` repo ships `sh install.sh` with only `--resolve`/`--uninstall` and `FORGEL_SOURCE`/`FORGEL_REF` environment inputs, and no `forgel-install` executable — so the documented default one-command install cannot obtain an engine and the pair is not installed. The combined-install tests and acceptance pass only against `tests/stub_engine_install.py`, which fabricates that interface; no test exercises the real engine installer, and the audit-remediation task that identified this (`20261128085012_release-audit-the-combined-installer-inv`) was cancelled without an implementation. The client README likewise advertises the nonexistent engine installer route. Separately, the `main` repository change set carries substantial product-code changes that no task attributes or review covers. The minimum-version declaration, the startup confirmation in one-shot and interactive paths, and the engine-version report appear sound; the installer contract mismatch is the blocking defect.

## Findings

- [critical] [code_defect] code: The combined installer delegates the engine phase to a `forgel-install` command and `--source/--available-version/--install` flags that the engine repository never provides, so the default one-command install cannot obtain an engine. — Make the combined run obtain and query the engine through the engine's actual published installer and its resolve mode, so a clean machine's default install leaves both a working client and a supported engine.
- [major] [requirement_gap] code: The client README documents `forgel-install --source … --install <version>` and `--available-version` as the engine's own installer, an engine installation route the engine does not provide. — Present the engine's actual installation route — its single installer command, its version-resolution mode, and the source/reference/interpreter inputs it reads — and align the engine installer and engine source defaults with what the engine publishes.
- [major] [process_defect] main: The main repository change set contains product-code changes that no task attributes and no review covers. — Attach each of these product changes to a reviewed task specification that justifies and verifies them, or remove them from the release change set so only the install/version work ships.
