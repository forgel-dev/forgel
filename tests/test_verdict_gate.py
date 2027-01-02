from __future__ import annotations

import copy
import json
import unittest

from forgel import verdict_gate
from forgel.model import ModelMessage, ModelReply, ToolCall
from forgel.release_train import (
    AUDIT_VERDICT_GATE_DECLARATION,
    AUDIT_VERDICT_GATE_PROMPT,
)
from forgel.task_review import (
    REVIEW_VERDICT_GATE_DECLARATION,
    REVIEW_VERDICT_GATE_PROMPT,
)
from tests.verdict_gate_model_stub import ToolCallingModelStub

AUDIT_EVIDENCE = {
    "required_checks": [
        {
            "kind": "unit",
            "command": "python3 -m unittest",
            "exit_code": 0,
            "output": "OK",
        }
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

AUDIT_FAIL_MIXED = {
    "verdict": "fail",
    "summary": "The change has findings.",
    "findings": [
        {
            "kind": "code_defect",
            "severity": "major",
            "repo_id": "web",
            "issue": "The widget is broken",
            "action": "new_task",
            "task": {
                "title": "Fix the widget",
                "request": "The widget works again",
                "acceptance": ["The widget is rendered"],
                "repo_id": "web",
            },
        },
        {
            "kind": "code_defect",
            "severity": "minor",
            "repo_id": "web",
            "issue": "The import is unused",
            "action": "none",
        },
    ],
}

REVIEW_EVIDENCE = {
    "criteria": ["The widget is rendered"],
    "qa_status": "pass",
    "checks": [
        {
            "criterion": "task test command",
            "command": "python -c \"print('task')\"",
            "verdict": "pass",
            "exit_code": 0,
        }
    ],
}

REVIEW_FAIL_MIXED = {
    "verdict": "fail",
    "summary": "The change is not accepted.",
    "requirements": [
        {
            "requirement": "The widget is rendered",
            "verdict": "fail",
            "note": "the widget is broken",
        }
    ],
    "blocking": ["The widget is broken", "The import is unused"],
}


def _stub_tool_specs(tools: list[dict]) -> list[dict]:
    translated: list[dict] = []
    for tool in tools:
        function = tool.get("function") if isinstance(tool, dict) else None
        if isinstance(function, dict):
            translated.append(
                {
                    "name": str(function.get("name") or ""),
                    "description": str(function.get("description") or ""),
                    "parameters": function.get("parameters") or {},
                }
            )
        elif isinstance(tool, dict):
            translated.append(dict(tool))
    return translated


def _stub_messages(messages: list[ModelMessage]) -> list[dict]:
    return [
        {
            "role": message.role,
            "content": message.content,
            "tool_calls": [
                {
                    "id": call.id,
                    "name": call.name,
                    "arguments": call.arguments,
                }
                for call in message.tool_calls
            ],
            "tool_call_id": message.tool_call_id,
        }
        for message in messages
    ]


class _StubModelClient:
    """Adapt the recorded model stub to the engine's model client."""

    def __init__(
        self,
        stubs: list[ToolCallingModelStub],
        *,
        forbid_complete: bool = False,
    ) -> None:
        self.stubs = list(stubs)
        self.supports_tools = bool(self.stubs) and self.stubs[0].supports_tools
        self.forbid_complete = forbid_complete
        self.complete_requests: list[list[ModelMessage]] = []
        self.tool_requests: list[tuple[list[ModelMessage], list[dict]]] = []

    def _next(self) -> ToolCallingModelStub:
        if not self.stubs:
            raise AssertionError("no stub reply left")
        if len(self.stubs) == 1:
            return self.stubs[0]
        return self.stubs.pop(0)

    def complete(self, messages, model=None):  # noqa: ANN001
        if self.forbid_complete:
            raise AssertionError(
                "the text path was used on a tool-capable service"
            )
        self.complete_requests.append(list(messages))
        response = self._next().complete(
            _stub_messages(messages), tools=None
        )
        return response.text

    def complete_with_tools(self, messages, tools, model=None):  # noqa: ANN001
        self.tool_requests.append((list(messages), list(tools)))
        response = self._next().complete(
            _stub_messages(messages), tools=_stub_tool_specs(tools)
        )
        return ModelReply(
            response.text,
            tool_calls=tuple(
                ToolCall(
                    f"stub-call-{index}",
                    call.name,
                    json.dumps(call.arguments),
                )
                for index, call in enumerate(response.tool_calls)
            ),
        )


class _ReplyClient:
    def __init__(self, replies: list[ModelReply]) -> None:
        self.supports_tools = True
        self.replies = list(replies)
        self.tool_requests: list[tuple[list[ModelMessage], list[dict]]] = []
        self.text_requests: list[list[ModelMessage]] = []

    def complete_with_tools(self, messages, tools, model=None):  # noqa: ANN001
        self.tool_requests.append((list(messages), list(tools)))
        if not self.replies:
            raise AssertionError("no reply left")
        return self.replies.pop(0)

    def complete(self, messages, model=None):  # noqa: ANN001
        self.text_requests.append(list(messages))
        raise AssertionError("the text path was used on a tool-capable service")


def _agree_reply(
    call_id: str,
    reason: str = "The verdict is supported.",
    findings: list[dict] | None = None,
) -> ModelReply:
    arguments: dict = {"reason": reason}
    if findings is not None:
        arguments["findings"] = findings
    return ModelReply(
        "",
        tool_calls=(
            ToolCall(call_id, "agree", json.dumps(arguments)),
        ),
    )


def _return_reply(
    call_id: str,
    reason: str = "The verdict is incorrect.",
    errors: list[str] | None = None,
) -> ModelReply:
    return ModelReply(
        "",
        tool_calls=(
            ToolCall(
                call_id,
                "return",
                json.dumps(
                    {
                        "reason": reason,
                        "errors": errors or ["The finding is unsupported."],
                    }
                ),
            ),
        ),
    )


def _messages(prompt: str) -> list[ModelMessage]:
    return [
        ModelMessage("system", prompt),
        ModelMessage("user", "Judge the returned verdict."),
    ]


AUDIT_JUDGEMENTS = [
    {
        "index": 1,
        "supported": True,
        "reason": "The broken widget matches the recorded evidence.",
        "evidence": "recorded release checks and task acceptance evidence",
    },
    {
        "index": 2,
        "supported": False,
        "reason": "The unused import is not a defect in the record.",
        "evidence": "the recorded release checks passed",
    },
]

REVIEW_JUDGEMENTS = [
    {
        "index": 1,
        "supported": True,
        "reason": "The broken widget is recorded.",
        "evidence": "recorded QA outcome 'pass' and acceptance checks",
    },
    {
        "index": 2,
        "supported": False,
        "reason": "The unused import is not recorded as a defect.",
        "evidence": "the recorded acceptance checks all passed",
    },
]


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


class VerdictGateDeclarationTest(unittest.TestCase):
    def test_only_the_stage_allowed_confirm_or_return_decisions_are_offered(
        self,
    ) -> None:
        audit = AUDIT_VERDICT_GATE_DECLARATION
        review = REVIEW_VERDICT_GATE_DECLARATION
        self.assertEqual(audit.decision_names, ("agree", "return"))
        self.assertEqual(review.decision_names, ("agree", "return"))
        self.assertEqual(
            list(audit.names), ["agree", "return", "context_page"]
        )
        self.assertEqual(
            list(review.names), ["agree", "return", "context_page"]
        )
        for declaration in (audit, review):
            for action in declaration.actions:
                self.assertTrue(action.description.strip(), action.name)
                self.assertTrue(action.properties, action.name)
                for required in action.required:
                    self.assertIn(required, action.properties, action.name)
            agree = next(
                action
                for action in declaration.actions
                if action.name == "agree"
            )
            schema = agree.properties["findings"]["items"]
            self.assertEqual(
                set(schema["required"]),
                {"index", "supported", "reason", "evidence"},
            )
            for foreign in (
                "submit_audit",
                "report_findings",
                "review_chunk",
                "write_file",
                "edit_file",
                "run",
                "done",
                "respec",
                "revise",
                "ask",
                "produce_plan",
            ):
                self.assertNotIn(foreign, declaration.names)


class VerdictGateStubContractTest(unittest.TestCase):
    def test_native_audit_gate_confirms_with_finding_judgements(self) -> None:
        stub = ToolCallingModelStub(
            selected_tool=(
                "agree",
                {
                    "reason": "The verdict is supported.",
                    "findings": AUDIT_JUDGEMENTS,
                },
            )
        )
        client = _StubModelClient([stub], forbid_complete=True)
        decision = verdict_gate.judge_verdict(
            "audit",
            AUDIT_FAIL_MIXED,
            AUDIT_EVIDENCE,
            _messages(AUDIT_VERDICT_GATE_PROMPT),
            AUDIT_VERDICT_GATE_DECLARATION,
            client,
            "model",
        )

        self.assertEqual(decision["decision"], "agree")
        self.assertEqual(decision["calls"], 1)
        self.assertEqual(client.complete_requests, [])
        self.assertEqual(len(stub.requests), 1)
        self.assertEqual(
            [tool["name"] for tool in stub.requests[0]["tools"]],
            ["agree", "return", "context_page"],
        )
        self.assertEqual(
            [entry["text"] for entry in decision["retained_findings"]],
            ["The widget is broken"],
        )
        self.assertEqual(
            [entry["text"] for entry in decision["rejected_findings"]],
            ["The import is unused"],
        )
        retained = decision["retained_findings"][0]
        self.assertEqual(
            retained["reason"],
            "The broken widget matches the recorded evidence.",
        )
        self.assertEqual(
            retained["evidence"],
            "recorded release checks and task acceptance evidence",
        )
        rejected = decision["rejected_findings"][0]
        self.assertEqual(
            rejected["reason"],
            "The unused import is not a defect in the record.",
        )
        self.assertEqual(
            decision["evidence"]["required_checks"],
            [
                {
                    "kind": "unit",
                    "command": "python3 -m unittest",
                    "exit_code": 0,
                }
            ],
        )

    def test_native_audit_gate_returns_with_the_concrete_errors(self) -> None:
        errors = ["The finding is outside the recorded evidence."]
        stub = ToolCallingModelStub(
            selected_tool=(
                "return",
                {
                    "reason": "The verdict is incorrect.",
                    "errors": errors,
                },
            )
        )
        client = _StubModelClient([stub], forbid_complete=True)
        decision = verdict_gate.judge_verdict(
            "audit",
            AUDIT_FAIL_MIXED,
            AUDIT_EVIDENCE,
            _messages(AUDIT_VERDICT_GATE_PROMPT),
            AUDIT_VERDICT_GATE_DECLARATION,
            client,
            "model",
        )

        self.assertEqual(decision["decision"], "return")
        self.assertEqual(decision["errors"], errors)
        self.assertEqual(decision["retained_findings"], [])
        self.assertEqual(decision["rejected_findings"], [])
        self.assertEqual(
            decision["evidence"]["known_repos"], ["web"]
        )

    def test_native_review_gate_confirms_and_filters_findings(self) -> None:
        stub = ToolCallingModelStub(
            selected_tool=(
                "agree",
                {
                    "reason": "The failing verdict is supported.",
                    "findings": REVIEW_JUDGEMENTS,
                },
            )
        )
        client = _StubModelClient([stub], forbid_complete=True)
        decision = verdict_gate.judge_verdict(
            "review",
            REVIEW_FAIL_MIXED,
            REVIEW_EVIDENCE,
            _messages(REVIEW_VERDICT_GATE_PROMPT),
            REVIEW_VERDICT_GATE_DECLARATION,
            client,
            "model",
        )

        self.assertEqual(decision["decision"], "agree")
        self.assertEqual(
            [tool["name"] for tool in stub.requests[0]["tools"]],
            ["agree", "return", "context_page"],
        )
        self.assertEqual(
            [entry["text"] for entry in decision["retained_findings"]],
            ["The widget is broken"],
        )
        self.assertEqual(
            [entry["text"] for entry in decision["rejected_findings"]],
            ["The import is unused"],
        )
        self.assertEqual(
            verdict_gate.effective_review_blocking(
                decision, REVIEW_FAIL_MIXED
            ),
            ["The widget is broken"],
        )

    def test_native_review_gate_returns_with_the_concrete_errors(self) -> None:
        errors = ["The fail verdict states no supported finding."]
        stub = ToolCallingModelStub(
            selected_tool=(
                "return",
                {"reason": "The verdict is incorrect.", "errors": errors},
            )
        )
        client = _StubModelClient([stub], forbid_complete=True)
        decision = verdict_gate.judge_verdict(
            "review",
            REVIEW_FAIL_MIXED,
            REVIEW_EVIDENCE,
            _messages(REVIEW_VERDICT_GATE_PROMPT),
            REVIEW_VERDICT_GATE_DECLARATION,
            client,
            "model",
        )
        self.assertEqual(decision["decision"], "return")
        self.assertEqual(decision["errors"], errors)

    def test_a_tool_capable_text_only_reply_is_not_a_decision(self) -> None:
        text_only = ToolCallingModelStub(
            text_response=json.dumps(
                {
                    "decision": "agree",
                    "reason": "Text claims agreement.",
                    "findings": AUDIT_JUDGEMENTS,
                }
            ),
        )
        tool_reply = ToolCallingModelStub(
            selected_tool=(
                "return",
                {
                    "reason": "The verdict is incorrect.",
                    "errors": ["The recorded evidence contradicts it."],
                },
            )
        )
        client = _StubModelClient(
            [text_only, tool_reply], forbid_complete=True
        )
        decision = verdict_gate.judge_verdict(
            "audit",
            AUDIT_FAIL_MIXED,
            AUDIT_EVIDENCE,
            _messages(AUDIT_VERDICT_GATE_PROMPT),
            AUDIT_VERDICT_GATE_DECLARATION,
            client,
            "model",
        )

        self.assertEqual(decision["decision"], "return")
        self.assertEqual(decision["calls"], 2)
        self.assertEqual(client.complete_requests, [])
        self.assertEqual(len(client.tool_requests), 2)
        second_messages = client.tool_requests[1][0]
        self.assertEqual(second_messages[-1].role, "user")
        self.assertIn(
            "Call the agree or return tool now",
            second_messages[-1].content,
        )
        self.assertIn("no gate decision", second_messages[-1].content)

    def test_embedded_action_syntax_in_text_cannot_confirm(self) -> None:
        text_only = ToolCallingModelStub(
            text_response=json.dumps(
                {
                    "action": "agree",
                    "reason": "Action syntax in prose.",
                }
            )
        )
        tool_reply = ToolCallingModelStub(
            selected_tool=(
                "return",
                {
                    "reason": "The verdict is incorrect.",
                    "errors": ["The recorded evidence contradicts it."],
                },
            )
        )
        client = _StubModelClient(
            [text_only, tool_reply], forbid_complete=True
        )
        decision = verdict_gate.judge_verdict(
            "review",
            REVIEW_FAIL_MIXED,
            REVIEW_EVIDENCE,
            _messages(REVIEW_VERDICT_GATE_PROMPT),
            REVIEW_VERDICT_GATE_DECLARATION,
            client,
            "model",
        )
        self.assertEqual(decision["decision"], "return")
        self.assertEqual(decision["calls"], 2)

    def test_a_disallowed_call_is_reported_and_the_gate_continues(
        self,
    ) -> None:
        client = _ReplyClient(
            [
                ModelReply(
                    "",
                    (ToolCall("bad-1", "deploy", "{}"),),
                ),
                _agree_reply(
                    "good", findings=REVIEW_JUDGEMENTS
                ),
            ]
        )
        decision = verdict_gate.judge_verdict(
            "review",
            REVIEW_FAIL_MIXED,
            REVIEW_EVIDENCE,
            _messages(REVIEW_VERDICT_GATE_PROMPT),
            REVIEW_VERDICT_GATE_DECLARATION,
            client,
            "model",
        )

        self.assertEqual(decision["decision"], "agree")
        self.assertEqual(decision["calls"], 2)
        second_messages = client.tool_requests[1][0]
        failures = [
            message.content
            for message in second_messages
            if message.role == "tool"
        ]
        self.assertEqual(len(failures), 1)
        self.assertIn("unknown action 'deploy'", failures[0])
        self.assertIn("available actions: agree, return", failures[0])

    def test_no_fixed_limit_stops_many_invalid_calls(self) -> None:
        replies: list[ModelReply] = []
        for index in range(30):
            if index % 3 == 0:
                replies.append(
                    ModelReply(
                        "", (ToolCall(f"bad-{index}", "deploy", "{}"),)
                    )
                )
            elif index % 3 == 1:
                replies.append(
                    ModelReply(
                        "",
                        (ToolCall(f"bad-{index}", "agree", "{not json"),),
                    )
                )
            else:
                replies.append(
                    ModelReply(
                        "",
                        (
                            ToolCall(
                                f"bad-{index}",
                                "return",
                                json.dumps({"reason": "No errors given."}),
                            ),
                        ),
                    )
                )
        replies.append(_return_reply("last"))
        client = _ReplyClient(replies)
        decision = verdict_gate.judge_verdict(
            "review",
            REVIEW_FAIL_MIXED,
            REVIEW_EVIDENCE,
            _messages(REVIEW_VERDICT_GATE_PROMPT),
            REVIEW_VERDICT_GATE_DECLARATION,
            client,
            "model",
        )

        self.assertEqual(decision["decision"], "return")
        self.assertEqual(decision["calls"], 31)

    def test_an_agree_without_a_supported_finding_is_asked_again(self) -> None:
        unsupported = [
            {
                "index": 1,
                "supported": False,
                "reason": "Not supported by the record.",
                "evidence": "the recorded checks passed",
            },
            {
                "index": 2,
                "supported": False,
                "reason": "Not supported by the record.",
                "evidence": "the recorded checks passed",
            },
        ]
        client = _ReplyClient(
            [
                _agree_reply("bad", findings=unsupported),
                _agree_reply("good", findings=REVIEW_JUDGEMENTS),
            ]
        )
        decision = verdict_gate.judge_verdict(
            "review",
            REVIEW_FAIL_MIXED,
            REVIEW_EVIDENCE,
            _messages(REVIEW_VERDICT_GATE_PROMPT),
            REVIEW_VERDICT_GATE_DECLARATION,
            client,
            "model",
        )

        self.assertEqual(decision["decision"], "agree")
        self.assertEqual(decision["calls"], 2)
        second_messages = client.tool_requests[1][0]
        failures = [
            message.content
            for message in second_messages
            if message.role == "tool"
        ]
        self.assertTrue(
            any(
                "needs at least one finding the recorded evidence supports"
                in content
                for content in failures
            ),
            failures,
        )

    def test_the_original_verdict_is_unmodified_after_filtering(self) -> None:
        original = copy.deepcopy(AUDIT_FAIL_MIXED)
        stub = ToolCallingModelStub(
            selected_tool=(
                "agree",
                {
                    "reason": "The verdict is supported.",
                    "findings": AUDIT_JUDGEMENTS,
                },
            )
        )
        client = _StubModelClient([stub], forbid_complete=True)
        decision = verdict_gate.judge_verdict(
            "audit",
            AUDIT_FAIL_MIXED,
            AUDIT_EVIDENCE,
            _messages(AUDIT_VERDICT_GATE_PROMPT),
            AUDIT_VERDICT_GATE_DECLARATION,
            client,
            "model",
        )
        self.assertEqual(AUDIT_FAIL_MIXED, original)
        self.assertEqual(
            [
                entry["issue"]
                for entry in verdict_gate.effective_findings(
                    decision, AUDIT_FAIL_MIXED
                )
            ],
            ["The widget is broken"],
        )


class VerdictGateFallbackEquivalenceTest(unittest.TestCase):
    def test_audit_text_fallback_matches_the_native_judgement(self) -> None:
        reason = "The verdict is supported."
        native_stub = ToolCallingModelStub(
            selected_tool=(
                "agree",
                {"reason": reason, "findings": AUDIT_JUDGEMENTS},
            )
        )
        native = verdict_gate.judge_verdict(
            "audit",
            AUDIT_FAIL_MIXED,
            AUDIT_EVIDENCE,
            _messages(AUDIT_VERDICT_GATE_PROMPT),
            AUDIT_VERDICT_GATE_DECLARATION,
            _StubModelClient([native_stub], forbid_complete=True),
            "model",
        )
        text_stub = ToolCallingModelStub(
            supports_tools=False,
            text_response=json.dumps(
                {
                    "decision": "agree",
                    "reason": reason,
                    "findings": AUDIT_JUDGEMENTS,
                }
            ),
        )
        fallback = verdict_gate.judge_verdict(
            "audit",
            AUDIT_FAIL_MIXED,
            AUDIT_EVIDENCE,
            _messages(AUDIT_VERDICT_GATE_PROMPT),
            AUDIT_VERDICT_GATE_DECLARATION,
            _StubModelClient([text_stub]),
            "model",
        )

        self.assertEqual(native, fallback)
        self.assertEqual(native["decision"], fallback["decision"])
        self.assertEqual(
            native["retained_findings"], fallback["retained_findings"]
        )
        self.assertEqual(
            native["rejected_findings"], fallback["rejected_findings"]
        )

    def test_review_fallback_matches_the_native_judgement(self) -> None:
        reason = "The returned verdict is consistent with the recorded evidence."
        native_stub = ToolCallingModelStub(
            selected_tool=(
                "agree",
                {"reason": reason, "findings": REVIEW_JUDGEMENTS},
            )
        )
        native = verdict_gate.judge_verdict(
            "review",
            REVIEW_FAIL_MIXED,
            REVIEW_EVIDENCE,
            _messages(REVIEW_VERDICT_GATE_PROMPT),
            REVIEW_VERDICT_GATE_DECLARATION,
            _StubModelClient([native_stub], forbid_complete=True),
            "model",
        )
        text_stub = ToolCallingModelStub(
            supports_tools=False,
            text_response=json.dumps(
                {
                    "decision": "agree",
                    "reason": reason,
                    "findings": REVIEW_JUDGEMENTS,
                }
            ),
        )
        fallback = verdict_gate.judge_verdict(
            "review",
            REVIEW_FAIL_MIXED,
            REVIEW_EVIDENCE,
            _messages(REVIEW_VERDICT_GATE_PROMPT),
            REVIEW_VERDICT_GATE_DECLARATION,
            _StubModelClient([text_stub]),
            "model",
        )

        self.assertEqual(native, fallback)
        self.assertEqual(native["decision"], fallback["decision"])
        self.assertEqual(native["reason"], fallback["reason"])
        self.assertEqual(
            native["retained_findings"], fallback["retained_findings"]
        )
        self.assertEqual(
            native["rejected_findings"], fallback["rejected_findings"]
        )
        retained = fallback["retained_findings"][0]
        self.assertEqual(retained["reason"], "The broken widget is recorded.")
        self.assertEqual(
            retained["evidence"],
            "recorded QA outcome 'pass' and acceptance checks",
        )
        rejected = fallback["rejected_findings"][0]
        self.assertEqual(
            rejected["reason"],
            "The unused import is not recorded as a defect.",
        )
        self.assertEqual(
            rejected["evidence"],
            "the recorded acceptance checks all passed",
        )
        self.assertEqual(native["evidence"], fallback["evidence"])
        self.assertEqual(
            verdict_gate.effective_review_blocking(
                native, REVIEW_FAIL_MIXED
            ),
            verdict_gate.effective_review_blocking(
                fallback, REVIEW_FAIL_MIXED
            ),
        )

    def test_review_text_fallback_returns_with_the_concrete_errors(self) -> None:
        errors = ["The fail verdict states no supported finding."]
        stub = ToolCallingModelStub(
            supports_tools=False,
            text_response=json.dumps(
                {
                    "decision": "return",
                    "reason": "The verdict is incorrect.",
                    "errors": errors,
                }
            ),
        )
        decision = verdict_gate.judge_verdict(
            "review",
            REVIEW_FAIL_MIXED,
            REVIEW_EVIDENCE,
            _messages(REVIEW_VERDICT_GATE_PROMPT),
            REVIEW_VERDICT_GATE_DECLARATION,
            _StubModelClient([stub]),
            "model",
        )

        self.assertEqual(decision["decision"], "return")
        self.assertEqual(decision["errors"], errors)
        self.assertEqual(decision["retained_findings"], [])
        self.assertEqual(decision["rejected_findings"], [])

    def test_a_service_without_tool_support_does_not_fail(self) -> None:
        stub = ToolCallingModelStub(
            supports_tools=False,
            text_response=json.dumps(
                {
                    "decision": "agree",
                    "reason": "The returned verdict is consistent.",
                    "findings": REVIEW_JUDGEMENTS,
                }
            ),
        )
        decision = verdict_gate.judge_verdict(
            "review",
            REVIEW_FAIL_MIXED,
            REVIEW_EVIDENCE,
            _messages(REVIEW_VERDICT_GATE_PROMPT),
            REVIEW_VERDICT_GATE_DECLARATION,
            _StubModelClient([stub]),
            "model",
        )
        self.assertEqual(decision["decision"], "agree")
        self.assertEqual(decision["calls"], 1)
        self.assertEqual(
            [entry["text"] for entry in decision["retained_findings"]],
            ["The widget is broken"],
        )
        self.assertEqual(
            [entry["text"] for entry in decision["rejected_findings"]],
            ["The import is unused"],
        )

    def test_a_tool_capable_service_uses_the_native_path(self) -> None:
        stub = ToolCallingModelStub(
            selected_tool=(
                "agree",
                {"reason": "The verdict is supported."},
            )
        )
        client = _StubModelClient([stub], forbid_complete=True)
        decision = verdict_gate.judge_verdict(
            "review",
            REVIEW_FAIL_MIXED,
            REVIEW_EVIDENCE,
            _messages(REVIEW_VERDICT_GATE_PROMPT),
            REVIEW_VERDICT_GATE_DECLARATION,
            client,
            "model",
        )
        self.assertEqual(decision["decision"], "agree")
        self.assertEqual(decision["calls"], 1)
        self.assertEqual(len(client.tool_requests), 1)
        self.assertEqual(client.complete_requests, [])


if __name__ == "__main__":
    unittest.main()
