# Task Review: Add the combined engine and client install mode

- Task: `20261124152248_add-the-combined-engine-and-client-insta`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-11-29T20:57:44+00:00

## Summary

The combined installation itself looks coherent: install.sh now queries the configured engine source, reads the engine in place, decides install/keep/replace, denies anything at or below the present version, enforces the client's declared minimum, reports the version and how it was obtained, supports --client-only, keeps the engine in place on removal and with FORGEL_CODE_NO_MODIFY_PATH, and the automated check that read the README text (tests/test_readme_install.py and the README assertions in tests/test_cli.py) is deleted with no replacement documentation check; QA and the repository test command pass. Two concrete defects remain. First, the new README section sends the reader to docs/engine-contract.md, a path the change does not create and that does not exist in this repository, so the front page's installation guidance links to a missing document. Second, the change also rewrites the client's human-readable `--version` output: the removed test that asserted the output names the supported engine floor was replaced by one asserting a plain single-line output, so a client output outside the combined installation changed, contrary to the requirement that it stay unchanged, and the CHANGELOG states the opposite.

## Requirements

- FR-1/AC-1: The default client installation also ensures a supported engine is in place, including on a machine with no engine.: pass — install.sh gained an engine decision path that obtains the offered version when no engine is present; covered by tests/test_install_engine.py against the stand-in facility and described in README and CHANGELOG.
- FR-2: The offered engine version is learned without changing anything on the machine.: pass — The installer only asks the engine source's installer for the offered version and delegates the actual install separately.
- FR-3, FR-4, FR-5/AC-2, AC-3, AC-4: Absent engine is obtained; a present engine is kept when the offered version is not strictly newer; a strictly newer offered version replaces it.: pass — The three-way decision is implemented and described in the README table and covered by the stand-in engine tests.
- FR-6: The installation never installs an engine older than or equal to the one present.: pass — Present and offered versions are compared and only a strictly newer offered version triggers an install.
- FR-7/AC-5: The finished state always satisfies the client's declared minimum, otherwise the run fails instead of reporting the pair as installed.: pass — The minimum comes from the single declaration forgel_code/__init__.py MIN_ENGINE_VERSION and the run fails when the end state is below it.
- FR-8/AC-6: A failed engine outcome names the required minimum, the version found or offered and a concrete action, and is distinguishable from success.: pass — Failure paths name the minimum, the found/offered version and the install or upgrade to run; the success path reports version and origin instead.
- FR-9: A successful installation states the engine version in place and how it was obtained (installed, kept or replaced).: pass — The installer reports version plus origin and the README documents exactly that reporting.
- FR-10/AC-9: Versions are ordered component-wise, tolerating one leading prefix and trailing zeros; an unorderable version never satisfies the minimum.: pass — Documented in README and covered by the stand-in engine checks including the unorderable case.
- FR-11/AC-7: The documented client-only installation installs the client and neither queries nor changes any engine.: pass — --client-only is documented and skips the engine path entirely; the README states an existing engine is left untouched.
- FR-12/AC-10: Removing the client installs nothing and leaves any engine in place.: pass — The uninstall path is documented as installing nothing and leaving any engine in place.
- FR-13: The documented option that keeps the startup configuration unchanged does not disable the engine part.: pass — README states that with FORGEL_CODE_NO_MODIFY_PATH=1 the engine part of the run still happens.
- FR-14: The engine source is documented configuration with a stated default and a documented way to point it elsewhere.: pass — FORGEL_ENGINE_SOURCE is documented with the default https://github.com/forgel-dev/forgel and an example override.
- FR-15/AC-8: Repeating the default installation changes no engine that needs no change and leaves one client installation and one startup entry.: pass — The compare-then-keep path plus the existing marked-block replacement keep the rerun idempotent; covered by the installer checks.
- FR-16/AC-11, AC-12, AC-13: The user documentation presents the default installation as the way to a working client-and-engine pair, describes obtain/keep/replace and the minimum-or-failure outcome, documents client-only and the engine source, and no longer tells the user to supply an engine separately.: fail — The engine, engine-version, engine-source and client-only sections cover AC-11..AC-13, but the new 'The engine' section points the reader at `docs/engine-contract.md`, which this change does not add and which is not present in the repository, so the front-page instructions reference a document that cannot be read.
- FR-17/AC-14: The automated checks contain no check that reads documentation text, and no documentation-text check replaces the removed one.: pass — tests/test_readme_install.py and the README assertions in tests/test_cli.py are gone, and tests/engine/ENGINE.md records that no check reads it.
- FR-18/AC-16: The installation instructions are accepted or returned solely by review of their text.: pass — No automated verdict on wording remains; this review judges the text.
- FR-19/AC-15: Every other automated check stays in place and unchanged and installer and client behavior outside the combined installation is unchanged.: fail — The client's human-readable `--version` output changed: the removed test asserting that this output names the supported engine floor was replaced by one asserting the plain single-line `forgel-code <version>`, so a client output outside the combined installation no longer reports the engine floor, while the CHANGELOG states the human-readable output is unchanged.
- Rules: do not add interfaces the requirements do not name.: fail — A `forgel-code --version --json` machine-readable result carrying the client version and the minimum engine version is added and documented; no requirement or acceptance criterion names this interface, and it is coupled with the `--version` output change above.
- Test removals are justified: 'removed' only for a gone scenario, 'replaced' only when the replacement exists.: pass — The documentation checks are legitimately removed under FR-17; the version-report replacement test exists in tests/test_version_report.py, however it drops the engine-floor assertion, which is the defect reported under FR-19.

## Blocking

- README.md's new 'The engine' section links [`docs/engine-contract.md`](docs/engine-contract.md), but that file is not part of this change and does not exist in the repository, so the installation documentation points at a missing document (a file the change needs is absent).
- The change alters client behavior outside the combined installation: the human-readable `forgel-code --version` output no longer names the supported engine floor, the test that guarded this (`test_the_human_readable_version_output_names_the_engine_floor`) was replaced by one asserting a plain single-line output, and the CHANGELOG asserts the human-readable output is unchanged.
- A `forgel-code --version --json` interface reporting the client version and the minimum engine version is added and documented although no requirement or acceptance criterion names it.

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
- line:def test_the_human_readable_version_output_names_the_engine_floor(self) -> None:

- tests/test_readme_install.py: removed
- tests/test_cli.py::ReadmeTest: removed
- tests/stub_engine_install.py: replaced -> tests/test_install_engine.py against the stand-in installer tests/stub_engine/install.sh (both part of this change)
- tests/test_version_report.py::VersionReportTest::test_the_human_readable_version_output_names_the_engine_floor: replaced -> tests/test_version_report.py::VersionReportTest::test_the_human_readable_version_output_is_unchanged (now asserts the exact single-line output)
