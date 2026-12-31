from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from typing import Any

from forgel import product, tasks
from forgel.agent import (
    AGENT_ACTIONS,
    ProjectAgent,
    UNFORMATTED_REPLY,
    chat_declaration,
)
from forgel.artifacts import write_text
from forgel.chat import CommandRouter
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger, new_project_id
from forgel.model import ModelMessage, ModelReply, ToolCall
from forgel.program_manifest import entries as manifest_entries
from forgel.project_config import render_project_config
from forgel.repo_tools import RESEARCH_ACTIONS

REPO_ROOT = Path(__file__).resolve().parents[1]

FORBIDDEN_CHAT_ACTIONS = {
    "edit_file",
    "write_file",
    "delete_file",
    "done",
    "bash",
    "continue",
    "finish",
    "rework",
    "block",
    "stop",
    "ask_user",
    "task_retry",
    "release_fix",
}


class _ToolClient:
    supports_tools = True
    answers_local = True

    def __init__(
        self,
        replies: list[ModelReply],
        classification: str = "question",
        narration: str = "Done.",
    ) -> None:
        self.replies = list(replies)
        self.classification = classification
        self.narration = narration
        self.requests: list[tuple[list[ModelMessage], list[dict[str, Any]]]] = []
        self.text_requests: list[list[ModelMessage]] = []
        self.complete_calls = 0
        self.tool_requests = 0
        self.last_usage: dict[str, Any] | None = None

    def complete(
        self, messages: list[ModelMessage], model: str | None = None
    ) -> str:
        self.complete_calls += 1
        self.text_requests.append(list(messages))
        if (
            messages
            and messages[0].role == "system"
            and "You classify the owner's message" in messages[0].content
        ):
            return json.dumps({"kind": self.classification})
        # Only the plain-text narration after an executed action may use the
        # text path on a tool-capable client.
        if (
            messages
            and messages[0].role == "system"
            and "The runtime executed these actions" in messages[0].content
        ):
            return self.narration
        raise AssertionError("a capable client must not take the text path")

    def complete_with_tools(
        self,
        messages: list[ModelMessage],
        tools: list[dict[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        self.tool_requests += 1
        self.requests.append((list(messages), list(tools)))
        if not self.replies:
            raise AssertionError("no native reply left")
        return self.replies.pop(0)


class _TextOnlyClient:
    supports_tools = False
    answers_local = True

    def __init__(
        self,
        responses: list[str],
        classification: str = "question",
    ) -> None:
        self.responses = list(responses)
        self.classification = classification
        self.requests: list[list[ModelMessage]] = []
        self.complete_calls = 0
        self.tool_requests = 0
        self.last_usage: dict[str, Any] | None = None

    def complete(
        self, messages: list[ModelMessage], model: str | None = None
    ) -> str:
        self.complete_calls += 1
        self.requests.append(list(messages))
        if (
            messages
            and messages[0].role == "system"
            and "You classify the owner's message" in messages[0].content
        ):
            return json.dumps({"kind": self.classification})
        if not self.responses:
            raise AssertionError("no response left")
        return self.responses.pop(0)

    def complete_with_tools(
        self,
        messages: list[ModelMessage],
        tools: list[dict[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        self.tool_requests += 1
        raise AssertionError(
            "a client without tool support cannot call tools"
        )


class AgentNativeTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.settings = Settings(
            home=Path(self._tmp.name),
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)

    def _project(self, name: str, brief: str) -> dict[str, Any]:
        project_id = new_project_id(name)
        workspace = self.settings.projects_dir / project_id
        workspace.mkdir(parents=True)
        write_text(
            workspace / "forgel.toml",
            render_project_config(name, recipe="hello-web@0.1.0"),
        )
        self.ledger.create_project(project_id, name, brief, str(workspace))
        project = self.ledger.get_project(project_id)
        assert project is not None
        return project

    def _agent(
        self, client: Any, change_proposals: bool = False
    ) -> ProjectAgent:
        agent = ProjectAgent(self.settings, self.ledger, client)
        agent.change_proposals = change_proposals
        return agent

    # ----------------------------------------------------------- declaration

    def test_declared_actions_are_offered_exactly_natively(self) -> None:
        project = self._project("Native", "A brief.")
        client = _ToolClient([ModelReply("Just an answer.")])
        result = self._agent(client).handle(project, "Hello", "@tester")

        self.assertEqual(result.kind, "answer")
        self.assertEqual(result.text, "Just an answer.")
        self.assertEqual(len(client.requests), 1)
        _messages, tools = client.requests[0]
        self.assertEqual(
            tools, chat_declaration().tool_specs()
        )
        names = {tool["function"]["name"] for tool in tools}
        self.assertEqual(
            names,
            set(AGENT_ACTIONS) | set(RESEARCH_ACTIONS) | {"context_page"},
        )
        self.assertNotIn("file_changes", names)
        self.assertTrue(names.isdisjoint(FORBIDDEN_CHAT_ACTIONS))
        for tool in tools:
            function = tool["function"]
            self.assertTrue(function["description"].strip())
            parameters = function["parameters"]
            self.assertTrue(
                set(parameters["required"])
                <= set(parameters["properties"]),
                function["name"],
            )

    def test_chat_actions_offer_no_accept_and_keep_rework(self) -> None:
        from forgel.agent import (
            CHAT_ACTION_SPECS,
            NATIVE_AGENT_SYSTEM_PROMPT,
            SYSTEM_PROMPT,
        )

        self.assertNotIn("accept", AGENT_ACTIONS)
        self.assertNotIn("accept", CHAT_ACTION_SPECS)
        self.assertNotIn(
            "accept", {action.name for action in chat_declaration().actions}
        )
        for prompt in (SYSTEM_PROMPT, NATIVE_AGENT_SYSTEM_PROMPT):
            self.assertNotIn("- accept {", prompt)
            self.assertNotIn("accept the task", prompt)
            self.assertNotIn("accept {task_id", prompt)
        self.assertIn("task_rework", SYSTEM_PROMPT)
        self.assertIn("task_process (QA and review for a task)", SYSTEM_PROMPT)

    def test_chat_actions_offer_no_reject_and_no_deploy_guidance(self) -> None:
        from forgel.agent import (
            CHAT_ACTION_SPECS,
            CLASSIFY_PROMPT,
            NATIVE_AGENT_SYSTEM_PROMPT,
            SYSTEM_PROMPT,
        )

        self.assertNotIn("reject", AGENT_ACTIONS)
        self.assertNotIn("reject", CHAT_ACTION_SPECS)
        self.assertNotIn(
            "reject", {action.name for action in chat_declaration().actions}
        )
        self.assertEqual(set(CHAT_ACTION_SPECS), set(AGENT_ACTIONS))
        for prompt in (SYSTEM_PROMPT, NATIVE_AGENT_SYSTEM_PROMPT):
            self.assertNotIn("- reject {", prompt)
            self.assertNotIn("deploy", prompt)
        self.assertNotIn("deploy", CLASSIFY_PROMPT)
        self.assertIn("task_rework", SYSTEM_PROMPT)

    def test_native_prompt_asks_for_tool_calls_not_a_json_shape(self) -> None:
        project = self._project("Native", "A brief.")
        client = _ToolClient([ModelReply("Привет!")])
        result = self._agent(client).handle(project, "Hello", "@tester")

        self.assertEqual(result.text, "Привет!")
        sent, _tools = client.requests[0]
        system = sent[0]
        user = sent[1]
        self.assertEqual(system.role, "system")
        self.assertIn("provided tools", system.content)
        self.assertNotIn("Return JSON only", system.content)
        self.assertNotIn("Return exactly one JSON object", system.content)
        self.assertIn("declared natively", user.content)
        self.assertIn("Runtime capabilities (this agent):", user.content)
        self.assertIn("Runtime process:", user.content)
        self.assertIn("Live work state", user.content)

    # ------------------------------------------------------- structured calls

    def test_structured_plan_call_records_the_request_with_all_fields(
        self,
    ) -> None:
        project = self._project("Plan", "A brief.")
        plan_args = {
            "goal": "Add dark mode",
            "title": "Add dark mode",
            "summary": "Add a dark theme toggle.",
            "product_intent": "A dark mode across the application.",
            "user_experience": "The owner toggles the theme in settings.",
            "research": ["Theme conventions — https://docs.example/theme"],
            "roadmap": ["Add the toggle", "Persist the choice"],
            "requirements": ["Add a dark theme toggle"],
            "acceptance": ["The toggle is visible"],
            "constraints": ["standard library only"],
            "user_decisions": [
                {"decision": "The theme follows the system", "source": "owner"}
            ],
            "goals": ["The owner can pick a theme"],
            "non_goals": ["Custom colour palettes"],
            "user_stories": ["As the owner I want a theme toggle"],
            "tests": ["The toggle changes the theme"],
            "risks": ["Theme state may not persist"],
            "open_questions": ["No open questions"],
            "assumptions": ["The toggle belongs to the main application"],
            "release_class": "minor",
            "max_tasks": 3,
        }
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "c1", "plan", json.dumps(plan_args)
                        ),
                    ),
                )
            ]
        )
        result = self._agent(client).handle(
            project, "Add dark mode", "@tester"
        )

        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "plan")
        self.assertIsNotNone(result.request)
        assert result.args is not None
        self.assertEqual(result.args["goal"], "Add dark mode")
        self.assertEqual(result.args["release_class"], "minor")
        self.assertEqual(result.args["max_tasks"], 3)
        assert result.request is not None
        layout = ProjectLayout.detect(project["workspace"])
        request_text = layout.artifact(result.request).read_text(
            encoding="utf-8"
        )
        for marker in (
            "Feature: Add dark mode",
            "Add a dark theme toggle.",
            "A dark mode across the application.",
            "The owner toggles the theme in settings.",
            "https://docs.example/theme",
            "Persist the choice",
            "The toggle is visible",
            "standard library only",
            "The owner can pick a theme",
            "Custom colour palettes",
            "As the owner I want a theme toggle",
            "Theme state may not persist",
            "The toggle belongs to the main application",
            "The theme follows the system",
        ):
            self.assertIn(marker, request_text)

    def test_a_free_text_answer_shape_is_not_read_when_native_is_available(
        self,
    ) -> None:
        project = self._project("Native", "A brief.")
        client = _ToolClient(
            [
                ModelReply(
                    json.dumps(
                        {"kind": "answer", "reply": "WRONG-TEXT"}
                    ),
                    (ToolCall("c1", "status", "{}"),),
                )
            ]
        )
        result = self._agent(client).handle(project, "status", "@tester")

        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "status")
        self.assertEqual(result.text, "")
        self.assertNotIn("WRONG-TEXT", result.text)
        self.assertEqual(len(client.requests), 1)

    def test_research_calls_run_in_order_and_results_return_to_the_model(
        self,
    ) -> None:
        project = self._project("Research", "A brief.")
        layout = ProjectLayout.detect(project["workspace"])
        repo_id = manifest_entries(layout)[0]["id"]
        repo = layout.repo_path(repo_id)
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "README.md").write_text(
            "NATIVE-README-MARKER\n", encoding="utf-8"
        )
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "c1",
                            "list_files",
                            json.dumps({"repo_id": repo_id, "path": "."}),
                        ),
                        ToolCall(
                            "c2",
                            "read_file",
                            json.dumps(
                                {
                                    "repo_id": repo_id,
                                    "path": "README.md",
                                }
                            ),
                        ),
                    ),
                ),
                ModelReply("Документ прочитан."),
            ]
        )
        result = self._agent(client).handle(
            project, "Что в README?", "@tester"
        )

        self.assertEqual(result.kind, "answer")
        self.assertEqual(result.text, "Документ прочитан.")
        self.assertEqual(len(client.requests), 2)
        second = client.requests[1][0]
        tool_messages = [
            message for message in second if message.role == "tool"
        ]
        self.assertEqual(
            [message.tool_call_id for message in tool_messages],
            ["c1", "c2"],
        )
        self.assertIn("README.md", tool_messages[0].content)
        self.assertIn("NATIVE-README-MARKER", tool_messages[1].content)
        self.assertTrue(
            any(
                message.role == "assistant" and message.tool_calls
                for message in second
            )
        )
        history = layout.root / ".forgel"
        self.assertTrue(history.exists())

    def test_multiple_structured_actions_keep_their_order(self) -> None:
        project = self._project("Order", "A brief.")
        client = _ToolClient(
            [
                ModelReply(
                    "Doing both.",
                    (
                        ToolCall(
                            "c1",
                            "roadmap",
                            json.dumps(
                                {
                                    "operation": "add",
                                    "title": "Later",
                                    "functionality": "Thing",
                                }
                            ),
                        ),
                        ToolCall(
                            "c2",
                            "runtime",
                            json.dumps(
                                {"operation": "task_retry", "task_id": "t1"}
                            ),
                        ),
                    ),
                )
            ]
        )
        result = self._agent(client).handle(
            project, "Do both", "@tester"
        )

        self.assertEqual(result.kind, "actions")
        self.assertEqual(result.text, "Doing both.")
        self.assertEqual(
            [item["action"] for item in result.actions or []],
            ["roadmap", "runtime"],
        )
        self.assertEqual(
            (result.actions or [])[0]["action_args"]["operation"], "add"
        )
        self.assertEqual(
            (result.actions or [])[1]["action_args"]["operation"],
            "task_retry",
        )

    def test_undeclared_and_malformed_calls_are_reported_and_work_continues(
        self,
    ) -> None:
        project = self._project("Recover", "A brief.")
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall("c1", "edit_file", "{}"),
                        ToolCall("c2", "read_file", "{not json"),
                    ),
                ),
                ModelReply("Recovered."),
            ]
        )
        result = self._agent(client).handle(project, "Hello", "@tester")

        self.assertEqual(result.kind, "answer")
        self.assertEqual(result.text, "Recovered.")
        self.assertEqual(len(client.requests), 2)
        second = client.requests[1][0]
        failures = {
            message.tool_call_id: message.content
            for message in second
            if message.role == "tool"
        }
        self.assertIn("call failed", failures["c1"])
        self.assertIn("unknown action", failures["c1"])
        self.assertIn("call failed", failures["c2"])
        self.assertIn("not valid JSON", failures["c2"])

    def test_a_plan_without_a_goal_is_not_recorded_and_is_reported(self) -> None:
        project = self._project("Goal", "A brief.")
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (ToolCall("c1", "plan", "{}"),),
                ),
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "c2",
                            "plan",
                            json.dumps({"goal": "Valid goal"}),
                        ),
                    ),
                ),
            ]
        )
        result = self._agent(client).handle(
            project, "Do something", "@tester"
        )

        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "plan")
        second = client.requests[1][0]
        tool_messages = [
            message for message in second if message.role == "tool"
        ]
        self.assertIn("plan goal", tool_messages[0].content)

    # ---------------------------------------------------- answers and actions

    def test_native_roadmap_and_runtime_actions_take_effect_through_chat(
        self,
    ) -> None:
        project_id = new_project_id("Live")
        workspace = self.settings.projects_dir / project_id
        workspace.mkdir(parents=True)
        write_text(
            workspace / "forgel.toml",
            render_project_config("Live", recipe="hello-web@0.1.0"),
        )
        self.ledger.create_project(
            project_id, "Live", "A brief.", str(workspace)
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        stored = product.load(layout)
        stored["roadmap"] = {
            "milestones": [
                {
                    "title": "Later release",
                    "functionality": "existing feature",
                    "status": "recorded later release",
                }
            ]
        }
        product.save(layout, stored)
        task = tasks.create_task(
            layout,
            "A running task",
            ["The result is delivered"],
            ["The result is verified"],
            repo_id="api",
        )
        tasks.update_task(layout, str(task["id"]), status="running")
        self.ledger.set_session(7, project_id)
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "c1",
                            "roadmap",
                            json.dumps(
                                {
                                    "operation": "add",
                                    "title": "Billing exports",
                                    "functionality": "scheduled runs",
                                }
                            ),
                        ),
                        ToolCall(
                            "c2",
                            "runtime",
                            json.dumps(
                                {
                                    "operation": "task_pause",
                                    "task_id": str(task["id"]),
                                }
                            ),
                        ),
                    ),
                )
            ],
            classification="product_request",
            narration="Roadmap changed and task paused.",
        )
        router = CommandRouter(
            self.settings,
            self.ledger,
            agent=self._agent(client),
        )
        router.handle(
            7,
            "Change the later release and pause the task",
            "@tester",
        )

        roadmap = product.load(layout)["roadmap"]["milestones"]
        self.assertEqual(roadmap[-1]["title"], "Billing exports")
        paused = tasks.get_task(layout, str(task["id"]))
        assert paused is not None
        self.assertEqual(paused["status"], "paused")

    # ---------------------------------------------------- markup/fallback/loops

    def test_markup_with_native_call_is_not_asked_again(self) -> None:
        project = self._project("Markup", "A brief.")
        markup = (
            "<｜｜DSML｜｜tool_calls><｜｜DSML｜｜invoke "
            'name="status"/></｜｜DSML｜｜tool_calls>'
        )
        client = _ToolClient(
            [
                ModelReply(
                    markup,
                    (ToolCall("c1", "status", "{}"),),
                )
            ]
        )
        result = self._agent(client).handle(project, "status?", "@tester")

        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "status")
        self.assertEqual(len(client.requests), 1)

    def test_markup_without_native_call_is_not_asked_again(self) -> None:
        project = self._project("Markup", "A brief.")
        markup = (
            "<｜｜DSML｜｜tool_calls><｜｜DSML｜｜invoke "
            'name="status"/></｜｜DSML｜｜tool_calls>'
        )
        client = _ToolClient([ModelReply(markup, ())])
        result = self._agent(client).handle(project, "status?", "@tester")

        self.assertEqual(result.kind, "error")
        self.assertEqual(result.text, UNFORMATTED_REPLY)
        self.assertEqual(len(client.requests), 1)

    def test_a_client_without_tool_support_keeps_the_text_path(self) -> None:
        project = self._project("Fallback", "A brief.")
        plan = {
            "kind": "action",
            "action": "plan",
            "action_args": {
                "goal": "Build the widget",
                "title": "Build the widget",
                "summary": "Build the widget.",
                "requirements": ["The widget exists"],
                "acceptance": ["The widget works"],
            },
        }
        client = _TextOnlyClient(
            [json.dumps(plan)], classification="question"
        )
        result = self._agent(client).handle(
            project, "Build the widget", "@tester"
        )

        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "plan")
        self.assertIsNotNone(result.request)
        self.assertEqual(client.tool_requests, 0)
        for request in client.requests:
            self.assertTrue(
                all(
                    not getattr(message, "tool_calls", ())
                    for message in request
                )
            )
        self.assertIn(
            "Return exactly one JSON object",
            client.requests[1][0].content,
        )

    def test_native_and_text_plan_calls_reach_the_same_outcome(self) -> None:
        fields = {
            "goal": "Add the toggle",
            "title": "Add the toggle",
            "summary": "The owner can toggle it.",
            "requirements": ["The toggle is visible"],
            "acceptance": ["The toggle works"],
            "assumptions": ["It belongs to the main application"],
        }
        native_project = self._project("Native outcome", "A brief.")
        native_client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "c1", "plan", json.dumps(fields)
                        ),
                    ),
                )
            ]
        )
        native_result = self._agent(native_client).handle(
            native_project, "Add the toggle", "@tester"
        )

        text_project = self._project("Text outcome", "A brief.")
        text_client = _TextOnlyClient(
            [
                json.dumps(
                    {
                        "kind": "action",
                        "action": "plan",
                        "action_args": fields,
                    }
                )
            ]
        )
        text_result = self._agent(text_client).handle(
            text_project, "Add the toggle", "@tester"
        )

        self.assertEqual(native_result.kind, text_result.kind)
        self.assertEqual(native_result.action, text_result.action)
        self.assertEqual(native_result.args, text_result.args)
        self.assertIsNotNone(native_result.request)
        self.assertIsNotNone(text_result.request)
        native_layout = ProjectLayout.detect(native_project["workspace"])
        text_layout = ProjectLayout.detect(text_project["workspace"])
        native_text = native_layout.artifact(
            native_result.request
        ).read_text(encoding="utf-8")
        text_text = text_layout.artifact(text_result.request).read_text(
            encoding="utf-8"
        )
        for marker in (
            "Feature: Add the toggle",
            "The owner can toggle it.",
            "The toggle is visible",
            "The toggle works",
            "It belongs to the main application",
        ):
            self.assertIn(marker, native_text)
            self.assertIn(marker, text_text)

    def test_repeated_tool_calls_are_not_capped(self) -> None:
        project = self._project("Loop", "A brief.")
        layout = ProjectLayout.detect(project["workspace"])
        repo_id = manifest_entries(layout)[0]["id"]
        repo = layout.repo_path(repo_id)
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "README.md").write_text("marker\n", encoding="utf-8")
        turns = 40
        replies = [
            ModelReply(
                "",
                (
                    ToolCall(
                        f"c{index}",
                        "read_file",
                        json.dumps(
                            {"repo_id": repo_id, "path": "README.md"}
                        ),
                    ),
                ),
            )
            for index in range(turns)
        ]
        replies.append(ModelReply("finished"))
        client = _ToolClient(replies)
        result = self._agent(client).handle(
            project, "Check it", "@tester"
        )

        self.assertEqual(result.kind, "answer")
        self.assertEqual(result.text, "finished")
        self.assertEqual(len(client.requests), turns + 1)

    def test_change_proposals_are_declared_when_the_session_allows_them(
        self,
    ) -> None:
        project = self._project("Propose", "A brief.")
        layout = ProjectLayout.detect(project["workspace"])
        repo_id = manifest_entries(layout)[0]["id"]
        files = [
            {
                "path": "greeting.py",
                "content": "GREETING = 'hello'\n",
            }
        ]
        client = _ToolClient(
            [
                ModelReply(
                    "",
                    (
                        ToolCall(
                            "c1",
                            "file_changes",
                            json.dumps(
                                {
                                    "reply": "Adds a greeting module.",
                                    "repo_id": repo_id,
                                    "files": files,
                                }
                            ),
                        ),
                    ),
                )
            ]
        )
        result = self._agent(
            client, change_proposals=True
        ).handle(project, "Add a greeting", "@tester")

        self.assertEqual(result.kind, "file_changes")
        self.assertEqual(result.repo_id, repo_id)
        self.assertEqual(result.text, "Adds a greeting module.")
        self.assertEqual(result.changes, files)
        names = {
            tool["function"]["name"]
            for tool in client.requests[0][1]
        }
        self.assertIn("file_changes", names)


if __name__ == "__main__":
    unittest.main()
