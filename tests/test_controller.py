from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from forgel import transcripts
from forgel.artifacts import write_text
from forgel.config import Settings
from forgel.controller import (
    OPERATIONS,
    RELEASE_ACTIONS,
    TASK_ACTIONS,
    ControllerError,
    ControllerOperationRefused,
    _window,
    decide,
    release_action,
    task_action,
)
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ModelError, ModelUnavailable, ScriptedModelClient
from forgel.projects import create_project
from forgel.tasks import create_task

REPO_ROOT = Path(__file__).resolve().parents[1]


class _TransportFlakyClient:
    def __init__(self, failures: int, response: str) -> None:
        self.failures = failures
        self.response = response
        self.last_usage = None

    def complete(self, messages, model=None):  # type: ignore[no-untyped-def]
        if self.failures:
            self.failures -= 1
            raise ModelError("the connection timed out")
        return self.response


class ControllerTest(unittest.TestCase):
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
        project_id = create_project(
            self.settings, self.ledger, "controller", "A brief."
        )
        self.project = self.ledger.get_project(project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])

    def _decide(self, response: str):
        return decide(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            "task_failure",
            {"failure": {"kind": "code", "message": "the test failed"}},
            ScriptedModelClient([response]),
            log=lambda _m: None,
        )

    def test_a_decision_is_parsed(self) -> None:
        decision = self._decide(
            json.dumps(
                {
                    "operation": "rework",
                    "reason": "the test is missing",
                    "feedback": ["Add the test for the new branch"],
                }
            )
        )
        self.assertEqual(decision.operation, "rework")
        self.assertEqual(decision.reason, "the test is missing")
        self.assertEqual(
            decision.feedback, ["Add the test for the new branch"]
        )

    def test_an_unanswered_decision_ends_without_asking_again(self) -> None:
        client = ScriptedModelClient(["I cannot decide."])
        with self.assertRaises(ControllerError) as caught:
            decide(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                "task_failure",
                {"failure": {"kind": "code", "message": "bad"}},
                client,
                log=lambda _m: None,
            )
        self.assertIn(
            "no answer could be obtained", str(caught.exception)
        )
        self.assertEqual(len(client.requests), 1)

    def test_an_unknown_operation_ends_the_decision(self) -> None:
        client = ScriptedModelClient(
            [
                json.dumps({"operation": "deploy"}),
                json.dumps({"operation": "continue", "reason": "ok"}),
            ]
        )
        with self.assertRaises(ControllerError) as caught:
            decide(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                "task_failure",
                {"failure": {"kind": "code", "message": "bad"}},
                client,
                log=lambda _m: None,
            )
        self.assertIn(
            "no answer could be obtained", str(caught.exception)
        )
        self.assertEqual(len(client.requests), 1)

    def test_an_empty_decision_ends_the_decision(self) -> None:
        client = ScriptedModelClient(
            [
                json.dumps({}),
                json.dumps({"operation": "continue", "reason": "ok"}),
            ]
        )
        with self.assertRaises(ControllerError) as caught:
            decide(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                "task_failure",
                {"failure": {"kind": "code", "message": "bad"}},
                client,
                log=lambda _m: None,
            )
        self.assertIn(
            "no answer could be obtained", str(caught.exception)
        )
        self.assertEqual(len(client.requests), 1)

    def test_invalid_decisions_do_not_repeat_the_request(self) -> None:
        client = ScriptedModelClient(
            [json.dumps({})] * 5
            + [json.dumps({"operation": "continue", "reason": "ok"})]
        )
        with self.assertRaises(ControllerError):
            decide(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                "task_failure",
                {"failure": {"kind": "code", "message": "bad"}},
                client,
                log=lambda _m: None,
            )
        self.assertEqual(len(client.requests), 1)

    def test_a_transport_error_is_retried(self) -> None:
        client = _TransportFlakyClient(
            2, json.dumps({"operation": "rework", "reason": "same work"})
        )
        decision = decide(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            "task_failure",
            {"failure": {"kind": "code", "message": "bad"}},
            client,
            log=lambda _m: None,
        )
        self.assertEqual(decision.operation, "rework")

    def test_three_transport_errors_stop_as_model_unavailable(self) -> None:
        client = _TransportFlakyClient(3, "{}")
        with self.assertRaises(ModelUnavailable):
            decide(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                "task_failure",
                {"failure": {"kind": "code", "message": "bad"}},
                client,
                log=lambda _m: None,
            )

    def test_dsml_markup_is_asked_again(self) -> None:
        client = ScriptedModelClient(
            [
                "<｜｜DSML｜｜tool_calls><｜｜DSML｜｜invoke/></｜｜DSML｜｜tool_calls>",
                json.dumps({"operation": "rework", "reason": "same work"}),
            ]
        )
        decision = decide(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            "task_failure",
            {"failure": {"kind": "code", "message": "bad"}},
            client,
            log=lambda _m: None,
        )
        self.assertEqual(decision.operation, "rework")
        self.assertEqual(len(client.requests), 2)

    def test_an_agent_style_action_is_accepted(self) -> None:
        decision = self._decide(
            json.dumps({"action": "rework", "reason": "same work"})
        )
        self.assertEqual(decision.operation, "rework")

    def test_an_accept_operation_is_refused_not_turned_into_rework(
        self,
    ) -> None:
        self.assertNotIn("accept", OPERATIONS)
        before = list(self.ledger.events(self.project["id"]))
        with self.assertRaises(ControllerError) as caught:
            self._decide(
                json.dumps({"operation": "accept", "reason": "the task is done"})
            )
        self.assertIn("accept", str(caught.exception))
        self.assertIn("refused", str(caught.exception))
        self.assertEqual(
            list(self.ledger.events(self.project["id"])), before
        )
        with self.assertRaises(ControllerOperationRefused) as task_refused:
            task_action("accept")
        self.assertIn("accept", str(task_refused.exception))
        with self.assertRaises(ControllerOperationRefused) as release_refused:
            release_action("accept")
        self.assertIn("accept", str(release_refused.exception))
        self.assertIn("rework", OPERATIONS)

    def test_an_operation_offered_at_another_stop_is_refused_here(self) -> None:
        before = list(self.ledger.events(self.project["id"]))
        with self.assertRaises(ControllerOperationRefused) as caught:
            self._decide(
                json.dumps({"operation": "finish", "reason": "done"})
            )
        self.assertIn("finish", str(caught.exception))
        self.assertIn("task_failure", str(caught.exception))
        self.assertEqual(
            list(self.ledger.events(self.project["id"])), before
        )

    def test_a_non_json_answer_ends_the_decision(self) -> None:
        client = ScriptedModelClient(
            ["not json"] * 5
            + [json.dumps({"operation": "continue", "reason": "ok"})]
        )
        with self.assertRaises(ControllerError) as caught:
            decide(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                "task_failure",
                {"failure": {"kind": "code", "message": "bad"}},
                client,
                log=lambda _m: None,
            )
        self.assertIn(
            "no answer could be obtained", str(caught.exception)
        )
        self.assertEqual(len(client.requests), 1)

    def test_xml_markup_is_asked_again(self) -> None:
        client = ScriptedModelClient(
            [
                "<|tool_call|><function_call>task_retry</function_call>",
                json.dumps({"operation": "rework", "reason": "same work"}),
            ]
        )
        decision = decide(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            "task_failure",
            {"failure": {"kind": "code", "message": "bad"}},
            client,
            log=lambda _m: None,
        )
        self.assertEqual(decision.operation, "rework")
        self.assertEqual(len(client.requests), 2)

    def test_an_unknown_operation_is_not_asked_again(self) -> None:
        client = ScriptedModelClient(
            [json.dumps({"operation": "deploy"})] * 5
            + [json.dumps({"operation": "continue", "reason": "ok"})]
        )
        with self.assertRaises(ControllerError):
            decide(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                "task_failure",
                {"failure": {"kind": "code", "message": "bad"}},
                client,
                log=lambda _m: None,
            )
        self.assertEqual(len(client.requests), 1)

    def test_the_controller_can_page_the_context(self) -> None:
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "context_page",
                        "key": "failure",
                        "page": 1,
                    }
                ),
                json.dumps(
                    {"operation": "stop", "reason": "seen the failure"}
                ),
            ]
        )

        decision = decide(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            "task_failure",
            {
                "failure": {
                    "kind": "code",
                    "message": "BOOM-MARKER",
                }
            },
            client,
            log=lambda _m: None,
        )

        self.assertEqual(decision.operation, "stop")
        self.assertIn(
            "context_page", client.requests[0][1].content
        )
        self.assertIn(
            "BOOM-MARKER", client.requests[1][-1].content
        )

    def test_the_controller_keeps_every_context_page_it_reads(
        self,
    ) -> None:
        message = (
            "PAGE-ONE-MARKER "
            + "A" * 8_800
            + " PAGE-TWO-MARKER "
            + "B" * 8_800
            + " PAGE-THREE-MARKER"
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "context_page",
                        "key": "failure",
                        "page": 2,
                    }
                ),
                json.dumps(
                    {
                        "action": "context_page",
                        "key": "failure",
                        "page": 3,
                    }
                ),
                json.dumps(
                    {"operation": "stop", "reason": "seen all pages"}
                ),
            ]
        )

        decision = decide(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            "task_failure",
            {
                "failure": {
                    "kind": "code",
                    "message": message,
                }
            },
            client,
            log=lambda _m: None,
        )

        self.assertEqual(decision.operation, "stop")
        after = "\n".join(
            message.content for message in client.requests[2]
        )
        self.assertIn("PAGE-TWO-MARKER", after)
        self.assertIn("PAGE-THREE-MARKER", after)
        self.assertNotIn("previous context page was released", after)

    def test_a_failure_context_carries_all_three_long_texts_whole(
        self,
    ) -> None:
        from forgel.tasks import create_task, update_task

        task = create_task(
            self.layout,
            "Long failure",
            ["Do the work"],
            ["The work is done"],
            repo_id="main",
        )
        respec_issue = (
            "RESPEC-ISSUE-" + "R" * 12_000 + "-RESPEC-TAIL-MARKER"
        )
        test_output = (
            "TEST-OUTPUT-" + "T" * 12_000 + "-TEST-TAIL-MARKER"
        )
        qa_output = (
            "QA-OUTPUT-" + "Q" * 12_000 + "-QA-TAIL-MARKER"
        )
        qa_ref = f"docs/program/agent/{task['id']}.qa.md"
        write_text(self.layout.artifact(qa_ref), qa_output)
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "task failed",
                "failure": {
                    "kind": "spec",
                    "message": respec_issue,
                },
                "test_output": test_output,
                "qa": {"status": "fail", "report": qa_ref},
            },
        )
        transcript = transcripts.transcript_path(
            self.layout, task['id']
        )
        write_text(
            transcript,
            json.dumps(
                {
                    "step": 1,
                    "action": "run",
                    "target": "tests",
                    "reason": "R" * 600,
                    "observation": test_output,
                }
            )
            + "\n",
        )
        window = _window(
            self.layout,
            self.project,
            self.ledger,
            "task_failure",
            {
                "task": {"id": task["id"]},
                "failure": {
                    "kind": "spec",
                    "message": respec_issue,
                },
                "result": {
                    "test_output": test_output,
                    "qa": {"status": "fail", "report": qa_ref},
                },
            },
        )
        def item_text(key: str) -> str:
            parts: list[str] = []
            page = 1
            while True:
                try:
                    block = window.read(key, page)
                except ValueError:
                    break
                parts.append(block.split("\n", 1)[1])
                page += 1
            return "".join(parts)

        self.assertIn(respec_issue, item_text("failure"))
        self.assertIn(respec_issue, item_text("situation"))
        self.assertIn(test_output, item_text("situation"))
        self.assertIn(test_output, item_text("task"))
        self.assertIn(qa_output, item_text("qa_report"))
        self.assertIn(test_output, item_text("transcript"))
        self.assertIn("R" * 600, item_text("transcript"))

    def test_a_stopped_release_carries_every_task_spec(self) -> None:
        from forgel.tasks import update_task

        first = create_task(
            self.layout,
            "Blocked installer",
            ["Ship the installer"],
            ["The installer runs"],
            spec="docs/program/specs/blocked.md",
        )
        update_task(self.layout, str(first["id"]), status="blocked")
        write_text(
            self.layout.artifact("docs/program/specs/blocked.md"),
            "SPEC-MARKER-BLOCKED",
        )
        second = create_task(
            self.layout,
            "Failed startup",
            ["Check the startup"],
            ["The startup check runs"],
            spec="docs/program/specs/failed.md",
        )
        update_task(self.layout, str(second["id"]), status="failed")
        write_text(
            self.layout.artifact("docs/program/specs/failed.md"),
            "SPEC-MARKER-FAILED",
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {"operation": "stop", "reason": "seen the tasks"}
                )
            ]
        )

        decide(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            "release_failed_task",
            {
                "release": {"id": "release-1"},
                "tasks": [
                    {"id": first["id"], "status": "blocked"},
                    {"id": second["id"], "status": "failed"},
                ],
                "last_error": {
                    "stage": "respec",
                    "task": first["id"],
                    "message": "LAST-ERROR-MARKER",
                },
                "stopped": [first["id"]],
            },
            client,
            log=lambda _m: None,
        )

        prompt = client.requests[0][1].content
        self.assertIn("SPEC-MARKER-BLOCKED", prompt)
        self.assertIn("SPEC-MARKER-FAILED", prompt)
        self.assertIn(f"specification:{first['id']}", prompt)
        self.assertIn(f"specification:{second['id']}", prompt)
        self.assertIn("LAST-ERROR-MARKER", prompt)
        # The acted-on task is named up front, before the long task list.
        self.assertIn("the tasks that stopped the release", prompt)
        self.assertIn(
            f"- {first['id']}: blocked — Blocked installer", prompt
        )
        self.assertLess(
            prompt.index("the tasks that stopped the release"),
            prompt.index("the release's inactive tasks"),
        )

    def test_tool_markup_is_asked_again(self) -> None:
        client = ScriptedModelClient(
            [
                "<|DSML|> calls> <|DSML|> invoke "
                'name="action": "context_page", "key": "failure", '
                '"page": 1}</|DSML|> parameter>',
                json.dumps(
                    {"operation": "stop", "reason": "seen"}
                ),
            ]
        )

        decision = decide(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            "task_failure",
            {"failure": {"kind": "code", "message": "BOOM-MARKER"}},
            client,
            log=lambda _m: None,
        )

        self.assertEqual(decision.operation, "stop")
        self.assertEqual(len(client.requests), 2)

    def test_every_operation_maps_for_both_stages(self) -> None:
        for operation in OPERATIONS:
            self.assertIn(task_action(operation), TASK_ACTIONS)
            self.assertIn(release_action(operation), RELEASE_ACTIONS)

    def test_a_release_review_is_a_review_and_not_a_fix(self) -> None:
        # Both spellings of the operation mean the same thing at a release:
        # the change set is reviewed again, not sent back for a fix.
        self.assertEqual(release_action("task_review"), "review")
        self.assertEqual(release_action("review"), "review")

    def test_finish_is_a_progress_operation(self) -> None:
        from forgel.controller import STAGE_NOTES

        self.assertIn("finish", OPERATIONS)
        self.assertIn("finish", STAGE_NOTES["task_progress"])

    def test_the_text_prompt_offers_exactly_the_stop_operations(self) -> None:
        from forgel.controller import (
            ALL_DECISION_OPERATIONS,
            STAGE_DECISION_OPERATIONS,
            decision_operations,
        )

        for stage in (*STAGE_DECISION_OPERATIONS, ""):
            with self.subTest(stage=stage or "default"):
                offered = set(decision_operations(stage))
                client = ScriptedModelClient(
                    [
                        json.dumps(
                            {
                                "operation": "stop",
                                "reason": "report the state",
                            }
                        )
                    ]
                )
                decide(
                    self.settings,
                    self.ledger,
                    self.project,
                    self.layout,
                    stage,
                    {"failure": {"kind": "code", "message": "bad"}},
                    client,
                    log=lambda _m: None,
                )
                system = client.requests[0][0]
                self.assertEqual(system.role, "system")
                listed = {
                    name
                    for name in ALL_DECISION_OPERATIONS
                    if f"- {name}:" in system.content
                }
                self.assertEqual(listed, offered)
                self.assertNotIn("- accept:", system.content)

    def test_a_review_rework_carries_the_reviewers_blocking(self) -> None:
        from forgel.controller import PERMISSIONS

        text = " ".join(PERMISSIONS.split())
        self.assertIn(
            "A rework after a review rejection carries the reviewer's "
            "blocking findings in its feedback",
            text,
        )

    def test_rework_feedback_cannot_ask_for_artifact_work(self) -> None:
        from forgel.controller import PERMISSIONS, SYSTEM_PROMPT

        for text in (PERMISSIONS, SYSTEM_PROMPT):
            text = " ".join(text.split())
            self.assertIn("completion step owns the commit set", text)
            self.assertIn(
                "Never ask the coding agent to commit", text
            )

    def test_the_controller_can_inspect_a_file(self) -> None:
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "read_file",
                        "repo_id": "main",
                        "path": "x.py",
                    }
                ),
                json.dumps(
                    {
                        "operation": "rework",
                        "reason": "seen",
                        "feedback": ["Fix it"],
                    }
                ),
            ]
        )
        with patch(
            "forgel.controller.execute_repo_action",
            return_value="FILE-CONTENT",
        ):
            decision = decide(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                "task_failure",
                {"failure": {"kind": "code", "message": "bad"}},
                client,
                log=lambda _m: None,
            )
        self.assertEqual(decision.operation, "rework")
        self.assertIn(
            "FILE-CONTENT", client.requests[1][-1].content
        )

    def test_the_controller_run_tool_is_read_only(self) -> None:
        from forgel.controller import _read_only_command

        self.assertEqual(
            _read_only_command(["git", "diff", "--stat"]),
            ["git", "diff", "--stat"],
        )
        self.assertEqual(
            _read_only_command(["python", "-m", "unittest"]),
            ["python", "-m", "unittest"],
        )
        self.assertEqual(
            _read_only_command(["sh", "-n", "install.sh"]),
            ["sh", "-n", "install.sh"],
        )
        for command in (
            ["git", "commit", "-m", "x"],
            ["rm", "-rf", "x"],
            ["find", ".", "-delete"],
            ["sh", "-c", "echo x"],
            ["sh", "install.sh"],
        ):
            with self.assertRaises(ValueError):
                _read_only_command(command)

    def test_a_failed_controller_run_keeps_its_complete_output(self) -> None:
        from forgel import command_output
        from forgel.controller import _tool_observation

        repo = self.layout.repo_path("main")
        write_text(
            repo / "tests" / "test_long_failure.py",
            "import sys\n"
            "import unittest\n"
            "\n"
            "\n"
            "class LongFailureTest(unittest.TestCase):\n"
            "    def test_fails(self):\n"
            "        sys.stderr.write(\n"
            "            'BEGIN-MARKER' + 'a' * 20000 + 'MIDDLE-MARKER'\n"
            "            + 'b' * 20000 + 'TAIL-MARKER\\n'\n"
            "        )\n"
            "        sys.stderr.flush()\n"
            "        self.fail('long failure')\n",
        )
        observation = _tool_observation(
            self.layout,
            {
                "action": "run",
                "command": [
                    "python3",
                    "-m",
                    "unittest",
                    "discover",
                    "-s",
                    "tests",
                    "-p",
                    "test_long_failure.py",
                ],
            },
            "main",
            None,
        )
        self.assertIn("exit code 1", observation)
        for marker in ("BEGIN-MARKER", "MIDDLE-MARKER", "TAIL-MARKER"):
            self.assertIn(marker, observation)
        store = command_output.CommandOutputStore.for_layout(self.layout)
        artifact = store.latest()
        self.assertIsNotNone(artifact)
        assert artifact is not None
        body = store.read(artifact)
        for marker in ("BEGIN-MARKER", "MIDDLE-MARKER", "TAIL-MARKER"):
            self.assertIn(marker, body)
        total = store.pages(artifact)
        self.assertGreater(total, 1)
        self.assertIn("TAIL-MARKER", store.page(artifact, total))

    def test_a_successful_controller_run_keeps_its_complete_output(
        self,
    ) -> None:
        from forgel import command_output
        from forgel.controller import _tool_observation

        repo = self.layout.repo_path("main")
        write_text(
            repo / "tests" / "test_long_pass.py",
            "import sys\n"
            "import unittest\n"
            "\n"
            "\n"
            "class LongPassTest(unittest.TestCase):\n"
            "    def test_passes(self):\n"
            "        sys.stdout.write(\n"
            "            'BEGIN-MARKER' + 'a' * 20000 + 'MIDDLE-MARKER'\n"
            "            + 'b' * 20000 + 'TAIL-MARKER\\n'\n"
            "        )\n"
            "        sys.stdout.flush()\n"
            "        self.assertTrue(True)\n",
        )
        observation = _tool_observation(
            self.layout,
            {
                "action": "run",
                "command": [
                    "python3",
                    "-m",
                    "unittest",
                    "discover",
                    "-s",
                    "tests",
                    "-p",
                    "test_long_pass.py",
                ],
            },
            "main",
            None,
        )
        self.assertIn("exit code 0", observation)
        for marker in ("BEGIN-MARKER", "MIDDLE-MARKER", "TAIL-MARKER"):
            self.assertIn(marker, observation)
        store = command_output.CommandOutputStore.for_layout(self.layout)
        artifact = store.latest()
        self.assertIsNotNone(artifact)
        assert artifact is not None
        body = store.read(artifact)
        for marker in ("BEGIN-MARKER", "MIDDLE-MARKER", "TAIL-MARKER"):
            self.assertIn(marker, body)
        total = store.pages(artifact)
        self.assertGreater(total, 1)
        self.assertIn("TAIL-MARKER", store.page(artifact, total))

    def test_the_task_context_carries_the_agent_state_and_actions(
        self,
    ) -> None:
        from forgel.tasks import create_task, update_task

        task = create_task(
            self.layout,
            "Do the work",
            ["Do it"],
            ["It is done"],
            repo_id="main",
            release_id="rel-1",
        )
        write_text(
            self.layout.artifact(
                f"docs/program/agent/{task['id']}.state.md"
            ),
            "# State\n\nSTATE-MARKER\n",
        )
        write_text(
            self.layout.artifact(
                "docs/program/releases/rel-1/release.json"
            ),
            '{"marker": "RELEASE-MARKER"}',
        )
        write_text(
            self.layout.artifact(
                "docs/program/releases/rel-1/plan.md"
            ),
            "PLAN-MARKER\n",
        )
        write_text(
            transcripts.transcript_path(self.layout, task['id']),
            json.dumps(
                {
                    "step": 3,
                    "action": "run",
                    "target": "run tests",
                    "reason": "TRACE-WHY",
                    "observation": "TRACE-MARKER",
                }
            )
            + "\n",
        )
        update_task(self.layout, task["id"], status="running")
        client = ScriptedModelClient(
            [json.dumps({"operation": "continue", "reason": "ok"})]
        )
        decide(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            "task_progress",
            {"task_id": task["id"], "task": {"id": task["id"]}},
            client,
            log=lambda _m: None,
        )
        prompt = " ".join(
            message.content for message in client.requests[0]
        )
        self.assertIn("STATE-MARKER", prompt)
        self.assertIn("TRACE-MARKER", prompt)
        self.assertIn("TRACE-WHY", prompt)
        self.assertIn("RELEASE-MARKER", prompt)
        self.assertIn("PLAN-MARKER", prompt)

    def test_a_non_json_answer_is_never_asked_again(self) -> None:
        client = ScriptedModelClient(
            [
                "I will retry the task.",
                json.dumps({"operation": "continue", "reason": "ok"}),
            ]
        )
        with self.assertRaises(ControllerError) as caught:
            decide(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                "task_failure",
                {"failure": {"kind": "code", "message": "bad"}},
                client,
                log=lambda _m: None,
            )
        self.assertIn(
            "no answer could be obtained", str(caught.exception)
        )
        self.assertEqual(len(client.requests), 1)


if __name__ == "__main__":
    unittest.main()


class ReplanOperationTest(unittest.TestCase):
    def test_release_replan_is_a_controller_operation(self) -> None:
        from forgel.controller import OPERATIONS, release_action

        self.assertIn("release_replan", OPERATIONS)
        self.assertEqual(release_action("release_replan"), "audit")
