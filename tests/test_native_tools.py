from __future__ import annotations

import json
import unittest
from typing import Any, Mapping
from unittest import mock

from forgel.model import (
    ModelMessage,
    ModelReply,
    ModelUnavailable,
    ScriptedModelClient,
    ToolCall,
)
from forgel.model_output import json_objects
from forgel.native_tools import (
    Action,
    ActionDeclaration,
    DecisionRule,
    run_decision,
    run_role,
)


def _declaration() -> ActionDeclaration:
    return ActionDeclaration(
        [
            Action(
                "read_notes",
                "Read the notes at one path.",
                {"path": {"type": "string"}},
                ["path"],
            ),
            Action(
                "record_note",
                "Record one note.",
                {"text": {"type": "string"}},
                ["text"],
            ),
        ]
    )


class _ToolClient:
    supports_tools = True

    def __init__(self, replies: list[ModelReply]) -> None:
        self.replies = list(replies)
        self.requests: list[tuple[list[ModelMessage], list[dict[str, Any]]]] = []
        self.complete_calls = 0

    def complete(
        self, messages: list[ModelMessage], model: str | None = None
    ) -> str:
        self.complete_calls += 1
        raise AssertionError("the native client must not take the text path")

    def complete_with_tools(
        self,
        messages: list[ModelMessage],
        tools: list[dict[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        self.requests.append((list(messages), list(tools)))
        if not self.replies:
            raise AssertionError("no reply left")
        return self.replies.pop(0)


class _TextClient:
    def __init__(self, responses: list[str]) -> None:
        self.responses = list(responses)
        self.requests: list[list[ModelMessage]] = []
        self.complete_calls = 0

    def complete(
        self, messages: list[ModelMessage], model: str | None = None
    ) -> str:
        self.complete_calls += 1
        self.requests.append(list(messages))
        if not self.responses:
            raise AssertionError("no response left")
        return self.responses.pop(0)

    def complete_with_tools(
        self,
        messages: list[ModelMessage],
        tools: list[dict[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        raise AssertionError("a client without tool support cannot call tools")


class _NoToolSupportClient(_TextClient):
    supports_tools = False


class _CapableTextClient(_TextClient):
    supports_tools = True

    def complete_with_tools(
        self,
        messages: list[ModelMessage],
        tools: list[dict[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        raise AssertionError("a role without actions must use the text path")


def _decision_declaration() -> ActionDeclaration:
    return ActionDeclaration(
        [
            Action(
                "agree",
                "Agree with the result.",
                {"reason": {"type": "string"}},
                ["reason"],
                decision=True,
            ),
            Action(
                "return",
                "Return the result as incorrect.",
                {
                    "reason": {"type": "string"},
                    "errors": {
                        "type": "array",
                        "items": {"type": "string"},
                    },
                },
                ["reason", "errors"],
                decision=True,
            ),
            Action(
                "context_page",
                "Read one page of context.",
                {
                    "key": {"type": "string"},
                    "page": {"type": "integer"},
                },
                ["key", "page"],
            ),
        ]
    )


def _normalize_decision(
    name: str, data: Mapping[str, Any]
) -> tuple[dict[str, Any] | None, str]:
    name = str(name or "").strip().lower()
    if name not in {"agree", "return"}:
        return None, 'the decision must be "agree" or "return"'
    reason = str(data.get("reason") or "").strip()
    if not reason:
        return None, f"a {name} decision needs a non-empty reason"
    errors = data.get("errors")
    if isinstance(errors, str):
        error_list = [errors.strip()] if errors.strip() else []
    elif isinstance(errors, (list, tuple)):
        error_list = [
            str(entry).strip() for entry in errors if str(entry).strip()
        ]
    else:
        error_list = []
    if name == "return" and not error_list:
        return None, "a return decision needs at least one concrete error"
    if name == "agree":
        error_list = []
    return (
        {
            "decision": name,
            "reason": reason,
            "errors": error_list,
        },
        "",
    )


def _decision_from_text(
    raw: str,
) -> tuple[dict[str, Any] | None, str]:
    error = ""
    for item in reversed(json_objects(raw)):
        name = str(item.get("decision") or "").strip()
        if name.lower() not in {"agree", "return"}:
            continue
        decision, error = _normalize_decision(name, item)
        if decision is not None:
            return decision, ""
    return None, error or 'the decision must be "agree" or "return"'


def _decision_rule() -> DecisionRule:
    return DecisionRule(
        from_call=_normalize_decision,
        from_text=_decision_from_text,
    )


class NativeToolFoundationTest(unittest.TestCase):
    def test_declared_actions_are_offered_exactly_natively(self) -> None:
        declaration = _declaration()
        client = _ToolClient([ModelReply("final answer")])
        sent: list[ModelMessage] = [
            ModelMessage("system", "You are a role."),
            ModelMessage("user", "Task state."),
        ]

        answer = run_role(
            client, sent, declaration, lambda _name, _args: "ok"
        )

        self.assertEqual(answer, "final answer")
        self.assertEqual(client.complete_calls, 0)
        self.assertEqual(len(client.requests), 1)
        _messages, tools = client.requests[0]
        self.assertEqual(
            [tool["function"]["name"] for tool in tools],
            list(declaration.names),
        )
        self.assertEqual(tools, declaration.tool_specs())

    def test_text_path_accepts_the_same_declared_action_set(self) -> None:
        declaration = _declaration()
        self.assertEqual(
            {tool["function"]["name"] for tool in declaration.tool_specs()},
            set(declaration.names),
        )
        self.assertIn("read_notes", declaration)
        self.assertNotIn("undeclared", declaration)
        client = _TextClient(
            [
                json.dumps(
                    {"action": "read_notes", "path": "notes.txt"}
                ),
                json.dumps({"action": "undeclared", "path": "notes.txt"}),
                json.dumps({"action": "read_notes", "path": "other.txt"}),
                "the final answer",
            ]
        )
        calls: list[tuple[str, dict[str, Any]]] = []

        def dispatch(name: str, arguments: Any) -> str:
            calls.append((name, dict(arguments)))
            return f"seen {arguments.get('path')}"

        answer = run_role(client, [ModelMessage("user", "go")], declaration, dispatch)

        self.assertEqual(answer, "the final answer")
        self.assertEqual(
            calls,
            [
                ("read_notes", {"path": "notes.txt"}),
                ("read_notes", {"path": "other.txt"}),
            ],
        )
        self.assertEqual(client.complete_calls, 4)
        self.assertTrue(
            any(
                message.role == "user"
                and "seen notes.txt" in message.content
                for message in client.requests[1]
            )
        )
        self.assertTrue(
            any(
                message.role == "user"
                and "call failed" in message.content
                and "unknown action" in message.content
                for message in client.requests[2]
            )
        )

    def test_client_without_tool_support_is_offered_no_actions(
        self,
    ) -> None:
        declaration = _declaration()
        client = _NoToolSupportClient(
            [
                json.dumps({"action": "record_note", "text": "hi"}),
                "final answer",
            ]
        )
        calls: list[tuple[str, dict[str, Any]]] = []

        def dispatch(name: str, arguments: Any) -> str:
            calls.append((name, dict(arguments)))
            return "recorded"

        answer = run_role(
            client, [ModelMessage("user", "go")], declaration, dispatch
        )

        self.assertEqual(answer, "final answer")
        self.assertEqual(calls, [("record_note", {"text": "hi"})])
        self.assertEqual(client.complete_calls, 2)
        for request in client.requests:
            self.assertTrue(all(
                not getattr(message, "tool_calls", ())
                for message in request
            ))

    def test_external_answer_source_uses_the_text_path(self) -> None:
        declaration = ActionDeclaration(
            [Action("record_note", "Record one note.", {"text": {"type": "string"}})]
        )
        client = ScriptedModelClient(
            [
                json.dumps({"action": "record_note", "text": "hi"}),
                "final answer",
            ]
        )
        calls: list[tuple[str, dict[str, Any]]] = []

        answer = run_role(
            client,
            [ModelMessage("user", "go")],
            declaration,
            lambda name, args: calls.append((name, dict(args))) or "ok",
        )

        self.assertEqual(answer, "final answer")
        self.assertEqual(calls, [("record_note", {"text": "hi"})])
        self.assertEqual(len(client.requests), 2)

    def test_one_native_call_is_carried_out_and_its_result_returned(
        self,
    ) -> None:
        declaration = _declaration()
        final_text = '{"action": "record_note", "text": "not parsed"}'
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (ToolCall("call_1", "read_notes", '{"path": "a"}'),),
                ),
                ModelReply(final_text),
            ]
        )
        calls: list[tuple[str, dict[str, Any]]] = []

        def dispatch(name: str, arguments: Any) -> str:
            calls.append((name, dict(arguments)))
            return "note contents"

        answer = run_role(
            client, [ModelMessage("user", "go")], declaration, dispatch
        )

        self.assertEqual(answer, final_text)
        self.assertEqual(calls, [("read_notes", {"path": "a"})])
        self.assertEqual(len(client.requests), 2)
        next_messages = client.requests[1][0]
        self.assertTrue(
            any(
                message.role == "assistant"
                and message.tool_calls
                and message.tool_calls[0].id == "call_1"
                for message in next_messages
            )
        )
        tool_messages = [
            message for message in next_messages if message.role == "tool"
        ]
        self.assertEqual(len(tool_messages), 1)
        self.assertEqual(tool_messages[0].tool_call_id, "call_1")
        self.assertEqual(tool_messages[0].content, "note contents")

    def test_several_native_calls_run_in_order_with_a_result_each(
        self,
    ) -> None:
        declaration = _declaration()
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall("c1", "read_notes", '{"path": "a"}'),
                        ToolCall("c2", "record_note", '{"text": "b"}'),
                    ),
                ),
                ModelReply("done"),
            ]
        )
        calls: list[tuple[str, dict[str, Any]]] = []

        def dispatch(name: str, arguments: Any) -> str:
            calls.append((name, dict(arguments)))
            return f"result of {name}"

        answer = run_role(
            client, [ModelMessage("user", "go")], declaration, dispatch
        )

        self.assertEqual(answer, "done")
        self.assertEqual(
            calls,
            [
                ("read_notes", {"path": "a"}),
                ("record_note", {"text": "b"}),
            ],
        )
        tool_messages = [
            message
            for message in client.requests[1][0]
            if message.role == "tool"
        ]
        self.assertEqual(
            [(m.tool_call_id, m.content) for m in tool_messages],
            [
                ("c1", "result of read_notes"),
                ("c2", "result of record_note"),
            ],
        )

    def test_failed_calls_are_reported_and_the_work_continues(self) -> None:
        declaration = _declaration()
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (ToolCall("c1", "undeclared", "{}"),),
                ),
                ModelReply(
                    "",
                    (ToolCall("c2", "read_notes", "{not json"),),
                ),
                ModelReply(
                    "",
                    (ToolCall("c3", "read_notes", "[1, 2]"),),
                ),
                ModelReply(
                    "",
                    (ToolCall("c4", "read_notes", '{"path": "a"}'),),
                ),
                ModelReply("  the final\n answer  "),
            ]
        )
        calls: list[tuple[str, dict[str, Any]]] = []

        def dispatch(name: str, arguments: Any) -> str:
            calls.append((name, dict(arguments)))
            return "found"

        answer = run_role(
            client, [ModelMessage("user", "go")], declaration, dispatch
        )

        self.assertEqual(answer, "  the final\n answer  ")
        self.assertEqual(calls, [("read_notes", {"path": "a"})])
        last_request = client.requests[-1][0]
        tool_messages = {
            message.tool_call_id: message.content
            for message in last_request
            if message.role == "tool"
        }
        for call_id in ("c1", "c2", "c3"):
            self.assertIn("call failed", tool_messages[call_id])
        self.assertEqual(tool_messages["c4"], "found")

    def test_no_counter_or_hard_limit_ends_the_repetition(self) -> None:
        declaration = _declaration()
        turns = 40
        replies = [
            ModelReply(
                "",
                (ToolCall(f"c{index}", "read_notes", '{"path": "a"}'),),
            )
            for index in range(turns)
        ]
        replies.append(ModelReply("finished"))
        client = _ToolClient(replies)
        calls: list[str] = []

        answer = run_role(
            client,
            [ModelMessage("user", "go")],
            declaration,
            lambda name, _args: calls.append(name) or "ok",
        )

        self.assertEqual(answer, "finished")
        self.assertEqual(len(calls), turns)
        self.assertEqual(len(client.requests), turns + 1)

    def test_native_and_text_paths_reach_the_same_outcome(self) -> None:
        declaration = _declaration()
        native_calls: list[tuple[str, dict[str, Any]]] = []
        native_client = _ToolClient(
            [
                ModelReply(
                    "",
                    (ToolCall("c1", "read_notes", '{"path": "a"}'),),
                ),
                ModelReply("final answer"),
            ]
        )
        native_answer = run_role(
            native_client,
            [ModelMessage("user", "go")],
            declaration,
            lambda name, args: native_calls.append((name, dict(args)))
            or "note contents",
        )

        text_calls: list[tuple[str, dict[str, Any]]] = []
        text_client = _TextClient(
            [
                json.dumps({"action": "read_notes", "path": "a"}),
                "final answer",
            ]
        )
        text_answer = run_role(
            text_client,
            [ModelMessage("user", "go")],
            declaration,
            lambda name, args: text_calls.append((name, dict(args)))
            or "note contents",
        )

        self.assertEqual(native_calls, text_calls)
        self.assertEqual(native_answer, text_answer)

    def test_empty_declaration_uses_the_text_path(self) -> None:
        declaration = ActionDeclaration([])
        client = _TextClient(["plain answer"])
        answer = run_role(
            client,
            [ModelMessage("user", "go")],
            declaration,
            lambda _name, _args: "ok",
        )
        self.assertEqual(answer, "plain answer")
        self.assertEqual(client.complete_calls, 1)

    def test_a_declaration_rejects_duplicate_or_empty_names(self) -> None:
        action = Action("same", "One action.")
        with self.assertRaises(ValueError):
            ActionDeclaration([action, action])
        with self.assertRaises(ValueError):
            ActionDeclaration([Action("", "No name.")])

    def test_offered_tools_carry_exact_declared_details(self) -> None:
        declaration = _declaration()
        client = _ToolClient([ModelReply("done")])
        run_role(
            client,
            [ModelMessage("user", "go")],
            declaration,
            lambda _name, _args: "ok",
        )
        tools = client.requests[0][1]
        self.assertEqual(
            [
                (
                    tool["function"]["name"],
                    tool["function"]["description"],
                    tool["function"]["parameters"]["properties"],
                    tool["function"]["parameters"]["required"],
                )
                for tool in tools
            ],
            [
                (
                    action.name,
                    action.description,
                    dict(action.properties),
                    list(action.required),
                )
                for action in declaration.actions
            ],
        )

    def test_tool_capable_markup_text_is_asked_again_not_parsed(
        self,
    ) -> None:
        declaration = _declaration()
        markup = '<tool_call>{"action": "read_notes", "path": "a"}</tool_call>'
        client = _ToolClient(
            [ModelReply(markup), ModelReply("plain final answer")]
        )
        calls: list[str] = []

        answer = run_role(
            client,
            [ModelMessage("user", "go")],
            declaration,
            lambda name, _args: calls.append(name) or "ok",
        )

        self.assertEqual(answer, "plain final answer")
        self.assertEqual(calls, [])
        self.assertEqual(len(client.requests), 2)
        repeated = client.requests[1][0]
        self.assertTrue(
            any(
                message.role == "assistant" and message.content == markup
                for message in repeated
            )
        )
        self.assertTrue(
            any(
                message.role == "user" and "markup" in message.content
                for message in repeated
            )
        )


class SingleDecisionRoleTest(unittest.TestCase):
    def test_path_selection_follows_support_and_declaration(self) -> None:
        declaration = _decision_declaration()
        rule = _decision_rule()
        expected = {
            "decision": "agree",
            "reason": "the result is correct",
            "errors": [],
        }
        native_client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "d1",
                            "agree",
                            '{"reason": "the result is correct"}',
                        ),
                    ),
                )
            ]
        )
        decision = run_decision(
            native_client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            lambda _name, _args: "ok",
        )
        self.assertEqual(decision, expected)
        self.assertEqual(native_client.complete_calls, 0)
        self.assertEqual(
            [
                tool["function"]["name"]
                for tool in native_client.requests[0][1]
            ],
            list(declaration.names),
        )

        text_client = _NoToolSupportClient(
            [
                json.dumps(
                    {
                        "decision": "agree",
                        "reason": "the result is correct",
                    }
                )
            ]
        )
        decision = run_decision(
            text_client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            lambda _name, _args: "ok",
        )
        self.assertEqual(decision, expected)
        self.assertEqual(text_client.complete_calls, 1)

        external_client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "decision": "return",
                        "reason": "contradicted",
                        "errors": ["the evidence is missing"],
                    }
                )
            ]
        )
        decision = run_decision(
            external_client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            lambda _name, _args: "ok",
        )
        self.assertEqual(
            decision,
            {
                "decision": "return",
                "reason": "contradicted",
                "errors": ["the evidence is missing"],
            },
        )

        empty_rule = DecisionRule(
            from_call=lambda _name, _args: (None, "no decision action"),
            from_text=lambda _raw: (expected, ""),
        )
        empty_client = _CapableTextClient(
            [json.dumps({"decision": "agree"})]
        )
        decision = run_decision(
            empty_client,
            [ModelMessage("user", "judge")],
            ActionDeclaration([]),
            empty_rule,
            lambda _name, _args: "ok",
        )
        self.assertEqual(decision, expected)
        self.assertEqual(empty_client.complete_calls, 1)

    def test_decision_role_accepts_only_declared_actions(self) -> None:
        declaration = _decision_declaration()
        rule = _decision_rule()
        expected = {
            "decision": "agree",
            "reason": "settled",
            "errors": [],
        }
        native_client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "c1",
                            "deploy",
                            '{"target": "production"}',
                        ),
                    ),
                ),
                ModelReply(
                    "",
                    (ToolCall("d1", "agree", '{"reason": "settled"}'),),
                ),
            ]
        )
        dispatched: list[str] = []
        decision = run_decision(
            native_client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            lambda name, _args: dispatched.append(name) or "ok",
        )
        self.assertEqual(decision, expected)
        self.assertEqual(dispatched, [])
        native_tools = [
            message
            for message in native_client.requests[1][0]
            if message.role == "tool"
        ]
        self.assertIn("unknown action 'deploy'", native_tools[0].content)
        self.assertIn("agree, return, context_page", native_tools[0].content)

        text_client = _NoToolSupportClient(
            [
                json.dumps({"action": "deploy", "target": "production"}),
                json.dumps({"decision": "agree", "reason": "settled"}),
            ]
        )
        decision = run_decision(
            text_client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            lambda name, _args: dispatched.append(name) or "ok",
        )
        self.assertEqual(decision, expected)
        self.assertEqual(dispatched, [])
        self.assertTrue(
            any(
                "call failed" in message.content
                and "unknown action 'deploy'" in message.content
                for message in text_client.requests[1]
            )
        )

    def test_unusable_decision_calls_are_reported_and_asked_again(
        self,
    ) -> None:
        declaration = _decision_declaration()
        rule = _decision_rule()
        client = _ToolClient(
            [
                ModelReply("", (ToolCall("c1", "agree", "{not json"),)),
                ModelReply("", (ToolCall("c2", "deploy", "{}"),)),
                ModelReply("", (ToolCall("c3", "agree", "{}"),)),
                ModelReply(
                    "",
                    (ToolCall("d1", "agree", '{"reason": "settled"}'),),
                ),
            ]
        )
        dispatched: list[str] = []
        decision = run_decision(
            client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            lambda name, _args: dispatched.append(name) or "ok",
        )
        self.assertEqual(
            decision,
            {"decision": "agree", "reason": "settled", "errors": []},
        )
        self.assertEqual(dispatched, [])
        self.assertEqual(len(client.requests), 4)
        failures = {
            message.tool_call_id: message.content
            for message in client.requests[-1][0]
            if message.role == "tool"
        }
        for call_id in ("c1", "c2", "c3"):
            self.assertIn("call failed", failures[call_id])
        self.assertIn("not valid JSON", failures["c1"])
        self.assertIn("unknown action", failures["c2"])
        self.assertIn("non-empty reason", failures["c3"])

    def test_tool_capable_markup_decision_text_is_asked_again(self) -> None:
        declaration = _decision_declaration()
        rule = _decision_rule()
        markup = (
            '<tool_call>{"decision": "return", "reason": "wrong", '
            '"errors": ["bad"]}</tool_call>'
        )
        client = _ToolClient(
            [
                ModelReply(markup),
                ModelReply(
                    "",
                    (ToolCall("d1", "agree", '{"reason": "settled"}'),),
                ),
            ]
        )
        decision = run_decision(
            client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            lambda _name, _args: "ok",
        )
        self.assertEqual(
            decision,
            {"decision": "agree", "reason": "settled", "errors": []},
        )
        self.assertEqual(len(client.requests), 2)
        self.assertTrue(
            any(
                message.role == "assistant" and message.content == markup
                for message in client.requests[1][0]
            )
        )
        reask = client.requests[1][0][-1].content
        self.assertIn("declared decision actions", reask)
        self.assertNotIn("plain text", reask)

    def test_same_decision_and_action_results_on_both_paths(self) -> None:
        declaration = _decision_declaration()
        rule = _decision_rule()
        expected = {
            "decision": "return",
            "reason": "contradicted",
            "errors": ["the evidence is missing"],
        }
        native_calls: list[tuple[str, dict[str, Any]]] = []
        native_client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "p1",
                            "context_page",
                            '{"key": "evidence", "page": 1}',
                        ),
                    ),
                ),
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "p2",
                            "context_page",
                            '{"key": "evidence", "page": 2}',
                        ),
                    ),
                ),
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "d1",
                            "return",
                            json.dumps(
                                {
                                    "reason": "contradicted",
                                    "errors": [
                                        "the evidence is missing"
                                    ],
                                }
                            ),
                        ),
                    ),
                ),
            ]
        )

        def native_dispatch(
            name: str, arguments: Any
        ) -> str:
            native_calls.append((name, dict(arguments)))
            return f"page {arguments['page']} of {arguments['key']}"

        native_decision = run_decision(
            native_client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            native_dispatch,
        )

        text_calls: list[tuple[str, dict[str, Any]]] = []
        text_client = _NoToolSupportClient(
            [
                json.dumps(
                    {"action": "context_page", "key": "evidence", "page": 1}
                ),
                json.dumps(
                    {"action": "context_page", "key": "evidence", "page": 2}
                ),
                json.dumps(
                    {
                        "decision": "return",
                        "reason": "contradicted",
                        "errors": ["the evidence is missing"],
                    }
                ),
            ]
        )

        def text_dispatch(
            name: str, arguments: Any
        ) -> str:
            text_calls.append((name, dict(arguments)))
            return f"page {arguments['page']} of {arguments['key']}"

        text_decision = run_decision(
            text_client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            text_dispatch,
        )

        self.assertEqual(native_calls, text_calls)
        self.assertEqual(
            native_calls,
            [
                ("context_page", {"key": "evidence", "page": 1}),
                ("context_page", {"key": "evidence", "page": 2}),
            ],
        )
        self.assertEqual(native_decision, expected)
        self.assertEqual(text_decision, expected)
        second_native = [
            message
            for message in native_client.requests[1][0]
            if message.role == "tool"
        ]
        self.assertEqual(
            second_native[-1].content, "page 1 of evidence"
        )
        third_native = [
            message
            for message in native_client.requests[2][0]
            if message.role == "tool"
        ]
        self.assertEqual(
            third_native[-1].content, "page 2 of evidence"
        )
        self.assertTrue(
            any(
                "Result of context_page:\npage 1 of evidence"
                == message.content
                for message in text_client.requests[1]
            )
        )
        self.assertTrue(
            any(
                "Result of context_page:\npage 2 of evidence"
                == message.content
                for message in text_client.requests[2]
            )
        )

    def test_decision_role_asks_again_without_a_limit(self) -> None:
        declaration = _decision_declaration()
        rule = _decision_rule()
        turns = 25
        native_client = _ToolClient(
            [
                ModelReply(
                    "",
                    (ToolCall(f"u{index}", "agree", "{}"),),
                )
                for index in range(turns)
            ]
            + [
                ModelReply(
                    "",
                    (ToolCall("d1", "agree", '{"reason": "settled"}'),),
                )
            ]
        )
        native_decision = run_decision(
            native_client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            lambda _name, _args: "ok",
        )
        self.assertEqual(
            native_decision,
            {"decision": "agree", "reason": "settled", "errors": []},
        )
        self.assertEqual(len(native_client.requests), turns + 1)

        text_client = _NoToolSupportClient(
            ["still no decision"] * turns
            + [json.dumps({"decision": "agree", "reason": "settled"})]
        )
        text_decision = run_decision(
            text_client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            lambda _name, _args: "ok",
        )
        self.assertEqual(text_decision, native_decision)
        self.assertEqual(text_client.complete_calls, turns + 1)
        self.assertTrue(
            any(
                "no usable decision" in message.content
                for message in text_client.requests[1]
            )
        )

    def test_action_rounds_without_a_limit_reach_the_decision(self) -> None:
        declaration = _decision_declaration()
        rule = _decision_rule()
        turns = 20
        replies = [
            ModelReply(
                "",
                (
                    ToolCall(
                        f"p{index}",
                        "context_page",
                        '{"key": "evidence", "page": 1}',
                    ),
                ),
            )
            for index in range(turns)
        ]
        replies.append(
            ModelReply(
                "",
                (ToolCall("d1", "agree", '{"reason": "settled"}'),),
            )
        )
        client = _ToolClient(replies)
        dispatched: list[str] = []
        decision = run_decision(
            client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            lambda name, _args: dispatched.append(name) or "page",
        )
        self.assertEqual(
            decision,
            {"decision": "agree", "reason": "settled", "errors": []},
        )
        self.assertEqual(len(dispatched), turns)
        self.assertEqual(len(client.requests), turns + 1)

    def test_complete_absence_of_answer_is_identical_on_both_paths(
        self,
    ) -> None:
        declaration = _decision_declaration()
        rule = _decision_rule()

        class _UnavailableToolClient(_ToolClient):
            def __init__(self) -> None:
                super().__init__([])

            def complete_with_tools(
                self,
                messages: list[ModelMessage],
                tools: list[dict[str, Any]],
                model: str | None = None,
            ) -> ModelReply:
                raise ModelUnavailable(
                    "the model is unavailable: no answer came"
                )

        class _UnavailableTextClient(_NoToolSupportClient):
            def __init__(self) -> None:
                super().__init__([])

            def complete(
                self,
                messages: list[ModelMessage],
                model: str | None = None,
            ) -> str:
                raise ModelUnavailable(
                    "the model is unavailable: no answer came"
                )

        with self.assertRaises(ModelUnavailable) as native_error:
            run_decision(
                _UnavailableToolClient(),
                [ModelMessage("user", "judge")],
                declaration,
                rule,
                lambda _name, _args: "ok",
            )
        with self.assertRaises(ModelUnavailable) as text_error:
            run_decision(
                _UnavailableTextClient(),
                [ModelMessage("user", "judge")],
                declaration,
                rule,
                lambda _name, _args: "ok",
            )
        self.assertEqual(
            str(native_error.exception), str(text_error.exception)
        )
        with self.assertRaises(ModelUnavailable) as native_role_error:
            run_role(
                _UnavailableToolClient(),
                [ModelMessage("user", "go")],
                declaration,
                lambda _name, _args: "ok",
            )
        with self.assertRaises(ModelUnavailable) as text_role_error:
            run_role(
                _UnavailableTextClient(),
                [ModelMessage("user", "go")],
                declaration,
                lambda _name, _args: "ok",
            )
        self.assertEqual(
            str(native_role_error.exception),
            str(text_role_error.exception),
        )

    def test_owner_message_takes_control_between_executed_actions(
        self,
    ) -> None:
        from forgel import preemption

        declaration = _declaration()
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "c1", "read_notes", '{"path": "a"}'
                        ),
                        ToolCall(
                            "c2", "record_note", '{"text": "b"}'
                        ),
                    ),
                ),
                ModelReply("done"),
            ]
        )
        executed: list[str] = []
        owner_took_control: list[list[str]] = []
        original = preemption.checkpoint

        def checkpoint() -> None:
            if len(executed) == 1 and not owner_took_control:
                owner_took_control.append(list(executed))
            original()

        with mock.patch.object(
            preemption, "checkpoint", checkpoint
        ):
            answer = run_role(
                client,
                [ModelMessage("user", "go")],
                declaration,
                lambda name, _args: executed.append(name) or "ok",
            )
        self.assertEqual(answer, "done")
        self.assertEqual(executed, ["read_notes", "record_note"])
        self.assertEqual(owner_took_control, [["read_notes"]])

        decision_declaration = _decision_declaration()
        decision_rule = _decision_rule()
        decision_client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "p1",
                            "context_page",
                            '{"key": "a", "page": 1}',
                        ),
                        ToolCall(
                            "p2",
                            "context_page",
                            '{"key": "b", "page": 2}',
                        ),
                    ),
                ),
                ModelReply(
                    "",
                    (ToolCall("d1", "agree", '{"reason": "settled"}'),),
                ),
            ]
        )
        decision_executed: list[str] = []
        decision_owner: list[list[str]] = []

        def decision_checkpoint() -> None:
            if len(decision_executed) == 1 and not decision_owner:
                decision_owner.append(list(decision_executed))
            original()

        with mock.patch.object(
            preemption, "checkpoint", decision_checkpoint
        ):
            decision = run_decision(
                decision_client,
                [ModelMessage("user", "judge")],
                decision_declaration,
                decision_rule,
                lambda name, arguments: decision_executed.append(
                    f"{name}:{arguments['key']}"
                )
                or "page",
            )
        self.assertEqual(
            decision,
            {"decision": "agree", "reason": "settled", "errors": []},
        )
        self.assertEqual(
            decision_executed,
            ["context_page:a", "context_page:b"],
        )
        self.assertEqual(
            decision_owner, [["context_page:a"]]
        )

    def test_decision_only_role_reasks_markup_and_plain_answers(
        self,
    ) -> None:
        declaration = ActionDeclaration(
            [
                Action(
                    "agree",
                    "Agree with the result.",
                    {"reason": {"type": "string"}},
                    ["reason"],
                    decision=True,
                ),
                Action(
                    "return",
                    "Return the result as incorrect.",
                    {
                        "reason": {"type": "string"},
                        "errors": {
                            "type": "array",
                            "items": {"type": "string"},
                        },
                    },
                    ["reason", "errors"],
                    decision=True,
                ),
            ]
        )
        rule = _decision_rule()
        markup = (
            '<tool_call>{"decision": "agree", "reason": "settled"}'
            "</tool_call>"
        )
        client = _ToolClient(
            [
                ModelReply(markup),
                ModelReply('{"decision": "agree", "reason": "settled"}'),
                ModelReply(
                    "",
                    (ToolCall("d1", "agree", '{"reason": "settled"}'),),
                ),
            ]
        )
        decision = run_decision(
            client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            lambda _name, _args: "ok",
        )
        self.assertEqual(
            decision,
            {"decision": "agree", "reason": "settled", "errors": []},
        )
        self.assertEqual(len(client.requests), 3)
        markup_reask = client.requests[1][0][-1].content
        self.assertIn("declared decision actions", markup_reask)
        self.assertNotIn("plain text", markup_reask)
        plain_reask = client.requests[2][0][-1].content
        self.assertIn("declared decision actions", plain_reask)
        self.assertNotIn("plain text", plain_reask)

    def test_no_decision_action_role_asks_for_the_required_form(
        self,
    ) -> None:
        declaration = _declaration()
        rule = DecisionRule(
            from_call=lambda _name, _args: (
                None,
                "this role has no decision actions",
            ),
            from_text=lambda raw: (
                ({"answer": raw}, "")
                if raw.startswith("verdict:")
                else (None, "the decision must be stated as verdict: ...")
            ),
        )
        markup = '<tool_call>{"action": "read_notes", "path": "a"}</tool_call>'
        client = _ToolClient(
            [
                ModelReply(markup),
                ModelReply("plain answer"),
                ModelReply("verdict: accept"),
            ]
        )
        decision = run_decision(
            client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            lambda _name, _args: "ok",
        )
        self.assertEqual(decision, {"answer": "verdict: accept"})
        self.assertEqual(len(client.requests), 3)
        markup_reask = client.requests[1][0][-1].content
        self.assertIn("markup", markup_reask)
        self.assertIn("required form", markup_reask)
        self.assertNotIn("declared decision", markup_reask)
        form_reask = client.requests[2][0][-1].content
        self.assertIn("required form", form_reask)
        self.assertNotIn("declared decision", form_reask)

    def test_declaration_marks_only_its_decision_actions(self) -> None:
        declaration = _decision_declaration()
        self.assertEqual(
            declaration.decision_names, ("agree", "return")
        )
        self.assertEqual(
            [tool["function"]["name"] for tool in declaration.tool_specs()],
            list(declaration.names),
        )

    def test_actions_without_a_decision_action_parse_the_text(self) -> None:
        declaration = _declaration()
        rule = DecisionRule(
            from_call=lambda _name, _args: (
                None,
                "this role has no decision actions",
            ),
            from_text=lambda raw: ({"answer": raw}, ""),
        )
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (ToolCall("c1", "read_notes", '{"path": "a"}'),),
                ),
                ModelReply("the decision text"),
            ]
        )
        dispatched: list[str] = []
        decision = run_decision(
            client,
            [ModelMessage("user", "judge")],
            declaration,
            rule,
            lambda name, _args: dispatched.append(name) or "ok",
        )
        self.assertEqual(decision, {"answer": "the decision text"})
        self.assertEqual(dispatched, ["read_notes"])


if __name__ == "__main__":
    unittest.main()
