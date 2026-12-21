from __future__ import annotations

import unittest

from forgel import verdict_gate


class AuditResultGateTest(unittest.TestCase):
    def _evidence(self, **changes: object) -> dict:
        evidence: dict = {
            "required_checks": [
                {
                    "kind": "unit",
                    "command": "python3 -m unittest",
                    "exit_code": 0,
                },
                {
                    "kind": "e2e",
                    "command": "python3 tests/e2e.py",
                    "exit_code": 0,
                },
            ],
            "tasks": [
                {
                    "id": "task-1",
                    "status": "done",
                    "acceptance": ["The widget is rendered"],
                    "qa_status": "pass",
                    "review_status": "pass",
                }
            ],
            "known_repos": ["web"],
        }
        evidence.update(changes)
        return evidence

    def test_a_clean_pass_is_valid(self) -> None:
        errors = verdict_gate.audit_result_errors(
            {"verdict": "pass", "summary": "ok", "findings": []},
            self._evidence(),
        )
        self.assertEqual(errors, [])

    def test_a_fail_with_a_non_blocking_finding_is_valid(self) -> None:
        errors = verdict_gate.audit_result_errors(
            {
                "verdict": "fail",
                "summary": "style",
                "findings": [
                    {
                        "severity": "minor",
                        "repo_id": "web",
                        "issue": "The import is unused",
                    }
                ],
            },
            self._evidence(),
        )
        self.assertEqual(errors, [])

    def test_a_missing_verdict_is_rejected(self) -> None:
        errors = verdict_gate.audit_result_errors(
            {"summary": "ok", "findings": []},
            self._evidence(),
        )
        self.assertTrue(any("no valid verdict" in item for item in errors))

    def test_a_pass_while_a_required_check_failed_is_rejected(self) -> None:
        evidence = self._evidence(
            required_checks=[
                {
                    "kind": "unit",
                    "command": "python3 -m unittest",
                    "exit_code": 1,
                }
            ]
        )
        errors = verdict_gate.audit_result_errors(
            {"verdict": "pass", "summary": "ok", "findings": []},
            evidence,
        )
        self.assertTrue(
            any(
                "python3 -m unittest" in item
                and "failed with exit code 1" in item
                for item in errors
            ),
            errors,
        )

    def test_a_pass_while_a_blocking_finding_is_recorded_is_rejected(self) -> None:
        errors = verdict_gate.audit_result_errors(
            {
                "verdict": "pass",
                "summary": "ok",
                "findings": [
                    {
                        "severity": "major",
                        "repo_id": "web",
                        "issue": "The widget is broken",
                        "action": "new_task",
                    }
                ],
            },
            self._evidence(),
        )
        self.assertTrue(
            any(
                "finding 1 is blocking (major)" in item
                and "The widget is broken" in item
                for item in errors
            ),
            errors,
        )

    def test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected(
        self,
    ) -> None:
        evidence = self._evidence(
            tasks=[
                {
                    "id": "task-1",
                    "status": "done",
                    "acceptance": ["The widget is rendered"],
                    "qa_status": "pass",
                    "review_status": "fail",
                }
            ]
        )
        errors = verdict_gate.audit_result_errors(
            {"verdict": "pass", "summary": "ok", "findings": []},
            evidence,
        )
        self.assertTrue(
            any(
                "acceptance criterion 'The widget is rendered'" in item
                and "task task-1 has no evidence" in item
                and "the review is fail" in item
                for item in errors
            ),
            errors,
        )

    def test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected(
        self,
    ) -> None:
        errors = verdict_gate.audit_result_errors(
            {
                "verdict": "pass",
                "summary": "ok",
                "coverage": [
                    {
                        "requirement": "Widget",
                        "tasks": [0],
                        "acceptance": ["The widget is rendered"],
                        "evidence": "",
                    }
                ],
                "findings": [],
            },
            self._evidence(),
        )
        self.assertTrue(
            any(
                "acceptance criterion 'The widget is rendered' has no "
                "evidence" in item
                for item in errors
            ),
            errors,
        )

    def test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected(
        self,
    ) -> None:
        errors = verdict_gate.audit_result_errors(
            {
                "verdict": "pass",
                "summary": "ok",
                "coverage": [
                    {
                        "requirement": "Widget",
                        "tasks": [0],
                        "acceptance": [],
                        "evidence": "QA pass",
                    }
                ],
                "findings": [],
            },
            self._evidence(),
        )
        self.assertTrue(
            any("states no acceptance criterion" in item for item in errors),
            errors,
        )

    def test_a_fail_with_no_finding_is_rejected(self) -> None:
        errors = verdict_gate.audit_result_errors(
            {"verdict": "fail", "summary": "bad", "findings": []},
            self._evidence(),
        )
        self.assertTrue(
            any("states no finding" in item for item in errors), errors
        )

    def test_a_fail_with_an_unsupported_finding_is_rejected(self) -> None:
        errors = verdict_gate.audit_result_errors(
            {
                "verdict": "fail",
                "summary": "bad",
                "findings": [
                    {
                        "severity": "minor",
                        "repo_id": "other-repo",
                        "issue": "Something is wrong",
                    }
                ],
            },
            self._evidence(),
        )
        self.assertTrue(
            any(
                "names repository 'other-repo'" in item for item in errors
            ),
            errors,
        )

    def test_a_blocking_finding_without_an_action_is_rejected(self) -> None:
        errors = verdict_gate.audit_result_errors(
            {
                "verdict": "fail",
                "summary": "bad",
                "findings": [
                    {
                        "severity": "critical",
                        "repo_id": "web",
                        "issue": "The widget has no test",
                    }
                ],
            },
            self._evidence(),
        )
        self.assertTrue(
            any(
                "finding 1 is blocking but has no usable action" in item
                for item in errors
            ),
            errors,
        )


class ReviewResultGateTest(unittest.TestCase):
    def _evidence(self, **changes: object) -> dict:
        evidence: dict = {
            "criteria": ["The widget is rendered"],
            "qa_status": "pass",
            "checks": [
                {
                    "criterion": "task test command",
                    "verdict": "pass",
                    "exit_code": 0,
                }
            ],
        }
        evidence.update(changes)
        return evidence

    def test_a_clean_pass_is_valid(self) -> None:
        errors = verdict_gate.review_result_errors(
            {
                "verdict": "pass",
                "summary": "ok",
                "requirements": [
                    {
                        "requirement": "The widget is rendered",
                        "verdict": "pass",
                        "note": "",
                    }
                ],
                "blocking": [],
            },
            self._evidence(),
        )
        self.assertEqual(errors, [])

    def test_a_fail_with_a_blocking_finding_is_valid(self) -> None:
        errors = verdict_gate.review_result_errors(
            {
                "verdict": "fail",
                "summary": "bad",
                "requirements": [
                    {
                        "requirement": "The widget is rendered",
                        "verdict": "pass",
                        "note": "",
                    }
                ],
                "blocking": ["The widget is broken"],
            },
            self._evidence(),
        )
        self.assertEqual(errors, [])

    def test_a_review_not_covering_every_criterion_is_rejected(self) -> None:
        errors = verdict_gate.review_result_errors(
            {
                "verdict": "pass",
                "summary": "ok",
                "requirements": [
                    {
                        "requirement": "Some other criterion",
                        "verdict": "pass",
                        "note": "",
                    }
                ],
                "blocking": [],
            },
            self._evidence(),
        )
        self.assertTrue(
            any(
                "does not cover every acceptance criterion" in item
                and "The widget is rendered" in item
                for item in errors
            ),
            errors,
        )

    def test_a_pass_while_a_criterion_failed_is_rejected(self) -> None:
        errors = verdict_gate.review_result_errors(
            {
                "verdict": "pass",
                "summary": "ok",
                "requirements": [
                    {
                        "requirement": "The widget is rendered",
                        "verdict": "fail",
                        "note": "",
                    }
                ],
                "blocking": [],
            },
            self._evidence(),
        )
        self.assertTrue(
            any(
                "verdict is pass while acceptance criterion "
                "'The widget is rendered' failed" in item
                for item in errors
            ),
            errors,
        )

    def test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected(self) -> None:
        errors = verdict_gate.review_result_errors(
            {
                "verdict": "pass",
                "summary": "ok",
                "requirements": [
                    {
                        "requirement": "The widget is rendered",
                        "verdict": "",
                        "note": "",
                    }
                ],
                "blocking": [],
            },
            self._evidence(),
        )
        self.assertTrue(
            any(
                "acceptance criterion 'The widget is rendered' has no valid "
                "verdict" in item
                for item in errors
            ),
            errors,
        )

    def test_a_pass_with_blocking_findings_is_rejected(self) -> None:
        errors = verdict_gate.review_result_errors(
            {
                "verdict": "pass",
                "summary": "ok",
                "requirements": [
                    {
                        "requirement": "The widget is rendered",
                        "verdict": "pass",
                        "note": "",
                    }
                ],
                "blocking": ["The widget is broken"],
            },
            self._evidence(),
        )
        self.assertTrue(
            any(
                "verdict is pass while blocking states" in item
                for item in errors
            ),
            errors,
        )

    def test_a_pass_contradicting_recorded_checks_is_rejected(self) -> None:
        evidence = self._evidence(
            checks=[
                {
                    "criterion": "task test command",
                    "verdict": "fail",
                    "exit_code": 2,
                }
            ]
        )
        errors = verdict_gate.review_result_errors(
            {
                "verdict": "pass",
                "summary": "ok",
                "requirements": [
                    {
                        "requirement": "The widget is rendered",
                        "verdict": "pass",
                        "note": "",
                    }
                ],
                "blocking": [],
            },
            evidence,
        )
        self.assertTrue(
            any(
                "recorded check for 'task test command' did not pass "
                "(exit 2)" in item
                for item in errors
            ),
            errors,
        )

    def test_a_fail_with_no_finding_is_rejected(self) -> None:
        errors = verdict_gate.review_result_errors(
            {
                "verdict": "fail",
                "summary": "bad",
                "requirements": [
                    {
                        "requirement": "The widget is rendered",
                        "verdict": "pass",
                        "note": "",
                    }
                ],
                "blocking": [],
            },
            self._evidence(),
        )
        self.assertTrue(
            any("states no blocking finding" in item for item in errors),
            errors,
        )


if __name__ == "__main__":
    unittest.main()
