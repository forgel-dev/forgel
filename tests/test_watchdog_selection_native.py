from __future__ import annotations

import importlib.util
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any, Sequence
from unittest import mock

from forgel import product, selection, watchdog
from forgel.agent import chat_declaration
from forgel.config import Settings
from forgel.controller import controller_declaration
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import (
    ModelMessage,
    ModelReply,
    ScriptedModelClient,
    ToolCall,
)
from forgel.native_tools import NATIVE_DECISION_INSTRUCTION
from forgel.planner import planner_declaration
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.release_train import save_release
from forgel.watchdog import CallContext, Diagnoser, Verdict

REPO_ROOT = Path(__file__).resolve().parents[1]


class _ToolClient:
    """A model service that supports declared native actions."""

    supports_tools = True

    def __init__(self, replies: Sequence[ModelReply] = ()) -> None:
        self.replies = list(replies)
        self.requests: list[tuple[list[ModelMessage], list[dict[str, Any]]]] = []
        self.text_requests: list[list[ModelMessage]] = []

    def complete(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ) -> str:
        self.text_requests.append(list(messages))
        raise AssertionError("a native-capable client must not use the text path")

    def complete_with_tools(
        self,
        messages: Sequence[ModelMessage],
        tools: Sequence[dict[str, Any]],
        model: str | None = None,
    ) -> ModelReply:
        self.requests.append((list(messages), list(tools)))
        if not self.replies:
            raise AssertionError("no native reply left")
        return self.replies.pop(0)


def _call(call_id: str, name: str, arguments: Any) -> ModelReply:
    raw = arguments if isinstance(arguments, str) else json.dumps(arguments)
    return ModelReply("", tool_calls=(ToolCall(call_id, name, raw),))


def _assert_declaration(test: unittest.TestCase, declaration: Any) -> None:
    test.assertTrue(declaration.names)
    test.assertEqual(
        [tool["function"]["name"] for tool in declaration.tool_specs()],
        list(declaration.names),
    )
    for action in declaration.actions:
        test.assertTrue(action.description.strip(), action.name)
        if action.required:
            test.assertTrue(action.properties, action.name)
        for required in action.required:
            test.assertIn(required, action.properties, action.name)
    for tool in declaration.tool_specs():
        function = tool["function"]
        test.assertTrue(function["description"].strip())
        parameters = function["parameters"]
        test.assertLessEqual(
            set(parameters["required"]), set(parameters["properties"])
        )


def _assert_no_foreign_actions(
    test: unittest.TestCase, names: Sequence[str]
) -> None:
    for foreign in (
        product.UPDATE_PRODUCT,
        product.SIZE_REQUEST,
        "produce_plan",
        "write_spec",
        "write_file",
        "edit_file",
        "run",
        "accept_task",
        "submit_audit",
        "update_product",
        "git",
        "docker",
    ):
        test.assertNotIn(foreign, names)


def _python(code: str) -> list[str]:
    return [sys.executable, "-c", code]


def _env() -> dict[str, str]:
    return dict(os.environ)


def _judgement_fixture(tmp: Path) -> tuple[Settings, Ledger, dict, ProjectLayout]:
    home = tmp / "home"
    home.mkdir(parents=True, exist_ok=True)
    settings = Settings(
        home=home,
        registry_path=REPO_ROOT / "registry" / "recipes.json",
        templates_path=REPO_ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=REPO_ROOT / "jurisdiction",
        qa_runtime="local",
    )
    ledger = Ledger(settings.db_path)
    project_id = create_project(
        settings, ledger, "selection native", "A brief.", mode="brownfield"
    )
    project = ledger.get_project(project_id)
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
    layout.repo_path("main").mkdir(parents=True, exist_ok=True)
    product.save(
        layout,
        {
            "goal": "A brief goal.",
            "stacks": [],
            "repositories": [],
            "decisions": [],
            "roadmap": {"milestones": []},
        },
    )
    return settings, ledger, project, layout


def _planned_release(
    layout: ProjectLayout,
    release_id: str,
    title: str,
    *,
    extra: dict[str, Any] | None = None,
) -> dict[str, Any]:
    release = {
        "id": release_id,
        "project": "selection-native",
        "title": title,
        "request": f"Request for {title}",
        "release_class": "minor",
        "plan_id": f"plan-{release_id}",
        "scope": {},
        "created_at": "2026-01-01T00:00:00+00:00",
        "status": "planned",
        "tasks": [],
        "repos": {},
        "audit": {
            "rounds": 0,
            "verdict": "",
            "summary": "",
            "report": "",
            "task_ids": [],
        },
        "control_push": {},
        "finalized_at": "",
        "detail": "",
    }
    if extra:
        release.update(extra)
    save_release(layout, release)
    return release


class SelectionNativeTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.settings, self.ledger, self.project, self.layout = (
            _judgement_fixture(Path(self._tmp.name))
        )
        self.addCleanup(self.ledger.close)

    def _two_candidates(self) -> list[dict[str, Any]]:
        _planned_release(
            self.layout,
            "20260101000000_alpha",
            "Alpha work",
            extra={"depends_on": ["20260101000001_beta"]},
        )
        _planned_release(
            self.layout,
            "20260101000001_beta",
            "Beta work",
            extra={"importance": "high"},
        )
        return selection.candidates(self.layout)

    def _run(self, client: Any) -> dict[str, Any]:
        return selection.run_selection(
            self.layout, client=client, log=lambda _m: None
        )

    # ------------------------------------------------- declaration

    def test_declaration_offers_only_selection_stage_actions(self) -> None:
        declaration = selection.selection_declaration()
        self.assertEqual(
            list(declaration.names),
            [selection.SELECTION_DECISION, "context_page"],
        )
        self.assertEqual(
            declaration.decision_names, (selection.SELECTION_DECISION,)
        )
        _assert_declaration(self, declaration)
        _assert_no_foreign_actions(self, declaration.names)
        action = declaration.actions[0]
        self.assertEqual(
            set(action.properties), {"candidate", "criterion", "reason"}
        )
        self.assertEqual(
            list(action.required), ["candidate", "criterion"]
        )
        for invented in (
            "add_candidate",
            "remove_candidate",
            "alter_candidate",
            "plan_release",
        ):
            self.assertNotIn(invented, declaration.names)

    # ------------------------------------------------- declared action path

    def test_native_call_is_executed_and_free_text_is_ignored(self) -> None:
        offered = self._two_candidates()
        misleading = json.dumps(
            {
                "candidate": offered[0]["id"],
                "criterion": "queue order",
                "reason": "A choice written in free text.",
            }
        )
        client = _ToolClient(
            [
                ModelReply(
                    misleading,
                    (
                        ToolCall(
                            "c1",
                            selection.SELECTION_DECISION,
                            json.dumps(
                                {
                                    "candidate": offered[1]["id"],
                                    "criterion": "dependency-free",
                                    "reason": "Beta work depends on nothing.",
                                }
                            ),
                        ),
                    ),
                )
            ]
        )

        result = self._run(client)

        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["chosen"]["id"], offered[1]["id"])
        self.assertEqual(result["chosen"]["title"], "Beta work")
        self.assertEqual(result["criterion"], "dependency-free")
        self.assertEqual(result["reason"], "Beta work depends on nothing.")
        self.assertEqual(result["source"], "model")
        self.assertEqual(client.text_requests, [])
        self.assertEqual(len(client.requests), 1)
        messages, tools = client.requests[0]
        self.assertEqual(
            tools, selection.selection_declaration().tool_specs()
        )
        prompt = "\n".join(message.content for message in messages)
        self.assertIn(NATIVE_DECISION_INSTRUCTION, prompt)
        self.assertNotIn(
            'Return exactly one JSON object and nothing else', prompt
        )
        self.assertLess(
            prompt.index(offered[0]["id"]), prompt.index(offered[1]["id"])
        )
        record = selection.latest_selection(self.layout)
        assert record is not None
        self.assertEqual(record["chosen"]["id"], offered[1]["id"])
        self.assertEqual(record["criterion"], "dependency-free")
        self.assertEqual(
            [item["id"] for item in record["offered"]],
            [item["id"] for item in offered],
        )

    def test_native_and_text_paths_record_the_same_selection(self) -> None:
        offered = self._two_candidates()
        choice = {
            "candidate": offered[1]["id"],
            "criterion": "dependency-free",
            "reason": "Beta work depends on nothing.",
        }
        native = _ToolClient(
            [_call("c1", selection.SELECTION_DECISION, choice)]
        )
        native_result = self._run(native)

        self.settings, self.ledger, self.project, self.layout = (
            _judgement_fixture(Path(self._tmp.name) / "text")
        )
        self.addCleanup(self.ledger.close)
        text_offered = self._two_candidates()
        text_choice = {
            "candidate": text_offered[1]["id"],
            "criterion": "dependency-free",
            "reason": "Beta work depends on nothing.",
        }
        text = ScriptedModelClient([json.dumps(text_choice)])
        text_result = self._run(text)

        def view(result: dict[str, Any]) -> dict[str, Any]:
            chosen = result["chosen"]
            return {
                "status": result["status"],
                "source": result["source"],
                "criterion": result["criterion"],
                "reason": result["reason"],
                "chosen_id": chosen["id"],
                "chosen_title": chosen["title"],
                "offered": [
                    (item["id"], item["title"], item["queue_position"])
                    for item in result["offered"]
                ],
            }

        self.assertEqual(view(native_result), view(text_result))
        self.assertEqual(
            [item["id"] for item in native_result["offered"]],
            [item["id"] for item in offered],
        )

    def test_out_of_stage_action_is_answered_back_and_never_executed(
        self,
    ) -> None:
        offered = self._two_candidates()
        client = _ToolClient(
            [
                _call("c1", "write_file", {"path": "x.py", "content": "no"}),
                _call(
                    "c2",
                    selection.SELECTION_DECISION,
                    {
                        "candidate": "release:never_offered",
                        "criterion": "queue order",
                    },
                ),
                _call(
                    "c3",
                    selection.SELECTION_DECISION,
                    {
                        "candidate": offered[0]["id"],
                        "criterion": "importance",
                        "reason": "Alpha work is more important.",
                    },
                ),
            ]
        )

        result = self._run(client)

        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["chosen"]["id"], offered[0]["id"])
        self.assertEqual(result["criterion"], "importance")
        self.assertEqual(len(client.requests), 3)
        self.assertEqual(client.text_requests, [])
        self.assertEqual(
            [item["id"] for item in result["offered"]],
            [item["id"] for item in offered],
        )
        self.assertEqual(
            client.requests[0][0][1].content,
            client.requests[-1][0][1].content,
        )
        failures = {
            message.tool_call_id: message.content
            for message in client.requests[-1][0]
            if message.role == "tool"
        }
        self.assertIn("call failed", failures["c1"])
        self.assertIn("unknown action", failures["c1"])
        self.assertIn("write_file", failures["c1"])
        self.assertIn("call failed", failures["c2"])
        self.assertIn(
            "not one of the offered candidates", failures["c2"]
        )
        self.assertFalse(
            (self.layout.repo_path("main") / "x.py").exists()
        )

    def test_native_service_markup_and_fixed_text_are_asked_again(self) -> None:
        offered = self._two_candidates()
        fixed = json.dumps(
            {
                "candidate": offered[0]["id"],
                "criterion": "queue order",
                "reason": "A fixed-form answer.",
            }
        )
        client = _ToolClient(
            [
                ModelReply(
                    "<tool_call>"
                    + json.dumps(
                        {
                            "action": selection.SELECTION_DECISION,
                            "candidate": offered[0]["id"],
                            "criterion": "queue order",
                        }
                    )
                    + "</tool_call>"
                ),
                ModelReply(fixed),
                ModelReply("plain prose without a call"),
                _call(
                    "final",
                    selection.SELECTION_DECISION,
                    {
                        "candidate": offered[1]["id"],
                        "criterion": "dependency-free",
                        "reason": "Beta work depends on nothing.",
                    },
                ),
            ]
        )

        result = self._run(client)

        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["chosen"]["id"], offered[1]["id"])
        self.assertEqual(result["criterion"], "dependency-free")
        self.assertEqual(len(client.requests), 4)
        self.assertEqual(client.text_requests, [])
        first_reask = client.requests[1][0][-1].content
        self.assertIn("markup", first_reask)
        second_reask = client.requests[2][0][-1].content
        self.assertIn("declared decision actions", second_reask)
        third_reask = client.requests[3][0][-1].content
        self.assertIn("declared decision actions", third_reask)
        self.assertTrue(
            any(
                message.role == "assistant" and fixed in message.content
                for message in client.requests[2][0]
            )
        )

    def test_no_counter_stops_repeated_unusable_native_answers(self) -> None:
        offered = self._two_candidates()
        turns = 25
        replies = [
            ModelReply(
                json.dumps(
                    {
                        "candidate": offered[0]["id"],
                        "criterion": "queue order",
                        "reason": "A fixed-form answer.",
                    }
                )
            )
            for _ in range(turns)
        ]
        replies.append(
            _call(
                "good",
                selection.SELECTION_DECISION,
                {
                    "candidate": offered[1]["id"],
                    "criterion": "dependency-free",
                    "reason": "Beta work depends on nothing.",
                },
            )
        )
        client = _ToolClient(replies)

        result = self._run(client)

        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["chosen"]["id"], offered[1]["id"])
        self.assertEqual(len(client.requests), turns + 1)
        self.assertEqual(client.text_requests, [])

    # ------------------------------------------------- text fallback path

    def test_text_path_for_a_service_without_native_support(self) -> None:
        offered = self._two_candidates()
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "candidate": offered[1]["id"],
                        "criterion": "dependency-free",
                        "reason": "Beta work depends on nothing.",
                    }
                )
            ]
        )
        self.assertFalse(getattr(client, "supports_tools", False))

        result = self._run(client)

        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["chosen"]["id"], offered[1]["id"])
        self.assertEqual(result["criterion"], "dependency-free")
        self.assertEqual(result["reason"], "Beta work depends on nothing.")
        self.assertEqual(len(client.requests), 1)
        system = client.requests[0][0].content
        self.assertIn(
            "Return exactly one JSON object and nothing else", system
        )
        self.assertNotIn(NATIVE_DECISION_INSTRUCTION, system)

    def test_text_answers_without_a_usable_choice_are_asked_again(self) -> None:
        offered = self._two_candidates()
        client = ScriptedModelClient(
            [
                "I cannot decide.",
                json.dumps(
                    {"candidate": "not offered", "criterion": "queue"}
                ),
                json.dumps(
                    {
                        "candidate": offered[0]["id"],
                        "criterion": "an unknown criterion",
                    }
                ),
                "{}",
                "[not json",
                json.dumps(
                    {
                        "candidate": offered[1]["id"],
                        "criterion": "dependency-free",
                        "reason": "Beta work depends on nothing.",
                    }
                ),
            ]
        )

        result = self._run(client)

        self.assertEqual(result["status"], "selected")
        self.assertEqual(result["chosen"]["id"], offered[1]["id"])
        self.assertEqual(result["criterion"], "dependency-free")
        self.assertEqual(len(client.requests), 6)
        self.assertEqual(selection.list_selections(self.layout)[0]["chosen"]["id"], offered[1]["id"])


class WatchdogJudgeNativeTest(unittest.TestCase):
    CONTEXT = CallContext(kind="command", caller="test", detail="sleep")

    def _evidence(self) -> dict[str, Any]:
        return {
            "elapsed_seconds": 600,
            "pid": 1,
            "pids": [1],
            "process_tree": "pid 1 S 0:01 sleep",
            "log_path": "",
        }

    def _judge(self, client: Any) -> Any:
        return Diagnoser(client)(self.CONTEXT, self._evidence())

    # ------------------------------------------------- declaration

    def test_declaration_offers_only_judge_stage_actions(self) -> None:
        declaration = watchdog.judge_declaration()
        self.assertEqual(
            list(declaration.names),
            [
                "read_output",
                "process_tree",
                "process_state",
                "stack_sample",
                "open_files",
                watchdog.JUDGE_VERDICT,
                "context_page",
            ],
        )
        self.assertEqual(
            declaration.decision_names, (watchdog.JUDGE_VERDICT,)
        )
        _assert_declaration(self, declaration)
        _assert_no_foreign_actions(self, declaration.names)
        verdict = next(
            action
            for action in declaration.actions
            if action.name == watchdog.JUDGE_VERDICT
        )
        self.assertEqual(
            set(verdict.properties), {"verdict", "reason"}
        )
        self.assertEqual(
            list(verdict.required), ["verdict", "reason"]
        )
        for foreign in ("select", "produce_plan", "submit_audit"):
            self.assertNotIn(foreign, declaration.names)

    # ------------------------------------------------- declared action path

    def test_native_verdict_action_states_the_verdict_unchanged(self) -> None:
        client = _ToolClient(
            [
                _call(
                    "v1",
                    watchdog.JUDGE_VERDICT,
                    {"verdict": "hung", "reason": "the tree never changes"},
                )
            ]
        )

        outcome = self._judge(client)

        self.assertIsInstance(outcome, Verdict)
        self.assertTrue(outcome.hung)
        self.assertEqual(outcome.reason, "the tree never changes")
        self.assertEqual(client.text_requests, [])
        self.assertEqual(len(client.requests), 1)
        messages, tools = client.requests[0]
        self.assertEqual(tools, watchdog.judge_declaration().tool_specs())
        system = messages[0].content
        self.assertIn("liveness judge", system)
        self.assertIn(NATIVE_DECISION_INSTRUCTION, "\n".join(
            message.content for message in messages
        ))
        self.assertIn(
            "declared verdict action", system
        )

    def test_native_alive_verdict_keeps_its_meaning(self) -> None:
        client = _ToolClient(
            [
                _call(
                    "v1",
                    watchdog.JUDGE_VERDICT,
                    {"verdict": "alive", "reason": "output is growing"},
                )
            ]
        )

        outcome = self._judge(client)

        self.assertIsInstance(outcome, Verdict)
        self.assertFalse(outcome.hung)
        self.assertEqual(outcome.reason, "output is growing")

    def test_out_of_stage_and_invalid_calls_are_answered_back(self) -> None:
        client = _ToolClient(
            [
                _call("bad", "write_file", {"path": "x", "content": "no"}),
                _call("run", "run", {"command": ["touch", "x"]}),
                _call(
                    "v0",
                    watchdog.JUDGE_VERDICT,
                    {"verdict": "maybe", "reason": "unclear"},
                ),
                _call(
                    "v0b",
                    watchdog.JUDGE_VERDICT,
                    {"verdict": "hung", "reason": ""},
                ),
                _call(
                    "v1",
                    watchdog.JUDGE_VERDICT,
                    {"verdict": "hung", "reason": "the tree is frozen"},
                ),
            ]
        )

        outcome = self._judge(client)

        self.assertIsInstance(outcome, Verdict)
        self.assertTrue(outcome.hung)
        self.assertEqual(outcome.reason, "the tree is frozen")
        self.assertEqual(len(client.requests), 5)
        self.assertEqual(client.text_requests, [])
        failures = {
            message.tool_call_id: message.content
            for message in client.requests[-1][0]
            if message.role == "tool"
        }
        self.assertIn("call failed", failures["bad"])
        self.assertIn("unknown action", failures["bad"])
        self.assertIn("write_file", failures["bad"])
        self.assertIn("call failed", failures["run"])
        self.assertIn("call failed", failures["v0"])
        self.assertIn("alive", failures["v0"])
        self.assertIn("call failed", failures["v0b"])
        self.assertIn("one reason", failures["v0b"])

    def test_text_markup_or_fixed_json_is_not_accepted_as_a_verdict(self) -> None:
        replies = [
            "<tool_call>"
            + json.dumps(
                {
                    "action": watchdog.JUDGE_VERDICT,
                    "verdict": "hung",
                    "reason": "written as markup",
                }
            )
            + "</tool_call>",
            json.dumps(
                {"verdict": "hung", "reason": "written as fixed JSON"}
            ),
            "plain prose with no verdict",
        ]
        for reply in replies:
            with self.subTest(reply=reply):
                client = _ToolClient([ModelReply(reply)])

                outcome = self._judge(client)

                self.assertIsInstance(outcome, watchdog.UnusableVerdict)
                self.assertEqual(outcome.text, reply)
                self.assertEqual(client.text_requests, [])

    def test_no_counter_stops_repeated_unusable_native_replies(self) -> None:
        turns = 25
        replies = [
            _call(
                f"bad{index}",
                "write_file",
                {"path": "x", "content": "no"},
            )
            for index in range(turns)
        ]
        replies.append(
            _call(
                "good",
                watchdog.JUDGE_VERDICT,
                {"verdict": "alive", "reason": "still making progress"},
            )
        )
        client = _ToolClient(replies)

        outcome = self._judge(client)

        self.assertIsInstance(outcome, Verdict)
        self.assertFalse(outcome.hung)
        self.assertEqual(len(client.requests), turns + 1)
        self.assertEqual(client.text_requests, [])

    def test_the_converted_judge_stopped_a_hung_command(self) -> None:
        client = _ToolClient(
            [
                _call(
                    "v1",
                    watchdog.JUDGE_VERDICT,
                    {"verdict": "hung", "reason": "the tree is frozen"},
                )
            ]
        )
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(
            os.environ,
            {"FORGEL_WATCHDOG_AFTER": "0.2", "FORGEL_WATCHDOG_INTERVAL": "0.2"},
        ):
            code, output = watchdog.run_command(
                _python("import time; time.sleep(30.0)"),
                cwd=Path(tmp),
                env=_env(),
                context=self.CONTEXT,
                diagnoser=Diagnoser(client),
                log=lambda _m: None,
            )
        self.assertEqual(code, 137)
        self.assertIn("the tree is frozen", output)
        self.assertIn("the watchdog stopped the command", output)

    # ------------------------------------------------- text fallback path

    def test_text_path_for_a_service_without_native_support(self) -> None:
        class Client:
            supports_tools = False

            def __init__(self) -> None:
                self.messages: list[ModelMessage] = []

            def complete(self, messages, model=None):
                self.messages = list(messages)
                return json.dumps(
                    {"verdict": "alive", "reason": "output is growing"}
                )

        client = Client()

        outcome = Diagnoser(client)(self.CONTEXT, self._evidence())

        self.assertIsInstance(outcome, Verdict)
        self.assertFalse(outcome.hung)
        self.assertEqual(outcome.reason, "output is growing")
        self.assertIn("Answer with one JSON object", client.messages[0].content)
        self.assertNotIn(
            "declared verdict action", client.messages[0].content
        )

    def test_repeated_text_answers_without_a_verdict_never_stop_a_command(
        self,
    ) -> None:
        calls: list[int] = []
        with tempfile.TemporaryDirectory() as tmp:
            marker = Path(tmp) / "judge_calls"
            marker.write_text("", encoding="utf-8")

            class Client:
                supports_tools = False

                def complete(self, messages, model=None):
                    calls.append(1)
                    with marker.open("a", encoding="utf-8") as handle:
                        handle.write(f"{len(calls)}\n")
                    return "I cannot decide."

            # The watched command ends only once the judge has answered more
            # rounds than consecutive unanswered calls may stop, so the number
            # of rounds does not depend on how fast this host is. The safety
            # deadline ends the command when the judge is never asked again.
            script = (
                "import sys, time\n"
                "from pathlib import Path\n"
                f"marker = Path({str(marker)!r})\n"
                "deadline = time.monotonic() + 15.0\n"
                "while time.monotonic() < deadline:\n"
                "    if len(marker.read_text().splitlines()) >= 6:\n"
                "        break\n"
                "    sys.stdout.write('tick\\n')\n"
                "    sys.stdout.flush()\n"
                "    time.sleep(0.02)\n"
                "print('done')\n"
            )
            with mock.patch.dict(
                os.environ,
                {"FORGEL_WATCHDOG_AFTER": "0.1", "FORGEL_WATCHDOG_INTERVAL": "0.1"},
            ):
                code, output = watchdog.run_command(
                    _python(script),
                    cwd=Path(tmp),
                    env=_env(),
                    context=self.CONTEXT,
                    diagnoser=Diagnoser(Client()),
                    log=lambda _m: None,
                )

        self.assertEqual(code, 0)
        self.assertIn("done", output)
        self.assertNotIn("the watchdog stopped the command", output)
        self.assertGreater(len(calls), watchdog.no_verdict_checks())


def _e2e_driver(name: str) -> Any:
    path = REPO_ROOT / "tests" / "e2e" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"forgel_e2e_{name}", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class SelectionNativeScenarioTest(unittest.TestCase):
    def setUp(self) -> None:
        self.driver = _e2e_driver("run_planner_gates_native_e2e")

    def test_the_selection_scenario_is_declared_in_the_e2e_set(self) -> None:
        from forgel.environment import load_environment

        environment = load_environment(ProjectLayout.detect(REPO_ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        declared = {
            name
            for _command, names in environment.e2e_scenarios
            for name in names
        }
        self.assertIn("selection_declared_action", declared)
        self.assertIn("selection_declared_action", self.driver.SCENARIOS)
        self.assertEqual(
            self.driver.scenario_selection("selection_declared_action"),
            ["selection_declared_action"],
        )

    def test_a_fallback_to_free_text_while_native_is_available_is_red(
        self,
    ) -> None:
        from forgel import native_tools

        def text_only(
            client: Any,
            messages: Sequence[ModelMessage],
            declaration: Any,
            rule: Any,
            dispatch: Any,
            model: str | None = None,
        ) -> Any:
            return native_tools._run_text_decision(
                client,
                list(messages),
                declaration,
                declaration.decision_names,
                rule,
                dispatch,
                model,
            )

        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(
            selection, "run_decision", side_effect=text_only
        ):
            checks = self.driver.run_selection_declared_action(Path(tmp))
        self.assertTrue(checks)
        self.assertFalse(
            all(ok for _name, ok, _detail in checks), checks
        )


class ExistingNativeRolesUnchangedTest(unittest.TestCase):
    def test_existing_native_declarations_stay_in_force(self) -> None:
        from forgel.coding_tools import TOOL_NAMES

        self.assertTrue(
            {"write_file", "edit_file", "run", "done"} <= set(TOOL_NAMES)
        )
        for declaration in (
            chat_declaration(),
            controller_declaration("task_progress"),
            planner_declaration(),
            product.product_declaration(),
        ):
            self.assertIn("list_files", declaration.names)
            self.assertNotIn("write_file", declaration.names)
        self.assertNotIn("write_spec", chat_declaration().names)
        self.assertIn("produce_plan", planner_declaration().names)
        self.assertNotIn(
            "select", chat_declaration().names
        )
        self.assertNotIn(
            "verdict", controller_declaration("task_progress").names
        )


if __name__ == "__main__":
    unittest.main()
