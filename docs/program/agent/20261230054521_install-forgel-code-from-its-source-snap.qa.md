# Task QA: Install Forgel Code from its source snapshot without relying on an external text-search utility

- Task: `20261230054521_install-forgel-code-from-its-source-snap`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-30T12:27:50+00:00

## Checks

- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ python3 -m unittest tests.test_install.SourceCheckToolsetTest -v
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_refused_where_no_search_tool_exists
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_refused_where_no_search_tool_exists", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_refused_where_no_search_tool_exists (1.061s)
FORGEL_TEST_EVENT {"duration": 1.061218, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_refused_where_no_search_tool_exists", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_still_refused_without_grep", "type": "test_start"}
running tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_still_refused_without_grep
passed tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_still_refused_without_grep (0.822s)
FORGEL_TEST_EVENT {"duration": 0.82189, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_still_refused_without_grep", "type": "test_finish"}
running tests.test_install.SourceCheckToolsetTest.test_a_new_terminal_starts_the_client_installed_where_grep_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_a_new_terminal_starts_the_client_installed_where_grep_fails", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_a_new_terminal_starts_the_client_installed_where_grep_fails (4.690s)
FORGEL_TEST_EVENT {"duration": 4.689796, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_a_new_terminal_starts_the_client_installed_where_grep_fails", "type": "test_finish"}
running tests.test_install.SourceCheckToolsetTest.test_a_tree_missing_its_declarations_is_refused_without_grep
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_a_tree_missing_its_declarations_is_refused_without_grep", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_a_tree_missing_its_declarations_is_refused_without_grep (0.893s)
FORGEL_TEST_EVENT {"duration": 0.892549, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_a_tree_missing_its_declarations_is_refused_without_grep", "type": "test_finish"}
running tests.test_install.SourceCheckToolsetTest.test_refusal_leaves_a_previous_installation_untouched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_refusal_leaves_a_previous_installation_untouched", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_refusal_leaves_a_previous_installation_untouched (4.780s)
FORGEL_TEST_EVENT {"duration": 4.77988, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_refusal_leaves_a_previous_installation_untouched", "type": "test_finish"}
running tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_grep_cannot_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_grep_cannot_answer", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_grep_cannot_answer (4.726s)
FORGEL_TEST_EVENT {"duration": 4.725765, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_grep_cannot_answer", "type": "test_finish"}
running tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_no_search_tool_exists
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_no_search_tool_exists", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_no_search_tool_exists (4.664s)
FORGEL_TEST_EVENT {"duration": 4.664034, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_no_search_tool_exists", "type": "test_finish"}

----------------------------------------------------------------------
Ran 7 tests in 21.637s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 7, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
