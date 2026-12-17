from __future__ import annotations

import json
import unittest
from typing import Any

from forgel.model import (
    ModelMessage,
    ModelReply,
    ScriptedModelClient,
    ToolCall,
)
from forgel.native_tools import (
    Action,
    ActionDeclaration,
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


if __name__ == "__main__":
    unittest.main()
