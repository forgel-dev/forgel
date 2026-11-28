# Task Review: Add the combined engine and client install mode

- Task: `20261124152248_add-the-combined-engine-and-client-insta`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-11-28T23:38:01+00:00

## Summary

The attributed work implements the combined engine-and-client installer: the default run resolves the offered engine version against the configured engine source, reads an engine already in place, and installs, keeps or replaces it while enforcing the client's declared minimum (0.1.0); it reports the resulting version and how it was obtained and fails with an actionable message naming the minimum and the found/offered version. The client-only mode, profile-unchanged option, uninstall behavior, engine-source configuration, version ordering (prefix and trailing zeros, unorderable versions rejected) and repeat-run idempotency are covered and documented. The README now presents the default install as producing a working pair, documents client-only install and the engine source with its default and override, and drops the separate-engine instruction; the documentation-reading checks and their supporting data are removed with no replacement. Deterministic checks passed per QA; the visible README, install.sh header and stub all agree on the interface, and no unrelated, temporary or generated files are committed. The version-report JSON addition belongs to separate, unattributed work and is out of this review's scope.

## Requirements

- Default install also ensures a supported engine in the same run (FR-1; AC-1..4, AC-7).: pass — install.sh adds the engine part; tests/test_install_engine.py exercises obtained/kept/replaced outcomes and installs the offered version, all passing under QA.
- Installation learns the offered engine version without changing the machine (FR-2).: pass — Engine installer is queried with --resolve, which the stub and the engine's own installer contract report as read-only.
- Obtain absent engine, keep non-strictly-newer present engine unchanged, replace with strictly newer, never install older/equal (FR-3..FR-6; AC-1..4).: pass — Decision table in README matches install.sh; tests assert install_calls is empty when kept and exactly one install when obtained/replaced.
- Failure names required minimum, found/offered version and an action, and is distinguishable from success (FR-8; AC-5, AC-6).: pass — install.sh failure paths and README failure description name minimum, found/offered version and the next action; success prints an 'Engine: forgel <version> installed/kept/replaced' line.
- Successful run states the engine version in place and how it was obtained (FR-9; AC-1..4).: pass — Report line is asserted in tests; README states that installed/kept/replaced and the version are reported.
- Versions ordered numerically by component, tolerating one leading prefix and trailing zeros; unorderable version never satisfies the minimum (FR-10; AC-9).: pass — compat.numeric_version normalizes prefix/trailing zeros and returns None for unorderable input; install-side comparison matches, tested with 'v0.1.0.0' vs '0.1' and non-ordered values.
- Documented client-only installation installs the client and neither queries nor changes an engine (FR-11; AC-7).: pass — README documents --client-only; tests assert no engine query and an engine present beforehand unchanged.
- Removing the client installs nothing and leaves any engine in place (FR-12; AC-10).: pass — Uninstall path removes only client artifacts; README states it and tests cover it.
- The profile-unchanged option does not disable the engine part (FR-13).: pass — README states the engine part still happens; behavior unchanged in install.sh.
- Repeating the default install changes nothing for an engine that needs no change and leaves one client install and one startup entry (FR-15; AC-8).: pass — Tests cover second-run behavior with a kept engine and a single marked profile block.
- Engine source is documented configuration with a default and a documented override (FR-14; AC-13) — review-only.: pass — README's 'Engine source' section documents FORGEL_ENGINE_SOURCE with default https://github.com/forgel-dev/forgel and an example override, matching the install.sh header.
- User documentation presents the default install as producing a working pair, documents client-only install and the engine source, and no longer instructs supplying an engine separately (FR-16; AC-11, AC-13) — review-only.: pass — README install section states one action yields client+engine, documents --client-only and engine source, and removes the old 'forgel engine on PATH' prerequisite.
- Documentation states absent engines are obtained, non-strictly-newer engines kept, strictly newer replace, and finished state always meets minimum or fails with actionable message naming minimum and found/offered version (AC-12) — review-only.: pass — The 'The engine' section states each outcome and the failure message content.
- Documentation states the engine version in place and how it was obtained are reported, describing what a successful install reports (AC-11) — review-only.: pass — README states installed/kept/replaced plus the version in place.
- No automated check reads documentation text and none is added in its place (FR-17; AC-14) — review-only/structural.: pass — tests/test_readme_install.py and the ReadmeTest class in tests/test_cli.py are removed in full with their supporting data (tests/stub_engine_install.py); no replacement documentation check appears; the new installer tests run install.sh, not documentation.
- Installation instructions are accepted or returned solely by review of their text (FR-18; AC-16) — review-only.: pass — No automated documentation check remains; wording was judged by reading the README.
- Every other automated check stays in place and unchanged; installer and client behavior outside the combined installation is unchanged (FR-19; AC-15).: pass — QA reports repository test and environment e2e pass; the attributed diff changes only the engine part of install.sh and documentation, with the documentation checks the spec requires removing.
- Removed tests are justified with an allowed reason and no unjustified weakening occurs.: pass — The removed tests are documentation-text checks whose removal the specification explicitly requires; the justifications 'removed' match the gone documentation-check scenario, and the supporting data file is also removed.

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

- tests/test_readme_install.py: removed
- tests/test_cli.py::ReadmeTest: removed
