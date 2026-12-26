# Task QA: Make the SDK an installable, dependency-free Python package

- Task: `20261226141929_make-the-sdk-an-installable-dependency-f`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-26T14:21:25+00:00

## Checks

- task test command: pass (exit 0) [task sdk @ /Users/okalistratov/Documents/sites/sdk]

## Output

```
$ python3 -m unittest discover -s tests -t . -v
# cwd: /Users/okalistratov/Documents/sites/sdk
running tests.test_packaging.BuildBackendTests.test_producing_the_distribution_needs_nothing_beyond_the_standard_library
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTests.test_producing_the_distribution_needs_nothing_beyond_the_standard_library", "type": "test_start"}
passed tests.test_packaging.BuildBackendTests.test_producing_the_distribution_needs_nothing_beyond_the_standard_library (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000306, "status": "passed", "test": "tests.test_packaging.BuildBackendTests.test_producing_the_distribution_needs_nothing_beyond_the_standard_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTests.test_sdist_carries_the_project_sources", "type": "test_start"}
running tests.test_packaging.BuildBackendTests.test_sdist_carries_the_project_sources
passed tests.test_packaging.BuildBackendTests.test_sdist_carries_the_project_sources (0.002s)
running tests.test_packaging.BuildBackendTests.test_wheel_carries_the_package_and_consistent_metadata
FORGEL_TEST_EVENT {"duration": 0.001685, "status": "passed", "test": "tests.test_packaging.BuildBackendTests.test_sdist_carries_the_project_sources", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTests.test_wheel_carries_the_package_and_consistent_metadata", "type": "test_start"}
passed tests.test_packaging.BuildBackendTests.test_wheel_carries_the_package_and_consistent_metadata (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001115, "status": "passed", "test": "tests.test_packaging.BuildBackendTests.test_wheel_carries_the_package_and_consistent_metadata", "type": "test_finish"}
running tests.test_packaging.InstalledPackageTests.test_declares_no_third_party_runtime_requirement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_declares_no_third_party_runtime_requirement", "type": "test_start"}
passed tests.test_packaging.InstalledPackageTests.test_declares_no_third_party_runtime_requirement (0.172s)
FORGEL_TEST_EVENT {"duration": 0.171597, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_declares_no_third_party_runtime_requirement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_import_needs_no_engine_and_invokes_no_command", "type": "test_start"}
running tests.test_packaging.InstalledPackageTests.test_import_needs_no_engine_and_invokes_no_command
passed tests.test_packaging.InstalledPackageTests.test_import_needs_no_engine_and_invokes_no_command (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058562, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_import_needs_no_engine_and_invokes_no_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_importable_from_outside_the_repository_under_its_public_name", "type": "test_start"}
running tests.test_packaging.InstalledPackageTests.test_importable_from_outside_the_repository_under_its_public_name
passed tests.test_packaging.InstalledPackageTests.test_importable_from_outside_the_repository_under_its_public_name (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045111, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_importable_from_outside_the_repository_under_its_public_name", "type": "test_finish"}
running tests.test_packaging.InstalledPackageTests.test_install_from_repository_sources_needs_no_network
passed tests.test_packaging.InstalledPackageTests.test_install_from_repository_sources_needs_no_network (0.000s)
running tests.test_packaging.InstalledPackageTests.test_reported_version_matches_installed_version_from_one_declared_value
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_install_from_repository_sources_needs_no_network", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_install_from_repository_sources_needs_no_network", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_reported_version_matches_installed_version_from_one_declared_value", "type": "test_start"}
passed tests.test_packaging.InstalledPackageTests.test_reported_version_matches_installed_version_from_one_declared_value (0.086s)
FORGEL_TEST_EVENT {"duration": 0.08602, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_reported_version_matches_installed_version_from_one_declared_value", "type": "test_finish"}

----------------------------------------------------------------------
Ran 8 tests in 4.403s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 8, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
