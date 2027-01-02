from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from forgel import command_output
from forgel.artifacts import write_text
from forgel.config import Settings
from forgel.daemon import run_once
from forgel.environment import Environment, render_environment
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import (
    ModelMessage,
    ModelReply,
    ScriptedModelClient,
    ToolCall,
)
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.task_review import (
    SYSTEM_PROMPT,
    _review_prompt,
    detected_test_removals,
    finish_reviewed,
    process_task_result,
    rerun_review,
    retry_failed_pushes,
    run_task_review,
    task_diff,
)
from forgel.task_qa import run_task_qa
from forgel.tasks import create_task, get_task, retry_task, update_task

REPO_ROOT = Path(__file__).resolve().parents[1]

PASS = json.dumps(
    {
        "verdict": "pass",
        "summary": "The change implements the requirements.",
        "requirements": [
            {"requirement": "It is done", "verdict": "pass", "note": ""}
        ],
        "blocking": [],
    }
)
FAIL = json.dumps(
    {
        "verdict": "fail",
        "summary": "The requirement is not met.",
        "requirements": [
            {"requirement": "It is done", "verdict": "fail", "note": "missing"}
        ],
        "blocking": ["The change does nothing"],
    }
)
PASS_PARTIAL = json.dumps(
    {
        "verdict": "pass",
        "summary": "Looks fine.",
        "requirements": [],
        "blocking": [],
    }
)


def _text_gate(
    decision: str = "agree",
    reason: str = "The review verdict is correct.",
    findings: list[dict] | None = None,
    errors: list[str] | None = None,
) -> str:
    return json.dumps(
        {
            "decision": decision,
            "reason": reason,
            "findings": list(findings or []),
            "errors": list(errors or []),
        }
    )


GATE_AGREE = _text_gate()
GATE_AGREE_BLOCKING = _text_gate(
    findings=[
        {
            "index": 1,
            "supported": True,
            "reason": "The recorded evidence supports the finding.",
            "evidence": "recorded QA outcome and acceptance checks",
        }
    ]
)


class _ReviewVerdictGateClient:
    """A tool-capable client for the reviewer and the review verdict gate."""

    supports_tools = True
    answers_local = True

    def __init__(
        self,
        reviewer_replies: list[ModelReply],
        gate_replies: list[ModelReply],
    ) -> None:
        self.reviewer_replies = list(reviewer_replies)
        self.gate_replies = list(gate_replies)
        self.reviewer_requests: list[list[ModelMessage]] = []
        self.reviewer_tools: list[list[dict]] = []
        self.gate_requests: list[tuple[list[ModelMessage], list[dict]]] = []

    def complete(self, messages, model=None):  # noqa: ANN001
        raise AssertionError("a tool-capable client must not take the text path")

    def complete_with_tools(self, messages, tools, model=None):  # noqa: ANN001
        system = messages[0].content if messages else ""
        if system == SYSTEM_PROMPT:
            self.reviewer_requests.append(list(messages))
            self.reviewer_tools.append(list(tools))
            if not self.reviewer_replies:
                raise AssertionError("no reviewer reply left")
            return self.reviewer_replies.pop(0)
        self.gate_requests.append((list(messages), list(tools)))
        if not self.gate_replies:
            raise AssertionError("no gate reply left")
        return self.gate_replies.pop(0)


def _review_gate_agree(
    reason: str = "The review verdict is correct.",
    findings: list[dict] | None = None,
    call_id: str = "gate-agree",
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


def _review_gate_return(
    errors: list[str],
    reason: str = "The review verdict is incorrect.",
    call_id: str = "gate-return",
) -> ModelReply:
    return ModelReply(
        "",
        tool_calls=(
            ToolCall(
                call_id,
                "return",
                json.dumps({"reason": reason, "errors": errors}),
            ),
        ),
    )


def _reviewer_pass(
    summary: str = "The change implements the requirements.",
    requirements: list[dict] | None = None,
    call_id: str = "review-pass",
) -> ModelReply:
    arguments = {
        "summary": summary,
        "requirements": list(
            [
                {
                    "requirement": "It is done",
                    "verdict": "pass",
                    "note": "",
                }
            ]
            if requirements is None
            else requirements
        ),
        "blocking": [],
    }
    return ModelReply(
        "",
        tool_calls=(ToolCall(call_id, "pass", json.dumps(arguments)),),
    )


def _reviewer_fail(
    summary: str = "The requirement is not met.",
    requirements: list[dict] | None = None,
    blocking: list[str] | None = None,
    call_id: str = "review-fail",
) -> ModelReply:
    arguments = {
        "summary": summary,
        "requirements": list(
            [
                {
                    "requirement": "It is done",
                    "verdict": "fail",
                    "note": "missing",
                }
            ]
            if requirements is None
            else requirements
        ),
        "blocking": list(
            ["The change does nothing"] if blocking is None else blocking
        ),
    }
    return ModelReply(
        "",
        tool_calls=(ToolCall(call_id, "fail", json.dumps(arguments)),),
    )


class ReviewerPromptTest(unittest.TestCase):
    def test_the_reviewer_requires_real_e2e(self) -> None:
        self.assertIn("real user experience", SYSTEM_PROMPT)
        self.assertIn("real UI", SYSTEM_PROMPT)
        self.assertIn("fake screen", SYSTEM_PROMPT)
        self.assertIn("recorded transcript", SYSTEM_PROMPT)
        self.assertIn("skipped end-to-end", SYSTEM_PROMPT)
        self.assertIn("is not a pass", SYSTEM_PROMPT)


class TaskReviewTest(unittest.TestCase):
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
            task_qa=True,
            task_review=True,
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        self.project_id = create_project(
            self.settings,
            self.ledger,
            "Review demo",
            "A demo project.",
            mode="brownfield",
        )
        self.project = self.ledger.get_project(self.project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])
        set_entries(
            self.layout,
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
        self.repo = self.layout.repo_path("main")
        self.repo.mkdir(parents=True)
        write_text(self.repo / "app.py", "value = 1\n")
        self._git("init", "-q", "-b", "main")
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "initial",
        )
        write_text(
            self.layout.control / "environment.yaml",
            render_environment(
                Environment(
                    image="python:3.12-slim",
                )
            ),
        )

    def _git(self, *args: str) -> None:
        subprocess.run(
            ["git", *args], cwd=self.repo, check=True,
            capture_output=True, text=True,
        )

    def _task(self, status: str = "done") -> dict:
        task = create_task(
            self.layout,
            "Do it",
            ["Do it"],
            ["It is done"],
            repo_id="main",
            test_command=["python", "-c", "print('task')"],
        )
        sha = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo, capture_output=True, text=True, check=True,
        ).stdout.strip()
        update_task(
            self.layout,
            task["id"],
            status=status,
            result={
                "summary": "implemented",
                "files_changed": ["app.py"],
                "git": {"base": sha, "head": sha},
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        return stored

    def test_diff_uses_only_attributed_commits(self) -> None:
        write_text(self.repo / "app.py", "value = 2\n")
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "agent change",
        )
        agent_sha = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo, capture_output=True, text=True, check=True,
        ).stdout.strip()
        write_text(self.repo / "other.py", "unrelated = True\n")
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "unrelated",
        )
        task = self._task()
        update_task(
            self.layout,
            task["id"],
            result={
                "summary": "implemented",
                "files_changed": ["app.py"],
                "git": {"commits": [agent_sha]},
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        diff = task_diff(self.layout, stored)
        self.assertIn("value = 2", diff)
        self.assertNotIn("unrelated", diff)
        prompt = _review_prompt(self.layout, stored)
        self.assertIn("Net change of the attributed work", prompt)
        self.assertIn("Commit series", prompt)

    def test_the_review_diff_leaves_out_work_committed_between_attempts(
        self,
    ) -> None:
        write_text(self.repo / "app.py", "value = 2\n")
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "first attempt",
        )
        first = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo, capture_output=True, text=True, check=True,
        ).stdout.strip()
        write_text(self.repo / "app.py", "value = 2\nforeign = True\n")
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "work of another task",
        )
        write_text(self.repo / "app.py", "value = 3\nforeign = True\n")
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "second attempt",
        )
        third = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo, capture_output=True, text=True, check=True,
        ).stdout.strip()
        task = self._task()
        update_task(
            self.layout,
            task["id"],
            result={
                "summary": "implemented",
                "files_changed": ["app.py"],
                "git": {"commits": [first, third]},
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        diff = task_diff(self.layout, stored)
        self.assertIn("+value = 2", diff)
        self.assertIn("+value = 3", diff)
        self.assertNotIn("+foreign = True", diff)

    def test_the_review_diff_ignores_reverted_work(self) -> None:
        write_text(self.repo / "app.py", "value = 2\n")
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "step one",
        )
        first = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo, capture_output=True, text=True, check=True,
        ).stdout.strip()
        write_text(self.repo / "app.py", "value = 1\n")
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "revert",
        )
        second = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo, capture_output=True, text=True, check=True,
        ).stdout.strip()
        task = self._task()
        update_task(
            self.layout,
            task["id"],
            result={
                "summary": "implemented",
                "files_changed": ["app.py"],
                "git": {"commits": [first, second]},
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        diff = task_diff(self.layout, stored)
        self.assertNotIn("value = 2", diff)
        self.assertIn("No net product changes", diff)

    def test_a_restored_test_is_not_reported_as_removed(self) -> None:
        test_file = self.repo / "tests" / "test_sample.py"
        test_file.parent.mkdir()
        test_file.write_text(
            "def test_old():\n    assert True\n", encoding="utf-8"
        )
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "add test",
        )
        first = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=self.repo,
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        test_file.write_text(
            "def test_new():\n    assert True\n", encoding="utf-8"
        )
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "rename test",
        )
        second = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=self.repo,
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        test_file.write_text(
            "def test_old():\n    assert True\n\n"
            "def test_new():\n    assert True\n",
            encoding="utf-8",
        )
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "restore test",
        )
        third = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=self.repo,
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        task = self._task()
        update_task(
            self.layout,
            task["id"],
            result={
                **task["result"],
                "files_changed": ["tests/test_sample.py"],
                "git": {
                    "base": first,
                    "head": third,
                    "commits": [first, second, third],
                },
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(
            detected_test_removals(self.layout, stored), []
        )

    def test_a_deleted_test_is_still_reported(self) -> None:
        test_file = self.repo / "tests" / "test_sample.py"
        test_file.parent.mkdir()
        test_file.write_text(
            "def test_old():\n    assert True\n", encoding="utf-8"
        )
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "add test",
        )
        first = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=self.repo,
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        test_file.write_text(
            "def test_new():\n    assert True\n", encoding="utf-8"
        )
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "delete test",
        )
        second = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=self.repo,
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        task = self._task()
        update_task(
            self.layout,
            task["id"],
            result={
                **task["result"],
                "files_changed": ["tests/test_sample.py"],
                "git": {
                    "base": first,
                    "head": second,
                    "commits": [first, second],
                },
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        removals = detected_test_removals(self.layout, stored)
        self.assertTrue(removals)
        self.assertTrue(
            any("test_old" in item for item in removals)
        )

    def test_the_completion_step_gets_its_own_role(self) -> None:
        stored = self._task()
        text = _review_prompt(
            self.layout, stored, process_role="completion step"
        )
        self.assertIn("You are the completion step.", text)
        self.assertNotIn("You are the reviewer.", text)

    def test_the_reviewer_keeps_its_own_role(self) -> None:
        stored = self._task()
        text = _review_prompt(self.layout, stored)
        self.assertIn("You are the reviewer.", text)

    def test_the_reviewer_receives_the_process_and_handoffs(self) -> None:
        stored = self._task()
        prompt = _review_prompt(self.layout, stored)
        self.assertIn("You are the reviewer.", prompt)
        self.assertIn("Control handoffs:", prompt)
        self.assertIn(
            "you hand control to runtime release train", prompt
        )

    def test_review_prompt_for_noop_uses_current_state(self) -> None:
        write_text(self.repo / "README.md", "README-MARKER\n")
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-s", "-m", "document it",
        )
        task = self._task()
        update_task(
            self.layout,
            task["id"],
            result={
                "summary": "already satisfied",
                "files_changed": [],
                "git": {},
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        prompt = _review_prompt(self.layout, stored)
        self.assertIn("README-MARKER", prompt)
        self.assertIn("Signed-off-by:", prompt)
        self.assertIn(
            "No product commits were attributed", prompt
        )

    def test_reviewer_retries_after_tool_markup(self) -> None:
        task = self._task()
        markup = (
            "<｜｜DSML｜｜ calls><｜｜DSML｜｜ invoke name=\"verdict\">"
            "</｜｜DSML｜｜ invoke></｜｜DSML｜｜ calls>"
        )
        client = ScriptedModelClient([markup, PASS, GATE_AGREE])
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.summary)
        self.assertIn(
            "tool-call markup", client.requests[1][-1].content
        )

    def test_reviewer_can_read_current_files(self) -> None:
        task = self._task()
        client = ScriptedModelClient(
            [
                json.dumps(
                    {"action": "read_file", "path": "app.py"}
                ),
                PASS,
                GATE_AGREE,
            ]
        )
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.summary)
        self.assertIn(
            "value = 1", client.requests[1][-1].content
        )

    def test_review_pass_is_recorded(self) -> None:
        task = self._task()
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            ScriptedModelClient([PASS, GATE_AGREE]),
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.summary)
        self.assertTrue((self.layout.root / result.report).exists())
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["result"]["review"]["status"], "pass")
        stages = [
            event["stage"] for event in self.ledger.events(self.project_id)
        ]
        self.assertIn("task_review", stages)

    def test_review_fail_fails_the_task(self) -> None:
        task = self._task()
        data = dict(task.get("result") or {})
        data["feedback"] = ["stale controller note"]
        update_task(self.layout, str(task["id"]), result=data)
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            ScriptedModelClient([FAIL, GATE_AGREE_BLOCKING]),
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "fail")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "failed")
        self.assertIn("task review failed", stored["result"]["summary"])
        self.assertEqual(
            stored["result"]["feedback"], ["The change does nothing"]
        )
        self.assertNotIn(
            "stale controller note", stored["result"]["feedback"]
        )

    def test_each_rework_records_its_own_review_event(self) -> None:
        task = self._task()
        for attempt in (0, 1):
            stored = get_task(self.layout, task["id"])
            assert stored is not None
            data = dict(stored.get("result") or {})
            data["rework_count"] = attempt
            update_task(self.layout, task["id"], result=data)
            current = get_task(self.layout, task["id"])
            assert current is not None
            run_task_review(
                self.settings,
                self.ledger,
                self.project,
                current,
                ScriptedModelClient([FAIL, GATE_AGREE_BLOCKING]),
                log=lambda _m: None,
            )
        events = [
            event
            for event in self.ledger.events(self.project_id)
            if event["stage"] == "task_review"
        ]
        self.assertEqual(len(events), 2)
        reworks = [
            json.loads(event["payload"])["rework"]
            for event in events
        ]
        self.assertEqual(reworks, [0, 1])

    def test_an_errored_review_can_be_rerun(self) -> None:
        settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            task_qa=False,
            task_review=True,
        )
        task = self._task()
        data = dict(task.get("result") or {})
        data["review"] = {
            "status": "error",
            "summary": "the review did not cover every acceptance criterion",
            "requirements": [],
            "blocking": [],
            "report": "",
        }
        update_task(
            self.layout,
            task["id"],
            status="review",
            result=data,
        )
        updated = rerun_review(
            settings,
            self.ledger,
            self.project,
            task["id"],
            ScriptedModelClient([PASS, GATE_AGREE]),
            log=lambda _m: None,
        )
        self.assertEqual(updated["status"], "done")
        self.assertEqual(
            updated["result"]["review"]["status"], "pass"
        )

    def test_only_a_review_task_can_be_rereviewed(self) -> None:
        task = create_task(
            self.layout,
            "Waiting",
            ["Do it"],
            ["It is done"],
            repo_id="main",
            test_command=[],
        )
        with self.assertRaises(ValueError):
            rerun_review(
                self.settings,
                self.ledger,
                self.project,
                task["id"],
                ScriptedModelClient([PASS]),
                log=lambda _m: None,
            )

    def test_a_marked_requirements_document_is_refused_on_every_work_path(
        self,
    ) -> None:
        from forgel import specs

        task = self._task(status="review")
        document = self.layout.artifact(specs.document_path(task))
        document.parent.mkdir(parents=True, exist_ok=True)
        write_text(document, specs.CANCEL_NOTE + "\n# Task\n")
        self.assertTrue(specs.cancelled(self.layout, task))

        with self.assertRaisesRegex(ValueError, "cancelled"):
            rerun_review(
                self.settings,
                self.ledger,
                self.project,
                task["id"],
                ScriptedModelClient([PASS]),
                log=lambda _m: None,
            )
        process_task_result(
            self.settings,
            self.ledger,
            self.project,
            task,
            ScriptedModelClient([PASS]),
            log=lambda _m: None,
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "review")

    def test_a_failed_task_can_be_rereviewed_repeatedly(self) -> None:
        settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            task_qa=False,
            task_review=True,
        )
        task = self._task()
        for _attempt in range(3):
            data = dict(task.get("result") or {})
            data["review"] = {
                "status": "fail",
                "summary": "the reviewer rejected the change",
                "requirements": [],
                "blocking": ["old finding"],
                "report": "",
            }
            update_task(
                self.layout,
                task["id"],
                status="failed",
                result=data,
            )
            updated = rerun_review(
                settings,
                self.ledger,
                self.project,
                task["id"],
                ScriptedModelClient([PASS, GATE_AGREE]),
                log=lambda _m: None,
            )
            self.assertEqual(updated["status"], "done")
            self.assertEqual(
                updated["result"]["review"]["status"], "pass"
            )
            task = updated

    def test_a_verdict_must_cover_every_criterion(self) -> None:
        task = self._task()
        client = ScriptedModelClient([PASS_PARTIAL, PASS, GATE_AGREE])
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.summary)
        self.assertEqual(len(client.requests), 3)
        self.assertIn(
            "cover every acceptance criterion",
            client.requests[1][-1].content,
        )

    def _task_with_two_criteria(self) -> dict:
        task = create_task(
            self.layout,
            "Do two things",
            ["Do two things"],
            ["One is done", "Two is done"],
            repo_id="main",
            test_command=["python", "-c", "print('task')"],
        )
        sha = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo, capture_output=True, text=True, check=True,
        ).stdout.strip()
        update_task(
            self.layout,
            task["id"],
            status="done",
            result={
                "summary": "implemented",
                "files_changed": ["app.py"],
                "git": {"base": sha, "head": sha},
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        return stored

    def test_a_review_missing_a_criterion_names_it_and_is_asked_again(
        self,
    ) -> None:
        task = self._task_with_two_criteria()
        partial = json.dumps(
            {
                "verdict": "pass",
                "summary": "Looks fine.",
                "requirements": [
                    {"requirement": "One is done", "verdict": "pass", "note": ""}
                ],
                "blocking": [],
            }
        )
        complete = json.dumps(
            {
                "verdict": "pass",
                "summary": "Looks fine.",
                "requirements": [
                    {"requirement": "One is done", "verdict": "pass", "note": ""},
                    {"requirement": "Two is done", "verdict": "pass", "note": ""},
                ],
                "blocking": [],
            }
        )
        client = ScriptedModelClient([partial, complete, GATE_AGREE])
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(result.status, "pass", result.summary)
        self.assertEqual(len(client.requests), 3)
        correction = client.requests[1][-1].content
        self.assertIn("does not cover every acceptance criterion", correction)
        self.assertIn("Two is done", correction)

    def test_a_review_missing_a_criterion_is_not_accepted(self) -> None:
        task = self._task_with_two_criteria()
        partial = json.dumps(
            {
                "verdict": "pass",
                "summary": "Looks fine.",
                "requirements": [
                    {"requirement": "One is done", "verdict": "pass", "note": ""}
                ],
                "blocking": [],
            }
        )
        client = ScriptedModelClient([partial])
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(result.status, "error")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertNotEqual(stored["status"], "done")
        self.assertIn(
            "Two is done", client.requests[1][-1].content
        )

    def test_a_review_passing_a_failed_criterion_is_rejected(self) -> None:
        task = self._task()
        wrong = json.dumps(
            {
                "verdict": "pass",
                "summary": "All good.",
                "requirements": [
                    {
                        "requirement": "It is done",
                        "verdict": "fail",
                        "note": "not done",
                    }
                ],
                "blocking": [],
            }
        )
        client = ScriptedModelClient([wrong])
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(result.status, "error")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertNotEqual(stored["status"], "done")
        correction = client.requests[1][-1].content
        self.assertIn(
            "the verdict is pass while acceptance criterion 'It is done' "
            "failed",
            correction,
        )

    def test_a_review_passing_a_blocking_finding_is_rejected(self) -> None:
        task = self._task()
        wrong = json.dumps(
            {
                "verdict": "pass",
                "summary": "All good.",
                "requirements": [
                    {"requirement": "It is done", "verdict": "pass", "note": ""}
                ],
                "blocking": ["The change breaks the widget"],
            }
        )
        client = ScriptedModelClient([wrong])
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(result.status, "error")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertNotEqual(stored["status"], "done")
        self.assertEqual(
            stored["result"]["review"]["status"], "error"
        )
        correction = client.requests[1][-1].content
        self.assertIn(
            "the verdict is pass while blocking states: "
            "The change breaks the widget",
            correction,
        )

    def test_a_review_passing_a_failed_recorded_check_is_rejected(
        self,
    ) -> None:
        task = self._task()
        data = dict(task.get("result") or {})
        data["qa"] = {
            "status": "pass",
            "runtime": "local",
            "checks": [
                {
                    "criterion": "task test command",
                    "command": "python -c \"print('task')\"",
                    "verdict": "fail",
                    "exit_code": 1,
                }
            ],
        }
        update_task(self.layout, task["id"], result=data)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        client = ScriptedModelClient(
            [PASS, FAIL, GATE_AGREE_BLOCKING]
        )
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            stored,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(result.status, "fail")
        self.assertEqual(len(client.requests), 3)
        correction = client.requests[1][-1].content
        self.assertIn(
            "recorded check for 'task test command' did not pass (exit 1)",
            correction,
        )
        final = get_task(self.layout, task["id"])
        assert final is not None
        self.assertNotEqual(final["status"], "done")

    def test_a_review_fail_with_no_finding_is_rejected(self) -> None:
        task = self._task()
        empty_fail = json.dumps(
            {
                "verdict": "fail",
                "summary": "It is not right.",
                "requirements": [
                    {"requirement": "It is done", "verdict": "pass", "note": ""}
                ],
                "blocking": [],
            }
        )
        client = ScriptedModelClient(
            [empty_fail, FAIL, GATE_AGREE_BLOCKING]
        )
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(result.status, "fail")
        self.assertEqual(len(client.requests), 3)
        correction = client.requests[1][-1].content
        self.assertIn(
            "the verdict is fail but the review states no blocking finding "
            "or failed criterion",
            correction,
        )

    def test_a_review_without_a_valid_verdict_is_asked_again(self) -> None:
        task = self._task()
        client = ScriptedModelClient(
            ["not json"] * 6 + [PASS, GATE_AGREE]
        )
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(result.status, "pass", result.summary)
        self.assertEqual(len(client.requests), 8)

    def test_unusable_review_is_an_error_not_a_pass(self) -> None:
        task = self._task()
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            ScriptedModelClient(["not json"]),
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "error")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        # No verdict is a failed stage, not a parked acceptance: the runtime
        # returns to it and retries the review.
        self.assertEqual(stored["status"], "failed")
        # It is an interruption of the run, not a defect of the change: the
        # record says where the run stopped and that the stage can be asked
        # for again, so the controlling agent decides from it.
        failure = stored["result"]["failure"]
        self.assertEqual(failure["kind"], "infrastructure")
        self.assertTrue(failure["retryable"])
        self.assertEqual(stored["result"]["review"]["status"], "error")
        self.assertIn("no verdict", stored["result"]["summary"])

    def test_a_green_review_finishes_the_task_without_a_wait(self) -> None:
        task = self._task()
        process_task_result(
            self.settings,
            self.ledger,
            self.project,
            task,
            ScriptedModelClient([PASS, GATE_AGREE]),
            log=lambda _m: None,
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "done")
        self.assertNotIn("acceptance", stored["result"])
        events = [
            event["stage"] for event in self.ledger.events(self.project_id)
        ]
        self.assertNotIn("task_accept", events)
        self.assertEqual(
            self.ledger.approvals(self.project_id, f"task:{stored['id']}"),
            [],
        )

    def test_a_stale_escalation_does_not_keep_a_green_task_waiting(self) -> None:
        from forgel import escalation_routing

        task = self._task()
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        update_task(
            self.layout,
            task["id"],
            status="review",
            result={
                **dict(stored.get("result") or {}),
                "review": {"status": "pass"},
                "escalated": [
                    {
                        "path": "already-handled.py",
                        "reason": "decided elsewhere",
                    }
                ],
            },
        )
        actions = escalation_routing.route_escalated_files(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            log=lambda _m: None,
        )
        self.assertIn(f"finished:{task['id']}", actions)
        final = get_task(self.layout, task["id"])
        assert final is not None
        self.assertEqual(final["status"], "done")

    def test_an_escalated_task_still_finishes_on_its_green_review(self) -> None:
        task = self._task()
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        write_text(self.repo / "extra.py", "value = 2\n")
        update_task(
            self.layout,
            task["id"],
            result={
                **dict(stored.get("result") or {}),
                "escalated": [
                    {
                        "path": "extra.py",
                        "reason": "belongs to another task",
                    }
                ],
            },
        )
        process_task_result(
            self.settings,
            self.ledger,
            self.project,
            task,
            ScriptedModelClient([PASS, GATE_AGREE]),
            log=lambda _m: None,
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "done")
        self.assertNotIn("acceptance", stored["result"])
        # The escalated file is a separate decision and does not keep the
        # reviewed task from finishing.
        self.assertEqual(
            stored["result"]["escalated"][0]["path"], "extra.py"
        )

    def test_a_green_review_finishes_without_an_acceptance_policy(self) -> None:
        self.settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            task_qa=True,
            task_review=True,
        )
        task = self._task()
        process_task_result(
            self.settings,
            self.ledger,
            self.project,
            task,
            ScriptedModelClient([PASS, GATE_AGREE]),
            log=lambda _m: None,
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "done")
        self.assertNotIn("acceptance", stored["result"])

    def test_a_task_parked_for_an_acceptance_is_left_untouched(self) -> None:
        self.settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            task_qa=True,
            task_review=True,
        )
        task = self._task(status="review")
        old_acceptance = {
            "status": "pending",
            "reason": "review passed; acceptance required",
        }
        update_task(
            self.layout,
            task["id"],
            status="review",
            result={
                **task["result"],
                "qa": {"status": "pass", "review_required": False},
                "review": {"status": "pass"},
                "acceptance": dict(old_acceptance),
            },
        )
        before = get_task(self.layout, task["id"])
        assert before is not None
        run_once(self.settings, self.ledger, log=lambda _m: None)
        final = get_task(self.layout, task["id"])
        assert final is not None
        self.assertEqual(final["status"], "review")
        self.assertEqual(final["finished_at"], before["finished_at"])
        self.assertEqual(final["result"]["acceptance"], old_acceptance)
        self.assertEqual(
            self.ledger.approvals(self.project_id, f"task:{task['id']}"),
            [],
        )
        events = [
            event["stage"] for event in self.ledger.events(self.project_id)
        ]
        self.assertNotIn("task_accept", events)
        # An explicit re-review finishes it and still leaves the old record.
        finished = rerun_review(
            self.settings,
            self.ledger,
            self.project,
            task["id"],
            ScriptedModelClient([PASS, GATE_AGREE]),
            log=lambda _m: None,
        )
        self.assertEqual(finished["status"], "done")
        self.assertEqual(finished["result"]["acceptance"], old_acceptance)

    def test_a_review_only_task_finishes_on_its_green_review(self) -> None:
        self.settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            task_qa=True,
            task_review=True,
        )
        task = self._task(status="review")
        old_acceptance = {
            "status": "pending",
            "reason": "acceptance checks require review",
        }
        update_task(
            self.layout,
            task["id"],
            status="review",
            result={
                **task["result"],
                "qa": {"status": "pass", "review_required": True},
                "review": {"status": "pass"},
                "acceptance": dict(old_acceptance),
            },
        )
        process_task_result(
            self.settings,
            self.ledger,
            self.project,
            task,
            ScriptedModelClient([PASS, GATE_AGREE]),
            log=lambda _m: None,
            skip_qa=True,
        )
        finished = get_task(self.layout, task["id"])
        assert finished is not None
        self.assertEqual(finished["status"], "done")
        self.assertTrue(finished["result"]["qa"]["review_required"])
        self.assertEqual(finished["result"]["acceptance"], old_acceptance)

    def test_daemon_runs_qa_review_and_finishes_the_task(
        self,
    ) -> None:
        task = create_task(
            self.layout,
            "Add a note",
            ["Create note.md"],
            ["It is done"],
            repo_id="main",
            test_command=["python", "-c", "print('task')"],
        )
        responses = [
            json.dumps(
                {
                    "action": "write_file",
                    "path": "note.md",
                    "content": "# Note\n",
                }
            ),
            json.dumps(
                {"action": "done", "summary": "added the note"}
            ),
            json.dumps(
                {"commit": ["note.md", ".gitignore"], "revert": [], "ignore": [], "escalate": []}
            ),
            PASS,
            GATE_AGREE,
        ]
        processed = run_once(
            self.settings,
            self.ledger,
            log=lambda _m: None,
            client=ScriptedModelClient(responses),
        )
        self.assertIn(self.project_id, processed)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "done", stored["result"])
        self.assertNotIn("acceptance", stored["result"])
        self.assertEqual(
            stored["result"]["qa"]["status"], "pass"
        )
        self.assertEqual(
            stored["result"]["review"]["status"], "pass"
        )
        self.assertNotEqual(
            stored["result"]["git"]["base"],
            stored["result"]["git"]["head"],
        )
        events = [
            event["stage"] for event in self.ledger.events(self.project_id)
        ]
        self.assertNotIn("task_accept", events)
        self.assertEqual(
            self.ledger.approvals(self.project_id, f"task:{stored['id']}"),
            [],
        )

    def test_a_stopped_task_does_not_block_the_remaining_tasks(
        self,
    ) -> None:
        write_text(
            self.layout.control / "environment.yaml",
            render_environment(
                Environment(
                    image="python:3.12-slim",
                )
            ),
        )
        first = create_task(
            self.layout,
            "First",
            ["Write a note"],
            ["It is done"],
            repo_id="main",
            plan_id="p1",
            order=1,
        )
        second = create_task(
            self.layout,
            "Second",
            ["Write another note"],
            ["The note exists"],
            repo_id="main",
            plan_id="p1",
            order=2,
        )
        responses = [
            json.dumps(
                {
                    "action": "write_file",
                    "path": "note.md",
                    "content": "# Note\n",
                }
            ),
            json.dumps({"action": "done", "summary": "added the note"}),
            json.dumps(
                {
                    "commit": ["note.md", ".gitignore"],
                    "revert": [],
                    "ignore": [],
                    "escalate": [],
                }
            ),
            FAIL,
            GATE_AGREE_BLOCKING,
            json.dumps(
                {"operation": "stop", "reason": "the run failed"}
            ),
        ]
        run_once(
            self.settings,
            self.ledger,
            log=lambda _m: None,
            client=ScriptedModelClient(responses),
        )
        stored = get_task(self.layout, first["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "blocked")
        self.assertIn(
            "stopped by the controller", stored["result"]["summary"]
        )
        dependent = get_task(self.layout, second["id"])
        assert dependent is not None
        # No deterministic cascade: the next task is left for its own run
        # and the controlling agent's decision, not marked as blocked.
        self.assertEqual(dependent["status"], "pending")
        self.assertNotIn("blocked_by", dependent["result"])

    def _deleted_test_diff(self) -> tuple[str, str]:
        test_dir = self.repo / "tests"
        test_dir.mkdir(exist_ok=True)
        (test_dir / "test_old.py").write_text(
            "def test_old():\n    assert True\n", encoding="utf-8"
        )
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "add test",
        )
        base = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo, capture_output=True, text=True, check=True,
        ).stdout.strip()
        (test_dir / "test_old.py").unlink()
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "remove test",
        )
        head = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo, capture_output=True, text=True, check=True,
        ).stdout.strip()
        return base, head

    def test_a_deleted_test_without_justification_fails_review(
        self,
    ) -> None:
        base, head = self._deleted_test_diff()
        task = self._task()
        data = dict(task.get("result") or {})
        data["git"] = {"base": base, "head": head}
        update_task(self.layout, task["id"], result=data)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            stored,
            None,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "fail")
        self.assertTrue(
            any(
                "tests/test_old.py" in item
                for item in result.blocking
            )
        )

    def test_a_justified_deleted_test_goes_to_the_reviewer(self) -> None:
        base, head = self._deleted_test_diff()
        task = self._task()
        data = dict(task.get("result") or {})
        data["git"] = {"base": base, "head": head}
        data["test_removals"] = [
            {
                "test": "tests/test_old.py",
                "reason": "removed",
                "replacement": "",
            }
        ]
        update_task(self.layout, task["id"], result=data)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            stored,
            ScriptedModelClient([PASS, GATE_AGREE]),
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.summary)

    def test_a_disabled_review_finishes_the_task(self) -> None:
        self.settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            task_qa=True,
            task_review=False,
        )
        # The work pipeline keeps a task that reached its own result running
        # until the stages after it close, so a task whose review is off
        # arrives at the finish with that running status.
        task = self._task(status="running")
        process_task_result(
            self.settings,
            self.ledger,
            self.project,
            task,
            ScriptedModelClient([]),
            log=lambda _m: None,
        )
        final = get_task(self.layout, task["id"])
        assert final is not None
        self.assertEqual(final["status"], "done")
        self.assertNotIn("acceptance", final["result"])
        # The outcome the cycle reached is the task's own result.
        self.assertEqual(final["result"]["summary"], "implemented")
        self.assertEqual(final["result"]["files_changed"], ["app.py"])
        self.assertEqual(final["result"]["review"]["status"], "skipped")

    def test_reviewer_handles_a_batch_of_actions_and_a_verdict(
        self,
    ) -> None:
        task = self._task()
        client = ScriptedModelClient(
            [
                json.dumps(
                    [
                        {"action": "list_files", "path": "."},
                        json.loads(PASS),
                    ]
                ),
                GATE_AGREE,
            ]
        )
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.summary)


    def test_a_green_review_pushes_the_finished_task(self) -> None:
        bare = self.home / "remote.git"
        subprocess.run(
            ["git", "init", "--bare", "-q", str(bare)], check=True
        )
        subprocess.run(
            ["git", "remote", "add", "origin", str(bare)],
            cwd=self.repo,
            check=True,
            capture_output=True,
            text=True,
        )
        self._git("push", "-u", "origin", "main")
        write_text(self.repo / "app.py", "value = 2\n")
        self._git("add", "-A")
        self._git(
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "reviewed change",
        )
        task = self._task(status="review")
        update_task(
            self.layout,
            str(task["id"]),
            result={
                **dict(task.get("result") or {}),
                "review": {"status": "pass"},
            },
        )
        updated = finish_reviewed(
            self.settings,
            self.ledger,
            self.project,
            task,
        )
        self.assertEqual(updated["status"], "done")
        log = subprocess.run(
            ["git", "--git-dir", str(bare), "log", "--format=%s", "main"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        self.assertIn("reviewed change", log)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(
            stored["result"]["push"]["status"], "pushed"
        )

    def test_a_failed_push_is_retried_after_acceptance(self) -> None:
        bare = self.home / "remote.git"
        subprocess.run(
            ["git", "init", "--bare", "-q", str(bare)], check=True
        )
        subprocess.run(
            ["git", "remote", "add", "origin", str(bare)],
            cwd=self.repo,
            check=True,
            capture_output=True,
            text=True,
        )
        self._git("push", "-u", "origin", "main")
        write_text(self.repo / "app.py", "value = 2\n")
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "accepted change",
        )
        task = self._task()
        update_task(
            self.layout,
            str(task["id"]),
            status="done",
            result={
                "acceptance": {
                    "status": "accepted",
                    "actor": "auto",
                    "at": "2026-11-20T00:00:00+00:00",
                    "notes": "",
                },
                "files_changed": ["app.py"],
                "push": {
                    "status": "failed",
                    "repo": "main",
                    "branch": "",
                    "detail": "ssh: Could not resolve hostname",
                    "attempts": 1,
                    "next_at": "",
                },
            },
        )

        pushed = retry_failed_pushes(
            self.settings, self.ledger, self.project
        )

        self.assertEqual(pushed, [task["id"]])
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(
            stored["result"]["push"]["status"], "pushed"
        )
        self.assertEqual(stored["result"]["push"]["attempts"], 2)
        log = subprocess.run(
            ["git", "--git-dir", str(bare), "log", "--format=%s", "main"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        self.assertIn("accepted change", log)

    def test_a_failed_push_is_retried_without_an_acceptance_record(
        self,
    ) -> None:
        bare = self.home / "remote.git"
        subprocess.run(
            ["git", "init", "--bare", "-q", str(bare)], check=True
        )
        subprocess.run(
            ["git", "remote", "add", "origin", str(bare)],
            cwd=self.repo,
            check=True,
            capture_output=True,
            text=True,
        )
        self._git("push", "-u", "origin", "main")
        write_text(self.repo / "app.py", "value = 3\n")
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "reviewed change",
        )
        task = self._task()
        update_task(
            self.layout,
            str(task["id"]),
            status="done",
            result={
                "files_changed": ["app.py"],
                "push": {
                    "status": "failed",
                    "repo": "main",
                    "branch": "",
                    "detail": "ssh: Could not resolve hostname",
                    "attempts": 1,
                    "next_at": "",
                },
            },
        )

        pushed = retry_failed_pushes(
            self.settings, self.ledger, self.project
        )

        self.assertEqual(pushed, [task["id"]])
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(
            stored["result"]["push"]["status"], "pushed"
        )

    def test_the_legacy_acceptance_handlers_are_gone(self) -> None:
        from forgel import task_review
        from forgel import tasks as tasks_module

        for name in (
            "confirm_complete",
            "reject_task",
            "accept_parked_green_tasks",
        ):
            with self.subTest(name=name):
                self.assertFalse(hasattr(task_review, name))
        self.assertFalse(hasattr(tasks_module, "reconcile_accepted"))

    def test_an_old_acceptance_record_is_left_exactly_as_it_is(
        self,
    ) -> None:
        task = self._task(status="review")
        old_acceptance = {
            "status": "accepted",
            "actor": "owner",
            "at": "2026-11-20T00:00:00+00:00",
            "notes": "recorded before acceptance was removed",
        }
        update_task(
            self.layout,
            str(task["id"]),
            status="review",
            result={
                **dict(task.get("result") or {}),
                "review": {"status": "pass"},
                "files_changed": ["app.py"],
                "acceptance": dict(old_acceptance),
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        delivered = dict(stored["result"])

        finished = finish_reviewed(
            self.settings,
            self.ledger,
            self.project,
            stored,
        )

        self.assertEqual(finished["status"], "done")
        self.assertEqual(
            finished["result"]["files_changed"],
            delivered["files_changed"],
        )
        self.assertEqual(
            finished["result"]["acceptance"], old_acceptance
        )
        stages = [
            event["stage"] for event in self.ledger.events(self.project_id)
        ]
        self.assertNotIn("task_accept", stages)

    def test_no_configuration_value_holds_a_task_for_an_acceptance(
        self,
    ) -> None:
        import os
        from dataclasses import replace
        from unittest.mock import patch

        self.assertEqual(
            {
                name
                for name in Settings.__dataclass_fields__
                if "accept" in name.lower()
            },
            set(),
        )
        with patch.dict(
            os.environ,
            {
                "FORGEL_TASK_ACCEPT": "human",
                "FORGEL_ACCEPTANCE": "human",
            },
        ):
            settings = replace(
                Settings.from_env(self.home),
                task_qa=True,
                task_review=True,
            )
        task = self._task(status="pending")
        process_task_result(
            settings,
            self.ledger,
            self.project,
            task,
            ScriptedModelClient([PASS, GATE_AGREE]),
            log=lambda _m: None,
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "done")
        self.assertNotIn("acceptance", stored["result"])

    def test_a_failed_review_leaves_the_task_unfinished(self) -> None:
        task = self._task()
        process_task_result(
            self.settings,
            self.ledger,
            self.project,
            task,
            ScriptedModelClient([FAIL, GATE_AGREE_BLOCKING]),
            log=lambda _m: None,
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "failed")
        self.assertNotIn("acceptance", stored["result"])
        retried = retry_task(self.layout, task["id"])
        self.assertEqual(retried["status"], "pending")
        self.assertNotIn("resume_stage", retried["result"])

    def test_a_legacy_acceptance_stage_is_not_resumed(self) -> None:
        task = create_task(
            self.layout,
            "Wait for a decision",
            ["Do it"],
            ["It is done"],
            repo_id="main",
            test_command=["python", "-c", "print('task')"],
        )
        update_task(
            self.layout,
            str(task["id"]),
            status="pending",
            result={
                "qa": {"status": "pass"},
                "review": {"status": "pass"},
                "resume_stage": "acceptance",
            },
        )
        with patch("forgel.daemon.process_task_result") as pipeline, patch(
            "forgel.daemon.CodingAgent"
        ) as agent:
            agent.return_value.run.return_value = SimpleNamespace(
                status="paused", control=None
            )
            run_once(
                self.settings,
                self.ledger,
                log=lambda _m: None,
                client=ScriptedModelClient([]),
            )
        pipeline.assert_not_called()
        self.assertTrue(agent.called)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertNotEqual(stored["status"], "done")
        self.assertNotIn("acceptance", stored["result"])

    def test_a_native_review_verdict_gate_confirms_a_passing_verdict(
        self,
    ) -> None:
        task = self._task()
        client = _ReviewVerdictGateClient(
            [_reviewer_pass()], [_review_gate_agree()]
        )
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(result.status, "pass", result.summary)
        self.assertEqual(len(client.reviewer_requests), 1)
        self.assertEqual(len(client.gate_requests), 1)
        _messages, tools = client.gate_requests[0]
        self.assertEqual(
            [tool["function"]["name"] for tool in tools],
            ["agree", "return", "context_page"],
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        review = stored["result"]["review"]
        gate = review["verdict_gate"]
        self.assertEqual(gate["decision"], "agree")
        self.assertEqual(gate["calls"], 1)
        self.assertEqual(gate["evidence"]["criteria"], ["It is done"])
        self.assertEqual(review["returned"]["status"], "pass")
        self.assertEqual(review["blocking"], [])

    def test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict(
        self,
    ) -> None:
        task = self._task()
        errors = ["The blocking finding contradicts the recorded checks."]
        client = _ReviewVerdictGateClient(
            [_reviewer_fail(), _reviewer_pass()],
            [_review_gate_return(errors), _review_gate_agree()],
        )
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(result.status, "pass", result.summary)
        self.assertEqual(len(client.reviewer_requests), 2)
        correction = client.reviewer_requests[1][-1].content
        self.assertIn(errors[0], correction)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        review = stored["result"]["review"]
        history = review["verdict_gate_history"]
        self.assertEqual(
            [entry["decision"] for entry in history],
            ["return", "agree"],
        )
        self.assertEqual(history[0]["errors"], errors)
        self.assertEqual(review["verdict_gate"]["decision"], "agree")
        self.assertEqual(stored["status"], "done")

    def test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict(
        self,
    ) -> None:
        task = self._task()
        wrong_fail = json.dumps(
            {
                "verdict": "fail",
                "summary": "Rejected.",
                "requirements": [
                    {
                        "requirement": "It is done",
                        "verdict": "fail",
                        "note": "not done",
                    }
                ],
                "blocking": ["The change does nothing"],
            }
        )
        errors = ["The blocking finding contradicts the recorded checks."]
        client = ScriptedModelClient(
            [
                wrong_fail,
                _text_gate(
                    decision="return",
                    reason="The review verdict is incorrect.",
                    errors=errors,
                ),
                PASS,
                GATE_AGREE,
            ]
        )
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(result.status, "pass", result.summary)
        self.assertEqual(len(client.requests), 4)
        self.assertIn(
            "Return the gate JSON now",
            client.requests[1][-1].content,
        )
        correction = client.requests[2][-1].content
        self.assertIn(errors[0], correction)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        review = stored["result"]["review"]
        history = review["verdict_gate_history"]
        self.assertEqual(
            [entry["decision"] for entry in history],
            ["return", "agree"],
        )
        self.assertEqual(history[0]["errors"], errors)
        self.assertEqual(review["verdict_gate"]["decision"], "agree")
        self.assertEqual(stored["status"], "done")

    def test_a_native_review_verdict_gate_filters_findings(self) -> None:
        task = self._task()
        judgements = [
            {
                "index": 1,
                "supported": True,
                "reason": "The recorded change breaks the widget.",
                "evidence": "recorded QA outcome 'pass' and acceptance checks",
            },
            {
                "index": 2,
                "supported": False,
                "reason": "The unused import is not a defect in the record.",
                "evidence": "the recorded acceptance checks passed",
            },
        ]
        client = _ReviewVerdictGateClient(
            [
                _reviewer_fail(
                    summary="Rejected.",
                    requirements=[
                        {
                            "requirement": "It is done",
                            "verdict": "fail",
                            "note": "not done",
                        }
                    ],
                    blocking=[
                        "The change breaks the widget",
                        "The import is unused",
                    ],
                )
            ],
            [_review_gate_agree(findings=judgements)],
        )
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(result.status, "fail")
        self.assertEqual(result.blocking, ["The change breaks the widget"])
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "failed")
        review = stored["result"]["review"]
        self.assertEqual(review["blocking"], ["The change breaks the widget"])
        self.assertEqual(
            review["returned"]["blocking"],
            ["The change breaks the widget", "The import is unused"],
        )
        gate = review["verdict_gate"]
        self.assertEqual(
            [entry["text"] for entry in gate["retained_findings"]],
            ["The change breaks the widget"],
        )
        self.assertEqual(
            [entry["text"] for entry in gate["rejected_findings"]],
            ["The import is unused"],
        )
        rejected = gate["rejected_findings"][0]
        self.assertEqual(
            rejected["reason"],
            "The unused import is not a defect in the record.",
        )
        self.assertEqual(
            rejected["evidence"],
            "the recorded acceptance checks passed",
        )
        self.assertEqual(gate["evidence"]["criteria"], ["It is done"])
        self.assertEqual(
            stored["result"]["feedback"], ["The change breaks the widget"]
        )
        report = self.layout.root / result.report
        self.assertIn("## Verdict Gate", report.read_text(encoding="utf-8"))
        self.assertIn(
            "The unused import is not a defect in the record.",
            report.read_text(encoding="utf-8"),
        )

    def test_a_contradicted_review_verdict_is_recorded_and_returned(
        self,
    ) -> None:
        task = self._task()
        data = dict(task.get("result") or {})
        data["qa"] = {
            "status": "pass",
            "runtime": "local",
            "checks": [
                {
                    "criterion": "task test command",
                    "command": "python -c \"print('task')\"",
                    "verdict": "fail",
                    "exit_code": 1,
                }
            ],
        }
        update_task(self.layout, task["id"], result=data)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        client = _ReviewVerdictGateClient(
            [_reviewer_pass(), _reviewer_fail()], [_review_gate_agree()]
        )
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            stored,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(result.status, "fail")
        self.assertEqual(len(client.gate_requests), 1)
        correction = client.reviewer_requests[1][-1].content
        self.assertIn(
            "recorded check for 'task test command' did not pass (exit 1)",
            correction,
        )
        final = get_task(self.layout, task["id"])
        assert final is not None
        review = final["result"]["review"]
        history = review["verdict_gate_history"]
        self.assertEqual(history[0]["decision"], "return")
        self.assertIn(
            "recorded check for 'task test command' did not pass (exit 1)",
            history[0]["errors"][0],
        )
        self.assertEqual(review["verdict_gate"]["decision"], "agree")
        self.assertEqual(final["status"], "failed")

    def test_native_and_text_review_gate_paths_reach_the_same_record(
        self,
    ) -> None:
        mixed = json.dumps(
            {
                "verdict": "fail",
                "summary": "Rejected.",
                "requirements": [
                    {
                        "requirement": "It is done",
                        "verdict": "fail",
                        "note": "not done",
                    }
                ],
                "blocking": [
                    "The change breaks the widget",
                    "The import is unused",
                ],
            }
        )
        judgements = [
            {
                "index": 1,
                "supported": True,
                "reason": "The recorded change breaks the widget.",
                "evidence": "recorded QA outcome 'pass' and acceptance checks",
            },
            {
                "index": 2,
                "supported": False,
                "reason": "The unused import is not a defect in the record.",
                "evidence": "the recorded acceptance checks passed",
            },
        ]
        reason = "The failing verdict is supported."
        native_task = self._task()
        native_client = _ReviewVerdictGateClient(
            [
                _reviewer_fail(
                    summary="Rejected.",
                    requirements=[
                        {
                            "requirement": "It is done",
                            "verdict": "fail",
                            "note": "not done",
                        }
                    ],
                    blocking=[
                        "The change breaks the widget",
                        "The import is unused",
                    ],
                )
            ],
            [_review_gate_agree(reason=reason, findings=judgements)],
        )
        native = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            native_task,
            native_client,
            log=lambda _m: None,
        )
        fallback_task = self._task()
        fallback_client = ScriptedModelClient(
            [
                mixed,
                _text_gate(reason=reason, findings=judgements),
            ]
        )
        fallback = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            fallback_task,
            fallback_client,
            log=lambda _m: None,
        )

        self.assertEqual(len(native_client.gate_requests), 1)
        self.assertEqual(len(fallback_client.requests), 2)
        self.assertIn(
            "Return the gate JSON now",
            fallback_client.requests[1][-1].content,
        )
        self.assertEqual(native.status, fallback.status)
        native_stored = get_task(self.layout, native_task["id"])
        fallback_stored = get_task(self.layout, fallback_task["id"])
        assert native_stored is not None and fallback_stored is not None
        native_review = native_stored["result"]["review"]
        fallback_review = fallback_stored["result"]["review"]
        self.assertEqual(
            native_review["blocking"], ["The change breaks the widget"]
        )
        self.assertEqual(
            native_review["blocking"], fallback_review["blocking"]
        )
        self.assertEqual(
            native_review["returned"], fallback_review["returned"]
        )
        self.assertEqual(
            native_review["returned"]["blocking"],
            ["The change breaks the widget", "The import is unused"],
        )
        for key in (
            "decision",
            "reason",
            "errors",
            "retained_findings",
            "rejected_findings",
            "evidence",
        ):
            self.assertEqual(
                native_review["verdict_gate"][key],
                fallback_review["verdict_gate"][key],
                key,
            )
        retained = fallback_review["verdict_gate"]["retained_findings"][0]
        self.assertEqual(retained["reason"], judgements[0]["reason"])
        self.assertEqual(retained["evidence"], judgements[0]["evidence"])
        rejected = fallback_review["verdict_gate"]["rejected_findings"][0]
        self.assertEqual(rejected["reason"], judgements[1]["reason"])
        self.assertEqual(rejected["evidence"], judgements[1]["evidence"])
        self.assertEqual(
            [entry["decision"] for entry in native_review[
                "verdict_gate_history"
            ]],
            [entry["decision"] for entry in fallback_review[
                "verdict_gate_history"
            ]],
        )
        self.assertEqual(
            native_stored["status"], fallback_stored["status"]
        )

    def test_review_prompt_carries_long_failed_check_first_and_tail(
        self,
    ) -> None:
        task = self._task()
        body = (
            "BEGIN-MARKER-"
            + "Q" * 9_000
            + "-MIDDLE-MARKER-"
            + "R" * 9_000
            + "-TAIL-MARKER"
        )
        data = dict(task.get("result") or {})
        data["qa"] = {
            "status": "fail",
            "runtime": "local",
            "checks": [
                {
                    "criterion": "task test command",
                    "command": "python -c fail",
                    "verdict": "fail",
                    "exit_code": 1,
                    "output": body,
                }
            ],
        }
        update_task(self.layout, task["id"], result=data)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        prompt = _review_prompt(self.layout, stored)
        total = command_output.page_count(body)
        self.assertIn(command_output.page(body, 1), prompt)
        self.assertIn(command_output.page(body, total), prompt)
        self.assertIn(f"{len(body)} chars", prompt)
        self.assertIn(f"{total} page(s)", prompt)
        self.assertIn('"key": "check-output:1"', prompt)
        self.assertIn("context_page", prompt)
        self.assertNotIn("-MIDDLE-MARKER-", prompt)
        self.assertNotIn(body, prompt)

    def test_review_prompt_carries_short_failed_check_output_whole(
        self,
    ) -> None:
        task = self._task()
        body = "SHORT-FAILURE-BEGIN-MARKER-SHORT-FAILURE-TAIL-MARKER"
        data = dict(task.get("result") or {})
        data["qa"] = {
            "status": "fail",
            "runtime": "local",
            "checks": [
                {
                    "criterion": "task test command",
                    "command": "python -c fail",
                    "verdict": "fail",
                    "exit_code": 1,
                    "output": body,
                }
            ],
        }
        update_task(self.layout, task["id"], result=data)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        prompt = _review_prompt(self.layout, stored)
        self.assertIn(body, prompt)

    def test_a_failed_check_pages_reach_the_reviewer_without_rerun(
        self,
    ) -> None:
        counter = self.home / "review-runs.txt"
        body = (
            "BEGIN-MARKER-"
            + "Q" * 9_000
            + "-MIDDLE-MARKER-"
            + "R" * 9_000
            + "-TAIL-MARKER"
        )
        script_path = self.repo / "long_check.py"
        script_path.write_text(
            "import sys\n"
            "from pathlib import Path\n"
            f"Path({str(counter)!r}).open('a').write('run\\n')\n"
            f"sys.stdout.write({body!r})\n"
            "sys.exit(1)\n",
            encoding="utf-8",
        )
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", "long check",
        )
        task = create_task(
            self.layout,
            "Run the long check",
            ["The check runs."],
            ["It is done"],
            repo_id="main",
            test_command=["python3", "long_check.py"],
        )
        sha = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        update_task(
            self.layout,
            task["id"],
            result={
                "summary": "implemented",
                "files_changed": ["app.py"],
                "git": {"base": sha, "head": sha},
            },
        )
        qa = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(qa.status, "fail", qa.output)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        failing = next(
            item
            for item in stored["result"]["qa"]["checks"]
            if item["verdict"] == "fail"
        )
        output = str(failing["output"])
        total = command_output.page_count(output)
        self.assertGreater(total, 1)
        tail = command_output.page(output, total)
        self.assertIn("-TAIL-MARKER", tail)
        self.assertEqual(
            len(counter.read_text(encoding="utf-8").splitlines()), 1
        )
        page_request = json.dumps(
            {
                "action": "context_page",
                "key": "check-output:1",
                "page": total,
            }
        )
        first_client = ScriptedModelClient(
            [page_request, FAIL, GATE_AGREE_BLOCKING]
        )
        first = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            stored,
            first_client,
            log=lambda _m: None,
        )
        self.assertEqual(first.status, "fail", first.summary)
        prompt = first_client.requests[0][1].content
        self.assertIn(command_output.page(output, 1), prompt)
        self.assertIn(tail, prompt)
        self.assertIn(f"{len(output)} chars", prompt)
        self.assertIn(f"{total} page(s)", prompt)
        self.assertIn("context_page", prompt)
        self.assertNotIn("-MIDDLE-MARKER-", prompt)
        page_reply = first_client.requests[1][-1].content
        self.assertIn(f"(page {total}/{total})", page_reply)
        observation = page_reply.split("Observations:\n", 1)[-1].split(
            "\n\nReturn another", 1
        )[0]
        self.assertTrue(observation.endswith(tail))
        self.assertEqual(
            len(counter.read_text(encoding="utf-8").splitlines()), 1
        )
        later = get_task(self.layout, task["id"])
        assert later is not None
        second_client = ScriptedModelClient(
            [page_request, FAIL, GATE_AGREE_BLOCKING]
        )
        second = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            later,
            second_client,
            log=lambda _m: None,
        )
        self.assertEqual(second.status, "fail")
        self.assertIn(tail, second_client.requests[0][1].content)
        self.assertIn(tail, second_client.requests[1][-1].content)
        self.assertEqual(
            len(counter.read_text(encoding="utf-8").splitlines()), 1
        )

    def test_a_withheld_failed_check_tail_fails_the_review_naming_it(
        self,
    ) -> None:
        task = self._task()
        body = (
            "BEGIN-MARKER-"
            + "Q" * 9_000
            + "-MIDDLE-MARKER-"
            + "R" * 9_000
            + "-TAIL-MARKER"
        )
        data = dict(task.get("result") or {})
        data["qa"] = {
            "status": "fail",
            "runtime": "local",
            "checks": [
                {
                    "criterion": "task test command",
                    "command": "python -c fail",
                    "verdict": "fail",
                    "exit_code": 1,
                    "output": body,
                }
            ],
        }
        update_task(self.layout, task["id"], result=data)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        client = ScriptedModelClient([])
        with patch(
            "forgel.task_review._review_material_text",
            return_value="(withheld)",
        ):
            result = run_task_review(
                self.settings,
                self.ledger,
                self.project,
                stored,
                client,
                log=lambda _m: None,
            )
        self.assertEqual(result.status, "fail")
        self.assertIn("missing tail", result.summary)
        self.assertTrue(
            any("missing tail" in item for item in result.blocking)
        )
        self.assertEqual(client.requests, [])
        final = get_task(self.layout, task["id"])
        assert final is not None
        self.assertEqual(final["status"], "failed")
        self.assertEqual(final["result"]["review"]["status"], "fail")
        self.assertIn(
            "missing tail", final["result"]["review"]["summary"]
        )
        self.assertIn(
            "missing tail", final["result"]["failure"]["message"]
        )


if __name__ == "__main__":
    unittest.main()
