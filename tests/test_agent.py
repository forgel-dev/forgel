from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from forgel.agent import (
    CHAT_ACTION_SPECS,
    NATIVE_AGENT_SYSTEM_PROMPT,
    ProjectAgent,
    SYSTEM_PROMPT,
    UNFORMATTED_REPLY,
    _unsafe_name,
    append_history,
    build_context,
    continue_request,
    conversation_path,
    load_history,
    load_session_state,
    mark_request,
    open_requests,
    parse_answer,
)
from forgel.artifacts import write_text
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger, new_project_id
from forgel.model import ModelError, ScriptedModelClient
from forgel.program_manifest import entries as manifest_entries
from forgel.program_manifest import set_entries
from forgel.repo_tools import RepoActionError, execute_repo_action
from forgel.project_config import render_project_config
from forgel.projects import create_project
from forgel.release_train import list_releases
from forgel.tasks import get_task, list_tasks

REPO_ROOT = Path(__file__).resolve().parents[1]


class AgentTest(unittest.TestCase):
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

    def _project(self, name: str, brief: str) -> dict:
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

    def test_a_product_request_can_ask_one_batch_of_clarifying_questions(
        self,
    ) -> None:
        project = self._project("Clarify", "A brief.")
        response = {
            "kind": "answer",
            "reply": "Two choices before I start.",
            "questions": [
                {
                    "question": "Which surface?",
                    "options": ["CLI", "TUI"],
                },
                {
                    "question": "Which reference?",
                    "options": ["A", "B"],
                    "free_form": True,
                },
            ],
        }
        client = ScriptedModelClient([json.dumps(response)])
        result = ProjectAgent(
            self.settings, self.ledger, client
        ).handle(project, "Build it.", "@tester")
        self.assertEqual(result.kind, "answer")
        self.assertEqual(len(result.questions or []), 2)
        self.assertEqual(
            result.questions[0]["options"], ["CLI", "TUI"]
        )
        self.assertTrue(result.questions[1]["free_form"])

    def test_a_work_request_is_not_returned_without_work(self) -> None:
        project = self._project("Restate", "A brief.")
        layout = ProjectLayout.detect(project["workspace"])
        repo_id = manifest_entries(layout)[0]["id"]
        restatement = {
            "kind": "answer",
            "reply": "Понял: нужен клиент с функциональностью Claude Code.",
        }
        change = {
            "kind": "action",
            "reply": "Начинаю планирование.",
            "action": "plan",
            "action_args": {
                "goal": "Build the client",
                "title": "Build the client",
                "summary": "Build the client.",
                "requirements": ["Do it"],
                "acceptance": ["It works"],
            },
        }
        client = ScriptedModelClient(
            [json.dumps(restatement), json.dumps(change)],
            classification="product_request",
        )
        result = ProjectAgent(
            self.settings, self.ledger, client
        ).handle(project, "Переделай Forgel Code", "@tester")
        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "plan")
        self.assertEqual(len(client.requests), 3)
        self.assertIn(
            "Returning the input", client.requests[2][-1].content
        )

    def test_a_legacy_change_request_is_corrected_to_a_plan(self) -> None:
        project = self._project("Legacy", "A brief.")
        legacy = {
            "kind": "change_request",
            "reply": "I will do it.",
            "title": "Build the client",
            "requirements": ["Do it"],
            "acceptance": ["It works"],
        }
        plan = {
            "kind": "action",
            "reply": "Planning.",
            "action": "plan",
            "action_args": {"goal": "Build the client"},
        }
        client = ScriptedModelClient(
            [json.dumps(legacy), json.dumps(plan)],
            classification="product_request",
        )
        result = ProjectAgent(
            self.settings, self.ledger, client
        ).handle(project, "Build the client", "@tester")
        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "plan")
        self.assertIn(
            'action="plan"', client.requests[2][-1].content
        )

    def test_the_agent_asks_the_owner_only_once_at_intake(self) -> None:
        prompt = " ".join(SYSTEM_PROMPT.split())
        self.assertIn("Ask at most one batch per request", prompt)
        self.assertIn("never ask the owner again", prompt)
        self.assertIn(
            "An answer is a valid outcome only for a question", prompt
        )

    def test_the_recorded_request_is_a_semantic_paraphrase(self) -> None:
        project = self._project("Owner", "A brief.")
        layout = ProjectLayout.detect(project["workspace"])
        agent = ProjectAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        relative = agent._record_request(
            layout,
            project,
            "OWNER-RAW-STATEMENT",
            "@tester",
            {
                "title": "A change",
                "summary": "A change.",
                "requirements": ["Do it"],
                "acceptance": ["It works"],
                "research": [
                    "Claude Code docs — https://docs.example/claude"
                ],
            },
        )
        text = layout.artifact(relative).read_text(encoding="utf-8")
        self.assertNotIn("## Owner Statement", text)
        self.assertIn("A change.", text)
        self.assertIn("## Research", text)
        self.assertIn("https://docs.example/claude", text)

    def test_answer_builds_a_project_scoped_prompt(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        client = ScriptedModelClient(
            [json.dumps({"kind": "answer", "reply": "It is a demo."})]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)

        result = agent.handle(project, "What is this?", "@tester")

        self.assertEqual(result.kind, "answer")
        self.assertEqual(result.text, "It is a demo.")
        system = client.requests[1][0].content
        user = client.requests[1][1].content
        self.assertIn("Alph", system)
        self.assertIn(project["id"], system)
        self.assertIn("An alpha brief.", user)
        self.assertIn("Runtime capabilities (this agent):", user)
        self.assertIn("github:", user)
        self.assertIn("Runtime process:", user)
        self.assertIn("runtime release train", user)
        self.assertIn("release tag points at the release's own commit", user)
        self.assertTrue(conversation_path(ProjectLayout.detect(project["workspace"])).exists())

    def test_context_names_a_stopped_release_and_its_blocker(self) -> None:
        project = self._project("Release", "A brief.")
        layout = ProjectLayout.detect(project["workspace"])
        write_text(
            layout.artifact(
                "docs/program/releases/"
                "20260101000000_widget/release.json"
            ),
            json.dumps(
                {
                    "id": "20260101000000_widget",
                    "title": "Fix the widget",
                    "status": "blocked",
                    "repos": {"main": {"version": ""}},
                    "detail": "the audit could not run",
                }
            ),
        )

        context = build_context(layout, project, self.ledger)

        self.assertIn("`20260101000000_widget`", context)
        self.assertIn("blocked", context)
        self.assertIn("the audit could not run", context)

    def test_a_request_older_than_the_newest_plan_is_not_open(self) -> None:
        project = self._project("Requests", "A brief.")
        layout = ProjectLayout.detect(project["workspace"])
        write_text(
            layout.artifact(
                "docs/program/requests/20260101000000_old.md"
            ),
            "# Feature: Old\n\n| Status | New |\n| Plan | — |\n",
        )
        write_text(
            layout.artifact(
                "docs/program/plans/20260102000000_plan.md"
            ),
            "# Plan: Something else\n",
        )
        self.assertEqual(open_requests(layout), [])

    def test_a_plan_with_a_request_reference_continues_it(self) -> None:
        project = self._project("Requests", "A brief.")
        layout = ProjectLayout.detect(project["workspace"])
        relative = (
            "docs/program/requests/20260101000000_add-widget.md"
        )
        write_text(
            layout.artifact(relative),
            "\n".join(
                [
                    "# Feature: Add the widget",
                    "",
                    "| Field | Value |",
                    "|---|---|",
                    "| Feature | Add the widget |",
                    "| Status | New |",
                    "| Plan | — |",
                    "",
                    "## Overview",
                    "The owner wants a widget.",
                ]
            )
            + "\n",
        )
        answer = {
            "kind": "action",
            "reply": "Планирую виджет.",
            "action": "plan",
            "action_args": {
                "goal": "Add the widget",
                "title": "Add the widget",
                "summary": "The owner wants a widget.",
                "request": relative,
            },
        }
        client = ScriptedModelClient(
            [json.dumps(answer)], classification="product_request"
        )
        result = ProjectAgent(
            self.settings, self.ledger, client
        ).handle(project, "посмотри мой предыдущий запрос", "@tester")
        self.assertEqual(result.action, "plan")
        self.assertEqual(result.request, relative)
        self.assertEqual(
            len(list(layout.artifact("docs/program/requests").glob("*.md"))),
            1,
        )
        text = layout.artifact(relative).read_text(encoding="utf-8")
        self.assertIn("| Status | Planning |", text)

    def test_an_open_request_is_listed_and_continued(self) -> None:
        project = self._project("Requests", "A brief.")
        layout = ProjectLayout.detect(project["workspace"])
        relative = (
            "docs/program/requests/20260101000000_add-widget.md"
        )
        write_text(
            layout.artifact(relative),
            "\n".join(
                [
                    "# Feature: Add the widget",
                    "",
                    "| Field | Value |",
                    "|---|---|",
                    "| Feature | Add the widget |",
                    "| Status | New |",
                    "| Plan | — |",
                    "",
                    "## Overview",
                    "The owner wants a widget.",
                    "",
                    "## Roadmap",
                    "- Add the widget",
                ]
            )
            + "\n",
        )

        context = build_context(layout, project, self.ledger)
        self.assertIn(relative, context)
        self.assertIn("The owner wants a widget.", context)

        self.assertEqual(continue_request(layout, relative), relative)
        text = layout.artifact(relative).read_text(encoding="utf-8")
        self.assertIn("| Status | Planning |", text)

        mark_request(layout, relative, "Planned", "plan-1")
        text = layout.artifact(relative).read_text(encoding="utf-8")
        self.assertIn("| Status | Planned |", text)
        self.assertIn("`plan-1`", text)
        self.assertEqual(open_requests(layout), [])

    def test_a_user_visible_report_keeps_its_producer(self) -> None:
        project = self._project("Reports", "A brief.")
        layout = ProjectLayout.detect(project["workspace"])
        append_history(
            layout,
            "report",
            "REPORT-MARKER: published 1.2.3",
            "runtime",
            session="0",
            agent="release",
        )
        client = ScriptedModelClient(
            [json.dumps({"kind": "answer", "reply": "ok"})]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)

        agent.handle(project, "next", "@tester", session="0")

        prompt = client.requests[1][1].content
        self.assertNotIn("REPORT-MARKER", prompt)
        rows = load_history(layout)
        reports = [row for row in rows if row.get("role") == "report"]
        self.assertTrue(reports)
        self.assertEqual(reports[-1].get("agent"), "release")

    def test_context_uses_documents_not_internal_bookkeeping(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        layout = ProjectLayout.detect(project["workspace"])
        repo_id = manifest_entries(layout)[0]["id"]
        repo = layout.repo_path(repo_id)
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "README.md").write_text(
            "README-MARKER\n\n# Roadmap\n", encoding="utf-8"
        )
        (repo / "PLAN.md").write_text(
            "PLAN-MARKER\n", encoding="utf-8"
        )
        (repo / "AGENTS.md").write_text(
            "AGENTS-MARKER\n", encoding="utf-8"
        )
        (repo / "FORGEL.md").write_text(
            "FORGEL-MARKER\n", encoding="utf-8"
        )
        context = build_context(layout, project, self.ledger)
        self.assertIn("README-MARKER", context)
        self.assertNotIn("PLAN-MARKER", context)
        self.assertIn("AGENTS-MARKER", context)
        self.assertIn("FORGEL-MARKER", context)
        self.assertNotIn("Workspace layout", context)
        self.assertNotIn("Recent ledger events", context)
        self.assertNotIn("adopted", context.lower())

    def test_context_includes_project_and_repository_instructions(
        self,
    ) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Rules",
            "A rules brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        set_entries(
            layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                }
            ],
        )
        layout.control.mkdir(parents=True, exist_ok=True)
        (layout.control / "FORGEL.md").write_text(
            "PROJECT-CONTEXT-MARKER\n", encoding="utf-8"
        )
        repo = layout.repo_path("main")
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "AGENTS.md").write_text(
            "REPO-CONTEXT-MARKER\n", encoding="utf-8"
        )
        context = build_context(layout, project, self.ledger)
        self.assertIn("PROJECT-CONTEXT-MARKER", context)
        self.assertIn("REPO-CONTEXT-MARKER", context)
        self.assertIn("take precedence", context)

    def test_example_env_templates_are_visible_but_real_env_files_hidden(
        self,
    ) -> None:
        self.assertFalse(_unsafe_name(".env.example"))
        self.assertFalse(_unsafe_name(".env.test.example"))
        self.assertTrue(_unsafe_name(".env"))
        self.assertTrue(_unsafe_name(".env.local"))
        self.assertTrue(_unsafe_name(".env.test"))

    def test_context_reads_only_tracked_documents(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        layout = ProjectLayout.detect(project["workspace"])
        repo_id = manifest_entries(layout)[0]["id"]
        repo = layout.repo_path(repo_id)
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "README.md").write_text(
            "TRACKED-MARKER\n", encoding="utf-8"
        )
        subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        subprocess.run(["git", "add", "README.md"], cwd=repo, check=True)
        subprocess.run(
            [
                "git",
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.com",
                "commit",
                "-q",
                "-m",
                "initial",
            ],
            cwd=repo,
            check=True,
        )
        (repo / "LOCAL.md").write_text(
            "UNTRACKED-MARKER\n", encoding="utf-8"
        )
        context = build_context(layout, project, self.ledger)
        self.assertIn("TRACKED-MARKER", context)
        self.assertNotIn("UNTRACKED-MARKER", context)

    def test_a_batch_of_actions_and_an_answer_is_handled(self) -> None:
        project = self._project("Batch", "A batch brief.")
        response = json.dumps(
            [
                {
                    "kind": "action",
                    "action": "list_files",
                    "action_args": {"path": "."},
                },
                {"kind": "answer", "reply": "Batch answer"},
            ]
        )
        agent = ProjectAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient([response]),
        )
        result = agent.handle(project, "What is here?", "@tester")
        self.assertEqual(result.kind, "answer")
        self.assertEqual(result.text, "Batch answer")

    def test_failure_is_explained_to_the_user(self) -> None:
        project = self._project("Failure", "A failure brief.")
        response = {
            "kind": "answer",
            "reply": "GitHub is unreachable; check the VPN and retry.",
        }
        agent = ProjectAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient([json.dumps(response)]),
        )
        text = agent.explain_failure(
            project,
            "создай репозиторий",
            "error: GitHub auth request failed",
        )
        self.assertIn("GitHub", text)
        self.assertIn("VPN", text)

    def test_structured_reply_aliases_are_read(self) -> None:
        for key in ("message", "text", "content", "explanation", "answer"):
            answer = parse_answer(json.dumps({key: "A visible answer."}))
            self.assertEqual(answer["reply"], "A visible answer.", key)

    def test_explain_uses_a_structured_explanation(self) -> None:
        project = self._project("Explain", "An explain brief.")
        agent = ProjectAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient(
                [json.dumps({"explanation": "The test command failed."})]
            ),
        )
        text = agent.explain(
            project, "what happened?", "observation", fallback="FALLBACK"
        )
        self.assertEqual(text, "The test command failed.")

    def test_explain_never_returns_the_unformatted_fallback(self) -> None:
        project = self._project("Explain2", "An explain brief.")
        agent = ProjectAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient(['{"kind": "answer"}']),
        )
        text = agent.explain(
            project, "what happened?", "observation", fallback="FALLBACK"
        )
        self.assertEqual(text, "FALLBACK")
        self.assertNotEqual(text, UNFORMATTED_REPLY)

    def test_narrate_never_returns_the_unformatted_fallback(self) -> None:
        project = self._project("Narrate", "A narrate brief.")
        agent = ProjectAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient(['{"kind": "answer"}']),
        )
        text = agent.narrate(project, "what happened?", "observation")
        self.assertNotIn(UNFORMATTED_REPLY, text)
        self.assertTrue(text.strip())


    def test_narrate_answers_who_carried_the_action_out(self) -> None:
        project = self._project("Narrate action", "A narrate brief.")
        client = ScriptedModelClient(
            [json.dumps({"kind": "answer", "reply": "I cancelled it."})]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)
        answer = agent.narrate(
            project,
            "drop that task",
            "Task T is cancelled.",
            action="runtime:task_cancel",
        )
        self.assertEqual(answer, "I cancelled it.")
        system = client.requests[0][0].content
        self.assertIn("runtime:task_cancel", system)
        self.assertIn(
            "whether the chat agent carried it out itself or handed it",
            system,
        )
        self.assertIn("as it stands after the actions", system)

    def test_a_product_request_is_recorded_as_an_artifact(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        response = {
            "kind": "action",
            "reply": "I recorded the request.",
            "action": "plan",
            "action_args": {
                "goal": "Add a dark theme to the landing page",
            },
            "title": "Add a dark theme",
            "summary": "Support a dark theme on the landing page.",
            "acceptance": ["The theme can be toggled."],
        }
        client = ScriptedModelClient([json.dumps(response)])
        agent = ProjectAgent(self.settings, self.ledger, client)

        result = agent.handle(project, "Please add dark mode.", "@tester")

        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "plan")
        self.assertIsNotNone(result.request)
        assert result.request is not None
        artifact = Path(project["workspace"]) / result.request
        self.assertTrue(artifact.exists())
        text = artifact.read_text(encoding="utf-8")
        self.assertIn("Feature: Add a dark theme", text)
        self.assertIn("The theme can be toggled.", text)
        for heading in (
            "## Document Information",
            "## User Decisions",
            "## Functional Requirements",
            "## Risks",
            "## Revision History",
        ):
            self.assertIn(heading, text)
        self.assertIn("## Overview", text)
        self.assertIn("Support a dark theme on the landing page.", text)
        stages = [event["stage"] for event in self.ledger.events(project["id"])]
        self.assertIn("request", stages)
        self.assertIn("agent", stages)

    def test_the_agent_does_not_choose_a_repository_for_a_plan(self) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Unclear",
            "A multi-repository brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        set_entries(
            layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                },
                {
                    "id": "code",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": ["main"],
                },
            ],
        )
        response = {
            "kind": "action",
            "reply": "I will plan it.",
            "action": "plan",
            "action_args": {
                "goal": "Fix the install guide",
                "summary": "Use plain pip.",
                "requirements": ["Use plain pip"],
                "acceptance": ["The first install command uses pip"],
            },
        }
        client = ScriptedModelClient([json.dumps(response)])
        agent = ProjectAgent(self.settings, self.ledger, client)

        result = agent.handle(project, "Поправь установку", "@tester")

        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "plan")
        self.assertIsNotNone(result.request)
        self.assertIsNone(result.task_id)
        self.assertEqual(len(client.requests), 2)

    def test_a_plan_without_a_goal_is_never_recorded(self) -> None:
        project = self._project("Empty", "A brief.")
        empty = json.dumps(
            {
                "kind": "action",
                "reply": "I will do it.",
                "action": "plan",
                "action_args": {},
            }
        )
        client = ScriptedModelClient([empty] * 4)
        agent = ProjectAgent(self.settings, self.ledger, client)

        result = agent.handle(project, "Сделай что-нибудь", "@tester")

        self.assertEqual(result.kind, "error")
        self.assertIsNone(result.request)
        layout = ProjectLayout.detect(project["workspace"])
        requests = layout.artifact("docs/program/requests")
        self.assertEqual(list(requests.glob("*.md")), [])
        self.assertIn("plan goal", client.requests[2][-1].content)

    def test_a_long_answer_keeps_the_previous_message_in_context(
        self,
    ) -> None:
        project = self._project("Alpha", "An alpha brief.")
        layout = ProjectLayout.detect(project["workspace"])
        append_history(
            layout,
            "user",
            "REPO-DECISION-MARKER: use the code repository",
            session="0",
        )
        append_history(
            layout, "assistant", "x" * 30_000 + "END-OF-ANSWER-MARKER",
            session="0",
        )
        client = ScriptedModelClient(
            [json.dumps({"kind": "answer", "reply": "ok"})]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)

        agent.handle(project, "Add test dependencies", "@tester", session="0")

        prompt = client.requests[1][1].content
        self.assertIn("REPO-DECISION-MARKER", prompt)
        self.assertIn("END-OF-ANSWER-MARKER", prompt)

    def test_the_agent_can_inspect_another_repository(self) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Inspect",
            "A multi-repository brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        set_entries(
            layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                },
                {
                    "id": "code",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": ["main"],
                },
            ],
        )
        code = layout.repo_path("code")
        source = code / "src" / "client.py"
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text(
            "FORGEL-CODE-MARKER = 1\n", encoding="utf-8"
        )
        reading = json.dumps(
            {
                "kind": "action",
                "action": "read_file",
                "action_args": {
                    "path": "src/client.py",
                    "repo_id": "code",
                },
            }
        )
        final = json.dumps(
            {
                "kind": "action",
                "reply": "I will plan the install guide change.",
                "action": "plan",
                "action_args": {
                    "goal": "Install Forgel Code with pip",
                    "title": "Install Forgel Code with pip",
                    "summary": "Use plain pip.",
                    "requirements": ["Use plain pip"],
                    "acceptance": ["The first install command uses pip"],
                },
            }
        )
        client = ScriptedModelClient([reading, final])
        agent = ProjectAgent(self.settings, self.ledger, client)

        result = agent.handle(
            project, "По Forgel Code: замени pipx на pip", "@tester"
        )

        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "plan")
        self.assertIsNotNone(result.request)
        self.assertIn(
            "FORGEL-CODE-MARKER", client.requests[2][-1].content
        )

    def test_a_product_request_becomes_a_plan_action(self) -> None:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Beta",
            "A beta brief.",
            mode="brownfield",
        )
        layout = ProjectLayout.detect(
            self.ledger.get_project(project_id)["workspace"]
        )
        set_entries(
            layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                }
            ],
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        response = {
            "kind": "action",
            "reply": "Planning.",
            "action": "plan",
            "action_args": {
                "goal": "Add dark mode",
                "summary": "Add a dark theme toggle.",
                "product_intent": "A dark mode across the application.",
                "user_experience": "The owner toggles the theme in settings.",
                "roadmap": ["Add the toggle", "Persist the choice"],
                "requirements": ["Add a dark theme toggle"],
                "acceptance": ["The toggle is visible"],
                "constraints": ["standard library only"],
                "assumptions": [
                    "The toggle belongs to the main application"
                ],
            },
            "release_class": "minor",
        }
        agent = ProjectAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient([json.dumps(response)]),
        )
        result = agent.handle(project, "Add dark mode", "@tester")
        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "plan")
        self.assertIsNone(result.task_id)
        assert result.args is not None
        self.assertEqual(result.args["goal"], "Add dark mode")
        self.assertEqual(result.args["release_class"], "minor")
        self.assertEqual(list_tasks(layout), [])
        assert result.request is not None
        request_text = layout.artifact(result.request).read_text(
            encoding="utf-8"
        )
        self.assertIn("## Assumptions", request_text)
        self.assertIn("main application", request_text)
        self.assertIn("## Product Intent", request_text)
        self.assertIn("A dark mode across the application.", request_text)
        self.assertIn(
            "The owner toggles the theme in settings.", request_text
        )
        self.assertIn("## Roadmap", request_text)
        self.assertIn("Persist the choice", request_text)

    def test_a_control_action_is_parsed_and_returned(self) -> None:
        project = self._project("Actions", "A brief.")
        response = {
            "kind": "action",
            "reply": "Planning the milestone.",
            "action": "plan",
            "action_args": {"goal": "Bring it to M1"},
        }
        agent = ProjectAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient([json.dumps(response)]),
        )
        result = agent.handle(project, "доведи до M1", "@tester")
        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "plan")
        assert result.args is not None
        self.assertEqual(result.args["goal"], "Bring it to M1")
        self.assertIsNone(result.task_id)

    def test_an_unknown_action_is_corrected_before_an_answer(self) -> None:
        project = self._project("Actions", "A brief.")
        unknown = {
            "kind": "action",
            "reply": "I cannot change secrets.",
            "action": "secret",
            "action_args": {},
        }
        answer = {"kind": "answer", "reply": "I cannot change secrets."}
        client = ScriptedModelClient(
            [json.dumps(unknown), json.dumps(answer)]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)
        result = agent.handle(project, "set the key", "@tester")
        self.assertEqual(result.kind, "answer")
        self.assertEqual(result.action, "")
        self.assertGreaterEqual(len(client.requests), 3)
        self.assertIn("concrete action", client.requests[-1][-1].content)

    def test_a_bare_action_is_corrected_not_run(self) -> None:
        project = self._project("Actions", "A brief.")
        bare = {"kind": "action", "reply": "I will replan now."}
        real = {
            "kind": "action",
            "reply": "",
            "action": "status",
            "action_args": {},
        }
        client = ScriptedModelClient([json.dumps(bare), json.dumps(real)])
        agent = ProjectAgent(self.settings, self.ledger, client)
        result = agent.handle(project, "replan the release", "@tester")
        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "status")
        self.assertIn("concrete action", client.requests[-1][-1].content)

    def test_non_json_answer_falls_back_to_text(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        client = ScriptedModelClient(["Just a plain answer."])
        agent = ProjectAgent(self.settings, self.ledger, client)

        result = agent.handle(project, "Hello", "@tester")

        self.assertEqual(result.kind, "answer")
        self.assertEqual(result.text, "Just a plain answer.")

    def test_action_without_a_reply_is_not_a_failed_answer(self) -> None:
        answer = parse_answer('{"kind": "action", "action": "status"}')
        self.assertEqual(answer["kind"], "action")
        self.assertEqual(answer["action"], "status")
        self.assertEqual(answer["reply"], "")

    def test_multiple_actions_are_parsed_in_order(self) -> None:
        answer = parse_answer(
            json.dumps(
                {
                    "kind": "actions",
                    "reply": "",
                    "actions": [
                        {"action": "status"},
                        {"action": "plan", "action_args": {"goal": "M1"}},
                    ],
                }
            )
        )
        self.assertEqual(answer["kind"], "actions")
        self.assertEqual(
            [item["action"] for item in answer["actions"]],
            ["status", "plan"],
        )
        self.assertEqual(
            answer["actions"][1]["action_args"], {"goal": "M1"}
        )

    def test_tool_call_markup_is_never_shown_to_the_user(self) -> None:
        markup = (
            "<｜｜DSML｜｜ calls><｜｜DSML｜｜ invoke name=\"action\">"
            "</｜｜DSML｜｜ invoke></｜｜DSML｜｜ calls>"
        )
        answer = parse_answer(markup)
        self.assertEqual(answer["reply"], UNFORMATTED_REPLY)
        self.assertNotIn("DSML", answer["reply"])

    def test_the_agent_retries_after_tool_call_markup(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        markup = (
            "<｜｜DSML｜｜ calls><｜｜DSML｜｜ invoke name=\"action\">"
            "</｜｜DSML｜｜ invoke></｜｜DSML｜｜ calls>"
        )
        client = ScriptedModelClient(
            [
                markup,
                json.dumps(
                    {"kind": "answer", "reply": "Вот план работы."}
                ),
            ]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)
        result = agent.handle(project, "Какой план?", "@tester")
        self.assertEqual(result.text, "Вот план работы.")
        self.assertIn(
            "tool-call markup", client.requests[2][-1].content
        )

    def test_answer_retries_do_not_exhaust_the_research_loop(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        layout = ProjectLayout.detect(project["workspace"])
        repo_id = manifest_entries(layout)[0]["id"]
        repo = layout.repo_path(repo_id)
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "README.md").write_text("marker\n", encoding="utf-8")
        reading = json.dumps(
            {
                "kind": "action",
                "action": "list_files",
                "action_args": {"path": ".", "repo_id": repo_id},
            }
        )
        client = ScriptedModelClient(
            [reading] * 6
            + [
                "<｜｜DSML｜｜ calls>",
                json.dumps(
                    {"kind": "answer", "reply": "After research."}
                ),
            ]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)
        result = agent.handle(project, "Что здесь?", "@tester")
        self.assertEqual(result.text, "After research.")

    def test_a_plan_action_without_a_reply_is_not_a_failed_answer(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "kind": "action",
                        "action": "plan",
                        "action_args": {"goal": "M1"},
                    }
                )
            ]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)
        result = agent.handle(project, "Доведи до M1", "@tester")
        self.assertEqual(result.kind, "action")
        self.assertEqual(result.action, "plan")
        self.assertEqual(result.text, "")

    def test_a_plan_object_is_retried_as_an_answer(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        client = ScriptedModelClient(
            [
                json.dumps({"notes": "plan", "tasks": []}),
                json.dumps(
                    {"kind": "answer", "reply": "План: сначала M0.5."}
                ),
            ]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)
        result = agent.handle(project, "Какой план?", "@tester")
        self.assertEqual(result.text, "План: сначала M0.5.")
        self.assertIn(
            "cannot be shown", client.requests[2][-1].content
        )

    def test_process_tool_results_are_not_replayed(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        layout = ProjectLayout.detect(project["workspace"])
        append_history(
            layout,
            "tool",
            "PROCESS-MARKER",
            "@tester",
            session="s",
            tool="read_file",
            path="docs/program/state.md",
        )
        append_history(
            layout,
            "tool",
            "DOC-MARKER",
            "@tester",
            session="s",
            tool="read_file",
            path="README.md",
        )
        append_history(layout, "user", "hello", "@tester", session="s")
        append_history(
            layout, "assistant", UNFORMATTED_REPLY, "@tester", session="s"
        )
        agent = ProjectAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        history = agent._session_history(layout, "s")
        self.assertNotIn("PROCESS-MARKER", history)
        self.assertNotIn("DOC-MARKER", history)
        self.assertNotIn(UNFORMATTED_REPLY, history)
        rows = load_history(layout)
        self.assertTrue(any(row.get("role") == "tool" for row in rows))

    def test_json_without_a_reply_is_not_dumped(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        agent = ProjectAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient(['{"kind": "answer"}']),
        )

        result = agent.handle(project, "Hello", "@tester")

        self.assertNotIn("{", result.text)
        self.assertNotIn('"kind"', result.text)
        self.assertTrue(result.text.strip())

    def test_broken_json_is_not_dumped(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        agent = ProjectAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient(['{"kind": "answer", broken']),
        )

        result = agent.handle(project, "Hello", "@tester")

        self.assertNotIn("{", result.text)
        self.assertTrue(result.text.strip())

    def test_narration_failure_returns_language_not_the_dump(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        agent = ProjectAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        text = agent.narrate(
            project, "status?", "project: alpha\nlayout: linked"
        )
        self.assertNotIn("project:", text)
        self.assertNotIn("layout:", text)
        self.assertTrue(text.strip())

    def test_research_cannot_read_process_artifacts(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        layout = ProjectLayout.detect(project["workspace"])
        with self.assertRaises(RepoActionError):
            execute_repo_action(
                layout,
                manifest_entries(layout),
                {
                    "action": "read_file",
                    "path": "docs/program/state.md",
                },
            )

    def test_agent_reads_repository_files_before_answering(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        layout = ProjectLayout.detect(project["workspace"])
        repo_id = manifest_entries(layout)[0]["id"]
        repo = layout.repo_path(repo_id)
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "README.md").write_text(
            "PROJECT DOC MARKER\n", encoding="utf-8"
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "kind": "action",
                        "action": "read_file",
                        "action_args": {
                            "path": "README.md",
                            "repo_id": repo_id,
                        },
                    }
                ),
                json.dumps(
                    {"kind": "answer", "reply": "Документ прочитан."}
                ),
            ]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)

        result = agent.handle(project, "Что в README?", "@tester")

        self.assertEqual(result.text, "Документ прочитан.")
        observation = client.requests[2][-1].content
        self.assertIn("PROJECT DOC MARKER", observation)
        turns = load_history(layout)
        self.assertTrue(
            any(
                turn["role"] == "tool"
                and "PROJECT DOC MARKER" in turn["text"]
                for turn in turns
            )
        )

    def test_session_history_keeps_more_than_eight_turns(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        layout = ProjectLayout.detect(project["workspace"])
        for index in range(10):
            append_history(
                layout, "user", f"USER-{index}", session="7"
            )
            append_history(
                layout, "assistant", f"ANSWER-{index}", session="7"
            )
        client = ScriptedModelClient(
            [json.dumps({"kind": "answer", "reply": "ok"})]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)

        agent.handle(project, "next", "@tester", session="7")

        prompt = client.requests[1][1].content
        self.assertIn("USER-0", prompt)
        self.assertIn("USER-9", prompt)

    def test_switching_projects_keeps_separate_sessions(self) -> None:
        first = self._project("First", "First brief.")
        second = self._project("Second", "Second brief.")
        client = ScriptedModelClient(
            [
                json.dumps({"kind": "answer", "reply": "A"}),
                json.dumps({"kind": "answer", "reply": "B"}),
                json.dumps({"kind": "answer", "reply": "A2"}),
            ]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)

        agent.handle(first, "FIRST-MARKER", "@tester", session="7")
        agent.handle(second, "SECOND-MARKER", "@tester", session="7")
        agent.handle(first, "again", "@tester", session="7")

        prompt = client.requests[5][1].content
        self.assertIn("FIRST-MARKER", prompt)
        self.assertNotIn("SECOND-MARKER", prompt)

    def test_older_turns_are_compacted_into_a_session_summary(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        layout = ProjectLayout.detect(project["workspace"])
        for index in range(6):
            append_history(
                layout,
                "user",
                f"old turn {index} " + "x" * 60,
                session="0",
            )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {"kind": "answer", "reply": "SUMMARY-MARKER"}
                ),
                json.dumps({"kind": "answer", "reply": "final"}),
            ]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)
        with patch("forgel.agent.HISTORY_COMPACT_CHARS", 100), patch(
            "forgel.agent.HISTORY_KEEP_TURNS", 2
        ), patch("forgel.agent.HISTORY_RECENT_CHARS", 500):
            agent.handle(project, "next", "@tester", session="0")
        state = load_session_state(layout, "0")
        self.assertEqual(state["summary"], "SUMMARY-MARKER")
        prompt = client.requests[2][1].content
        self.assertIn("SUMMARY-MARKER", prompt)

    def test_agent_cannot_read_outside_the_repository(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        layout = ProjectLayout.detect(project["workspace"])
        repo_id = manifest_entries(layout)[0]["id"]
        repo = layout.repo_path(repo_id)
        repo.mkdir(parents=True, exist_ok=True)
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "kind": "action",
                        "action": "read_file",
                        "action_args": {
                            "path": "../../etc/passwd",
                            "repo_id": repo_id,
                        },
                    }
                ),
                json.dumps(
                    {"kind": "answer", "reply": "Не удалось прочитать."}
                ),
            ]
        )
        agent = ProjectAgent(self.settings, self.ledger, client)

        agent.handle(project, "Прочитай passwd", "@tester")

        observation = client.requests[2][-1].content
        self.assertIn("escapes the repository", observation)
        self.assertNotIn("root:", observation)

    def test_model_failure_is_reported_without_a_crash(self) -> None:
        project = self._project("Alpha", "An alpha brief.")
        agent = ProjectAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        result = agent.handle(project, "Hello", "@tester")
        self.assertEqual(result.kind, "error")
        self.assertIn("Model call failed", result.text)

    def test_a_key_endpoint_failure_reaches_the_message_answer(self) -> None:
        explanation = (
            "the model key and endpoint pair does not work: one of the two "
            "is specified incorrectly; check model.api_key and "
            "models.base_url (address in use: https://example.test/v1). "
            "the endpoint refused the presented credential (HTTP 401)"
        )

        class BrokenPairClient:
            def complete(self, messages, model=None):  # noqa: ANN001
                raise ModelError(explanation)

        project = self._project("Alpha", "An alpha brief.")
        agent = ProjectAgent(
            self.settings, self.ledger, BrokenPairClient()
        )
        with patch("forgel.agent.time.sleep"):
            result = agent.handle(project, "Hello", "@tester")
        self.assertEqual(result.kind, "error")
        self.assertEqual(result.text, explanation)
        self.assertNotIn("Model call failed", result.text)

    def test_a_key_endpoint_failure_is_explained_on_the_native_path(self) -> None:
        explanation = (
            "the model key and endpoint pair does not work: one of the two "
            "is specified incorrectly; check model.api_key and "
            "models.base_url (address in use: https://example.test/v1). "
            "the endpoint refused the presented credential (HTTP 401)"
        )

        class BrokenNativeClient:
            supports_tools = True

            def complete(self, messages, model=None):  # noqa: ANN001
                return json.dumps({"kind": "answer"})

            def complete_with_tools(
                self, messages, tools, model=None
            ):  # noqa: ANN001
                raise ModelError(explanation)

        project = self._project("Alpha", "An alpha brief.")
        agent = ProjectAgent(
            self.settings, self.ledger, BrokenNativeClient()
        )
        with patch("forgel.agent.time.sleep"):
            result = agent.handle(project, "Hello", "@tester")
        self.assertEqual(result.kind, "error")
        self.assertEqual(result.text, explanation)
        self.assertNotIn("Model call failed", result.text)

    def test_context_and_history_do_not_cross_projects(self) -> None:
        alpha = self._project("Alpha Marker", "Alpha brief marker.")
        beta = self._project("Beta Marker", "Beta brief marker.")
        write_text(
            Path(beta["workspace"]) / "program.yaml",
            "project: beta-marker-secret\n",
        )
        append_history(
            ProjectLayout.detect(beta["workspace"]),
            "user",
            "beta conversation marker",
        )
        context = build_context(
            ProjectLayout.detect(alpha["workspace"]), alpha, self.ledger
        )
        self.assertIn("Alpha brief marker.", context)
        self.assertNotIn("Beta brief marker", context)
        self.assertNotIn("beta-marker-secret", context)
        self.assertNotIn("beta conversation marker", context)
        history = load_history(ProjectLayout.detect(alpha["workspace"]))
        self.assertEqual(history, [])

    def test_the_agent_knows_the_running_work_actions(self) -> None:
        for marker in (
            "release_stop",
            "task_cancel",
            "task_respec",
            "Requests about the work in progress",
            "whether you carried it out yourself or handed it to the agent",
            "is answered as not carried out, with the reason",
        ):
            self.assertIn(marker, SYSTEM_PROMPT)

    def test_the_agent_knows_the_release_change_routing_rule(self) -> None:
        for prompt in (SYSTEM_PROMPT, NATIVE_AGENT_SYSTEM_PROMPT):
            normalized = " ".join(prompt.split())
            for marker in (
                "release-change request",
                "task-level request",
                "never to a release replan",
                "leave release_id empty unless the owner names another release",
            ):
                self.assertIn(marker, normalized)
        description = CHAT_ACTION_SPECS["release_replan"][0]
        self.assertIn(
            "not for a request that changes only one task's requirements",
            description,
        )
        self.assertIn("release_replan", SYSTEM_PROMPT)
        self.assertIn("release_replan", NATIVE_AGENT_SYSTEM_PROMPT)

    def test_parse_answer_accepts_the_stop_release_action(self) -> None:
        parsed = parse_answer(
            json.dumps(
                {
                    "kind": "action",
                    "reply": "",
                    "action": "release_stop",
                    "action_args": {"release_id": "r1"},
                }
            )
        )
        self.assertEqual(parsed["action"], "release_stop")

    def test_parse_answer_handles_fenced_json(self) -> None:
        parsed = parse_answer(
            '```json\n{"kind": "answer", "reply": "ok"}\n```'
        )
        self.assertEqual(parsed["kind"], "answer")
        self.assertEqual(parsed["reply"], "ok")


if __name__ == "__main__":
    unittest.main()


class ControlRequestTest(unittest.TestCase):
    def test_a_control_request_is_not_fulfilled_by_status(self) -> None:
        planner_test = AgentTest('test_non_json_answer_falls_back_to_text')
        planner_test.setUp()
        try:
            project = planner_test._project("Actions", "A brief.")
            status = {
                "kind": "action",
                "action": "status",
                "reply": "Everything is fine.",
            }
            replan = {
                "kind": "action",
                "action": "release_replan",
                "reply": "",
                "action_args": {"release_id": "release-1"},
            }
            client = ScriptedModelClient(
                [json.dumps(status), json.dumps(replan)],
                classification="product_request",
            )
            agent = ProjectAgent(
                planner_test.settings, planner_test.ledger, client
            )
            result = agent.handle(project, "Re-plan the release", "@tester")
            self.assertEqual(result.kind, "action")
            self.assertEqual(result.action, "release_replan")
            self.assertIn(
                "not a status question", client.requests[-1][-1].content
            )
        finally:
            planner_test.doCleanups()
