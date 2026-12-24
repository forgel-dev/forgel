from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from forgel.artifacts import write_text
from forgel.config import Settings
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
    REVIEW_DECLARATION,
    REVIEW_DECISION_ACTIONS,
    SYSTEM_PROMPT,
    review_declaration,
    run_task_review,
)
from forgel.tasks import create_task, get_task, update_task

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


def _gate_agree(
    reason: str = "The review verdict is correct.",
    findings: list[dict] | None = None,
    call_id: str = "gate-agree",
) -> ModelReply:
    arguments: dict = {"reason": reason}
    if findings is not None:
        arguments["findings"] = findings
    return ModelReply(
        "",
        tool_calls=(ToolCall(call_id, "agree", json.dumps(arguments)),),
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


class _NativeReviewerClient:
    """A tool-capable client serving the reviewer and the review verdict gate."""

    supports_tools = True
    answers_local = True

    def __init__(
        self,
        reviewer_replies: list[ModelReply],
        gate_replies: list[ModelReply] | None = None,
    ) -> None:
        self.reviewer_replies = list(reviewer_replies)
        self.gate_replies = list(gate_replies or [])
        self.reviewer_requests: list[list[ModelMessage]] = []
        self.reviewer_tools: list[list[dict]] = []
        self.gate_requests: list[tuple[list[ModelMessage], list[dict]]] = []
        self.complete_calls = 0

    def complete(self, messages, model=None):  # noqa: ANN001
        self.complete_calls += 1
        raise AssertionError(
            "a tool-capable reviewer must not take the text path"
        )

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


class ReviewDeclarationTest(unittest.TestCase):
    def test_the_declaration_offers_only_review_stage_actions(self) -> None:
        declaration = review_declaration()
        names = set(declaration.names)
        self.assertEqual(
            names,
            {
                "list_files",
                "read_file",
                "search_files",
                "web_search",
                "web_fetch",
                "context_page",
                "pass",
                "fail",
            },
        )
        self.assertEqual(
            set(REVIEW_DECLARATION.decision_names),
            set(REVIEW_DECISION_ACTIONS),
        )
        for forbidden in (
            "write_file",
            "edit_file",
            "run",
            "done",
            "agree",
            "return",
            "submit_audit",
            "produce_plan",
            "ask_user",
            "retry",
            "stop",
            "replan",
        ):
            self.assertNotIn(forbidden, names)

    def test_each_review_action_declares_its_inputs(self) -> None:
        tools = {
            tool["function"]["name"]: tool["function"]
            for tool in review_declaration().tool_specs()
        }
        for name in ("pass", "fail"):
            properties = tools[name]["parameters"]["properties"]
            self.assertIn("summary", properties)
            self.assertIn("requirements", properties)
            self.assertIn("blocking", properties)
        self.assertIn(
            "path", tools["read_file"]["parameters"]["properties"]
        )
        self.assertIn(
            "pattern", tools["search_files"]["parameters"]["properties"]
        )
        self.assertIn(
            "query", tools["web_search"]["parameters"]["properties"]
        )
        self.assertIn(
            "url", tools["web_fetch"]["parameters"]["properties"]
        )
        self.assertIn(
            "key", tools["context_page"]["parameters"]["properties"]
        )
        self.assertIn(
            "page", tools["context_page"]["parameters"]["properties"]
        )


class TaskReviewNativeTest(unittest.TestCase):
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
            "Native review demo",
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
            render_environment(Environment(image="python:3.12-slim")),
        )

    def _git(self, *args: str) -> None:
        subprocess.run(
            ["git", *args],
            cwd=self.repo,
            check=True,
            capture_output=True,
            text=True,
        )

    def _task(self) -> dict:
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
            cwd=self.repo,
            capture_output=True,
            text=True,
            check=True,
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

    def _review(self, task: dict, client):  # noqa: ANN001, ANN202
        return run_task_review(
            self.settings,
            self.ledger,
            self.project,
            task,
            client,
            log=lambda _m: None,
        )

    def test_native_pass_records_verdict_from_the_declared_action(self) -> None:
        task = self._task()
        client = _NativeReviewerClient(
            [_reviewer_pass()], [_gate_agree()]
        )
        result = self._review(task, client)

        self.assertEqual(result.status, "pass", result.summary)
        self.assertEqual(client.complete_calls, 0)
        self.assertEqual(len(client.reviewer_requests), 1)
        self.assertEqual(
            [tool["function"]["name"] for tool in client.reviewer_tools[0]],
            list(REVIEW_DECLARATION.names),
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        review = stored["result"]["review"]
        self.assertEqual(review["status"], "pass")
        self.assertEqual(
            review["summary"], "The change implements the requirements."
        )
        self.assertEqual(
            review["requirements"],
            [{"requirement": "It is done", "verdict": "pass", "note": ""}],
        )
        self.assertEqual(review["blocking"], [])

    def test_native_context_page_serves_a_failed_check_tail(self) -> None:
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
        from forgel import command_output

        total = command_output.page_count(body)
        tail = command_output.page(body, total)
        judgements = [
            {
                "index": 1,
                "supported": True,
                "reason": "The recorded failing check supports it.",
                "evidence": "the recorded failed check output",
            }
        ]
        client = _NativeReviewerClient(
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "page-tail",
                            "context_page",
                            json.dumps(
                                {
                                    "key": "check-output:1",
                                    "page": total,
                                }
                            ),
                        ),
                    ),
                ),
                _reviewer_fail(),
            ],
            [_gate_agree(findings=judgements)],
        )
        result = self._review(stored, client)

        self.assertEqual(result.status, "fail")
        initial = client.reviewer_requests[0][1].content
        self.assertIn(command_output.page(body, 1), initial)
        self.assertIn(tail, initial)
        self.assertIn(f"{total} page(s)", initial)
        self.assertIn("context_page", initial)
        self.assertNotIn("-MIDDLE-MARKER-", initial)
        page_reply = client.reviewer_requests[1][-1].content
        self.assertIn(f"(page {total}/{total})", page_reply)
        self.assertIn(tail, page_reply)

    def test_native_fail_records_findings_from_the_call_not_prose(
        self,
    ) -> None:
        task = self._task()
        prose = json.dumps(
            {
                "verdict": "pass",
                "summary": "Everything is fine.",
                "requirements": [
                    {
                        "requirement": "It is done",
                        "verdict": "pass",
                        "note": "",
                    }
                ],
                "blocking": [],
            }
        )
        arguments = {
            "summary": "The change breaks the widget.",
            "requirements": [
                {
                    "requirement": "It is done",
                    "verdict": "fail",
                    "note": "the widget is broken",
                }
            ],
            "blocking": ["The change breaks the widget"],
        }
        judgements = [
            {
                "index": 1,
                "supported": True,
                "reason": "The recorded change breaks the widget.",
                "evidence": "recorded QA outcome 'pass' and acceptance checks",
            }
        ]
        reply = ModelReply(
            prose,
            tool_calls=(ToolCall("call-fail", "fail", json.dumps(arguments)),),
        )
        client = _NativeReviewerClient(
            [reply], [_gate_agree(findings=judgements)]
        )
        result = self._review(task, client)

        self.assertEqual(result.status, "fail")
        self.assertEqual(result.blocking, ["The change breaks the widget"])
        self.assertEqual(result.summary, "The change breaks the widget.")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "failed")
        review = stored["result"]["review"]
        self.assertEqual(review["returned"]["summary"], arguments["summary"])
        self.assertEqual(review["returned"]["blocking"], arguments["blocking"])
        self.assertEqual(
            review["returned"]["requirements"], arguments["requirements"]
        )
        self.assertEqual(review["blocking"], arguments["blocking"])

    def test_native_research_action_runs_before_the_decision(self) -> None:
        task = self._task()
        client = _NativeReviewerClient(
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "read-1",
                            "read_file",
                            json.dumps(
                                {"path": "app.py", "repo_id": "main"}
                            ),
                        ),
                    ),
                ),
                _reviewer_pass(),
            ],
            [_gate_agree()],
        )
        result = self._review(task, client)

        self.assertEqual(result.status, "pass", result.summary)
        self.assertEqual(len(client.reviewer_requests), 2)
        tool_messages = [
            message
            for message in client.reviewer_requests[1]
            if message.role == "tool"
        ]
        self.assertEqual(len(tool_messages), 1)
        self.assertEqual(tool_messages[0].tool_call_id, "read-1")
        self.assertIn("0001| value = 1", tool_messages[0].content)

    def test_a_call_outside_the_review_actions_is_refused(self) -> None:
        task = self._task()
        client = _NativeReviewerClient(
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "write-1",
                            "write_file",
                            json.dumps(
                                {"path": "other.py", "content": "x = 1\n"}
                            ),
                        ),
                    ),
                ),
                _reviewer_pass(),
            ],
            [_gate_agree()],
        )
        result = self._review(task, client)

        self.assertEqual(result.status, "pass", result.summary)
        self.assertEqual(len(client.reviewer_requests), 2)
        self.assertFalse((self.repo / "other.py").exists())
        tool_messages = [
            message
            for message in client.reviewer_requests[1]
            if message.role == "tool"
        ]
        self.assertEqual(len(tool_messages), 1)
        self.assertIn("unknown action", tool_messages[0].content)

    def test_a_text_only_native_answer_is_not_accepted_as_a_verdict(
        self,
    ) -> None:
        task = self._task()
        markup = (
            '<｜｜DSML｜｜ calls><｜｜DSML｜｜ invoke name="pass">'
            "</｜｜DSML｜｜ invoke></｜｜DSML｜｜ calls>"
        )
        client = _NativeReviewerClient(
            [
                ModelReply(PASS),
                ModelReply(
                    json.dumps(
                        {
                            "action": "pass",
                            "summary": "Text action.",
                            "requirements": [],
                        }
                    )
                ),
                ModelReply(markup),
                _reviewer_pass(),
            ],
            [_gate_agree()],
        )
        result = self._review(task, client)

        self.assertEqual(result.status, "pass", result.summary)
        self.assertEqual(len(client.reviewer_requests), 4)
        self.assertEqual(len(client.gate_requests), 1)
        for index in (1, 2, 3):
            reask = client.reviewer_requests[index][-1]
            self.assertEqual(reask.role, "user")
            self.assertIn("declared", reask.content)
        self.assertIn(
            "tool-call markup", client.reviewer_requests[3][-1].content
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        review = stored["result"]["review"]
        self.assertEqual(review["summary"], "The change implements the requirements.")

    def test_repeated_unstructured_answers_keep_asking(self) -> None:
        task = self._task()
        replies = [ModelReply(f"verdict written as prose {index}") for index in range(12)]
        client = _NativeReviewerClient(
            [*replies, _reviewer_pass()], [_gate_agree()]
        )
        result = self._review(task, client)

        self.assertEqual(result.status, "pass", result.summary)
        self.assertEqual(len(client.reviewer_requests), 13)
        self.assertEqual(len(client.gate_requests), 1)

    def test_text_fallback_keeps_pass_and_fail_outcomes(self) -> None:
        gate_agree_blocking = json.dumps(
            {
                "decision": "agree",
                "reason": "The review verdict is correct.",
                "findings": [
                    {
                        "index": 1,
                        "supported": True,
                        "reason": "The recorded evidence supports the finding.",
                        "evidence": "recorded QA outcome and acceptance checks",
                    }
                ],
                "errors": [],
            }
        )
        gate_agree = json.dumps(
            {
                "decision": "agree",
                "reason": "The review verdict is correct.",
                "findings": [],
                "errors": [],
            }
        )
        pass_task = self._task()
        pass_result = self._review(
            pass_task, ScriptedModelClient([PASS, gate_agree])
        )
        fail_task = self._task()
        fail_result = self._review(
            fail_task,
            ScriptedModelClient([FAIL, gate_agree_blocking]),
        )

        self.assertEqual(pass_result.status, "pass", pass_result.summary)
        self.assertEqual(pass_result.blocking, [])
        self.assertEqual(fail_result.status, "fail")
        self.assertEqual(fail_result.blocking, ["The change does nothing"])
        fail_stored = get_task(self.layout, fail_task["id"])
        assert fail_stored is not None
        self.assertEqual(fail_stored["status"], "failed")
        self.assertEqual(
            fail_stored["result"]["review"]["blocking"],
            ["The change does nothing"],
        )

    def test_native_and_text_paths_record_the_same_review(self) -> None:
        cases = [
            (
                {"verdict": "pass", "summary": "The change implements the requirements.", "requirements": [{"requirement": "It is done", "verdict": "pass", "note": ""}], "blocking": []},
                _reviewer_pass(),
                _gate_agree(),
                json.dumps(
                    {
                        "decision": "agree",
                        "reason": "The review verdict is correct.",
                        "findings": [],
                        "errors": [],
                    }
                ),
            ),
            (
                {"verdict": "fail", "summary": "The change breaks the widget.", "requirements": [{"requirement": "It is done", "verdict": "fail", "note": "the widget is broken"}], "blocking": ["The change breaks the widget"]},
                _reviewer_fail(
                    summary="The change breaks the widget.",
                    requirements=[
                        {
                            "requirement": "It is done",
                            "verdict": "fail",
                            "note": "the widget is broken",
                        }
                    ],
                    blocking=["The change breaks the widget"],
                ),
                _gate_agree(
                    findings=[
                        {
                            "index": 1,
                            "supported": True,
                            "reason": "The recorded change breaks the widget.",
                            "evidence": "recorded QA outcome 'pass' and acceptance checks",
                        }
                    ]
                ),
                json.dumps(
                    {
                        "decision": "agree",
                        "reason": "The review verdict is correct.",
                        "findings": [
                            {
                                "index": 1,
                                "supported": True,
                                "reason": "The recorded change breaks the widget.",
                                "evidence": "recorded QA outcome 'pass' and acceptance checks",
                            }
                        ],
                        "errors": [],
                    }
                ),
            ),
        ]
        for text_result, native_reply, gate_reply, gate_text in cases:
            with self.subTest(verdict=text_result["verdict"]):
                native_task = self._task()
                native = self._review(
                    native_task,
                    _NativeReviewerClient([native_reply], [gate_reply]),
                )
                fallback_task = self._task()
                fallback = self._review(
                    fallback_task,
                    ScriptedModelClient([json.dumps(text_result), gate_text]),
                )
                self.assertEqual(native.status, fallback.status)
                self.assertEqual(native.blocking, fallback.blocking)
                self.assertEqual(native.summary, fallback.summary)
                self.assertEqual(
                    native.requirements, fallback.requirements
                )
                native_stored = get_task(self.layout, native_task["id"])
                fallback_stored = get_task(self.layout, fallback_task["id"])
                assert native_stored is not None
                assert fallback_stored is not None
                native_review = native_stored["result"]["review"]
                fallback_review = fallback_stored["result"]["review"]
                for key in (
                    "status",
                    "summary",
                    "requirements",
                    "blocking",
                    "returned",
                ):
                    self.assertEqual(
                        native_review[key], fallback_review[key], key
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
