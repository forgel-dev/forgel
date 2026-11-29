# Release audit 20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o

- Round: 3
- Verdict: pass
- At: 2026-11-29T21:40:55+00:00

## Summary

The change set delivers the requested pair: the engine ships its own one-command installer (main/install.sh) with install/resolve/uninstall modes, the client installer performs the combined engine+client install with obtain/keep/replace and never targets an engine at or below the installed version, and the client declares one minimum engine version enforced at startup with an actionable message naming the minimum, the found/offered version and the next action. Reviews and QA gates report passing runs on both repositories. No blocking defect (product break, data loss/leak, broken contract, or unverified required check) was found, so the release may proceed. Two non-blocking issues remain to be routed: a large volume of engine product code in the change set is not attributed to any reviewed task, and one test in the client version-report suite can never fail.

## Findings

- [major] [process_defect] main: Substantial engine product code is present in the release diff but is not listed in any done task's files_changed and has no reviewed acceptance covering its implementation. — Have the requirements writer create (or extend) a reviewed task that covers and reviews the delivered engine behaviour behind these modules, or confirm each module's change is attributed to a reviewed task.
- [minor] [code_defect] code: The test meant to prove the version report never runs an engine cannot ever fail. — Assert on evidence an actual engine invocation would produce (e.g., a stub that records its argv when run), or drop the assertion in favour of the existing no-engine test.
- [minor] [process_defect] code: The combined-install task's delivered change removes the client's machine-readable version report (--version --json) and alters the human `--version` output and one of its tests, contradicting its own requirement that client behaviour outside the combined installation and all other checks stay unchanged. — Attribute this removal and the changed `--version` output to a reviewed change (or restore the previous client behaviour) so the delivered client behaviour matches the task's own accepted scope.
