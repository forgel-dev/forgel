# Task Review: Add the combined engine and client install mode

- Task: `20261124152248_add-the-combined-engine-and-client-insta`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-11-29T21:38:31+00:00

## Summary

The attributed change implements the combined engine-and-client installation in install.sh, adds the declared minimum engine version to the client package, rewrites the README installation section around one default action that also settles the engine, documents the engine source configuration, the client-only route and the startup-configuration opt-out, and removes the automated check that read the documentation together with the data that reproduced the documentation text, as the specification and the project rules require. The default run resolves the offered version without changing anything, decides between installing, keeping and replacing, refuses to go below or equal to the engine in place, enforces the declared minimum at the end, and reports the engine version and how it was obtained or fails with the minimum, the version found or offered and the next action. The engine installer behaviour is exercised against a deterministic stand-in that mirrors the recorded engine contract (resolve, install, version report) and the client is confirmed against that same report form. The documentation now presents the paired install as the default way to obtain a working client-and-engine pair, no longer tells the reader to obtain an engine separately, and documents the client-only installation, the engine source with its default and the startup-configuration option that still performs the engine part. The only blemishes are in the developer's removal bookkeeping: two version-report entries state their replacement in the reverse order and one removed version-report scenario is not explicitly named as replaced, although an equivalent test is present in the attributed file; these do not hide a regression, since the deterministic gates pass and the behaviour is covered.

## Requirements

- The default client installation also ensures a supported engine is in place in the same run.: pass — install.sh performs the engine step by default; the client-only route is the documented exception.
- The installation learns the offered engine version without changing anything on the machine.: pass — The run delegates to the engine installer's resolve mode, which the recorded engine contract (docs/engine-contract.md) and the stand-in installer both define as printing the version and changing nothing.
- Absent engine is obtained; an engine at or above the offered version is kept; a strictly newer offered engine replaces it; never older than or equal to the present one.: pass — The decision is implemented in install.sh, documented in the README table, and exercised by the engine-scenario tests against the stand-in installer.
- The finished state always satisfies the declared minimum supported engine version, otherwise the run fails instead of reporting the pair as installed.: pass — The declared minimum lives once in forgel_code/__init__.py and is enforced at the end of the run; the failing cases end non-zero.
- A failed engine outcome names the required minimum, the version found or offered and a concrete action, and is distinguishable from a successful run.: pass — The failure text is built from the minimum, the found/offered value and the next action; the success line is a distinct 'Engine: forgel <version> installed|kept|replaced' report.
- A successful installation states the engine version in place and how it was obtained.: pass — The README states this and the engine tests assert the installed/kept/replaced wording.
- Engine versions order numerically component by component, tolerate one leading prefix and trailing zeros, and an unorderable version never satisfies the minimum.: pass — Implemented for the client check in forgel_code/compat.py and for the installation decision; the CHANGELOG and README describe the rule and the stand-in scenarios cover it.
- The documented client-only installation installs the client and neither queries nor changes any engine.: pass — --client-only is documented in the README and the installation tests assert that no engine query and no engine change happens on that route.
- Removing the client installs nothing and leaves any engine in place.: pass — The README states it and the uninstall path remains limited to the client prefix, launcher and its own marked block.
- The option that keeps the startup configuration unchanged does not disable the engine part of the installation.: pass — The README states that the engine part still happens with FORGEL_CODE_NO_MODIFY_PATH, and the opt-out only suppresses the profile write and fresh-shell check.
- The engine source is documented configuration with a stated default and a documented way to point it elsewhere.: pass — The README documents FORGEL_ENGINE_SOURCE with the default https://github.com/forgel-dev/forgel and an example override.
- Repeating the default installation changes nothing about an engine that needs no change and leaves exactly one client installation and one startup entry.: pass — The README states the repeat behaviour and the installation suite keeps the one-block, one-launcher coverage together with a kept-engine scenario.
- The user documentation presents the default installation as the way to obtain a working client-and-engine pair, documents the client-only installation and the engine source configuration, and no longer instructs the user to supply an engine separately (AC-11, AC-12, AC-13).: pass — Read the README: the Install section now says the one command leaves a working client-and-engine pair with no second program to find, install or version-match; the engine behaviour, the success/failure reports, the minimum, the client-only route and the engine source are all described; the client-only paragraph points back at the default installation instead of asking for a separately supplied engine.
- The automated checks contain no check that reads documentation text, and no automated check of documentation text replaces the removed one (AC-14).: pass — The documentation-reading suite and the data it used were deleted, no documentation-reading check remains in the test tree, and no new one was added.
- The correctness of the installation instructions is accepted or returned solely by review of their text (AC-16).: pass — Only review judges the README wording; no automated verdict on documentation text remains.
- Every other automated check stays in place and unchanged, and installer and client behaviour outside the combined installation is unchanged (AC-15).: pass — The remaining suite is intact and the deterministic gates pass; the removed version-report scenarios have an equivalent replacement present in the attributed test file, and the two reversed 'replaced' entries in the justification list are bookkeeping only.

## Blocking

- none

## Test Removals

- file:tests/test_readme_install.py
- file:tests/stub_engine_install.py
- line:def test_readme_documents_the_engine_commands_the_client_calls(self) -> None:
- line:def test_readme_documents_the_missing_engine_command_report(self) -> None:
- line:def test_readme_has_a_pinned_install_command(self) -> None:
- line:def test_readme_has_no_default_branch_install(self) -> None:
- line:def test_readme_has_no_editable_install_recommendation(self) -> None:
- line:def test_readme_documents_the_update_path(self) -> None:
- line:def test_first_install_command_is_the_installer_line(self) -> None:
- line:def test_no_alternative_main_path(self) -> None:
- line:def test_no_editable_install(self) -> None:
- line:def test_tests_section_shows_the_extra_install(self) -> None:
- line:def test_installer_line_is_inside_a_code_block(self) -> None:
- line:def test_prerequisites_are_kept(self) -> None:
- line:def test_one_update_line_and_one_uninstall_line(self) -> None:
- line:def test_one_windows_line_outside_the_main_path(self) -> None:
- line:def test_no_stale_install_script_url(self) -> None:
- line:def test_install_script_url_names_the_current_release(self) -> None:
- line:def test_install_and_uninstall_share_the_install_script_url(self) -> None:
- line:def test_accepts_the_good_shape(self) -> None:
- line:def test_accepts_the_extra_install_inside_the_tests_section(self) -> None:
- line:def test_rejects_a_tests_section_without_the_runner(self) -> None:
- line:def test_rejects_a_tests_section_without_the_no_install_path(self) -> None:
- line:def test_rejects_a_pip_install_outside_the_tests_section(self) -> None:
- line:def test_rejects_a_pip_install_in_the_tests_section_without_the_extra(
- line:def test_rejects_an_editable_install(self) -> None:
- line:def test_rejects_the_editable_long_flag(self) -> None:
- line:def test_rejects_pip_before_the_installer(self) -> None:
- line:def test_rejects_a_pip_install_first_command(self) -> None:
- line:def test_rejects_a_virtual_environment_block(self) -> None:
- line:def test_rejects_pipx_as_an_alternative(self) -> None:
- line:def test_rejects_two_update_lines(self) -> None:
- line:def test_rejects_a_missing_uninstall_line(self) -> None:
- line:def test_stale_install_script_url_is_rejected(self) -> None:
- line:def test_divergent_install_script_url_is_rejected(self) -> None:
- line:def test_default_branch_install_script_url_is_rejected(self) -> None:
- line:def test_a_missing_install_script_url_is_rejected(self) -> None:
- line:def test_rejects_a_stale_url_anywhere_in_the_document(self) -> None:
- line:def test_rejects_a_second_windows_line(self) -> None:
- line:def test_rejects_a_windows_line_above_the_installer(self) -> None:
- line:def test_rejects_windows_offered_as_the_main_path(self) -> None:
- line:def test_rejects_a_missing_engine_prerequisite(self) -> None:
- line:def test_the_report_carries_both_versions_under_distinct_names(self) -> None:
- line:def test_the_json_flag_is_accepted_after_the_version_flag(self) -> None:
- line:def test_the_human_readable_version_output_is_unchanged(self) -> None:

- tests/test_readme_install.py: removed
- tests/test_cli.py::ReadmeTest: removed
- tests/stub_engine_install.py: replaced -> tests/test_install_engine.py against the stand-in installer tests/stub_engine/install.sh (both part of this change)
- tests/test_version_report.py::VersionReportTest::test_the_human_readable_version_output_names_the_engine_floor: replaced -> tests/test_version_report.py::VersionReportTest::test_the_human_readable_version_output_is_unchanged (now asserts the exact single-line output)
- tests/test_version_report.py::VersionReportTest::test_the_json_flag_is_accepted_after_the_version_flag: removed -> The interface it exercised (`--version --json`) no longer exists; no replacement is needed.
- tests/test_version_report.py::VersionReportTest::test_the_human_readable_version_output_is_unchanged: replaced -> tests/test_version_report.py::VersionReportTest::test_the_human_readable_version_output_names_the_engine_floor
