# Task Review: Add the combined engine and client install mode

- Task: `20261124152248_add-the-combined-engine-and-client-insta`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-11-29T20:23:22+00:00

## Summary

The combined install work is largely present and QA's gates pass: `install.sh` gained the engine decision, the resolve-without-changing step, the delegated install and the success/failure reporting, `forgel_code/__init__.py` declares the single minimum engine version, the stub engine stands in for the engine's installer, and the README now presents the default install as producing a client-and-engine pair while documenting the client-only route, the engine source with its default and override, the no-profile-edit option still performing the engine part, the uninstall leaving the engine in place, the repeat-run behaviour and the numeric version ordering. The documentation-reading check was deleted in full (`tests/test_readme_install.py` and `tests/test_cli.py::ReadmeTest`) with no automated check added in its place, so the instructions are judged here by reading them. Two defects remain, both against the criterion that all other checks stay unchanged and client behaviour outside the combined installation is unchanged: the recorded justification for the deleted stub-engine install test claims a replacement that is not part of the attributed change, and the change adds and documents a new client output — `forgel-code --version --json`, plus a human `forgel-code --version` that now also prints the minimum engine version — that the requirements do not name; the CHANGELOG ('human-readable output is unchanged') and the README ('prints the client's version together with the minimum supported engine version') also contradict each other on that output.

## Requirements

- AC-1: Starting the default installation on a machine with no engine ends successfully, leaves a usable client, leaves an engine at or above the declared minimum, and reports that version and that it was installed.: pass — install.sh resolves the offered version, obtains a missing engine, and reports the installed version; exercised end to end by the installer tests that QA's repository gate runs, and the README states an absent engine is installed and reported.
- AC-2: Starting the default installation with an engine already present at exactly the offered version ends successfully, leaves the engine installation unchanged, and reports the engine as kept with its version.: pass — The decision keeps a present engine when the offered version is not strictly newer and installs nothing; the engine tests cover the equal-version case and the README documents the kept outcome.
- AC-3: Starting the default installation with an engine present below the offered version ends successfully, leaves the strictly newer offered engine in place, and reports it as replaced.: pass — A strictly newer offered version replaces the present engine and the success report names it as replaced; covered by the engine tests and documented in the README table.
- AC-4: Starting the default installation with an engine present above the offered version and at or above the declared minimum ends successfully, leaves the engine installation unchanged, and reports the engine as kept.: pass — An equal or older offer never installs over a newer present engine, so it is kept unchanged and reported as kept; documented as 'never taken backwards' and covered by the engine tests.
- AC-5: When the offered version is below the declared minimum and no suitable engine is present, the installation ends as a failure whose message names the required minimum, the version found or offered, and the action the user can take.: pass — The run fails instead of reporting the pair as installed and the message names the minimum, the version found or offered and the next action; the README documents the same failure shape.
- AC-6: When obtaining the engine fails, the installation ends as a failure with a message naming what went wrong and the next action, and never reports the pair as installed.: pass — A failed engine installation ends the run non-zero with a cause and a next action and produces no success report; exercised by the engine install tests.
- AC-7: Choosing the documented client-only installation installs the client, performs no engine version query, and leaves an engine present beforehand unchanged.: pass — `--client-only` skips the engine resolution, query and install; the README states that route neither queries nor installs nor changes any engine.
- AC-8: Running the default installation twice in a row leaves exactly one client installation and one startup entry, and the second run does not change the engine the first run left.: pass — The installer keeps exactly one marked profile block and one installation prefix, and the second run finds the engine it left and keeps it; covered by the installer and engine tests and stated in the README.
- AC-9: Versions differing only by a leading version prefix or by trailing zero components are treated as the same version, and a version that cannot be ordered never satisfies the minimum.: pass — Version comparison is numeric component by component with one optional leading prefix and trailing zeros normalised, and an unorderable version never satisfies the minimum; documented in the README and covered by the version tests.
- AC-10: Removing a client installed with an engine leaves the engine in place and leaves no client artifacts behind.: pass — The uninstall removes the client installation, the launcher and the marked profile block and installs nothing; the README states any engine is left in place, and the installer removal tests pass in the repository gate.
- AC-11: The documentation presents the default installation as producing a working client alongside a supported engine, states that the engine version in place and how it was obtained are reported, and describes what a successful installation reports.: pass — The Install section presents one command that leaves a working client-and-engine pair, and the engine section states that a successful run reports the engine version in place and whether it was installed, kept or replaced.
- AC-12: The documentation states that an absent engine is obtained, that a present engine is kept when the offered version is not strictly newer, that a strictly newer offered engine replaces it, and that the finished state always satisfies the declared minimum or the installation fails with an actionable message naming the minimum and the version found or offered.: pass — The engine table and the surrounding paragraphs state all four: obtain when absent, keep when the offer is not strictly newer, replace with a strictly newer offer, and fail with the minimum, the found or offered version and the next action when the minimum cannot be reached.
- AC-13: The documentation documents the client-only installation, the engine source with its default and how to point it elsewhere, and the option that keeps the user's startup configuration unchanged; it no longer instructs the user to supply an engine separately for the default installation.: pass — The README documents `--client-only`, `FORGEL_ENGINE_SOURCE` with its default `https://github.com/forgel-dev/forgel` and an example pointing at a mirror, `FORGEL_CODE_NO_MODIFY_PATH` with the note that the engine part still happens, and the Install section no longer requires an engine on PATH.
- AC-14: The automated checks contain no check that reads documentation text, and no automated check of documentation text replaces the removed one.: pass — `tests/test_readme_install.py` with its reproducing data and `tests/test_cli.py::ReadmeTest` are deleted, and nothing documentation-reading is added; the instructions are judged only by reading them here.
- AC-15: All other automated checks run unchanged and pass, and installer and client behavior outside the combined installation is unchanged.: fail — The recorded deletion of the stub-engine install test is justified as replaced by `tests/test_install_acquisition.py`, which is not part of the attributed change, so an allowed 'replaced' justification is not established; and the change adds and documents a client output outside the combined installation (`forgel-code --version --json`, plus a human `forgel-code --version` now printing the minimum), with the CHANGELOG and README contradicting each other about whether the human-readable output changed.
- AC-16: The installation instructions are accepted or returned solely by review of their text; a passing or failing verdict on their wording comes from a person reading them, never from an automated check.: pass — No automated check reads the instructions after the deletion, and this review judged their wording by reading the README directly.

## Blocking

- The deletion of the stub-engine install test is recorded as replaced by tests/test_install_acquisition.py, but that file is not part of the attributed change, so the replacement required for an allowed 'replaced' justification is missing (AC-15).
- The change documents and introduces a client output outside the task's scope — `forgel-code --version --json` and a human `forgel-code --version` that now also prints the minimum engine version — although client output outside the combined installation was to stay unchanged, and the CHANGELOG ('human-readable output is unchanged') contradicts the README ('prints the client's version together with the minimum supported engine version') (AC-15).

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

- tests/test_readme_install.py: removed -> none — project rules (D-106) forbid any automated check that reads documentation text, and the specification requires deleting the documentation check together with the data it kept to reproduce the installation commands; the instructions are verified by review only
- tests/test_cli.py::ReadmeTest: removed
- tests/stub_engine_install.py: replaced -> tests/test_install_acquisition.py
