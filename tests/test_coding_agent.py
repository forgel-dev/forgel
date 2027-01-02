from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

from forgel import command_output, git_ops, transcripts
from forgel import settings as settings_store
from forgel.adopt import add_repository, adopt_repository
from forgel.artifacts import write_text
from forgel.coding_agent import (
    SYSTEM_PROMPT,
    AgentError,
    CodingAgent,
    PROMPT_RUN_OBSERVATION,
    _context_page,
    _preserved_evidence,
    _prompt_observation,
    _safe_env,
)
from forgel.config import Settings
from forgel.context_window import PAGE_CHARS, page_text
from forgel.daemon import run_daemon
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import (
    ModelError,
    ModelReply,
    ScriptedModelClient,
    ToolCall,
)
from forgel.model_fit import request_tokens, usable_tokens
from forgel.planner import plan_project
from forgel.project_config import render_project_config
from forgel.repo_tools import read_text_page
from forgel.runtime_model import process_model
from forgel.tasks import (
    create_task,
    get_task,
    recover_running,
    update_task,
)
from tests import github_support, pin_peak_always

REPO_ROOT = Path(__file__).resolve().parents[1]


class _SandboxSession:
    def __init__(self) -> None:
        self.commands: list[list[str]] = []
        self.repo_id = ""
        self.closed = False

    def __enter__(self) -> _SandboxSession:
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.closed = True

    def run(self, command, timeout: float = 120.0):  # type: ignore[no-untyped-def]
        self.commands.append(list(command))
        return 0, "sandbox ok\n"


class _Sandbox:
    def __init__(self) -> None:
        self.session_obj = _SandboxSession()

    def available(self) -> tuple[bool, str]:
        return True, "27.5.1"

    def ensure_image(self, layout, environment, project_id):  # type: ignore[no-untyped-def]
        return "python:3.12-slim"

    def session(self, layout, environment, project_id, repo_id):  # type: ignore[no-untyped-def]
        self.session_obj.repo_id = repo_id
        return self.session_obj


def _run(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, check=True
    )


class CodingAgentTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name)
        self.settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        github_support.isolate_github(self)
        source = self.home / "source"
        source.mkdir()
        (source / "README.md").write_text("source\n", encoding="utf-8")
        _run(source, "init", "-q")
        _run(source, "add", "-A")
        _run(
            source,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "initial",
        )
        origin = self.home / "source-origin.git"
        _run(
            self.home,
            "init",
            "--bare",
            "-q",
            "-b",
            "main",
            str(origin),
        )
        _run(source, "remote", "add", "origin", str(origin))
        adopted = adopt_repository(
            self.settings, self.ledger, str(source), brief="Test project",
            name="coding-agent",
        )
        self.project_id = adopted.project_id
        self.project = self.ledger.get_project(self.project_id)
        assert self.project is not None
        pin_peak_always(self.project["workspace"])
        self.layout = ProjectLayout.detect(self.project["workspace"])
        self.repo = self.layout.repo_path("main")

    def test_run_accepts_repository_scripts_and_tools(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        (self.repo / "install.sh").write_text(
            "#!/bin/sh\nexit 0\n", encoding="utf-8"
        )
        allowed = (
            ["sh", "-n", "install.sh"],
            ["sh", "install.sh", "--resolve"],
            ["bash", "install.sh"],
            ["git", "tag", "--list"],
            ["git", "ls-remote", "origin"],
            ["git", "config", "--get", "user.name"],
            ["rg", "pattern", "."],
            ["tar", "-xf", "archive.tar"],
        )
        for command in allowed:
            self.assertEqual(
                agent._command(command, self.repo), command
            )
        denied = (
            ["sh", "-c", "echo hi"],
            ["sh", "missing.sh"],
            ["sh", "/tmp/script.sh"],
            ["git", "tag", "-d", "v1"],
            ["git", "config", "user.name", "x"],
            ["git", "remote", "add", "origin", "x"],
            ["rm", "-rf", "/tmp/x"],
            ["not-a-real-tool"],
        )
        for command in denied:
            with self.assertRaises(AgentError):
                agent._command(command, self.repo)

    def test_the_forced_finalizer_commits_the_tasks_files(self) -> None:
        task = create_task(
            self.layout, "Finalize me", ["A"], ["B"], repo_id="main"
        )
        update_task(
            self.layout,
            task["id"],
            status="failed",
            result={"files_changed": ["README.md"]},
        )
        (self.repo / "README.md").write_text(
            "changed\n", encoding="utf-8"
        )
        decision = json.dumps(
            {
                "commit": ["README.md"],
                "revert": [],
                "ignore": [],
                "escalate": [],
            }
        )
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([decision])
        )
        result = agent.finalize(
            self.project, task, lambda _m: None
        )
        self.assertEqual(result["committed"], ["README.md"])
        self.assertTrue(result["commit"])
        self.assertEqual(
            subprocess.run(
                [
                    "git", "-C", str(self.repo), "status",
                    "--porcelain", "--", "README.md",
                ],
                capture_output=True,
                text=True,
            ).stdout.strip(),
            "",
        )

    def test_the_forced_finalizer_survives_a_non_utf8_file(self) -> None:
        task = create_task(
            self.layout, "Finalize non-utf8", ["A"], ["B"], repo_id="main"
        )
        update_task(
            self.layout,
            task["id"],
            status="failed",
            result={"files_changed": ["README.md"]},
        )
        (self.repo / "README.md").write_bytes(b"changed \x99 bytes\n")
        decision = json.dumps(
            {
                "commit": ["README.md"],
                "revert": [],
                "ignore": [],
                "escalate": [],
            }
        )
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([decision])
        )
        # The preview of a file that is not valid UTF-8 must not break the
        # finalizer: git output is decoded leniently.
        result = agent.finalize(
            self.project, task, lambda _m: None
        )
        self.assertEqual(result["committed"], ["README.md"])
        self.assertTrue(result["commit"])

    def test_the_release_finalizer_has_no_escalate_outcome(self) -> None:
        task = create_task(
            self.layout, "Finalize release", ["A"], ["B"], repo_id="main"
        )
        update_task(
            self.layout,
            task["id"],
            status="failed",
            result={"files_changed": ["README.md"]},
        )
        (self.repo / "README.md").write_text(
            "unrelated\n", encoding="utf-8"
        )
        escalate = json.dumps(
            {
                "commit": [],
                "revert": [],
                "ignore": [],
                "escalate": [
                    {"path": "README.md", "reason": "separate change"}
                ],
            }
        )
        revert = json.dumps(
            {
                "commit": [],
                "revert": ["README.md"],
                "ignore": [],
            }
        )
        agent = CodingAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient([escalate, revert]),
        )
        result = agent.finalize(
            self.project,
            task,
            lambda _m: None,
            allow_escalate=False,
        )
        self.assertEqual(result["reverted"], ["README.md"])
        self.assertEqual(result["escalated"], [])
        self.assertEqual(
            subprocess.run(
                [
                    "git", "-C", str(self.repo), "status",
                    "--porcelain", "--", "README.md",
                ],
                capture_output=True,
                text=True,
            ).stdout.strip(),
            "",
        )

    def test_the_release_finalizer_decides_control_files(self) -> None:
        task = create_task(
            self.layout, "Finalize release", ["A"], ["B"], repo_id="main"
        )
        update_task(
            self.layout,
            task["id"],
            status="failed",
            result={"files_changed": []},
        )
        foreign = self.layout.artifact(
            "docs/program/tasks/foreign-record.json"
        )
        write_text(foreign, "{}\n")
        decision = json.dumps(
            {
                "commit": git_ops.status_paths(self.repo),
                "revert": [],
                "ignore": [],
            }
        )
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([decision])
        )
        result = agent.finalize(
            self.project,
            task,
            lambda _m: None,
            allow_escalate=False,
            allow_control=True,
        )
        self.assertIn(
            "docs/program/tasks/foreign-record.json",
            result["committed"],
        )
        self.assertEqual(
            subprocess.run(
                [
                    "git", "-C", str(self.repo), "status",
                    "--porcelain", "--",
                    "docs/program/tasks/foreign-record.json",
                ],
                capture_output=True,
                text=True,
            ).stdout.strip(),
            "",
        )

    def test_the_forced_finalizer_escalates_an_unrelated_file(self) -> None:
        task = create_task(
            self.layout, "Finalize me", ["A"], ["B"], repo_id="main"
        )
        update_task(
            self.layout,
            task["id"],
            status="failed",
            result={"files_changed": ["README.md"]},
        )
        (self.repo / "README.md").write_text(
            "unrelated\n", encoding="utf-8"
        )
        decision = json.dumps(
            {
                "commit": [],
                "revert": [],
                "ignore": [],
                "escalate": [
                    {"path": "README.md", "reason": "unrelated"}
                ],
            }
        )
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([decision])
        )
        result = agent.finalize(
            self.project, task, lambda _m: None
        )
        self.assertEqual(
            [item["path"] for item in result["escalated"]],
            ["README.md"],
        )
        self.assertTrue(
            self.layout.artifact(
                f"docs/program/escalations/{task['id']}.md"
            ).exists()
        )

    def test_the_coder_prompt_requires_real_e2e(self) -> None:
        self.assertIn("real UI", SYSTEM_PROMPT)
        self.assertIn("real local services and databases", SYSTEM_PROMPT)
        self.assertIn("fake screen", SYSTEM_PROMPT)
        self.assertIn("recorded transcript", SYSTEM_PROMPT)

    def test_a_reply_may_carry_several_actions(self) -> None:
        self.assertIn("one or more JSON action objects", SYSTEM_PROMPT)
        task = self._task()
        client = ScriptedModelClient(
            [
                "\n".join(
                    [
                        json.dumps(
                            {
                                "action": "write_file",
                                "path": "a.txt",
                                "content": "a",
                            }
                        ),
                        json.dumps(
                            {
                                "action": "write_file",
                                "path": "b.txt",
                                "content": "b",
                            }
                        ),
                        json.dumps(
                            {
                                "action": "done",
                                "summary": "wrote both files",
                                "files": ["a.txt", "b.txt"],
                                "test_command": [],
                            }
                        ),
                    ]
                )
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _message: None)
        self.assertEqual(result.status, "done", result.summary)
        self.assertTrue((self.repo / "a.txt").exists())
        self.assertTrue((self.repo / "b.txt").exists())

    def test_a_progress_checkpoint_can_continue_the_same_attempt(self) -> None:
        with patch("forgel.coding_agent.STEP_CHECKPOINT", 2):
            task = self._task()
            client = ScriptedModelClient(
                [
                    json.dumps(
                        {
                            "action": "write_file",
                            "path": "a.txt",
                            "content": "a",
                        }
                    ),
                    json.dumps(
                        {"operation": "continue", "reason": "healthy"}
                    ),
                    json.dumps(
                        {
                            "action": "write_file",
                            "path": "b.txt",
                            "content": "b",
                        }
                    ),
                    json.dumps(
                        {
                            "action": "write_file",
                            "path": "c.txt",
                            "content": "c",
                        }
                    ),
                    json.dumps(
                        {"operation": "continue", "reason": "still healthy"}
                    ),
                    json.dumps(
                        {
                            "action": "done",
                            "summary": "wrote the files",
                            "files": ["a.txt", "b.txt", "c.txt"],
                            "test_command": [],
                        }
                    ),
                ]
            )
            result = CodingAgent(
                self.settings, self.ledger, client
            ).run(self.project, task, log=lambda _message: None)
        self.assertEqual(result.status, "done", result.summary)
        self.assertTrue((self.repo / "a.txt").exists())
        self.assertTrue((self.repo / "b.txt").exists())
        self.assertTrue((self.repo / "c.txt").exists())
        checkpoints = []
        for event in self.ledger.events(self.project["id"]):
            if event["stage"] != "controller":
                continue
            payload = event.get("payload") or "{}"
            if isinstance(payload, str):
                payload = json.loads(payload)
            if payload.get("stage") == "task_progress":
                checkpoints.append(event)
        self.assertEqual(len(checkpoints), 2)
        controller_prompts = [
            " ".join(message.content for message in request)
            for request in client.requests
            if any(
                "Stage: task_progress" in message.content
                for message in request
            )
        ]
        self.assertEqual(len(controller_prompts), 2)
        for prompt in controller_prompts:
            self.assertIn("workspace", prompt)
            self.assertIn("last_failing", prompt)
            self.assertIn("recent_transcript", prompt)
            self.assertIn("attempt_history", prompt)

    def test_a_progress_checkpoint_can_finish_the_task(self) -> None:
        task = create_task(
            self.layout,
            "Finish demo",
            ["Do the work"],
            ["It is done"],
            repo_id="main",
        )
        with patch("forgel.coding_agent.STEP_CHECKPOINT", 1):
            client = ScriptedModelClient(
                [
                    json.dumps(
                        {
                            "operation": "finish",
                            "reason": "the tests pass",
                        }
                    )
                ]
            )
            result = CodingAgent(
                self.settings, self.ledger, client
            ).run(self.project, task, log=lambda _message: None)
        self.assertEqual(result.status, "done", result.summary)
        self.assertIn("the tests pass", result.summary)
        self.assertEqual(len(client.requests), 1)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "done")

    def test_a_progress_checkpoint_hands_the_attempt_over(self) -> None:
        with patch("forgel.coding_agent.STEP_CHECKPOINT", 1):
            task = self._task()
            client = ScriptedModelClient(
                [
                    json.dumps(
                        {
                            "operation": "cancel",
                            "reason": "no progress",
                        }
                    )
                ]
            )
            result = CodingAgent(
                self.settings, self.ledger, client
            ).run(self.project, task, log=lambda _message: None)
        self.assertEqual(result.status, "running")
        self.assertEqual(result.control["operation"], "cancel")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "pending")

    def test_a_progress_checkpoint_without_an_answer_fails_the_attempt(
        self,
    ) -> None:
        with patch("forgel.coding_agent.STEP_CHECKPOINT", 1):
            task = self._task()
            client = ScriptedModelClient(["I cannot decide."])
            result = CodingAgent(
                self.settings, self.ledger, client
            ).run(self.project, task, log=lambda _message: None)
        self.assertEqual(result.status, "failed", result.summary)
        self.assertIn("progress checkpoint", result.summary)
        self.assertIn("no answer could be obtained", result.summary)
        # The decision that could not be answered is asked once: the attempt
        # ends with its failure instead of repeating the same request.
        self.assertEqual(len(client.requests), 1)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "failed")
        failure = (stored.get("result") or {}).get("failure") or {}
        self.assertEqual(failure.get("kind"), "infrastructure")
        self.assertIn(
            "no answer could be obtained", str(failure.get("message"))
        )

    def test_a_key_endpoint_failure_reaches_the_task_outcome(self) -> None:
        explanation = (
            "the model key and endpoint pair does not work: one of the two "
            "is specified incorrectly; check model.api_key and "
            "models.base_url (address in use: https://example.test/v1). "
            "the endpoint refused the presented credential (HTTP 401)"
        )

        class BrokenPairClient:
            def complete(self, messages, model=None):  # noqa: ANN001
                raise ModelError(explanation)

        task = self._task()
        result = CodingAgent(
            self.settings, self.ledger, BrokenPairClient()
        ).run(self.project, task, log=lambda _message: None)
        self.assertEqual(result.status, "failed", result.summary)
        self.assertIn("model key and endpoint pair does not work", result.summary)
        self.assertIn("model.api_key", result.summary)
        self.assertIn("models.base_url", result.summary)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        failure = (stored.get("result") or {}).get("failure") or {}
        self.assertIn(
            "model key and endpoint pair does not work",
            str(failure.get("message")),
        )
        self.assertIn(
            "models.base_url", str(failure.get("message"))
        )

    def test_a_refused_progress_decision_leaves_the_task_unchanged(
        self,
    ) -> None:
        task = self._task()
        update_task(self.layout, task["id"], status="running")
        before = get_task(self.layout, task["id"])
        assert before is not None
        events = list(self.ledger.events(self.project["id"]))
        logs: list[str] = []
        client = ScriptedModelClient(
            [json.dumps({"operation": "accept", "reason": "the task is done"})]
        )
        decision = CodingAgent(
            self.settings, self.ledger, client
        )._progress_checkpoint(
            self.layout,
            self.project,
            before,
            "main",
            self.repo,
            1,
            0,
            [],
            [],
            [],
            0,
            None,
            logs.append,
        )
        self.assertIsNone(decision)
        after = get_task(self.layout, task["id"])
        assert after is not None
        self.assertEqual(after, before)
        self.assertEqual(list(self.ledger.events(self.project["id"])), events)
        self.assertTrue(
            any("accept" in line and "refused" in line for line in logs),
            logs,
        )

    def test_a_refused_progress_operation_changes_nothing_and_continues(
        self,
    ) -> None:
        task = create_task(
            self.layout,
            "Finish demo",
            ["Do the work"],
            ["It is done"],
            repo_id="main",
        )
        with patch("forgel.coding_agent.STEP_CHECKPOINT", 1):
            client = ScriptedModelClient(
                [
                    json.dumps(
                        {"operation": "accept", "reason": "the task is done"}
                    ),
                    json.dumps(
                        {
                            "action": "write_file",
                            "path": "a.txt",
                            "content": "a",
                        }
                    ),
                    json.dumps(
                        {"operation": "finish", "reason": "the work is done"}
                    ),
                ]
            )
            logs: list[str] = []
            result = CodingAgent(
                self.settings, self.ledger, client
            ).run(self.project, task, log=logs.append)
        self.assertEqual(result.status, "done", result.summary)
        self.assertIn("the work is done", result.summary)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "done")
        self.assertEqual((stored.get("result") or {}).get("failure"), {})
        decisions = []
        for event in self.ledger.events(self.project["id"]):
            if str(event.get("stage")) != "controller":
                continue
            payload = event.get("payload") or "{}"
            if isinstance(payload, str):
                payload = json.loads(payload)
            decisions.append(str((payload or {}).get("operation") or ""))
        self.assertEqual(decisions, ["finish"])
        self.assertTrue(
            any("accept" in line and "refused" in line for line in logs),
            logs,
        )
        self.assertTrue((self.repo / "a.txt").exists())

    def test_the_coding_agent_receives_the_process_and_handoffs(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        process = process_model(
            self.layout, self.project, role="coding agent"
        )
        prompt = agent._task_prompt(
            self.layout, self._task(), "main", self.repo, process
        )
        self.assertIn("You are the coding agent.", prompt)
        self.assertIn("Control handoffs:", prompt)
        self.assertIn("you hand control to completion step", prompt)

    def test_an_edit_returns_the_new_sha_for_the_next_edit(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        path = self.repo / "a.txt"
        path.write_text("one two\n", encoding="utf-8")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()[:16]
        observation, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "edit_file",
                "path": "a.txt",
                "old": "one",
                "new": "three",
                "expected_sha256": digest,
            },
            set(),
        )
        self.assertIn("sha256:", observation)
        new_sha = observation.rsplit("sha256:", 1)[1].strip()
        second, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "edit_file",
                "path": "a.txt",
                "old": "two",
                "new": "four",
                "expected_sha256": new_sha,
            },
            set(),
        )
        self.assertIn("edited a.txt", second)
        self.assertEqual(
            path.read_text(encoding="utf-8"), "three four\n"
        )

    def test_an_edit_can_use_the_sha_the_runtime_remembers(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        path = self.repo / "a.txt"
        path.write_text("one two\n", encoding="utf-8")
        agent._execute(
            self.layout,
            self.repo,
            {"action": "read_file", "path": "a.txt"},
            set(),
        )
        observation, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "edit_file",
                "path": "a.txt",
                "old": "one",
                "new": "three",
            },
            set(),
        )
        self.assertIn("edited a.txt", observation)
        self.assertEqual(
            path.read_text(encoding="utf-8"), "three two\n"
        )

    def test_an_external_change_conflicts_with_the_remembered_sha(
        self,
    ) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        path = self.repo / "a.txt"
        path.write_text("one two\n", encoding="utf-8")
        agent._execute(
            self.layout,
            self.repo,
            {"action": "read_file", "path": "a.txt"},
            set(),
        )
        path.write_text("someone else changed this\n", encoding="utf-8")
        observation, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "edit_file",
                "path": "a.txt",
                "old": "one",
                "new": "three",
            },
            set(),
        )
        self.assertIn("conflict", observation)
        self.assertEqual(
            path.read_text(encoding="utf-8"),
            "someone else changed this\n",
        )

    def test_write_file_on_an_existing_file_needs_a_read(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        path = self.repo / "existing.txt"
        path.write_text("old\n", encoding="utf-8")
        refused, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "write_file",
                "path": "existing.txt",
                "content": "new\n",
            },
            set(),
        )
        self.assertIn("needs expected_sha256", refused)
        self.assertEqual(path.read_text(encoding="utf-8"), "old\n")
        agent._execute(
            self.layout,
            self.repo,
            {"action": "read_file", "path": "existing.txt"},
            set(),
        )
        written, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "write_file",
                "path": "existing.txt",
                "content": "new\n",
            },
            set(),
        )
        self.assertIn("wrote", written)
        self.assertEqual(path.read_text(encoding="utf-8"), "new\n")

    def test_write_file_accepts_a_large_file(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        content = "x" * 250_000 + "\nTAIL\n"
        written, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "write_file",
                "path": "big.py",
                "content": content,
            },
            set(),
        )
        self.assertIn("wrote", written)
        self.assertEqual(
            (self.repo / "big.py").read_text(encoding="utf-8"), content
        )

    def test_a_write_is_accepted_at_any_size(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        content = "y" * 1_500_000 + "\n"
        written, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "write_file",
                "path": "huge.txt",
                "content": content,
            },
            set(),
        )
        self.assertIn(f"wrote {len(content.encode('utf-8'))} bytes", written)
        self.assertEqual(
            (self.repo / "huge.txt").read_text(encoding="utf-8"), content
        )

    def test_a_write_that_cannot_be_applied_fails_and_says_why(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        (self.repo / "adir").mkdir()
        written, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "write_file", "path": "adir", "content": "x"},
            set(),
        )
        self.assertTrue(written.startswith("error: "), written)
        self.assertTrue((self.repo / "adir").is_dir())

    def test_write_file_conflicts_on_an_external_change(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        path = self.repo / "existing.txt"
        path.write_text("old\n", encoding="utf-8")
        agent._execute(
            self.layout,
            self.repo,
            {"action": "read_file", "path": "existing.txt"},
            set(),
        )
        path.write_text("changed outside\n", encoding="utf-8")
        refused, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "write_file",
                "path": "existing.txt",
                "content": "new\n",
            },
            set(),
        )
        self.assertIn("conflict", refused)
        self.assertEqual(
            path.read_text(encoding="utf-8"), "changed outside\n"
        )

    def test_read_files_reads_several_files_in_one_action(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        (self.repo / "a.txt").write_text("AAA\n", encoding="utf-8")
        (self.repo / "b.txt").write_text("BBB\n", encoding="utf-8")
        observation, command = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "read_files",
                "files": ["a.txt", {"path": "b.txt", "limit": 10}],
            },
            set(),
        )
        self.assertIsNone(command)
        self.assertIn("AAA", observation)
        self.assertIn("BBB", observation)
        self.assertIn("sha256:", observation)

    def test_the_prompt_asks_for_batched_reads(self) -> None:
        self.assertIn("read_files", SYSTEM_PROMPT)
        self.assertIn("one turn", SYSTEM_PROMPT)
        self.assertIn('"reason"', SYSTEM_PROMPT)
        self.assertIn("completion step", SYSTEM_PROMPT)

    def test_an_action_reason_is_recorded(self) -> None:
        task = create_task(
            self.layout,
            "Reason demo",
            ["Do it"],
            ["It is done"],
            repo_id="main",
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "a.txt",
                        "content": "x",
                        "reason": "create the fixture",
                    }
                ),
                json.dumps(
                    {
                        "action": "done",
                        "summary": "done",
                        "files": ["a.txt"],
                        "test_command": [],
                    }
                ),
            ]
        )
        logs: list[str] = []
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=logs.append)
        self.assertEqual(result.status, "done", result.summary)
        self.assertTrue(
            any("create the fixture" in line for line in logs)
        )
        transcript = transcripts.transcript_path(
            self.layout, task['id']
        )
        entries = [
            json.loads(line)
            for line in transcript.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        self.assertTrue(
            any(
                entry.get("reason") == "create the fixture"
                for entry in entries
            )
        )

    def test_a_long_action_reason_is_marked_where_it_is_recorded(
        self,
    ) -> None:
        task = create_task(
            self.layout,
            "Long reason",
            ["Do it"],
            ["It is done"],
            repo_id="main",
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "a.txt",
                        "content": "x",
                        "reason": "r" * 500,
                    }
                ),
                json.dumps(
                    {
                        "action": "done",
                        "summary": "done",
                        "files": ["a.txt"],
                        "test_command": [],
                    }
                ),
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        transcript = transcripts.transcript_path(
            self.layout, task['id']
        )
        reasons = [
            json.loads(line).get("reason")
            for line in transcript.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        self.assertTrue(
            any(
                reason and "reason truncated" in reason
                for reason in reasons
            ),
            reasons,
        )

    def test_output_caps_keep_the_failure_summary(self) -> None:
        from forgel.coding_agent import _cap_output

        text = "HEAD" + ("x" * 200) + "TAIL-SUMMARY"
        capped = _cap_output(text, 60, 30)
        self.assertIn("TAIL-SUMMARY", capped)
        self.assertIn("HEAD", capped)

    def test_a_command_output_is_delivered_whole(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        action = {
            "action": "run",
            "command": [
                sys.executable,
                "-c",
                "import sys; sys.stdout.write("
                "'BEGIN-MARKER-' + 'z' * 300000 + '-TAIL-MARKER')",
            ],
        }
        first, command = agent._execute(self.layout, self.repo, action, set())
        second, _ = agent._execute(self.layout, self.repo, action, set())
        self.assertEqual(first, second)
        self.assertEqual(command["exit_code"], 0)
        self.assertTrue(first.startswith("exit code 0\nBEGIN-MARKER-"))
        self.assertTrue(first.endswith("-TAIL-MARKER"))
        self.assertNotIn("truncated", first)

    def test_a_failed_command_keeps_its_complete_output_in_the_project(
        self,
    ) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        action = {
            "action": "run",
            "command": [
                sys.executable,
                "-c",
                "import sys; sys.stdout.write("
                "'BEGIN-MARKER-' + 'z' * 300000 + '-TAIL-MARKER'); "
                "sys.exit(3)",
            ],
        }
        observation, command = agent._execute(
            self.layout, self.repo, action, set()
        )
        self.assertEqual(command["exit_code"], 3)
        self.assertTrue(observation.endswith("-TAIL-MARKER"))
        store = command_output.CommandOutputStore.for_layout(self.layout)
        artifact = store.latest()
        self.assertIsNotNone(artifact)
        assert artifact is not None
        kept = store.read(artifact)
        self.assertTrue(kept.startswith("BEGIN-MARKER-"))
        self.assertTrue(kept.endswith("-TAIL-MARKER"))
        self.assertIn(
            "-TAIL-MARKER", store.page(artifact, store.pages(artifact))
        )

    def test_a_successful_long_command_is_kept_in_the_project(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        action = {
            "action": "run",
            "command": [
                sys.executable,
                "-c",
                "import sys; sys.stdout.write("
                "'BEGIN-MARKER-' + 'z' * 300000 + '-MIDDLE-MARKER-' "
                "+ 'w' * 5000 + '-TAIL-MARKER')",
            ],
        }
        observation, command = agent._execute(
            self.layout, self.repo, action, set()
        )
        self.assertEqual(command["exit_code"], 0)
        self.assertIn("-MIDDLE-MARKER-", observation)
        self.assertTrue(observation.endswith("-TAIL-MARKER"))
        store = command_output.CommandOutputStore.for_layout(self.layout)
        artifact = store.latest()
        self.assertIsNotNone(artifact)
        assert artifact is not None
        kept = store.read(artifact)
        self.assertTrue(kept.startswith("BEGIN-MARKER-"))
        self.assertIn("-MIDDLE-MARKER-", kept)
        self.assertTrue(kept.endswith("-TAIL-MARKER"))
        self.assertIn(
            "-TAIL-MARKER", store.page(artifact, store.pages(artifact))
        )

    def test_search_reads_a_nested_repository(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        nested = self.repo / "vendor"
        nested.mkdir()
        _run(nested, "init", "-q")
        (nested / "tool.sh").write_text(
            "#!/bin/sh\necho needle\n", encoding="utf-8"
        )
        found = agent._search(
            self.layout,
            self.repo.resolve(),
            {
                "action": "search_files",
                "pattern": "needle",
                "path": "vendor/tool.sh",
            },
        )
        self.assertIn("needle", found)

    def _task(self):
        return create_task(
            self.layout,
            "Add a calculator",
            ["Expose add(a, b)", "Write tests"],
            ["python -m unittest passes"],
            constraints=["stdlib only"],
            repo_id="main",
            test_command=[
                sys.executable,
                "-m",
                "unittest",
                "discover",
                "-s",
                "tests",
            ],
        )

    def _responses(self) -> list[str]:
        return [
            json.dumps(
                {
                    "action": "write_file",
                    "path": "calc.py",
                    "content": "def add(a, b):\n    return a + b\n",
                }
            ),
            json.dumps(
                {
                    "action": "write_file",
                    "path": "tests/test_calc.py",
                    "content": (
                        "import unittest\n"
                        "from calc import add\n\n"
                        "class CalcTest(unittest.TestCase):\n"
                        "    def test_add(self):\n"
                        "        self.assertEqual(add(2, 3), 5)\n"
                    ),
                }
            ),
            json.dumps(
                {
                    "action": "run",
                    "command": [
                        sys.executable,
                        "-m",
                        "unittest",
                        "discover",
                        "-s",
                        "tests",
                    ],
                }
            ),
            json.dumps(
                {
                    "action": "done",
                    "summary": "added add and tests",
                    "assumptions": ["The calculator is a plain module"],
                }
            ),
            json.dumps({"commit": ["calc.py", "tests/test_calc.py", ".gitignore"], "revert": [], "ignore": [], "escalate": []}),
        ]

    def test_bash_runs_in_the_sandbox_with_a_shell(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        calls: list[list[str]] = []

        class Runner:
            def run(self, command):
                calls.append(list(command))
                return 0, "ok"

        observation, command = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "bash",
                "command": "python -m unittest 2>&1 | tail -3",
            },
            set(),
            Runner(),
        )
        self.assertIn("exit code 0", observation)
        self.assertEqual(
            calls[0],
            ["sh", "-c", "python -m unittest 2>&1 | tail -3"],
        )
        assert command is not None
        self.assertEqual(
            command["command"],
            ["sh", "-c", "python -m unittest 2>&1 | tail -3"],
        )
        no_runner, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "bash", "command": "echo hi"},
            set(),
        )
        self.assertIn("project sandbox", no_runner)
        git_write, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "bash", "command": "git commit -m x"},
            set(),
            Runner(),
        )
        self.assertIn("git history", git_write)

    def test_agent_uses_native_tools_when_the_model_supports_them(
        self,
    ) -> None:
        task = self._task()

        class ToolClient:
            supports_tools = True

            def __init__(self) -> None:
                self.requests: list[list[object]] = []
                self.last_usage = None
                self._calls = [
                    ModelReply("I am done.", ()),
                    ModelReply(
                        "",
                        (
                            ToolCall(
                                "a",
                                "write_file",
                                json.dumps(
                                    {
                                        "path": "calc.py",
                                        "content": (
                                            "def add(a, b):\n"
                                            "    return a + b\n"
                                        ),
                                    }
                                ),
                            ),
                        ),
                    ),
                    ModelReply(
                        "",
                        (
                            ToolCall(
                                "b",
                                "write_file",
                                json.dumps(
                                    {
                                        "path": "tests/test_calc.py",
                                        "content": (
                                            "import unittest\n"
                                            "from calc import add\n\n"
                                            "class CalcTest(unittest.TestCase):\n"
                                            "    def test_add(self):\n"
                                            "        self.assertEqual(add(2, 3), 5)\n"
                                        ),
                                    }
                                ),
                            ),
                        ),
                    ),
                    ModelReply(
                        "",
                        (
                            ToolCall(
                                "c",
                                "run",
                                json.dumps(
                                    {
                                        "command": [
                                            sys.executable,
                                            "-m",
                                            "unittest",
                                            "discover",
                                            "-s",
                                            "tests",
                                        ]
                                    }
                                ),
                            ),
                        ),
                    ),
                    ModelReply(
                        "",
                        (
                            ToolCall(
                                "d",
                                "done",
                                json.dumps(
                                    {
                                        "summary": "added add and tests",
                                        "files": [
                                            "calc.py",
                                            "tests/test_calc.py",
                                        ],
                                        "assumptions": [
                                            "The calculator is a plain module"
                                        ],
                                    }
                                ),
                            ),
                        ),
                    ),
                ]

            def complete(self, messages, model=None):
                return json.dumps(
                    {
                        "commit": [
                            "calc.py",
                            "tests/test_calc.py",
                            ".gitignore",
                        ],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                )

            def complete_with_tools(self, messages, tools, model=None):
                self.requests.append(list(messages))
                if not self._calls:
                    raise AssertionError("no native reply left")
                return self._calls.pop(0)

        client = ToolClient()
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        self.assertTrue((self.repo / "calc.py").exists())
        self.assertTrue((self.repo / "tests/test_calc.py").exists())
        self.assertTrue(
            any(
                getattr(message, "role", "") == "user"
                and "Use the provided tools"
                in str(getattr(message, "content", ""))
                for message in client.requests[1]
            )
        )
        self.assertTrue(
            any(
                getattr(message, "role", "") == "tool"
                for message in client.requests[2]
            )
        )
        self.assertTrue(
            any(
                getattr(message, "tool_calls", ())
                for message in client.requests[2]
            )
        )

    def test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn(
        self,
    ) -> None:
        """A respec in flight lands after the turn's tool results."""
        task = create_task(
            self.layout,
            "Change a note",
            ["Old requirement"],
            ["Old acceptance"],
            repo_id="main",
            test_command=[],
        )
        state = {"rewritten": False}

        class ToolClient:
            supports_tools = True

            def __init__(self) -> None:
                self.requests: list[list[object]] = []
                self.last_usage = None
                self._calls = [
                    ModelReply(
                        "",
                        (
                            ToolCall(
                                "a",
                                "list_files",
                                json.dumps({"path": "."}),
                            ),
                            ToolCall(
                                "b",
                                "read_file",
                                json.dumps({"path": "README.md"}),
                            ),
                        ),
                    ),
                    ModelReply(
                        "",
                        (
                            ToolCall(
                                "c",
                                "done",
                                json.dumps({"summary": "finished"}),
                            ),
                        ),
                    ),
                ]

            def complete(self, messages, model=None):
                return json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                )

            def complete_with_tools(self, messages, tools, model=None):
                self.requests.append(list(messages))
                if not self._calls:
                    raise AssertionError("no native reply left")
                return self._calls.pop(0)

        client = ToolClient()
        agent = CodingAgent(self.settings, self.ledger, client)
        execute = agent._execute

        def respec_during_first_call(*args, **kwargs):
            observation = execute(*args, **kwargs)
            action = args[2] if len(args) > 2 else kwargs.get("action")
            if (
                not state["rewritten"]
                and str(action.get("action")) == "list_files"
            ):
                state["rewritten"] = True
                update_task(
                    self.layout,
                    str(task["id"]),
                    requirements=["New requirement"],
                    acceptance=["New acceptance"],
                )
            return observation

        with patch.object(
            agent,
            "_execute",
            side_effect=respec_during_first_call,
        ):
            result = agent.run(self.project, task, log=lambda _m: None)

        self.assertEqual(result.status, "done", result.summary)
        self.assertTrue(state["rewritten"])
        self.assertEqual(len(client.requests), 2)
        before, after = client.requests
        self.assertFalse(
            any(
                getattr(message, "role", "") == "user"
                and "no longer govern" in str(getattr(message, "content", ""))
                for message in before
            )
        )
        calls_index = next(
            index
            for index, message in enumerate(after)
            if getattr(message, "tool_calls", ())
        )
        calls = after[calls_index]
        ids = [call.id for call in calls.tool_calls]
        self.assertEqual(ids, ["a", "b"])
        # The assistant tool_calls message is immediately followed by all
        # of its tool results.
        results = after[calls_index + 1 : calls_index + 3]
        self.assertEqual(
            [getattr(message, "role", "") for message in results],
            ["tool", "tool"],
        )
        self.assertEqual(
            [message.tool_call_id for message in results],
            ids,
        )
        # The replaced requirements reach the session only after the whole
        # turn has been recorded and before the next model call.
        update = after[calls_index + 3]
        self.assertEqual(getattr(update, "role", ""), "user")
        text = str(getattr(update, "content", ""))
        self.assertIn("no longer govern", text)
        self.assertIn("New requirement", text)
        self.assertIn("New acceptance", text)
        self.assertNotIn("Old requirement", text)
        transcript = transcripts.transcript_path(
            self.layout, task['id']
        )
        entries = [
            json.loads(line)
            for line in transcript.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        self.assertEqual(
            [entry["action"] for entry in entries],
            ["list_files", "read_file"],
        )

    def test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite(
        self,
    ) -> None:
        task = create_task(
            self.layout,
            "Finish a note",
            ["Old requirement"],
            ["Old acceptance"],
            repo_id="main",
            test_command=[],
        )
        state = {"rewritten": False}

        class ToolClient:
            supports_tools = True

            def __init__(self) -> None:
                self.requests: list[list[object]] = []
                self.last_usage = None
                self._calls = [
                    ModelReply(
                        "",
                        (
                            ToolCall(
                                "a",
                                "list_files",
                                json.dumps({"path": "."}),
                            ),
                            ToolCall(
                                "b",
                                "done",
                                json.dumps({"summary": "finished"}),
                            ),
                        ),
                    ),
                ]

            def complete(self, messages, model=None):
                return json.dumps(
                    {
                        "commit": [],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                )

            def complete_with_tools(self, messages, tools, model=None):
                self.requests.append(list(messages))
                if not self._calls:
                    raise AssertionError("no native reply left")
                return self._calls.pop(0)

        client = ToolClient()
        agent = CodingAgent(self.settings, self.ledger, client)
        execute = agent._execute

        def respec_during_first_call(*args, **kwargs):
            observation = execute(*args, **kwargs)
            action = args[2] if len(args) > 2 else kwargs.get("action")
            if (
                not state["rewritten"]
                and str(action.get("action")) == "list_files"
            ):
                state["rewritten"] = True
                update_task(
                    self.layout,
                    str(task["id"]),
                    requirements=["New requirement"],
                    acceptance=["New acceptance"],
                )
            return observation

        with patch.object(
            agent,
            "_execute",
            side_effect=respec_during_first_call,
        ):
            result = agent.run(self.project, task, log=lambda _m: None)

        self.assertEqual(result.status, "done", result.summary)
        self.assertTrue(state["rewritten"])
        # The turn ended in completion, so no further model call received the
        # conversation and the requirements update never split the turn.
        self.assertEqual(len(client.requests), 1)
        self.assertFalse(
            any(
                getattr(message, "role", "") == "user"
                and "no longer govern" in str(getattr(message, "content", ""))
                for message in client.requests[0]
            )
        )
        transcript = transcripts.transcript_path(
            self.layout, task['id']
        )
        entries = [
            json.loads(line)
            for line in transcript.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        self.assertEqual(
            [entry["action"] for entry in entries],
            ["list_files"],
        )
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["requirements"], ["New requirement"])
        self.assertEqual(stored["acceptance"], ["New acceptance"])

    def test_the_task_prompt_includes_the_carry_over(self) -> None:
        task = self._task()
        task = update_task(
            self.layout,
            str(task["id"]),
            carry_over={
                "from_tasks": ["old"],
                "files": ["carry.py"],
                "spec": "OLD-SPEC",
                "state": "OLD-STATE",
                "diff": "OLD-DIFF",
            },
        )
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        prompt = agent._task_prompt(
            self.layout, task, "main", self.repo
        )
        self.assertIn("Carry-over", prompt)
        self.assertIn("OLD-SPEC", prompt)
        self.assertIn("OLD-STATE", prompt)
        self.assertIn("OLD-DIFF", prompt)
        self.assertIn("carry.py", prompt)

    def test_a_huge_carry_over_reaches_the_first_answer_inside_the_window(
        self,
    ) -> None:
        task = self._task()
        record = {
            "from_tasks": ["old-task", "older-task"],
            "files": ["calc.py", "tests/test_calc.py"],
            "spec": "SPEC-BEGIN\n"
            + ("Earlier requirement text.\n" * 60_000)
            + "SPEC-END\n",
            "state": (
                "# Session State: the superseded work\n\n"
                "- Status: in progress\n\n"
                "## Actions\n\n"
                "- edited calc.py\n"
                "- ran the unit tests\n\n"
                "## Next Step\n\n"
                "- finish tests/test_calc.py\n"
            ),
            "diff": "DIFF-BEGIN\n"
            + ("diff line of the earlier work\n" * 120_000)
            + "DIFF-END\n",
        }
        stored = update_task(
            self.layout, str(task["id"]), carry_over=record
        )
        self.assertGreater(len(json.dumps(stored["carry_over"])), 3_000_000)
        client = ScriptedModelClient(self._responses())
        window = 32_768
        with patch.dict(
            os.environ,
            {
                "FORGEL_CONTEXT_WINDOW": str(window),
                "FORGEL_TOKENIZER": "heuristic",
            },
        ), settings_store.use_home(self.home):
            result = CodingAgent(self.settings, self.ledger, client).run(
                self.project, stored, log=lambda _m: None
            )
        self.assertEqual(result.status, "done", result.summary)
        self.assertTrue(client.requests)
        for request in client.requests:
            self.assertLessEqual(
                request_tokens(request), usable_tokens(window)
            )
        prompt = client.requests[0][1].content
        self.assertIn("old-task", prompt)
        self.assertIn("older-task", prompt)
        self.assertIn("calc.py", prompt)
        self.assertIn("tests/test_calc.py", prompt)
        self.assertIn("edited calc.py", prompt)
        self.assertIn("finish tests/test_calc.py", prompt)
        self.assertIn("in progress", prompt)
        self.assertIn("DIFF-BEGIN", prompt)
        self.assertIn("DIFF-END", prompt)
        self.assertNotIn("diff line of the earlier work\n" * 20, prompt)
        self.assertNotIn("Earlier requirement text.\n" * 20, prompt)
        self.assertIn("condensed-", prompt)
        after = get_task(self.layout, task["id"])
        assert after is not None
        self.assertEqual(after["carry_over"], record)

    def test_agent_implements_a_task(self) -> None:
        task = self._task()
        client = ScriptedModelClient(self._responses())
        result = CodingAgent(self.settings, self.ledger, client).run(
            self.project, task, log=lambda _m: None
        )
        self.assertEqual(result.status, "done", result.summary)
        self.assertTrue((self.repo / "calc.py").exists())
        self.assertTrue((self.repo / "tests/test_calc.py").exists())
        self.assertIn("OK", result.test_output)
        self.assertTrue((self.layout.root / result.report).exists())
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "done")
        self.assertIn("added add", stored["result"]["summary"])
        self.assertEqual(
            stored["result"]["assumptions"],
            ["The calculator is a plain module"],
        )
        report = (self.layout.root / result.report).read_text(
            encoding="utf-8"
        )
        self.assertIn("## Assumptions", report)
        self.assertIn("plain module", report)
        log = _run(self.repo, "log", "--format=%s").stdout
        self.assertIn("Agent: Add a calculator", log)
        events = [
            event
            for event in self.ledger.events(self.project_id)
            if event["stage"] == "agent_run"
        ]
        self.assertEqual(events[-1]["status"], "done")

    def test_done_without_changes_on_a_rework_fails(self) -> None:
        task = create_task(
            self.layout,
            "Rework without changes",
            ["Do it"],
            ["It is done"],
            repo_id="main",
            test_command=[],
        )
        update_task(
            self.layout,
            task["id"],
            status="done",
            result={"summary": "implemented", "rework_count": 1},
        )
        current = get_task(self.layout, task["id"])
        assert current is not None
        client = ScriptedModelClient(
            [json.dumps({"action": "done", "summary": "fixed it"})]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, current, log=lambda _m: None)
        self.assertEqual(result.status, "failed")
        self.assertIn("without changing anything", result.summary)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(
            stored["result"]["failure"]["kind"], "agent"
        )

    def test_each_rework_records_its_own_run_and_cost(self) -> None:
        class UsageClient(ScriptedModelClient):
            last_usage = {
                "prompt_tokens": 100,
                "completion_tokens": 50,
            }

        task = self._task()
        first = CodingAgent(
            self.settings,
            self.ledger,
            UsageClient(self._responses()),
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(first.status, "done", first.summary)

        stored = get_task(self.layout, task["id"])
        assert stored is not None
        data = dict(stored.get("result") or {})
        data["rework_count"] = 1
        update_task(self.layout, task["id"], result=data)
        current = get_task(self.layout, task["id"])
        assert current is not None
        second = CodingAgent(
            self.settings,
            self.ledger,
            UsageClient(
                [
                    json.dumps(
                        {
                            "action": "write_file",
                            "path": "calc.py",
                            "content": (
                                "def add(a, b):\n    return b + a\n"
                            ),
                        }
                    ),
                    json.dumps(
                        {
                            "action": "done",
                            "summary": "rewrote add",
                        }
                    ),
                    json.dumps({"commit": ["calc.py", ".gitignore"], "revert": [], "ignore": [], "escalate": []}),
                ]
            ),
        ).run(self.project, current, log=lambda _m: None)
        self.assertEqual(second.status, "done", second.summary)

        events = [
            event
            for event in self.ledger.events(self.project_id)
            if event["stage"] == "agent_run"
        ]
        self.assertEqual(len(events), 2)
        self.assertEqual(
            [
                json.loads(event["payload"])["rework"]
                for event in events
            ],
            [0, 1],
        )
        self.assertTrue(
            all(float(event["cost"]) > 0 for event in events)
        )

    def test_a_run_record_carries_calls_tokens_and_cache_share(self) -> None:
        class UsageClient(ScriptedModelClient):
            last_usage = {
                "prompt_tokens": 120,
                "completion_tokens": 30,
                "prompt_cache_hit_tokens": 80,
                "prompt_cache_miss_tokens": 40,
            }

        task = self._task()
        result = CodingAgent(
            self.settings,
            self.ledger,
            UsageClient(self._responses()),
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)

        stored = get_task(self.layout, task["id"])
        assert stored is not None
        context = dict(stored["result"]["context"])
        calls = int(context["model_calls"])
        self.assertGreaterEqual(calls, 1)
        self.assertEqual(context["provider_input_tokens"], 120 * calls)
        self.assertEqual(context["provider_output_tokens"], 30 * calls)
        self.assertEqual(context["cache_hit_tokens"], 80 * calls)
        self.assertEqual(context["cache_miss_tokens"], 40 * calls)

    def test_a_rework_with_the_work_already_committed_is_done(self) -> None:
        (self.repo / ".gitignore").write_text(
            "__pycache__/\n", encoding="utf-8"
        )
        (self.repo / "work.py").write_text(
            "value = 1\n", encoding="utf-8"
        )
        _run(self.repo, "add", "-A")
        _run(
            self.repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "the work is committed",
        )
        sha = _run(
            self.repo, "rev-parse", "HEAD"
        ).stdout.strip()
        task = create_task(
            self.layout,
            "Add a work file",
            ["Add a work file"],
            ["The work file is committed"],
            repo_id="main",
            test_command=[],
        )
        update_task(
            self.layout,
            task["id"],
            status="pending",
            result={
                "summary": "the work is already committed",
                "files_changed": ["work.py"],
                "rework_count": 1,
                "git": {
                    "base": sha,
                    "head": sha,
                    "commit": sha,
                    "commits": [sha],
                },
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        client = ScriptedModelClient(
            [
                json.dumps(
                    {"action": "done", "summary": "already done"}
                )
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, stored, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        final = get_task(self.layout, task["id"])
        assert final is not None
        self.assertIn("work.py", final["result"]["files_changed"])
        self.assertIn(
            sha, final["result"]["git"]["commits"]
        )

    def test_agent_executes_a_batch_of_actions(self) -> None:
        task = self._task()
        responses = self._responses()
        actions = [json.loads(item) for item in responses[:-1]]
        client = ScriptedModelClient(
            [json.dumps(actions), responses[-1]]
        )
        result = CodingAgent(self.settings, self.ledger, client).run(
            self.project, task, log=lambda _m: None
        )
        self.assertEqual(result.status, "done", result.summary)
        self.assertTrue((self.repo / "calc.py").exists())
        self.assertTrue((self.repo / "tests/test_calc.py").exists())
        self.assertIn("OK", result.test_output)

    def test_resumed_task_reads_previous_state(self) -> None:
        task = create_task(
            self.layout,
            "Resume after a crash",
            ["Finish the work"],
            ["The work is finished"],
            repo_id="main",
            test_command=[],
        )
        write_text(
            self.layout.artifact(
                f"docs/program/agent/{task['id']}.state.md"
            ),
            "# Session State: previous\n\n- Task: finish the work\n",
        )
        update_task(self.layout, task["id"], status="running")
        recovered = recover_running(self.layout)
        self.assertEqual(recovered[0]["status"], "pending")
        resumed = get_task(self.layout, task["id"])
        assert resumed is not None
        task = resumed
        client = ScriptedModelClient(
            [json.dumps({"action": "done", "summary": "resumed"})]
        )
        result = CodingAgent(self.settings, self.ledger, client).run(
            self.project, task, log=lambda _m: None
        )
        self.assertEqual(result.status, "done", result.summary)
        self.assertIn(
            "Previous session state", client.requests[0][1].content
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["result"]["resume_count"], 1)

    def test_a_linked_project_runs_tasks_in_another_repository(
        self,
    ) -> None:
        web = self.home / "sources" / "web"
        web.mkdir(parents=True)
        (web / "README.md").write_text("web\n", encoding="utf-8")
        _run(web, "init", "-q", "-b", "main")
        _run(web, "add", "-A")
        _run(
            web,
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "initial",
        )
        added = add_repository(
            self.settings,
            self.ledger,
            self.project,
            str(web),
            repo_id="web",
        )
        self.assertEqual(added.entry["id"], "web")
        self.assertEqual(
            self.layout.repo_path("web").resolve(), web.resolve()
        )
        task = create_task(
            self.layout,
            "Add a web page",
            ["Create page.py"],
            ["The file exists"],
            repo_id="web",
            test_command=[],
        )
        responses = [
            json.dumps(
                {
                    "action": "write_file",
                    "path": "page.py",
                    "content": "value = 1\n",
                }
            ),
            json.dumps(
                {"action": "done", "summary": "added the page"}
            ),
            json.dumps({"commit": ["page.py", ".gitignore"], "revert": [], "ignore": [], "escalate": []}),
        ]
        result = CodingAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient(responses),
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        self.assertTrue((web / "page.py").exists())
        self.assertFalse((self.repo / "page.py").exists())
        log = _run(web, "log", "--format=%s").stdout
        self.assertIn("Agent: Add a web page", log)

    def test_test_removals_are_recorded(self) -> None:
        task = create_task(
            self.layout,
            "Update a test",
            ["Replace the old test"],
            ["The new test exists"],
            repo_id="main",
            test_command=[],
        )
        response = json.dumps(
            {
                "action": "done",
                "summary": "replaced the test",
                "test_removals": [
                    {
                        "test": "tests/test_old.py",
                        "reason": "replaced",
                        "replacement": "tests/test_new.py",
                    }
                ],
            }
        )
        result = CodingAgent(
            self.settings,
            self.ledger,
            ScriptedModelClient([response]),
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(
            stored["result"]["test_removals"][0]["reason"], "replaced"
        )
        report = (self.layout.root / result.report).read_text(
            encoding="utf-8"
        )
        self.assertIn("## Test Removals", report)
        self.assertIn("tests/test_old.py", report)

    def test_commands_run_in_the_sandbox_when_configured(self) -> None:
        settings = replace(
            self.settings,
            sandbox="docker",
            sandbox_image="python:3.12-slim",
        )
        sandbox = _Sandbox()
        task = self._task()
        client = ScriptedModelClient(self._responses())
        with patch(
            "forgel.coding_agent.docker_runner", return_value=sandbox
        ):
            result = CodingAgent(settings, self.ledger, client).run(
                self.project, task, log=lambda _m: None
            )
        self.assertEqual(result.status, "done", result.summary)
        self.assertTrue((self.repo / "calc.py").exists())
        self.assertEqual(sandbox.session_obj.repo_id, "main")
        self.assertEqual(len(sandbox.session_obj.commands), 2)
        self.assertEqual(
            sandbox.session_obj.commands[1][:3],
            [sys.executable, "-m", "unittest"],
        )
        self.assertTrue(sandbox.session_obj.closed)


    def test_path_escape_and_secret_files_are_rejected(self) -> None:
        task = create_task(
            self.layout,
            "Rejected paths",
            ["nothing"],
            ["nothing"],
            repo_id="main",
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "../escape.txt",
                        "content": "x",
                    }
                ),
                json.dumps(
                    {
                        "action": "write_file",
                        "path": ".env",
                        "content": "TOKEN=x",
                    }
                ),
                json.dumps(
                    {
                        "action": "run",
                        "command": ["ssh", "example.com"],
                    }
                ),
                json.dumps({"action": "done", "summary": "done"}),
            ]
        )
        result = CodingAgent(self.settings, self.ledger, client).run(
            self.project, task, log=lambda _m: None
        )
        self.assertEqual(result.status, "done")
        self.assertFalse((self.layout.repos_root / "escape.txt").exists())
        self.assertFalse((self.repo / ".env").exists())
        self.assertEqual(result.commands, [])

    def test_step_limit_stops_the_loop(self) -> None:
        task = self._task()
        client = ScriptedModelClient(
            [json.dumps({"action": "list_files", "path": "."})] * 5
        )
        result = CodingAgent(
            self.settings, self.ledger, client, max_steps=4
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "failed")
        self.assertIn("step limit", result.summary)

    def test_context_handoff_writes_state_and_continues(self) -> None:
        write_text(
            self.layout.control / "forgel.toml",
            render_project_config("Test project", model_context_window=4096),
        )
        (self.repo / "large.txt").write_text(
            "x" * 30_000 + "\n", encoding="utf-8"
        )
        task = create_task(
            self.layout,
            "Inspect and finish",
            ["Inspect the repository", "Report completion"],
            ["The task is done"],
            repo_id="main",
            test_command=[],
        )
        responses = [
            json.dumps({"action": "read_file", "path": "large.txt"}),
            json.dumps(
                {"action": "done", "summary": "inspected and done"}
            ),
            json.dumps({"commit": [".gitignore"], "revert": ["large.txt"], "ignore": [], "escalate": []}),
        ]
        client = ScriptedModelClient(responses)
        result = CodingAgent(
            self.settings,
            self.ledger,
            client,
            max_steps=1000,
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        handoffs = [
            request
            for request in client.requests
            if any(
                "A previous session of this task ran out of context"
                in message.content
                for message in request
            )
        ]
        self.assertTrue(handoffs)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        context = stored["result"]["context"]
        self.assertGreaterEqual(context["sessions"], 2)
        self.assertGreaterEqual(context["compactions"], 1)
        state = self.layout.artifact(
            f"docs/program/agent/{task['id']}.state.md"
        )
        self.assertTrue(state.exists())
        text = state.read_text(encoding="utf-8")
        self.assertIn("Session State", text)
        self.assertIn("read_file", text)

        report = (self.layout.root / result.report).read_text(
            encoding="utf-8"
        )
        self.assertIn("## Context", report)
        self.assertIn("Handoffs:", report)





    def test_handoff_records_the_failing_check_and_next_step(self) -> None:
        write_text(
            self.layout.control / "forgel.toml",
            render_project_config("Test project", model_context_window=4096),
        )
        (self.repo / "large.txt").write_text(
            "x" * 30_000 + "\n", encoding="utf-8"
        )
        task = create_task(
            self.layout,
            "Record the handoff",
            ["Record the failing check"],
            ["The handoff names the failure"],
            repo_id="main",
            test_command=[],
        )
        responses = [
            json.dumps(
                {
                    "action": "run",
                    "command": [
                        sys.executable,
                        "-c",
                        "import sys; sys.exit(3)",
                    ],
                }
            ),
            json.dumps({"action": "read_file", "path": "large.txt"}),
            json.dumps({"action": "done", "summary": "recorded"}),
            json.dumps(
                {
                    "commit": [],
                    "revert": ["large.txt"],
                    "ignore": [],
                    "escalate": [],
                }
            ),
        ]
        client = ScriptedModelClient(responses)
        result = CodingAgent(
            self.settings, self.ledger, client, max_steps=1000
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        state = self.layout.artifact(
            f"docs/program/agent/{task['id']}.state.md"
        ).read_text(encoding="utf-8")
        self.assertIn("## Last Test Outcome", state)
        self.assertIn("failed:", state)
        self.assertIn("exit 3", state)
        self.assertIn("## Failing Check", state)
        self.assertIn("## Next Step", state)
        self.assertIn("Investigate the failing command", state)

    def test_free_text_queues_a_task_the_daemon_runs(self) -> None:
        planning = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "notes": "One step.",
                        "tasks": [
                            {
                                "title": "Add a feature module",
                                "summary": "Add a feature module.",
                                "repo_id": "main",
                            }
                        ],
                    }
                ),
                json.dumps(
                    {
                        "problem": "No feature module",
                        "outcome": "A feature module is available.",
                        "scope": ["the feature module"],
                        "non_goals": [],
                        "requirements": ["A feature module exists"],
                        "acceptance": ["The feature module can be imported"],
                        "constraints": ["standard library only"],
                        "assumptions": [],
                        "risks": [],
                    }
                ),
                json.dumps({"sufficient": True, "findings": []}),
            ]
        )
        result = plan_project(
            self.settings,
            self.ledger,
            self.project,
            "Please add a feature module",
            client=planning,
            log=lambda _m: None,
        )
        self.assertEqual(len(result.tasks), 1)
        task_id = str(result.tasks[0]["task_id"])

        coding = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "feature.py",
                        "content": "VALUE = 1\n",
                    }
                ),
                json.dumps(
                    {"action": "done", "summary": "added feature.py"}
                ),
                json.dumps({"commit": ["feature.py", ".gitignore"], "revert": [], "ignore": [], "escalate": []}),
            ]
        )
        run_daemon(
            self.settings,
            self.ledger,
            once=True,
            log=lambda _m: None,
            client=coding,
        )
        stored = get_task(self.layout, task_id)
        assert stored is not None
        self.assertEqual(stored["status"], "done")
        self.assertTrue((self.repo / "feature.py").exists())

    def test_a_working_read_is_bounded_to_one_page_and_complete(
        self,
    ) -> None:
        body = "START-" + "x" * 10_000 + "-END"
        (self.repo / "big.py").write_text(body, encoding="utf-8")
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        chunks: dict[int, str] = {}
        pages: list[str] = []
        action: dict[str, object] = {
            "action": "read_file",
            "path": "big.py",
        }
        seen: set[int] = set()
        while True:
            observation, _ = agent._execute(
                self.layout, self.repo, action, set()
            )
            pages.append(observation)
            self.assertNotIn("line truncated", observation)
            lines = observation.splitlines()
            self.assertTrue(lines[0].startswith("sha256:"))
            self.assertIn("lines 1-1 of 1", lines[1])
            content = [
                line
                for line in lines[2:]
                if not line.startswith("... ")
            ]
            self.assertLessEqual(
                sum(len(line) for line in content)
                + max(0, len(content) - 1),
                PAGE_CHARS,
            )
            for line in content:
                self.assertTrue(line.startswith("0001| "))
                chunks[1] = chunks.get(1, "") + line[len("0001| "):]
            match = re.search(r"page=(\d+)", observation)
            if not match:
                break
            wanted = int(match.group(1))
            self.assertNotIn(wanted, seen)
            seen.add(wanted)
            offset = re.search(r"offset=(\d+)", observation)
            limit = re.search(r"limit=(\d+)", observation)
            action = {
                "action": "read_file",
                "path": "big.py",
                "page": wanted,
            }
            if offset:
                action["offset"] = int(offset.group(1))
            if limit:
                action["limit"] = int(limit.group(1))
        self.assertGreater(len(pages), 1)
        self.assertEqual(chunks[1], body)
        self.assertTrue(chunks[1].endswith("-END"))

    def test_a_read_is_the_same_view_on_every_call(self) -> None:
        body = "a" * 250_000 + "END"
        (self.repo / "one-line.txt").write_text(body, encoding="utf-8")
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        action = {"action": "read_file", "path": "one-line.txt"}
        first, _ = agent._execute(self.layout, self.repo, action, set())
        second, _ = agent._execute(self.layout, self.repo, action, set())
        self.assertEqual(first, second)
        self.assertIn("lines 1-1 of 1", first)
        self.assertNotIn("line truncated", first)
        self.assertTrue(first.splitlines()[0].startswith("sha256:"))
        self.assertRegex(first, r"page 1 of \d+")
        self.assertIn("page=2", first)
        pages = (len(first) + PAGE_CHARS - 1) // PAGE_CHARS
        joined = ""
        for number in range(1, pages + 1):
            chunk = _context_page(
                [
                    {
                        "step": 1,
                        "action": "read_file",
                        "observation": first,
                    }
                ],
                "obs-1",
                number,
            )
            header, _, text = chunk.partition("\n")
            self.assertIn(f"page {number}/{pages}", header)
            self.assertLessEqual(len(text), PAGE_CHARS)
            joined += text
        self.assertEqual(joined, first)
        numbered = first.splitlines()[2]
        self.assertTrue(numbered.startswith("0001| "))
        self.assertLessEqual(len(numbered), PAGE_CHARS)

        seen: set[int] = set()
        tail_parts: list[str] = []
        page_action: dict[str, object] = dict(action)
        while True:
            observation, _ = agent._execute(
                self.layout, self.repo, page_action, set()
            )
            lines = observation.splitlines()
            content = [
                line
                for line in lines[2:]
                if not line.startswith("... ")
            ]
            tail_parts = [line[len("0001| "):] for line in content]
            match = re.search(r"page=(\d+)", observation)
            if not match:
                break
            wanted = int(match.group(1))
            self.assertNotIn(wanted, seen)
            seen.add(wanted)
            page_action = {
                "action": "read_file",
                "path": "one-line.txt",
                "page": wanted,
            }
        self.assertEqual(tail_parts, [body[-len(tail_parts[0]):]])
        self.assertTrue(body.endswith(tail_parts[0]))
        self.assertTrue(tail_parts[0].endswith("END"))

    def test_prompt_observation_pages_a_long_one(self) -> None:
        observation = (
            "BEGIN-MARKER-"
            + "x" * 20_000
            + "-MIDDLE-MARKER-"
            + "y" * 20_000
            + "-TAIL-MARKER"
        )
        pages = (len(observation) + PAGE_CHARS - 1) // PAGE_CHARS
        rendered = _prompt_observation("run", observation, "obs-7")
        self.assertIn("BEGIN-MARKER-", rendered)
        self.assertIn("-TAIL-MARKER", rendered)
        self.assertNotIn("-MIDDLE-MARKER-", rendered)
        self.assertIn(f"{len(observation)} chars", rendered)
        self.assertIn(f"{pages} page(s)", rendered)
        self.assertIn("page 1 of", rendered)
        self.assertIn("the tail", rendered)
        self.assertIn("context_page", rendered)
        self.assertIn('"key": "obs-7"', rendered)
        self.assertEqual(
            _prompt_observation("run", "short output"),
            "short output",
        )

    def test_run_cannot_be_used_to_print_a_file(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        observation, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "run",
                "command": [
                    sys.executable,
                    "-c",
                    "print(open('README.md').read())",
                ],
            },
            set(),
        )
        self.assertIn("read_file", observation)
        self.assertNotIn("source", observation)

    def test_the_step_index_says_when_earlier_steps_are_not_listed(
        self,
    ) -> None:
        from forgel.coding_agent import _transcript_index

        entries = [
            {"step": number, "action": "read_file", "target": f"f{number}"}
            for number in range(1, 251)
        ]
        index = _transcript_index(entries)
        self.assertIn("50 earlier steps are not listed", index)
        self.assertIn("step 250", index)
        self.assertNotIn("step 1:", index)

    def test_history_is_not_trimmed_within_a_session(self) -> None:
        task = create_task(
            self.layout,
            "Read the README",
            ["Read README.md"],
            ["The file was read"],
            repo_id="main",
            test_command=[],
        )
        responses = [
            json.dumps(
                {"action": "read_file", "path": "README.md"}
            )
        ] + [
            json.dumps({"action": "list_files", "path": "."})
            for _ in range(8)
        ] + [
            json.dumps({"action": "done", "summary": "read it"})
        ]
        client = ScriptedModelClient(responses)
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        final_prompt = "\n".join(
            message.content for message in client.requests[-1]
        )
        self.assertIn("source", final_prompt)

    def test_read_file_pages_by_lines(self) -> None:
        lines = [f"line {index}" for index in range(2500)]
        (self.repo / "big.txt").write_text(
            "\n".join(lines) + "\n", encoding="utf-8"
        )
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        action: dict[str, object] = {
            "action": "read_file",
            "path": "big.txt",
        }
        collected: dict[int, str] = {}
        first = ""
        seen: set[tuple[object, ...]] = set()
        for _ in range(50):
            observation, _ = agent._execute(
                self.layout, self.repo, action, set()
            )
            if not first:
                first = observation
                self.assertIn("lines 1-", observation)
                self.assertIn("of 2500 (page 1 of", observation)
                self.assertNotIn("line 1999", observation)
            lines_out = observation.splitlines()[2:]
            content = [
                line for line in lines_out if not line.startswith("... ")
            ]
            self.assertLessEqual(
                sum(len(line) for line in content)
                + max(0, len(content) - 1),
                PAGE_CHARS,
            )
            for line in content:
                number, _, text = line.partition("| ")
                collected[int(number)] = (
                    collected.get(int(number), "") + text
                )
            page = re.search(r"page=(\d+)", observation)
            if page:
                next_action: dict[str, object] = {
                    "action": "read_file",
                    "path": "big.txt",
                    "page": int(page.group(1)),
                }
                offset = re.search(r"offset=(\d+)", observation)
                limit = re.search(r"limit=(\d+)", observation)
                if offset:
                    next_action["offset"] = int(offset.group(1))
                if limit:
                    next_action["limit"] = int(limit.group(1))
            else:
                following = re.search(r"offset=(\d+)", observation)
                if not following:
                    break
                next_action = {
                    "action": "read_file",
                    "path": "big.txt",
                    "offset": int(following.group(1)),
                }
            marker = tuple(
                sorted((key, str(value)) for key, value in next_action.items())
            )
            self.assertNotIn(marker, seen)
            seen.add(marker)
            action = next_action
        self.assertEqual(sorted(collected), list(range(1, 2501)))
        self.assertEqual(collected[1], "line 0")
        self.assertEqual(collected[2500], "line 2499")

    def test_read_files_returns_every_requested_file(self) -> None:
        for index in range(25):
            (self.repo / f"part_{index:02d}.txt").write_text(
                f"MARKER-{index:02d}\n", encoding="utf-8"
            )
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        observation, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "read_files",
                "files": [f"part_{index:02d}.txt" for index in range(25)],
            },
            set(),
        )
        self.assertIn("MARKER-00", observation)
        self.assertIn("MARKER-24", observation)
        self.assertNotIn("truncated", observation)

    def test_tool_markup_is_retried(self) -> None:
        task = create_task(
            self.layout,
            "Finish",
            ["Finish it"],
            ["It is finished"],
            repo_id="main",
            test_command=[],
        )
        markup = (
            "<｜｜DSML｜｜ calls><｜｜DSML｜｜ invoke name=\"action\">"
            "</｜｜DSML｜｜ invoke></｜｜DSML｜｜ calls>"
        )
        client = ScriptedModelClient(
            [
                markup,
                json.dumps({"action": "done", "summary": "done"}),
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        self.assertIn(
            "tool-call markup", client.requests[1][-1].content
        )

    def test_docker_compose_is_allowed(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        self.assertEqual(
            agent._command(["docker", "compose", "up", "--build", "-d"]),
            ["docker", "compose", "up", "--build", "-d"],
        )
        self.assertEqual(
            agent._command(["docker", "compose", "version"]),
            ["docker", "compose", "version"],
        )
        with self.assertRaises(AgentError):
            agent._command(["docker", "ps"])

    def test_dependency_manager_commands_are_allowed(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        for argv in (
            ["python", "-m", "pip", "install", "pytest"],
            ["pip", "install", "pytest"],
            ["pip3", "install", "pytest"],
            ["npm", "install"],
            ["npm", "ci"],
            ["npm", "add", "vite"],
            ["yarn", "install"],
            ["pnpm", "install"],
            ["uv", "pip", "install", "pytest"],
            ["poetry", "add", "pytest"],
            ["bundle", "install"],
            ["composer", "install"],
        ):
            self.assertEqual(agent._command(argv), argv)

    def test_the_task_prompt_carries_project_and_repository_rules(
        self,
    ) -> None:
        write_text(
            self.layout.control / "FORGEL.md",
            "PROJECT-RULE-MARKER\n",
        )
        (self.repo / "AGENTS.md").write_text(
            "REPO-RULE-MARKER\n", encoding="utf-8"
        )
        task = self._task()
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        prompt = agent._task_prompt(
            self.layout, task, "main", self.repo
        )
        self.assertIn("PROJECT-RULE-MARKER", prompt)
        self.assertIn("REPO-RULE-MARKER", prompt)
        self.assertIn("take precedence", prompt)

    def test_reading_different_ranges_is_not_a_repeated_action(
        self,
    ) -> None:
        path = self.repo / "notes.txt"
        path.write_text(
            "one\ntwo\nthree\nfour\nfive\n", encoding="utf-8"
        )
        task = create_task(
            self.layout,
            "Read in ranges",
            ["Read the notes"],
            ["The notes are read"],
            repo_id="main",
            test_command=[],
        )
        responses = [
            json.dumps(
                {
                    "action": "read_file",
                    "path": "notes.txt",
                    "offset": number,
                    "limit": 1,
                }
            )
            for number in range(1, 6)
        ] + [
            json.dumps({"action": "done", "summary": "read"}),
            json.dumps({"commit": [".gitignore"], "revert": ["notes.txt"], "ignore": [], "escalate": []}),
        ]
        client = ScriptedModelClient(responses)
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)

    def _search_fixtures(self) -> None:
        src = self.repo / "src"
        src.mkdir()
        (src / "a.py").write_text("needle = 1\n", encoding="utf-8")
        (src / "b.txt").write_text("needle\n", encoding="utf-8")
        (src / "literal.py").write_text("a.b\naxb\n", encoding="utf-8")
        (self.repo / "other.py").write_text(
            "other = 'needle'\n", encoding="utf-8"
        )
        (self.repo / "untracked.py").write_text(
            "untracked needle\n", encoding="utf-8"
        )
        (self.repo / "secrets.toml").write_text(
            "token = 'needle'\n", encoding="utf-8"
        )
        docs = self.repo / "docs" / "program"
        docs.mkdir(parents=True, exist_ok=True)
        (docs / "note.md").write_text("needle\n", encoding="utf-8")
        _run(
            self.repo,
            "add",
            "src/a.py",
            "src/b.txt",
            "src/literal.py",
            "other.py",
            "secrets.toml",
            "docs/program/note.md",
        )
        _run(
            self.repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "search fixtures",
        )

    def test_search_files_finds_tracked_and_untracked_and_filters_secrets(
        self,
    ) -> None:
        self._search_fixtures()
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        observation, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "search_files", "pattern": "needle"},
            set(),
        )
        self.assertIn("src/a.py", observation)
        self.assertIn("src/b.txt", observation)
        self.assertIn("untracked.py", observation)
        self.assertNotIn("secrets.toml", observation)
        self.assertNotIn("docs/program", observation)

    def test_search_files_respects_glob_and_path(self) -> None:
        self._search_fixtures()
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        by_glob, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "search_files",
                "pattern": "needle",
                "glob": "*.py",
            },
            set(),
        )
        self.assertIn("src/a.py", by_glob)
        self.assertNotIn("src/b.txt", by_glob)
        by_path, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "search_files",
                "pattern": "needle",
                "path": "src",
            },
            set(),
        )
        self.assertIn("src/a.py", by_path)
        self.assertNotIn("other.py", by_path)

    def test_search_files_supports_literal_mode(self) -> None:
        self._search_fixtures()
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        literal, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "search_files",
                "pattern": "a.b",
                "path": "src/literal.py",
                "literal": True,
            },
            set(),
        )
        self.assertIn("a.b", literal)
        self.assertNotIn("axb", literal)
        regex, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "search_files",
                "pattern": "a.b",
                "path": "src/literal.py",
            },
            set(),
        )
        self.assertIn("a.b", regex)
        self.assertIn("axb", regex)

    def test_search_files_rejects_invalid_queries(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        empty, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "search_files", "pattern": ""},
            set(),
        )
        self.assertIn("needs a pattern", empty)
        long_pattern, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "search_files", "pattern": "x" * 257},
            set(),
        )
        self.assertIn("too long", long_pattern)
        outside, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "search_files",
                "pattern": "x",
                "path": "../outside",
            },
            set(),
        )
        self.assertIn("error", outside)
        invalid, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "search_files", "pattern": "["},
            set(),
        )
        self.assertIn("search failed", invalid)

    def test_search_files_returns_every_match(self) -> None:
        lines = [f"needle line {index}" for index in range(130)]
        (self.repo / "many.txt").write_text(
            "\n".join(lines) + "\n", encoding="utf-8"
        )
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        observation, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "search_files", "pattern": "needle"},
            set(),
        )
        self.assertIn("needle line 0", observation)
        self.assertIn("needle line 129", observation)
        self.assertNotIn("truncated", observation)

    def test_list_files_returns_every_entry(self) -> None:
        for index in range(210):
            (self.repo / f"entry_{index:03d}.txt").write_text(
                "x", encoding="utf-8"
            )
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        observation, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "list_files", "path": "."},
            set(),
        )
        self.assertIn("entry_000.txt", observation)
        self.assertIn("entry_209.txt", observation)
        self.assertNotIn("truncated", observation)

    def test_read_cache_invalidates_when_content_changes(self) -> None:
        path = self.repo / "cache.txt"
        path.write_text("old\n", encoding="utf-8")
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        first, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "read_file", "path": "cache.txt"},
            set(),
        )
        self.assertIn("old", first)
        path.write_text("new\n", encoding="utf-8")
        second, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "read_file", "path": "cache.txt"},
            set(),
        )
        self.assertIn("new", second)
        self.assertNotIn("old", second)

    def _read_digest(self, agent, path: str) -> str:
        observation, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "read_file", "path": path},
            set(),
        )
        self.assertTrue(observation.startswith("sha256:"))
        return observation.splitlines()[0].split(":", 1)[1]

    def test_edit_file_applies_an_exact_unique_change(self) -> None:
        path = self.repo / "edit.txt"
        path.write_text("alpha\nbeta\n", encoding="utf-8")
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        digest = self._read_digest(agent, "edit.txt")
        touched: set[str] = set()
        observation, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "edit_file",
                "path": "edit.txt",
                "old": "beta",
                "new": "gamma",
                "expected_sha256": digest,
            },
            touched,
        )
        self.assertIn("edited", observation)
        self.assertEqual(
            path.read_text(encoding="utf-8"), "alpha\ngamma\n"
        )
        self.assertIn("edit.txt", touched)
        self.assertEqual(
            [item.name for item in self.repo.glob(".edit.txt.*.tmp")],
            [],
        )

    def test_edit_file_rejects_a_stale_or_non_unique_old_text(self) -> None:
        path = self.repo / "edit.txt"
        path.write_text("x\nx\n", encoding="utf-8")
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        digest = self._read_digest(agent, "edit.txt")
        stale, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "edit_file",
                "path": "edit.txt",
                "old": "x",
                "new": "y",
                "expected_sha256": "0" * 16,
            },
            set(),
        )
        self.assertIn("conflict", stale)
        repeated, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "edit_file",
                "path": "edit.txt",
                "old": "x",
                "new": "y",
                "expected_sha256": digest,
            },
            set(),
        )
        self.assertIn("exactly once", repeated)
        missing, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "edit_file",
                "path": "edit.txt",
                "old": "missing",
                "new": "y",
                "expected_sha256": digest,
            },
            set(),
        )
        self.assertIn("found 0", missing)
        self.assertEqual(path.read_text(encoding="utf-8"), "x\nx\n")

    def test_edit_file_rejects_secret_missing_file_and_no_hash(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        (self.repo / ".env").write_text("SECRET=1\n", encoding="utf-8")
        secret, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "edit_file",
                "path": ".env",
                "old": "SECRET=1",
                "new": "SECRET=2",
                "expected_sha256": "0" * 16,
            },
            set(),
        )
        self.assertIn("secret-like", secret)
        missing, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "edit_file",
                "path": "missing.txt",
                "old": "a",
                "new": "b",
                "expected_sha256": "0" * 16,
            },
            set(),
        )
        self.assertIn("file not found", missing)
        path = self.repo / "edit.txt"
        path.write_text("alpha\n", encoding="utf-8")
        no_hash, _ = agent._execute(
            self.layout,
            self.repo,
            {
                "action": "edit_file",
                "path": "edit.txt",
                "old": "alpha",
                "new": "beta",
            },
            set(),
        )
        self.assertIn("expected_sha256", no_hash)
        self.assertEqual(path.read_text(encoding="utf-8"), "alpha\n")

    def test_signatures_are_content_and_state_aware(self) -> None:
        path = self.repo / "sig.txt"
        path.write_text("one\n", encoding="utf-8")
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        read = {"action": "read_file", "path": "sig.txt"}
        first = agent._signature(read, self.repo)
        self.assertEqual(first, agent._signature(read, self.repo))
        path.write_text("two\n", encoding="utf-8")
        self.assertNotEqual(first, agent._signature(read, self.repo))

        run = {
            "action": "run",
            "command": [sys.executable, "-c", "pass"],
        }
        run_first = agent._signature(run, self.repo)
        self.assertEqual(run_first, agent._signature(run, self.repo))
        (self.repo / "changed.txt").write_text("x\n", encoding="utf-8")
        self.assertNotEqual(run_first, agent._signature(run, self.repo))


    def test_project_shell_scripts_are_allowed(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        scripts = self.repo / "scripts"
        scripts.mkdir()
        (scripts / "e2e.sh").write_text(
            "#!/bin/sh\nexit 0\n", encoding="utf-8"
        )
        (scripts / "test.sh").write_text(
            "#!/bin/sh\nexit 0\n", encoding="utf-8"
        )
        self.assertEqual(
            agent._command(["sh", "scripts/e2e.sh"], self.repo),
            ["sh", "scripts/e2e.sh"],
        )
        self.assertEqual(
            agent._command(["bash", "scripts/e2e.sh"], self.repo),
            ["bash", "scripts/e2e.sh"],
        )
        self.assertEqual(
            agent._command(["sh", "-n", "scripts/e2e.sh"], self.repo),
            ["sh", "-n", "scripts/e2e.sh"],
        )
        self.assertEqual(
            agent._command(["./scripts/test.sh"], self.repo),
            ["./scripts/test.sh"],
        )
        with self.assertRaises(AgentError):
            agent._command(["sh", "scripts/other.sh"], self.repo)
        with self.assertRaises(AgentError):
            agent._command(["sh", "-c", "echo unsafe"], self.repo)
        with self.assertRaises(AgentError):
            agent._command(["sh", "/tmp/outside.sh"], self.repo)

    def test_env_local_is_not_readable(self) -> None:
        (self.repo / ".env.local").write_text(
            "FORGEL_MODEL_API_KEY=secret\n", encoding="utf-8"
        )
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        observation, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "read_file", "path": ".env.local"},
            set(),
        )
        self.assertIn("secret-like", observation)
        (self.repo / ".env.example").write_text(
            "FORGEL_MODEL_API_KEY=\n", encoding="utf-8"
        )
        example, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "read_file", "path": ".env.example"},
            set(),
        )
        self.assertIn("FORGEL_MODEL_API_KEY", example)
        (self.repo / ".env.local.example").write_text(
            "FORGEL_MODEL_API_KEY=\n", encoding="utf-8"
        )
        local_example, _ = agent._execute(
            self.layout,
            self.repo,
            {"action": "read_file", "path": ".env.local.example"},
            set(),
        )
        self.assertIn("FORGEL_MODEL_API_KEY", local_example)

    def test_a_symlink_into_git_is_rejected(self) -> None:
        link = self.repo / "link"
        link.symlink_to(self.repo / ".git" / "config")
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        with self.assertRaises(AgentError):
            agent._path(self.repo, "link")

    def test_agent_event_records_cost_from_tokens(self) -> None:
        task = self._task()
        report = self.layout.artifact(
            "docs/program/agent/cost-event.md"
        )
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text("report\n", encoding="utf-8")
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        agent._record_event(
            self.layout,
            self.project,
            task,
            "done",
            report,
            "summary",
            [],
            {
                "provider_input_tokens": 1_000_000,
                "provider_output_tokens": 1_000_000,
            },
        )
        events = [
            event
            for event in self.ledger.events(self.project_id)
            if event["stage"] == "agent_run"
        ]
        self.assertAlmostEqual(float(events[-1]["cost"]), 0.70)

    def test_existing_evidence_survives_report_regeneration(self) -> None:
        path = self.home / "report.md"
        path.write_text(
            "# Agent Run\n\n## Compose Evidence\n\nproof\n\n"
            "## Other\n\nnot evidence\n",
            encoding="utf-8",
        )
        evidence = _preserved_evidence(path)
        self.assertIn("Compose Evidence", evidence)
        self.assertIn("proof", evidence)
        self.assertNotIn("not evidence", evidence)


    def test_recall_reads_an_earlier_step_from_the_transcript(self) -> None:
        task = self._task()
        task["test_command"] = [
            sys.executable,
            "-c",
            "print('ok')",
        ]
        client = ScriptedModelClient(
            [
                json.dumps(
                    {"action": "read_file", "path": "README.md"}
                ),
                json.dumps(
                    {"action": "recall", "from": 1, "count": 1}
                ),
                json.dumps(
                    {"action": "done", "summary": "read the readme"}
                ),
            ]
        )

        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _m: None)

        self.assertEqual(result.status, "done")
        transcript = transcripts.transcript_path(
            self.layout, task['id']
        )
        self.assertTrue(transcript.exists())
        self.assertIn(
            "README.md",
            transcript.read_text(encoding="utf-8"),
        )
        recalled = client.requests[2][-1].content
        self.assertIn("step 1", recalled)
        self.assertIn("source", recalled)

    def test_long_step_observations_are_delivered_paged_in_the_prompt(
        self,
    ) -> None:
        cases = ["command", "file", "search", "short"]
        for index, name in enumerate(cases):
            with self.subTest(observation=name):
                dirty: list[str] = []
                if name == "command":
                    body = (
                        "BEGIN-COMMAND-"
                        + "a" * 10_000
                        + "-MIDDLE-COMMAND-"
                        + "b" * 10_000
                        + "-TAIL-COMMAND"
                    )
                    (self.repo / "emit.txt").write_text(
                        body, encoding="utf-8"
                    )
                    (self.repo / "emit.py").write_text(
                        "import sys\n"
                        "from pathlib import Path\n"
                        "sys.stdout.write("
                        "Path('emit.txt').read_text(encoding='utf-8'))\n",
                        encoding="utf-8",
                    )
                    dirty = ["emit.py", "emit.txt"]
                    action = {
                        "action": "run",
                        "command": [sys.executable, "emit.py"],
                    }
                    first, middle, tail = (
                        "BEGIN-COMMAND-",
                        "-MIDDLE-COMMAND-",
                        "-TAIL-COMMAND",
                    )
                elif name == "file":
                    body = (
                        "BEGIN-FILE-"
                        + "c" * 10_000
                        + "-MIDDLE-FILE-"
                        + "d" * 10_000
                        + "-TAIL-FILE\n"
                    )
                    (self.repo / "big-file.txt").write_text(
                        body, encoding="utf-8"
                    )
                    dirty = ["big-file.txt"]
                    action = {"action": "read_file", "path": "big-file.txt"}
                    first, middle, tail = (
                        "BEGIN-FILE-",
                        "-MIDDLE-FILE-",
                        "page=2",
                    )
                elif name == "search":
                    lines = ["needle BEGIN-SEARCH"]
                    for number in range(78):
                        marker = (
                            " MIDDLE-SEARCH" if number == 39 else ""
                        )
                        lines.append(
                            f"line {number:04d} needle{marker} "
                            + "s" * 250
                        )
                    lines.append("needle TAIL-SEARCH")
                    (self.repo / "needles.txt").write_text(
                        "\n".join(lines) + "\n", encoding="utf-8"
                    )
                    dirty = ["needles.txt"]
                    action = {
                        "action": "search_files",
                        "pattern": "needle",
                    }
                    first, middle, tail = (
                        "BEGIN-SEARCH",
                        "MIDDLE-SEARCH",
                        "TAIL-SEARCH",
                    )
                else:
                    action = {"action": "read_file", "path": "README.md"}
                    first = middle = tail = "source"
                task = create_task(
                    self.layout,
                    f"Inspect a {name} observation {index}",
                    ["Run the inspection"],
                    ["The observation is delivered"],
                    repo_id="main",
                    test_command=[],
                )
                client = ScriptedModelClient(
                    [
                        json.dumps(action),
                        json.dumps(
                            {"action": "done", "summary": "inspected"}
                        ),
                        json.dumps(
                            {
                                "commit": [],
                                "revert": list(dirty),
                                "ignore": [],
                                "escalate": [],
                            }
                        ),
                    ]
                )
                result = CodingAgent(
                    self.settings, self.ledger, client
                ).run(self.project, task, log=lambda _m: None)
                self.assertEqual(result.status, "done", result.summary)
                prompt = client.requests[1][-1].content
                self.assertIn(first, prompt)
                if name == "short":
                    self.assertIn("0001| source", prompt)
                    self.assertNotIn("page 1 of", prompt)
                    self.assertNotIn("context_page", prompt)
                    continue
                self.assertIn(tail, prompt)
                self.assertNotIn(middle, prompt)
                self.assertIn("page 1 of", prompt)
                self.assertIn("the tail", prompt)
                self.assertIn("context_page", prompt)
                self.assertRegex(prompt, r"\d+ chars, \d+ page\(s\)")
                self.assertIn('"key": "obs-1"', prompt)

    def test_context_page_returns_every_page_without_repeating_the_action(
        self,
    ) -> None:
        body = (
            "BEGIN-PAGES-"
            + "p" * 10_000
            + "-MIDDLE-PAGES-"
            + "q" * 10_000
            + "-TAIL-PAGES\n"
        )
        path = self.repo / "pages.txt"
        path.write_text(body, encoding="utf-8")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()[:16]
        expected = (
            f"sha256:{digest}\n"
            + read_text_page(path, 1, 2000, display="pages.txt", page=1)
        )
        pages = (len(expected) + PAGE_CHARS - 1) // PAGE_CHARS
        self.assertGreaterEqual(pages, 2)
        responses = [
            json.dumps({"action": "read_file", "path": "pages.txt"}),
            json.dumps({"action": "list_files", "path": "."}),
        ]
        responses += [
            json.dumps(
                {
                    "action": "context_page",
                    "key": "obs-1",
                    "page": number,
                }
            )
            for number in range(1, pages + 1)
        ]
        responses += [
            json.dumps({"action": "done", "summary": "read every page"}),
            json.dumps(
                {
                    "commit": [],
                    "revert": ["pages.txt"],
                    "ignore": [],
                    "escalate": [],
                }
            ),
        ]
        task = create_task(
            self.layout,
            "Read a long observation page by page",
            ["Read every page"],
            ["Every page is obtainable"],
            repo_id="main",
            test_command=[],
        )
        client = ScriptedModelClient(responses)
        executed: list[str] = []
        original = CodingAgent._execute

        def counting(agent, layout, repo, action, *args, **kwargs):
            executed.append(str(action.get("action")))
            return original(agent, layout, repo, action, *args, **kwargs)

        with patch.object(CodingAgent, "_execute", counting):
            result = CodingAgent(
                self.settings, self.ledger, client
            ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        self.assertEqual(executed.count("read_file"), 1)
        self.assertNotIn("context_page", executed)
        for number in range(1, pages + 1):
            message = client.requests[2 + number][-1].content
            portion = page_text(expected, number)
            self.assertIn(portion, message)
            if number == pages:
                self.assertIn("page=2", portion)
                self.assertTrue(message.endswith(portion))
        transcript = transcripts.transcript_path(
            self.layout, task['id']
        )
        entries = [
            json.loads(line)
            for line in transcript.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        self.assertEqual(len(entries), 2)
        self.assertEqual(entries[0]["step"], 1)
        self.assertEqual(entries[1]["action"], "list_files")

    def test_page_continuations_past_the_repeat_limit_reach_the_line_end(
        self,
    ) -> None:
        body = "START-LONG-LINE-" + "x" * 50_000 + "-END-OF-LINE"
        path = self.repo / "one-line.txt"
        path.write_text(body, encoding="utf-8")

        actions: list[dict[str, object]] = [
            {"action": "read_file", "path": "one-line.txt"}
        ]
        page = 1
        while True:
            result = read_text_page(
                path, 1, 2000, display="one-line.txt", page=page
            )
            match = re.search(
                r"offset=(\d+), limit=(\d+), page=(\d+)", result
            )
            if match is None:
                break
            offset, limit, page = (int(value) for value in match.groups())
            actions.append(
                {
                    "action": "read_file",
                    "path": "one-line.txt",
                    "offset": offset,
                    "limit": limit,
                    "page": page,
                }
            )
        pages = len(actions)
        self.assertGreater(pages, 5)

        responses = [json.dumps(action) for action in actions]
        responses += [
            json.dumps(
                {"action": "done", "summary": "read the line to its end"}
            ),
            json.dumps(
                {
                    "commit": [],
                    "revert": ["one-line.txt"],
                    "ignore": [],
                    "escalate": [],
                }
            ),
        ]
        task = create_task(
            self.layout,
            "Follow a read page by page to the line end",
            ["Read every page"],
            ["The last character of the line is reached"],
            repo_id="main",
            test_command=[],
        )
        client = ScriptedModelClient(responses)
        observations: list[str] = []
        original = CodingAgent._execute

        def recording(agent, layout, repo, action, *args, **kwargs):
            result = original(agent, layout, repo, action, *args, **kwargs)
            if action.get("action") == "read_file":
                observations.append(result[0])
            return result

        with patch.object(CodingAgent, "_execute", recording):
            result = CodingAgent(
                self.settings, self.ledger, client
            ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        self.assertEqual(len(observations), pages)
        self.assertTrue(observations[-1].rstrip().endswith("-END-OF-LINE"))
        for request in client.requests:
            text = "\n".join(message.content for message in request)
            self.assertNotIn("You have repeated", text)
            self.assertNotIn("repeated action skipped", text)

    def test_native_context_page_reads_a_long_observation_page(self) -> None:
        body = (
            "BEGIN-NATIVE-"
            + "n" * 10_000
            + "-MIDDLE-NATIVE-"
            + "m" * 10_000
            + "-NATIVE-TAIL\n"
        )
        path = self.repo / "native.txt"
        path.write_text(body, encoding="utf-8")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()[:16]
        expected = (
            f"sha256:{digest}\n"
            + read_text_page(path, 1, 2000, display="native.txt", page=1)
        )
        pages = (len(expected) + PAGE_CHARS - 1) // PAGE_CHARS
        self.assertGreaterEqual(pages, 2)

        class ToolClient:
            supports_tools = True

            def __init__(self) -> None:
                self.requests: list[list[object]] = []
                self.offered: list[str] = []
                self.last_usage = None
                self._replies = [
                    ModelReply(
                        "",
                        (
                            ToolCall(
                                "r",
                                "read_file",
                                json.dumps({"path": "native.txt"}),
                            ),
                        ),
                    ),
                    ModelReply(
                        "",
                        (
                            ToolCall(
                                "p",
                                "context_page",
                                json.dumps(
                                    {"key": "obs-1", "page": pages}
                                ),
                            ),
                        ),
                    ),
                    ModelReply(
                        "",
                        (
                            ToolCall(
                                "d",
                                "done",
                                json.dumps({"summary": "read the tail"}),
                            ),
                        ),
                    ),
                ]

            def complete(self, messages, model=None):
                return json.dumps(
                    {
                        "commit": [],
                        "revert": ["native.txt"],
                        "ignore": [],
                        "escalate": [],
                    }
                )

            def complete_with_tools(self, messages, tools, model=None):
                self.requests.append(list(messages))
                self.offered = [
                    tool["function"]["name"] for tool in tools
                ]
                return self._replies.pop(0)

        client = ToolClient()
        task = create_task(
            self.layout,
            "Read a stored page natively",
            ["Read it"],
            ["The page is returned"],
            repo_id="main",
            test_command=[],
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        self.assertIn("context_page", client.offered)
        tail = page_text(expected, pages)
        last = client.requests[2][-1]
        self.assertEqual(getattr(last, "role", ""), "tool")
        self.assertTrue(str(last.content).endswith(tail))

    def test_recall_pages_a_long_step_and_reads_any_character_range(
        self,
    ) -> None:
        body = (
            "BEGIN-RECALL-"
            + "r" * 9_000
            + "-MIDDLE-RECALL-"
            + "s" * 9_000
            + "-RECALL-TAIL"
        )
        (self.repo / "emit.py").write_text(
            f"print({body!r})\n", encoding="utf-8"
        )
        expected = f"exit code 0\n{body}\n"
        recalled = f"step 1 [run]\n{expected}"
        total = len(recalled)
        pages = (total + PAGE_CHARS - 1) // PAGE_CHARS
        self.assertGreaterEqual(pages, 3)
        tail = "-RECALL-TAIL"
        start = total - len(tail)
        responses = [
            json.dumps(
                {
                    "action": "run",
                    "command": [sys.executable, "emit.py"],
                }
            ),
            json.dumps({"action": "recall", "from": 1, "count": 1}),
            json.dumps(
                {
                    "action": "recall",
                    "from": 1,
                    "count": 1,
                    "start": start,
                    "end": total,
                }
            ),
            json.dumps({"action": "done", "summary": "recalled"}),
            json.dumps(
                {
                    "commit": [],
                    "revert": [],
                    "ignore": [],
                    "escalate": [],
                }
            ),
        ]
        task = create_task(
            self.layout,
            "Recall a long earlier step",
            ["Read it back"],
            ["Any range is obtainable"],
            repo_id="main",
            test_command=[],
        )
        client = ScriptedModelClient(responses)
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        paged = client.requests[2][-1].content
        self.assertIn(f"{total} chars", paged)
        self.assertIn(f"{pages} page(s)", paged)
        self.assertIn("page 1 of", paged)
        self.assertIn("the tail", paged)
        self.assertIn("BEGIN-RECALL-", paged)
        self.assertIn(tail, paged)
        self.assertNotIn("-MIDDLE-RECALL-", paged)
        self.assertIn("request any character range with", paged)
        self.assertIn('"action": "recall"', paged)
        ranged = client.requests[3][-1].content
        self.assertIn(f"{total} chars", ranged)
        self.assertIn(f"characters {start}..{total}", ranged)
        self.assertIn(tail, ranged)
        self.assertTrue(ranged.rstrip("\n").endswith(tail))
        self.assertNotIn("-MIDDLE-RECALL-", ranged)
        self.assertIn("request any range with", ranged)

    def test_recall_reports_when_selected_steps_exceed_one_page(
        self,
    ) -> None:
        one = (
            "ONE-START-" + "u" * 9_000 + "-ONE-MIDDLE-"
            + "w" * 3_000 + "-ONE-END\n"
        )
        two = "TWO-START-" + "v" * 6_000 + "-TWO-END\n"
        (self.repo / "one.txt").write_text(one, encoding="utf-8")
        (self.repo / "two.txt").write_text(two, encoding="utf-8")
        responses = [
            json.dumps({"action": "read_file", "path": "one.txt"}),
            json.dumps({"action": "read_file", "path": "two.txt"}),
            json.dumps({"action": "recall", "from": 1, "count": 2}),
            json.dumps({"action": "done", "summary": "recalled both"}),
            json.dumps(
                {
                    "commit": [],
                    "revert": ["one.txt", "two.txt"],
                    "ignore": [],
                    "escalate": [],
                }
            ),
        ]
        task = create_task(
            self.layout,
            "Recall several steps",
            ["Read them back"],
            ["The rest is named"],
            repo_id="main",
            test_command=[],
        )
        client = ScriptedModelClient(responses)
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        recalled = client.requests[3][-1].content
        self.assertIn("page 1 of", recalled)
        self.assertIn("the tail", recalled)
        self.assertIn("ONE-START-", recalled)
        self.assertIn("TWO-END", recalled)
        self.assertNotIn("-ONE-MIDDLE-", recalled)
        self.assertRegex(recalled, r"\[recall: \d+ chars in steps 1\.\.2")
        self.assertIn("request any character range with", recalled)
        self.assertIn('"action": "recall"', recalled)

    def test_recall_reports_an_empty_range_past_the_recorded_steps(
        self,
    ) -> None:
        (self.repo / "small.txt").write_text(
            "SMALL-STEP-BODY\n", encoding="utf-8"
        )
        responses = [
            json.dumps({"action": "read_file", "path": "small.txt"}),
            json.dumps({"action": "recall", "from": 99, "count": 2}),
            json.dumps(
                {
                    "action": "recall",
                    "from": 1,
                    "count": 1,
                    "start": 100_000,
                    "end": 200_000,
                }
            ),
            json.dumps(
                {
                    "action": "recall",
                    "from": 1,
                    "count": 1,
                    "start": 1,
                    "end": 200_000,
                }
            ),
            json.dumps({"action": "done", "summary": "recalled"}),
            json.dumps(
                {
                    "commit": [],
                    "revert": ["small.txt"],
                    "ignore": [],
                    "escalate": [],
                }
            ),
        ]
        task = create_task(
            self.layout,
            "Recall past the recorded steps",
            ["Ask for an empty range"],
            ["The run continues to done"],
            repo_id="main",
            test_command=[],
        )
        client = ScriptedModelClient(responses)
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        past = client.requests[2][-1].content
        self.assertIn("recall range is empty", past)
        self.assertIn("99..100", past)
        self.assertIn("recorded steps 1..1", past)
        wider = client.requests[3][-1].content
        self.assertIn("recall range is empty", wider)
        self.assertIn("100000..200000", wider)
        self.assertIn("steps 1..1", wider)
        self.assertIn("request any character range with", wider)
        self.assertIn('"action": "recall"', wider)
        clamped = client.requests[4][-1].content
        self.assertIn("characters 1..", clamped)
        self.assertIn("SMALL-STEP-BODY", clamped)

    def test_an_oversized_observation_keeps_every_prompt_within_budget(
        self,
    ) -> None:
        from forgel.session_context import budget_for
        from forgel.tokens import count_tokens

        window = 32_768
        write_text(
            self.layout.control / "forgel.toml",
            render_project_config(
                "Test project", model_context_window=window
            ),
        )
        body = (
            "BEGIN-OVERSIZED-"
            + "h" * 50_000
            + "-MIDDLE-OVERSIZED-"
            + "k" * 50_000
            + "-OVERSIZED-TAIL"
        )
        (self.repo / "huge.txt").write_text(body, encoding="utf-8")
        (self.repo / "huge.py").write_text(
            "import sys\n"
            "from pathlib import Path\n"
            "sys.stdout.write("
            "Path('huge.txt').read_text(encoding='utf-8'))\n",
            encoding="utf-8",
        )
        observation = "exit code 0\n" + body
        self.assertGreater(count_tokens(observation), window)
        pages = (len(observation) + PAGE_CHARS - 1) // PAGE_CHARS
        budget = budget_for(window)
        task = create_task(
            self.layout,
            "Handle an observation larger than the window",
            ["Run the command"],
            ["The run reaches done"],
            repo_id="main",
            test_command=[],
        )
        responses = [
            json.dumps(
                {
                    "action": "run",
                    "command": [sys.executable, "huge.py"],
                }
            ),
            json.dumps(
                {
                    "action": "context_page",
                    "key": "obs-1",
                    "page": pages,
                }
            ),
            json.dumps(
                {"action": "done", "summary": "reached the tail"}
            ),
            json.dumps(
                {
                    "commit": [],
                    "revert": ["huge.py", "huge.txt"],
                    "ignore": [],
                    "escalate": [],
                }
            ),
        ]
        client = ScriptedModelClient(responses)
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        context = stored["result"]["context"]
        self.assertEqual(context["sessions"], 1)
        self.assertEqual(context["compactions"], 0)
        for request in client.requests:
            self.assertLessEqual(
                budget.usage(request), budget.usable
            )
        paged = client.requests[1][-1].content
        self.assertIn("BEGIN-OVERSIZED-", paged)
        self.assertIn("-OVERSIZED-TAIL", paged)
        self.assertNotIn("-MIDDLE-OVERSIZED-", paged)
        self.assertIn(f"{len(observation)} chars", paged)
        self.assertIn(f"{pages} page(s)", paged)
        self.assertIn('"key": "obs-1"', paged)
        tail = page_text(observation, pages)
        self.assertTrue(tail.endswith("-OVERSIZED-TAIL"))
        self.assertTrue(client.requests[2][-1].content.endswith(tail))

    def test_handoff_state_is_bounded_and_pages_survive_handover(
        self,
    ) -> None:
        from forgel.session_context import budget_for
        from forgel.tokens import count_tokens

        window = 12_000
        write_text(
            self.layout.control / "forgel.toml",
            render_project_config(
                "Test project", model_context_window=window
            ),
        )
        body = (
            "BEGIN-HANDOFF-"
            + "m" * 30_000
            + "-MIDDLE-HANDOFF-"
            + "n" * 30_000
            + "-HANDOFF-TAIL"
        )
        (self.repo / "big.txt").write_text(body, encoding="utf-8")
        (self.repo / "big.py").write_text(
            "import sys\n"
            "from pathlib import Path\n"
            "sys.stdout.write("
            "Path('big.txt').read_text(encoding='utf-8'))\n",
            encoding="utf-8",
        )
        observation = "exit code 0\n" + body
        self.assertGreater(count_tokens(observation), window)
        pages = (len(observation) + PAGE_CHARS - 1) // PAGE_CHARS
        budget = budget_for(window)
        task = create_task(
            self.layout,
            "Keep the handoff state bounded",
            ["Run the command"],
            ["The run reaches done"],
            repo_id="main",
            test_command=[],
        )
        responses = [
            json.dumps(
                {
                    "action": "run",
                    "command": [sys.executable, "big.py"],
                }
            ),
            json.dumps(
                {
                    "action": "context_page",
                    "key": "obs-1",
                    "page": pages,
                }
            ),
            json.dumps({"action": "delete_file", "path": "big.py"}),
            json.dumps({"action": "delete_file", "path": "big.txt"}),
            json.dumps({"action": "done", "summary": "kept the tail"}),
        ]
        client = ScriptedModelClient(responses)
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        context = stored["result"]["context"]
        self.assertGreaterEqual(context["sessions"], 2)
        self.assertLessEqual(context["sessions"], 4)
        state = self.layout.artifact(
            f"docs/program/agent/{task['id']}.state.md"
        ).read_text(encoding="utf-8")
        max_state = max(512, int(window * 0.05))
        self.assertLessEqual(count_tokens(state), max_state + 32)
        self.assertNotIn("BEGIN-HANDOFF-", state)
        self.assertNotIn("m" * 100, state)
        self.assertIn("long observation", state)
        self.assertIn("obs-1", state)
        self.assertIn("context_page", state)
        for index, request in enumerate(client.requests):
            self.assertLessEqual(
                budget.usage(request),
                budget.usable,
                f"request {index}",
            )
        tail = page_text(observation, pages)
        self.assertTrue(tail.endswith("-HANDOFF-TAIL"))
        self.assertTrue(
            any(
                request[-1].content.endswith(tail)
                for request in client.requests
            )
        )

    def test_a_failed_run_reports_the_changed_files(self) -> None:
        task = self._task()
        client = ScriptedModelClient(
            [
                json.dumps(
                    {"action": "read_file", "path": "README.md"}
                ),
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "README.md",
                        "content": "changed\n",
                    }
                ),
                json.dumps({"action": "fail", "reason": "stop"}),
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, task, log=lambda _m: None)
        self.assertEqual(result.status, "failed")
        self.assertIn("README.md", result.files_changed)

    def test_a_failed_command_keeps_its_partial_output(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        code, output = agent._run_command(
            self.layout,
            self.repo,
            [
                sys.executable,
                "-c",
                "import sys; "
                "sys.stderr.write('partial error'); sys.stderr.flush(); "
                "sys.exit(3)",
            ],
        )
        self.assertEqual(code, 3)
        self.assertIn("partial error", output)

    def test_agent_env_keeps_docker_client_config(self) -> None:
        parent = self.home / "parent-home"
        (parent / ".docker").mkdir(parents=True)
        with patch.dict(
            os.environ,
            {
                "HOME": str(parent),
                "DOCKER_HOST": "unix:///tmp/docker.sock",
                "TOP_SECRET": "leak",
            },
            clear=False,
        ):
            os.environ.pop("DOCKER_CONFIG", None)
            env = _safe_env(self.layout)
        self.assertEqual(
            env["HOME"],
            str(self.layout.root / ".forgel" / "agent-home"),
        )
        self.assertEqual(
            env["DOCKER_HOST"], "unix:///tmp/docker.sock"
        )
        self.assertEqual(
            env["DOCKER_CONFIG"], str(parent / ".docker")
        )
        self.assertNotIn("TOP_SECRET", env)

    def test_a_retry_prompt_keeps_previous_work(self) -> None:
        task = create_task(
            self.layout,
            "Add the missing evidence",
            ["Produce the compose evidence"],
            ["The evidence exists"],
            repo_id="main",
            test_command=[],
        )
        update_task(
            self.layout,
            task["id"],
            status="failed",
            result={
                "summary": "the template and its tests are already done",
                "failure": {
                    "kind": "agent",
                    "message": "the compose output is missing",
                },
                "review": {
                    "status": "fail",
                    "blocking": ["the Output section still says TODO"],
                    "requirements": [
                        {
                            "requirement": "compose evidence",
                            "verdict": "fail",
                            "note": "only expected output is provided",
                        }
                    ],
                },
                "files_changed": ["template/app.py"],
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        client = ScriptedModelClient(
            [json.dumps({"action": "done", "summary": "added evidence"})]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, stored, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        prompt = client.requests[0][1].content
        self.assertIn("This is a retry", prompt)
        self.assertIn("already done", prompt)
        self.assertIn("the compose output is missing", prompt)
        self.assertIn("the Output section still says TODO", prompt)
        self.assertIn("template/app.py", prompt)
        self.assertIn("Do not repeat finished work", prompt)
        self.assertNotIn("If the blocker is missing evidence", prompt)

    def test_a_retry_prompt_says_which_feedback_it_does_not_show(
        self,
    ) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        task = {
            "result": {
                "review": {
                    "blocking": [
                        f"defect {number}" for number in range(8)
                    ]
                },
                "feedback": [
                    f"note {number}" for number in range(7)
                ],
                "files_changed": [
                    f"file{number}.py" for number in range(25)
                ],
            }
        }
        text = agent._previous_attempt(task)
        self.assertIn("defect 4", text)
        self.assertNotIn("defect 5", text)
        self.assertIn("3 more blocking defects are not shown here", text)
        self.assertIn("2 more feedback items are not shown here", text)
        self.assertIn("5 more files are not shown here", text)

    def test_done_commits_only_the_task_files(self) -> None:
        parallel = self.repo / "parallel.py"
        parallel.write_text("value = 0\n", encoding="utf-8")
        task = create_task(
            self.layout,
            "Add a work file",
            ["Add a work file"],
            ["The work file is committed"],
            repo_id="main",
            test_command=[],
        )
        update_task(
            self.layout, task["id"], status="pending", result={}
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "work.py",
                        "content": "value = 2\n",
                    }
                ),
                json.dumps({"action": "done", "summary": "finished"}),
                json.dumps({"commit": ["work.py", ".gitignore"], "revert": [], "ignore": [], "escalate": [{"path": "parallel.py", "reason": "unrelated"}]}),
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, stored, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        tracked = _run(
            self.repo, "ls-files", "parallel.py", "work.py"
        ).stdout.split()
        self.assertEqual(sorted(tracked), ["work.py"])
        status = _run(
            self.repo, "status", "--porcelain"
        ).stdout.strip()
        self.assertIn("parallel.py", status)
        self.assertIn("work.py", result.files_changed)
        self.assertNotIn("parallel.py", result.files_changed)

    def test_a_failed_attempt_does_not_commit(self) -> None:
        parallel = self.repo / "parallel.py"
        parallel.write_text("value = 0\n", encoding="utf-8")
        task = create_task(
            self.layout,
            "Partial work",
            ["Write a work file"],
            ["The work is committed"],
            repo_id="main",
            test_command=[],
        )
        update_task(
            self.layout, task["id"], status="pending", result={}
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "work.py",
                        "content": "value = 2\n",
                    }
                ),
                json.dumps({"action": "fail", "reason": "not finished"}),
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, stored, log=lambda _m: None)
        self.assertEqual(result.status, "failed")
        tracked = _run(
            self.repo, "ls-files", "parallel.py", "work.py"
        ).stdout.split()
        self.assertEqual(tracked, [])
        status = _run(
            self.repo, "status", "--porcelain"
        ).stdout.strip()
        self.assertIn("work.py", status)
        self.assertIn("work.py", result.files_changed)

    def test_completion_attributes_earlier_session_files(self) -> None:
        leftover = self.repo / "leftover"
        leftover.mkdir()
        (leftover / "note.py").write_text("value = 1\n", encoding="utf-8")
        task = create_task(
            self.layout,
            "Finish a partial change",
            ["Keep the note", "Add a work file"],
            ["Everything is committed"],
            repo_id="main",
            test_command=[],
        )
        update_task(
            self.layout, task["id"], status="pending", result={}
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "work.py",
                        "content": "value = 2\n",
                    }
                ),
                json.dumps({"action": "done", "summary": "finished"}),
                json.dumps(
                    {"commit": ["work.py", "leftover/note.py", ".gitignore"], "revert": [], "ignore": [], "escalate": []}
                ),
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, stored, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        tracked = _run(
            self.repo, "ls-files", "leftover/note.py", "work.py"
        ).stdout.split()
        self.assertEqual(
            sorted(tracked), ["leftover/note.py", "work.py"]
        )
        self.assertEqual(
            _run(
                self.repo,
                "status",
                "--porcelain",
                "--",
                "leftover/note.py",
                "work.py",
            ).stdout.strip(),
            "",
        )
        self.assertIn("leftover/note.py", result.files_changed)

    def test_completion_reverts_temporary_files(self) -> None:
        task = create_task(
            self.layout,
            "Add a work file",
            ["Add a work file"],
            ["The work file is committed"],
            repo_id="main",
            test_command=[],
        )
        update_task(
            self.layout, task["id"], status="pending", result={}
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "work.py",
                        "content": "value = 1\n",
                    }
                ),
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "probe.py",
                        "content": "print('probe')\n",
                    }
                ),
                json.dumps({"action": "done", "summary": "done"}),
                json.dumps(
                    {
                        "commit": ["work.py", ".gitignore"],
                        "revert": ["probe.py"],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, stored, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        self.assertFalse((self.repo / "probe.py").exists())
        self.assertNotIn("probe.py", result.files_changed)
        tracked = _run(self.repo, "ls-files", "work.py").stdout.strip()
        self.assertEqual(tracked, "work.py")

    def test_completion_ignores_an_artifact(self) -> None:
        task = create_task(
            self.layout,
            "Add a work file",
            ["Add a work file"],
            ["The work file is committed"],
            repo_id="main",
            test_command=[],
        )
        update_task(
            self.layout, task["id"], status="pending", result={}
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "work.py",
                        "content": "value = 1\n",
                    }
                ),
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "debug.log",
                        "content": "a log\n",
                    }
                ),
                json.dumps({"action": "done", "summary": "done"}),
                json.dumps(
                    {
                        "commit": ["work.py"],
                        "revert": [],
                        "ignore": ["debug.log"],
                        "escalate": [],
                    }
                ),
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, stored, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        self.assertTrue((self.repo / "debug.log").exists())
        tracked = _run(self.repo, "ls-files", "debug.log").stdout.strip()
        self.assertEqual(tracked, "")
        gitignore = (self.repo / ".gitignore").read_text(encoding="utf-8")
        self.assertIn("/debug.log", gitignore)
        self.assertIn(".gitignore", result.files_changed)
        status = _run(self.repo, "status", "--porcelain").stdout
        self.assertNotIn("debug.log", status)

    def test_completion_escalates_unrelated_work(self) -> None:
        (self.repo / "other.py").write_text(
            "other = 1\n", encoding="utf-8"
        )
        task = create_task(
            self.layout,
            "Add a work file",
            ["Add a work file"],
            ["The work file is committed"],
            repo_id="main",
            test_command=[],
        )
        update_task(
            self.layout, task["id"], status="pending", result={}
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "work.py",
                        "content": "value = 1\n",
                    }
                ),
                json.dumps({"action": "done", "summary": "done"}),
                json.dumps(
                    {
                        "commit": ["work.py", ".gitignore"],
                        "revert": [],
                        "ignore": [],
                        "escalate": [
                            {
                                "path": "other.py",
                                "reason": "unrelated parallel work",
                            }
                        ],
                    }
                ),
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, stored, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        data = stored.get("result") or {}
        self.assertEqual(
            [item["path"] for item in data.get("escalated") or []],
            ["other.py"],
        )
        self.assertTrue((self.repo / "other.py").exists())
        status = _run(self.repo, "status", "--porcelain").stdout
        self.assertIn("other.py", status)
        artifact = self.layout.artifact(
            f"docs/program/escalations/{task['id']}.md"
        )
        self.assertTrue(artifact.exists())
        stages = [
            event["stage"]
            for event in self.ledger.events(self.project_id)
        ]
        self.assertIn("escalation", stages)

    def test_the_completion_step_retries_an_incomplete_decision(self) -> None:
        task = create_task(
            self.layout,
            "Add a work file",
            ["Add a work file"],
            ["The work file is committed"],
            repo_id="main",
            test_command=[],
        )
        update_task(
            self.layout, task["id"], status="pending", result={}
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "work.py",
                        "content": "value = 1\n",
                    }
                ),
                json.dumps({"action": "done", "summary": "done"}),
                json.dumps(
                    {
                        "commit": ["work.py"],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
                json.dumps(
                    {
                        "commit": ["work.py", ".gitignore"],
                        "revert": [],
                        "ignore": [],
                        "escalate": [],
                    }
                ),
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, stored, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        tracked = _run(self.repo, "ls-files", "work.py").stdout.strip()
        self.assertEqual(tracked, "work.py")


    def test_an_undecided_completion_falls_back_to_the_agents_files(self) -> None:
        parallel = self.repo / "parallel.py"
        parallel.write_text("value = 0\n", encoding="utf-8")
        task = create_task(
            self.layout,
            "Add a work file",
            ["Add a work file"],
            ["The work file is committed"],
            repo_id="main",
            test_command=[],
        )
        update_task(
            self.layout, task["id"], status="pending", result={}
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        invalid = json.dumps({"files": []})
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "write_file",
                        "path": "work.py",
                        "content": "value = 1\n",
                    }
                ),
                json.dumps({"action": "done", "summary": "done"}),
                invalid,
                invalid,
                invalid,
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, stored, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        self.assertIn("did not decide", result.summary)
        tracked = _run(self.repo, "ls-files", "work.py").stdout.strip()
        self.assertEqual(tracked, "work.py")
        status = _run(self.repo, "status", "--porcelain").stdout
        self.assertIn("parallel.py", status)
        final = get_task(self.layout, task["id"])
        assert final is not None
        escalated = [
            item["path"]
            for item in (final["result"].get("escalated") or [])
        ]
        self.assertIn("parallel.py", escalated)

    def test_a_retry_commits_files_left_by_an_earlier_attempt(self) -> None:
        leftover = self.repo / "leftover"
        leftover.mkdir()
        (leftover / "note.py").write_text("value = 1\n", encoding="utf-8")
        task = create_task(
            self.layout,
            "Finish a partial change",
            ["Keep the note"],
            ["The note is committed"],
            repo_id="main",
            test_command=[],
        )
        update_task(
            self.layout,
            task["id"],
            result={
                "summary": "earlier attempt",
                "files_changed": ["leftover/"],
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        client = ScriptedModelClient(
            [
                json.dumps(
                    {"action": "done", "summary": "already written"}
                ),
                json.dumps({"commit": ["leftover/note.py", ".gitignore"], "revert": [], "ignore": [], "escalate": []}),
            ]
        )
        result = CodingAgent(
            self.settings, self.ledger, client
        ).run(self.project, stored, log=lambda _m: None)
        self.assertEqual(result.status, "done", result.summary)
        tracked = _run(
            self.repo, "ls-files", "leftover/note.py"
        ).stdout.strip()
        self.assertEqual(tracked, "leftover/note.py")
        self.assertIn("leftover/note.py", result.files_changed)

    def test_daemon_processes_a_pending_task(self) -> None:
        task = self._task()
        client = ScriptedModelClient(self._responses())
        run_daemon(
            self.settings,
            self.ledger,
            once=True,
            log=lambda _m: None,
            client=client,
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "done")
        self.assertTrue((self.repo / "calc.py").exists())


if __name__ == "__main__":
    unittest.main()
