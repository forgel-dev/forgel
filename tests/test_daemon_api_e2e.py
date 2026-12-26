"""The declared daemon API end-to-end entry judges its contract reliably.

These cases judge the driver as a contract gate: its declared scenarios, its
report, and the facts it checks. Each fact is fed a passing observation and
then a single regressed value, so a documented behaviour or the progress
reporting that stops holding turns the run red instead of leaving it green.
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import os
import shlex
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any
from unittest import mock

from forgel import test_wrapper
from forgel.environment import command_argv, load_environment
from forgel.layout import ProjectLayout

REPO_ROOT = Path(__file__).resolve().parents[1]
E2E_ROOT = REPO_ROOT / "tests" / "e2e"
SCRIPT = "run_daemon_api_e2e.py"


def _load_driver() -> Any:
    if str(E2E_ROOT) not in sys.path:
        sys.path.insert(0, str(E2E_ROOT))
    path = E2E_ROOT / SCRIPT
    spec = importlib.util.spec_from_file_location("forgel_e2e_base_driver", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _lifecycle() -> dict[str, Any]:
    return {
        "status_before": {"exit": 0, "running": False, "stopped": True},
        "ensure": {"exit": 0, "pid": 4321},
        "status_after_start": {"exit": 0, "running": True, "pid": 4321},
        "pid_alive": True,
        "ensure_again": {"exit": 0, "pid": 4321},
        "status_after_ensure": {"pid": 4321},
        "projects": {
            "ok": True,
            "kind": "projects",
            "session": "local",
            "has_project": True,
            "selected": False,
        },
        "use": {
            "ok": True,
            "kind": "use",
            "project_matches": True,
            "session": "local",
        },
        "session": {
            "ok": True,
            "kind": "session",
            "project_matches": True,
            "questions_empty": True,
        },
        "projects_after_use": {"ok": True, "selected": True},
        "project_for": {
            "ok": True,
            "kind": "project_for",
            "folder_matches": True,
            "project_matches": True,
        },
        "active": {"ok": True, "kind": "active", "project_is_null": True},
        "pause": {"ok": True, "kind": "control", "paused": True},
        "task_add": {
            "ok": True,
            "kind": "task",
            "task_id": "t-1",
            "title_matches": True,
        },
        "tasks": {
            "ok": True,
            "kind": "tasks",
            "project_matches": True,
            "has_task": True,
            "task_fields": True,
        },
        "status": {
            "ok": True,
            "kind": "status",
            "project_fields": True,
            "release_null": True,
            "task_listed": True,
        },
        "history": {
            "ok": True,
            "kind": "history",
            "session": "local",
            "project_matches": True,
            "is_list": True,
        },
        "resume": {
            "ok": True,
            "kind": "control",
            "paused": False,
            "session": "local",
        },
        "session_release": {"ok": True, "project_is_null": True},
        "stop": {"exit": 0, "stopped": True, "pid": 4321},
        "status_after_stop": {
            "exit": 0,
            "running": False,
            "stopped": True,
        },
        "endpoint_closed": True,
    }


def _errors() -> dict[str, Any]:
    def failed(code: str, **extra: Any) -> dict[str, Any]:
        return {"ok": False, "code": code, "message": "refused", **extra}

    return {
        "unknown_param": failed("invalid_params"),
        "wrong_type": failed("invalid_params"),
        "unknown_context": failed("invalid_params"),
        "malformed_type": failed("malformed_request"),
        "malformed_params": failed("malformed_request"),
        "unsupported": failed(
            "unsupported_operation", names_operations=True
        ),
        "operation_failed": failed("operation_failed"),
        "recovery": {"ok": True, "kind": "projects"},
        "running": True,
        "pid_same": True,
    }


def _live() -> dict[str, Any]:
    return {
        "stream": {
            "ack_type": "subscribed",
            "ack_operation": "subscribe",
            "ack_project_matches": True,
            "first_event": "snapshot",
            "snapshot_project_matches": True,
            "snapshot_has_fields": True,
            "snapshot_first": True,
            "all_attributed": True,
            "client_frames": 1,
        },
        "say": {
            "ok": True,
            "kind": "answer",
            "request_id_matches": True,
            "text_matches": True,
        },
        "output": {
            "count": 2,
            "all_documented": True,
            "live_present": True,
            "concatenated_matches": True,
            "first_before_completion": True,
        },
        "stream_activity": {
            "arrived": True,
            "action_matches": True,
            "project_matches": True,
            "before_completion": True,
        },
        "ordering": {
            "running_before_completed": True,
            "completed_before_next_operation": True,
        },
        "history": {
            "ok": True,
            "has_user_message": True,
            "has_answer": True,
        },
    }


def _questions() -> dict[str, Any]:
    return {
        "plan_a": {"failed_with": "operation_failed", "names_question": True},
        "plan_b": {"failed_with": "operation_failed", "names_question": True},
        "questions_all": {
            "ok": True,
            "kind": "questions",
            "count": 2,
            "ordered": True,
            "documented": True,
            "options_documented": True,
        },
        "questions_a": {"ok": True, "count": 1, "project_matches": True},
        "answer_a": {
            "ok": True,
            "kind": "answer",
            "status": "answered",
            "choices_match": True,
            "text_matches": True,
            "own_text": True,
            "declined": False,
        },
        "answer_b": {
            "ok": True,
            "kind": "answer",
            "status": "answered",
            "choices_match": True,
            "own_text": False,
            "declined": False,
        },
        "questions_after": {"ok": True, "count": 0},
        "answer_again": {"ok": False, "code": "operation_failed"},
        "history": {
            "ok": True,
            "question_turn": True,
            "answer_turn": True,
        },
        "plan_continue": {
            "ok": True,
            "kind": "plan",
            "has_plan_id": True,
            "not_paused": True,
            "has_tasks": True,
        },
        "planner_prompt": {
            "contains_choices": True,
            "contains_free_text": True,
        },
        "tasks": {"ok": True, "has_task": True},
        "status": {
            "ok": True,
            "release_present": True,
            "task_listed": True,
        },
    }


def _interrupt() -> dict[str, Any]:
    partial = "Partial answer before interrupt"
    return {
        "partial": {"arrived": True, "live": True, "text": partial},
        "in_flight": True,
        "interrupt": {
            "ok": True,
            "kind": "interrupt",
            "request_id_matches": True,
            "interrupted": True,
            "reason": "",
            "operation": "say",
            "project_matches": True,
            "accepted_while_running": True,
        },
        "say_result": {
            "ok": False,
            "code": "interrupted",
            "kind": "interrupted",
            "interrupted": True,
            "text_matches": True,
            "error_states_it": True,
            "no_further_text": True,
        },
        "history": {"has_interrupted": True, "text_matches": True},
        "next_say": {
            "ok": True,
            "kind": "answer",
            "text_matches": True,
        },
        "agent_prompt": {"contains_partial": True},
        "still": {
            "projects_ok": True,
            "running": True,
            "pid_same": True,
        },
        "unknown_interrupt": {
            "ok": True,
            "interrupted": False,
            "reason": "unknown",
            "message": "Nothing was interrupted.",
        },
    }


def _version() -> dict[str, Any]:
    return {
        "reply_version": {
            "api_version": 1,
            "compared": True,
            "ok": True,
        },
        "unsupported": {
            "ok": False,
            "code": "version_mismatch",
            "client_version": 2,
            "supported_versions": [1],
            "message_states_mismatch": True,
        },
        "missing": {
            "ok": False,
            "code": "version_mismatch",
            "client_version_is_null": True,
            "supported_versions": [1],
        },
        "subscribe_mismatch": {
            "ok": False,
            "code": "version_mismatch",
            "client_version": 9,
        },
        "still_usable": {
            "projects_ok": True,
            "running": True,
            "pid_same": True,
        },
    }


def _endpoint() -> dict[str, Any]:
    return {
        "local": {
            "stopped_before": True,
            "operation_ok": True,
            "bounded": True,
            "daemon_running": True,
            "endpoint_present": True,
            "endpoint_private": True,
            "credential_present": True,
            "credential_private": True,
            "contract_call_ok": True,
            "second_operation_ok": True,
            "second_bounded": True,
            "single_daemon": True,
            "stopped_after": True,
            "endpoint_removed": True,
        },
        "untrusted": {
            "bounded": True,
            "refused": True,
            "message": True,
            "received_nothing": True,
            "no_daemon_started": True,
            "error": "the local daemon file is not private; refusing to connect",
        },
        "silent": {
            "bounded": True,
            "failed": True,
            "message": True,
            "no_daemon_started": True,
            "error": "the daemon endpoint did not answer",
        },
    }


def _progress() -> dict[str, Any]:
    starts = [
        {
            "type": "test_start",
            "test": name,
            "status": "running",
            "duration": 0.0,
        }
        for name in (
            "progress_probe.py::first",
            "progress_probe.py::second",
        )
    ]
    finishes = [
        {
            "type": "test_finish",
            "test": name,
            "status": "passed",
            "duration": 0.01,
        }
        for name in (
            "progress_probe.py::first",
            "progress_probe.py::second",
        )
    ]
    events: list[dict[str, Any]] = []
    for start, finish in zip(starts, finishes):
        events.append(start)
        events.append(finish)
    summary = {
        "type": "summary",
        "status": "passed",
        "passed": 2,
        "failed": 0,
        "skipped": 0,
        "terminated": 0,
    }
    events.append(summary)
    return {
        "live_run": {
            "code": 0,
            "events": events,
            "summary": summary,
            "judge_observed_live": True,
            "gate_written": True,
        },
        "no_events": {
            "code": 2,
            "summary_status": "no_tests",
            "passed": 0,
        },
        "lost_finish": {
            "code": 1,
            "finish_status": "failed",
            "summary_status": "failed",
        },
    }


class DeclaredDaemonApiEntryTest(unittest.TestCase):
    def test_the_entry_and_its_scenarios_are_declared(self) -> None:
        driver = _load_driver()
        environment = load_environment(ProjectLayout.detect(REPO_ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        command = next(
            (
                item
                for item in environment.e2e
                if SCRIPT in item
            ),
            "",
        )
        self.assertTrue(command, "the daemon api entry is not declared")
        self.assertIn("forgel.test_wrapper", command)
        self.assertIn(test_wrapper.ADAPTER_FORGEL_E2E, command)
        argv = command_argv(command)
        self.assertTrue((REPO_ROOT / "src").is_dir())
        scenarios = dict(environment.e2e_scenarios).get(command, ())
        self.assertEqual(
            list(scenarios), list(driver.SCENARIO_ORDER)
        )
        self.assertIn(SCRIPT, test_wrapper.PROJECT_E2E_SCRIPTS)
        self.assertEqual(
            test_wrapper.detect_adapter(argv),
            test_wrapper.ADAPTER_FORGEL_E2E,
        )

    def test_the_repository_suite_declares_the_script(self) -> None:
        environment = load_environment(ProjectLayout.detect(REPO_ROOT))
        assert environment is not None
        declared = {
            Path(item).name
            for command in environment.e2e
            for item in shlex.split(command)
            if item.endswith(".py")
        }
        self.assertIn(SCRIPT, declared)
        self.assertEqual(declared, set(test_wrapper.PROJECT_E2E_SCRIPTS))

    def test_the_entry_relies_on_no_telegram_behaviour(self) -> None:
        driver = _load_driver()
        text = (E2E_ROOT / SCRIPT).read_text(encoding="utf-8").lower()
        self.assertNotIn("telegram", text)
        self.assertFalse(
            any("telegram" in name.lower() for name in driver.SCENARIO_ORDER)
        )

    def test_no_automated_check_reads_the_api_documentation(self) -> None:
        text = (E2E_ROOT / SCRIPT).read_text(encoding="utf-8")
        self.assertNotIn("daemon-api.md", text)
        self.assertNotIn("docs/daemon-api", text)


class ScenarioSelectionTest(unittest.TestCase):
    def setUp(self) -> None:
        self.driver = _load_driver()

    def test_no_selection_runs_every_declared_scenario(self) -> None:
        self.assertEqual(
            self.driver.scenario_selection(""),
            list(self.driver.SCENARIO_ORDER),
        )

    def test_a_selection_keeps_the_order_it_asked_for(self) -> None:
        chosen = [
            self.driver.SCENARIO_ORDER[1],
            self.driver.SCENARIO_ORDER[0],
        ]
        self.assertEqual(
            self.driver.scenario_selection(
                ",".join(chosen)
            ),
            chosen,
        )

    def test_an_unknown_scenario_is_refused(self) -> None:
        with self.assertRaises(Exception):
            self.driver.scenario_selection("telepathy")


class ReportTest(unittest.TestCase):
    def setUp(self) -> None:
        self.driver = _load_driver()

    def _report(self, checks: list[tuple[str, bool, str]], **kwargs: Any):
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            code = self.driver.report(checks, **kwargs)
        return code, stream.getvalue()

    def test_it_is_green_when_every_check_passed(self) -> None:
        code, output = self._report(
            [("a documented operation returned its result", True, "")]
        )
        self.assertEqual(code, 0, output)
        self.assertIn("PASS a documented operation", output)
        self.assertIn("daemon api e2e is green", output)

    def test_it_is_red_and_names_the_missing_behaviour(self) -> None:
        code, output = self._report(
            [
                ("a documented operation returned its result", True, ""),
                (
                    "an in-flight request is interrupted",
                    False,
                    "not holding: the interrupt arrived after the answer",
                ),
            ]
        )
        self.assertEqual(code, 1, output)
        self.assertIn("FAIL an in-flight request is interrupted", output)
        self.assertIn("the interrupt arrived after the answer", output)
        self.assertIn("missing behaviour", output)
        self.assertNotIn("daemon api e2e is green", output)

    def test_it_is_red_when_it_judged_no_behaviour(self) -> None:
        code, output = self._report([])
        self.assertEqual(code, 1, output)
        self.assertIn("no behaviour was exercised", output)

    def test_it_is_red_when_the_run_could_not_be_carried_out(self) -> None:
        code, output = self._report(
            [("a documented operation returned its result", True, "")],
            failure="ContractUnavailable: no daemon endpoint accepted",
        )
        self.assertEqual(code, 1, output)
        self.assertIn("could not be carried out", output)
        self.assertNotIn("daemon api e2e is green", output)


class FactRegressionTest(unittest.TestCase):
    """A regressed behaviour turns its own check red."""

    def setUp(self) -> None:
        self.driver = _load_driver()

    def _assert_fact_turns_red(
        self,
        facts: Any,
        observed: dict[str, Any],
        mutate: Any,
        fact: str,
    ) -> None:
        self.assertEqual(
            [name for name, held in facts(observed).items() if not held],
            [],
        )
        mutate(observed)
        after = facts(observed)
        self.assertFalse(after[fact], f"{fact} stayed green")

    def test_the_lifecycle_facts_fail_on_a_regression(self) -> None:
        self._assert_fact_turns_red(
            self.driver.lifecycle_facts,
            _lifecycle(),
            lambda o: o["status_after_stop"].update({"running": True}),
            "the status operation reports the stopped daemon",
        )
        self._assert_fact_turns_red(
            self.driver.lifecycle_facts,
            _lifecycle(),
            lambda o: o.update({"endpoint_closed": False}),
            "no endpoint accepts a client connection after the stop",
        )
        self._assert_fact_turns_red(
            self.driver.lifecycle_facts,
            _lifecycle(),
            lambda o: o["tasks"].update({"task_fields": False}),
            "tasks lists the queued task with its documented fields",
        )
        self._assert_fact_turns_red(
            self.driver.lifecycle_facts,
            _lifecycle(),
            lambda o: o["status_before"].update({"stopped": False}),
            "the status operation reports no daemon before the start",
        )

    def test_the_endpoint_facts_fail_on_a_regression(self) -> None:
        self.assertEqual(
            [name for name, held in self.driver.endpoint_rule_facts(_endpoint()).items() if not held],
            [],
        )
        self._assert_fact_turns_red(
            self.driver.endpoint_rule_facts,
            _endpoint(),
            lambda o: o["local"].update({"bounded": False}),
            "a forwarded client operation with no daemon running starts a "
            "daemon and completes within a bounded time through exactly one "
            "daemon",
        )
        self._assert_fact_turns_red(
            self.driver.endpoint_rule_facts,
            _endpoint(),
            lambda o: o["local"].update({"single_daemon": False}),
            "a forwarded client operation with no daemon running starts a "
            "daemon and completes within a bounded time through exactly one "
            "daemon",
        )
        self._assert_fact_turns_red(
            self.driver.endpoint_rule_facts,
            _endpoint(),
            lambda o: o["untrusted"].update({"message": False}),
            "a local interface the client may not trust is refused clearly "
            "within a bounded time, receives nothing and starts no daemon",
        )
        self._assert_fact_turns_red(
            self.driver.endpoint_rule_facts,
            _endpoint(),
            lambda o: o["untrusted"].update({"received_nothing": False}),
            "a local interface the client may not trust is refused clearly "
            "within a bounded time, receives nothing and starts no daemon",
        )
        self._assert_fact_turns_red(
            self.driver.endpoint_rule_facts,
            _endpoint(),
            lambda o: o["untrusted"].update({"no_daemon_started": False}),
            "a local interface the client may not trust is refused clearly "
            "within a bounded time, receives nothing and starts no daemon",
        )
        self._assert_fact_turns_red(
            self.driver.endpoint_rule_facts,
            _endpoint(),
            lambda o: o["silent"].update({"bounded": False}),
            "a private listener that does not answer as the daemon fails "
            "clearly within a bounded time instead of hanging",
        )
        self._assert_fact_turns_red(
            self.driver.endpoint_rule_facts,
            _endpoint(),
            lambda o: o["silent"].update({"message": False}),
            "a private listener that does not answer as the daemon fails "
            "clearly within a bounded time instead of hanging",
        )
        self._assert_fact_turns_red(
            self.driver.endpoint_rule_facts,
            _endpoint(),
            lambda o: o["local"].update({"credential_private": False}),
            "the local HTTP endpoint serves the current user automatically "
            "and keeps its interface and credential private to that user",
        )
        self._assert_fact_turns_red(
            self.driver.endpoint_rule_facts,
            _endpoint(),
            lambda o: o["local"].update({"stopped_after": False}),
            "the local HTTP endpoint serves the current user automatically "
            "and keeps its interface and credential private to that user",
        )

    def test_a_hanging_client_operation_is_reported_as_timed_out(self) -> None:
        import subprocess

        def hang(*_args: Any, **_kwargs: Any) -> Any:
            raise subprocess.TimeoutExpired(["forgel"], 0.1)

        with tempfile.TemporaryDirectory() as folder:
            with mock.patch.object(
                self.driver.subprocess, "run", side_effect=hang
            ):
                outcome = self.driver._client_operation(
                    Path(folder), timeout=0.1
                )
        self.assertTrue(outcome["timed_out"])
        self.assertEqual(outcome["code"], -1)
        self.assertGreaterEqual(outcome["elapsed"], 0.0)
        self.assertEqual(outcome["payload"], {})

    def test_the_error_facts_fail_on_a_regression(self) -> None:
        self._assert_fact_turns_red(
            self.driver.error_facts,
            _errors(),
            lambda o: o["unknown_param"].update({"code": "internal_error"}),
            "an unknown parameter is rejected with the invalid-parameter error",
        )
        self._assert_fact_turns_red(
            self.driver.error_facts,
            _errors(),
            lambda o: o.update({"recovery": {"ok": False, "kind": "projects"}}),
            "the daemon keeps running and serves later operations normally",
        )

    def test_the_live_delivery_facts_fail_on_a_regression(self) -> None:
        self._assert_fact_turns_red(
            self.driver.live_facts,
            _live(),
            lambda o: o["output"].update({"first_before_completion": False}),
            "the reply's own text arrives as documented live progress events "
            "before the operation completes",
        )
        self._assert_fact_turns_red(
            self.driver.live_facts,
            _live(),
            lambda o: o["stream_activity"].update(
                {"before_completion": False}
            ),
            "the live work-event stream reports the owner-message activity "
            "while the request is in flight",
        )
        self._assert_fact_turns_red(
            self.driver.live_facts,
            _live(),
            lambda o: o["ordering"].update(
                {"completed_before_next_operation": False}
            ),
            "events arrive in the order the daemon produced them",
        )
        self._assert_fact_turns_red(
            self.driver.live_facts,
            _live(),
            lambda o: o["stream"].update({"client_frames": 4}),
            "events arrive by subscription without the client asking "
            "repeatedly",
        )

    def test_the_question_facts_fail_on_a_regression(self) -> None:
        self._assert_fact_turns_red(
            self.driver.questions_facts,
            _questions(),
            lambda o: o["answer_a"].update({"choices_match": False}),
            "a multi-select question is answered with several choices and "
            "free text and the recorded decision matches",
        )
        self._assert_fact_turns_red(
            self.driver.questions_facts,
            _questions(),
            lambda o: o["planner_prompt"].update(
                {"contains_free_text": False}
            ),
            "the daemon continues after the client's answer with the recorded "
            "answer reaching the agent",
        )
        self._assert_fact_turns_red(
            self.driver.questions_facts,
            _questions(),
            lambda o: o["questions_all"].update({"ordered": False}),
            "several pending questions are listed as one ordered list with "
            "their options and project",
        )

    def test_the_interrupt_facts_fail_on_a_regression(self) -> None:
        self._assert_fact_turns_red(
            self.driver.interrupt_facts,
            _interrupt(),
            lambda o: o["say_result"].update({"no_further_text": False}),
            "the interrupted request delivers no further text and carries the "
            "part already delivered",
        )
        self._assert_fact_turns_red(
            self.driver.interrupt_facts,
            _interrupt(),
            lambda o: o["interrupt"].update(
                {"accepted_while_running": False}
            ),
            "an in-flight request is interrupted while it runs and reported "
            "as interrupted",
        )
        self._assert_fact_turns_red(
            self.driver.interrupt_facts,
            _interrupt(),
            lambda o: o["agent_prompt"].update({"contains_partial": False}),
            "the conversation records the interrupted answer and keeps it as "
            "the context of the next message",
        )

    def test_the_version_facts_fail_on_a_regression(self) -> None:
        self._assert_fact_turns_red(
            self.driver.version_facts,
            _version(),
            lambda o: o["unsupported"].update(
                {"supported_versions": [1, 2]}
            ),
            "a client naming an unsupported protocol version receives a clear "
            "incompatibility statement",
        )
        self._assert_fact_turns_red(
            self.driver.version_facts,
            _version(),
            lambda o: o["missing"].update({"code": "malformed_request"}),
            "a request naming no protocol version receives the incompatibility "
            "statement too",
        )

    def test_the_progress_facts_fail_on_a_regression(self) -> None:
        self._assert_fact_turns_red(
            self.driver.progress_facts,
            _progress(),
            lambda o: o["live_run"].update({"judge_observed_live": False}),
            "the watchdog observes the structured progress events while the "
            "run is still going",
        )
        self._assert_fact_turns_red(
            self.driver.progress_facts,
            _progress(),
            lambda o: o["no_events"].update(
                {"code": 0, "summary_status": "passed"}
            ),
            "a run without structured progress events is not accepted as a "
            "successful verification",
        )
        self._assert_fact_turns_red(
            self.driver.progress_facts,
            _progress(),
            lambda o: o["lost_finish"].update({"code": 0}),
            "losing the progress reporting during the run fails it",
        )
        self._assert_fact_turns_red(
            self.driver.progress_facts,
            _progress(),
            lambda o: o["live_run"]["events"].pop(1),
            "the wrapper emits structured start and finish events for every "
            "scenario report with status and duration",
        )


class ProgressCoverageTest(unittest.TestCase):
    def setUp(self) -> None:
        self.driver = _load_driver()
        self.selected = list(self.driver.SCENARIO_ORDER)

    def _reported(self, each: tuple[int, int]) -> dict[str, dict[str, int]]:
        started, finished = each
        return {
            f"{SCRIPT}::{name}": {
                "started": started,
                "finished": finished,
            }
            for name in self.selected
        }

    def test_every_scenario_reporting_its_start_and_finish_holds(self) -> None:
        facts = self.driver.progress_coverage_facts(
            self.selected, self._reported((2, 2))
        )
        self.assertTrue(all(facts.values()), facts)

    def test_a_run_without_structured_progress_events_fails(self) -> None:
        facts = self.driver.progress_coverage_facts(self.selected, {})
        self.assertFalse(
            facts["the run produced structured test-progress events"]
        )
        self.assertFalse(
            facts[
                "every executed scenario reported its start and its finish"
            ]
        )

    def test_losing_a_report_during_the_run_fails(self) -> None:
        reported = self._reported((2, 2))
        reported[f"{SCRIPT}::{self.selected[0]}"]["finished"] = 1
        facts = self.driver.progress_coverage_facts(self.selected, reported)
        self.assertFalse(
            facts["no scenario progress report was lost during the run"]
        )

    def test_a_scenario_that_never_reported_fails(self) -> None:
        reported = self._reported((2, 2))
        reported.pop(f"{SCRIPT}::{self.selected[-1]}")
        facts = self.driver.progress_coverage_facts(self.selected, reported)
        self.assertFalse(
            facts[
                "every executed scenario reported its start and its finish"
            ]
        )


def _realtime_prefix() -> dict[str, Any]:
    return {
        "stream": {
            "ack_type": "subscribed",
            "ack_operation": "subscribe",
            "ack_project_matches": True,
            "first_event": "snapshot",
            "snapshot_project_matches": True,
            "snapshot_has_fields": True,
            "snapshot_first": True,
            "all_attributed": True,
            "client_frames": 1,
        },
        "output": {
            "count": 2,
            "all_documented": True,
            "live_present": True,
            "concatenated_matches": True,
            "first_before_completion": True,
        },
        "stream_activity": {
            "arrived": True,
            "action_matches": True,
            "project_matches": True,
            "before_completion": True,
        },
        "ordering": {
            "running_before_completed": True,
            "completed_before_next_operation": True,
        },
        "say": {
            "ok": True,
            "kind": "answer",
            "request_id_matches": True,
            "text_matches": True,
        },
        "history": {
            "ok": True,
            "has_user_message": True,
            "has_answer": True,
        },
        "partial": {
            "arrived": True,
            "live": True,
            "text": "Partial answer before interrupt",
        },
        "in_flight": True,
        "interrupt": {
            "ok": True,
            "kind": "interrupt",
            "request_id_matches": True,
            "interrupted": True,
            "reason": "",
            "operation": "say",
            "project_matches": True,
            "accepted_while_running": True,
        },
        "say_result": {
            "ok": False,
            "code": "interrupted",
            "kind": "interrupted",
            "interrupted": True,
            "text_matches": True,
            "error_states_it": True,
            "no_further_text": True,
        },
        "interrupted_history": {
            "has_interrupted": True,
            "text_matches": True,
        },
    }


def _access_question() -> dict[str, Any]:
    return {
        "plan": {"failed_with": "operation_failed", "names_question": True},
        "questions": {
            "ok": True,
            "kind": "questions",
            "count": 1,
            "documented": True,
            "options_documented": True,
        },
        "answer": {
            "ok": True,
            "kind": "answer",
            "status": "answered",
            "choices_match": True,
            "text_matches": True,
            "own_text": True,
            "declined": False,
        },
        "questions_after": {"ok": True, "count": 0},
        "continuation": {
            "ok": True,
            "kind": "plan",
            "has_plan_id": True,
            "not_paused": True,
            "has_tasks": True,
        },
        "planner_prompt": {
            "contains_choices": True,
            "contains_free_text": True,
        },
        "tasks": {"ok": True, "has_task": True},
        "status": {
            "ok": True,
            "release_present": True,
            "task_listed": True,
        },
    }


def _http_local() -> dict[str, Any]:
    return {
        "fresh": {
            "no_endpoint_before_start": True,
            "daemon_started": True,
            "projects_after_add": 1,
            "history_empty": True,
            "tokens_empty": True,
            "credential_created_by_daemon": True,
        },
        "access": {
            "endpoint_private": True,
            "credential_private": True,
            "endpoint_loopback": True,
            "credential_created_by_daemon": True,
            "daemon_pid_alive": True,
            "projects_ok": True,
            "projects_kind": "projects",
            "projects_count": 1,
            "use_ok": True,
            "use_project_matches": True,
            "selected_after_use": True,
            "session_ok": True,
            "cli_operation_ok": True,
            "credential_absent_from_replies": True,
            "credential_absent_from_command_output": True,
            "credential_absent_from_records": True,
            "anonymous_status": 401,
            "anonymous_code": "unauthorized",
            "anonymous_structured": True,
            "wrong_status": 401,
            "wrong_code": "unauthorized",
            "untrusted_refused": True,
            "untrusted_message": True,
            "recovered_after_refusals": True,
            "still_ok": True,
            "still_running": True,
            "pid_same": True,
        },
        "realtime": _realtime_prefix(),
        "question": _access_question(),
    }


def _http_remote() -> dict[str, Any]:
    return {
        "token": {
            "create_ok": True,
            "secret_present": True,
            "created_at_present": True,
            "last_used_null_before_use": True,
            "store_private": True,
            "secret_absent_from_store": True,
            "list_ok": True,
            "list_count": 1,
            "list_name_matches": True,
            "list_created_matches": True,
            "list_last_used_null": True,
            "list_secret_absent": True,
            "list_text_secret_absent": True,
            "second_create_refused": True,
            "secret_absent_from_replies": True,
            "secret_absent_from_store_after_use": True,
            "secret_absent_from_listing_after_use": True,
            "last_used_recorded_after_use": True,
        },
        "proxy": {
            "handshakes": 2,
            "forwarded": 2,
            "tls_versions": ["TLSv1.3", "TLSv1.3"],
            "endpoint_loopback": True,
            "daemon_handshake": {
                "connected": True,
                "handshake": False,
                "error": "the handshake operation timed out",
            },
            "network_reported_enabled": True,
        },
        "remote": {
            "established": True,
            "instance_matches": True,
            "projects_ok": True,
            "projects_kind": "projects",
            "projects_count": 1,
            "local_ok": True,
            "local_kind": "projects",
        },
        "realtime": _realtime_prefix(),
        "question": _access_question(),
    }


def _refusal() -> dict[str, Any]:
    def refused(code: str) -> dict[str, Any]:
        return {
            "status": 401,
            "code": code,
            "message": "refused",
            "structured": True,
            "reveals_nothing": True,
        }

    return {
        "revoked": {
            "served_before": True,
            "served_kind": "projects",
            "revoke_ok": True,
            **refused("unauthorized"),
            "no_work_started": True,
            "history_unchanged": True,
            "state_unchanged": True,
        },
        "missing": {
            **refused("unauthorized"),
            "no_work_started": True,
            "history_unchanged": True,
        },
        "plaintext": {
            "status": 403,
            "code": "unprotected_channel",
            "message": "unprotected",
            "structured": True,
            "reveals_nothing": True,
            "http_proto_refused": True,
            "no_work_started": True,
            "history_unchanged": True,
            "store_unchanged": True,
            "no_token_in_reply": True,
        },
        "default": {
            "status": 403,
            "code": "remote_access_disabled",
            "message": "disabled",
            "structured": True,
            "reveals_nothing": True,
            "network_reported_disabled": True,
            "endpoint_loopback": True,
            "local_ok": True,
            "remote_status": 403,
            "remote_code": "remote_access_disabled",
            "remote_structured": True,
            "remote_no_work": True,
        },
        "enabled": {
            "network_reported_enabled": True,
            "endpoint_loopback": True,
            "served": True,
            "served_kind": "projects",
        },
        "coexistence": {"local_ok": True, "local_kind": "projects"},
    }


def _remote_target() -> dict[str, Any]:
    return {
        "address_only": {
            "code": 1,
            "bounded": True,
            "names_missing_token": True,
            "no_daemon": True,
            "no_endpoint": True,
            "no_process": True,
        },
        "token_only": {
            "code": 1,
            "bounded": True,
            "names_missing_address": True,
            "token_not_disclosed": True,
            "no_daemon": True,
            "no_endpoint": True,
            "no_process": True,
        },
        "local": {"code": 0, "ok": True, "kind": "projects"},
    }


class HttpAccessFactTest(unittest.TestCase):
    """The HTTP access proof turns red on a single regressed property."""

    def setUp(self) -> None:
        self.driver = _load_driver()

    def _assert_turns_red(
        self,
        facts: Any,
        observed: dict[str, Any],
        mutate: Any,
        fact: str,
    ) -> None:
        self.assertEqual(
            [name for name, held in facts(observed).items() if not held],
            [],
        )
        mutate(observed)
        after = facts(observed)
        self.assertFalse(after[fact], f"{fact} stayed green")

    def test_the_local_access_facts_fail_on_a_regression(self) -> None:
        self._assert_turns_red(
            self.driver.http_local_facts,
            _http_local(),
            lambda o: o["access"].update({"anonymous_status": 200}),
            "an access without the local credential, with another credential "
            "or through a file the current user cannot trust is not served "
            "as trusted local access",
        )
        self._assert_turns_red(
            self.driver.http_local_facts,
            _http_local(),
            lambda o: o["access"].update(
                {"credential_absent_from_records": False}
            ),
            "the local credential appears in no client output, in no command "
            "output and in no project record",
        )
        self._assert_turns_red(
            self.driver.http_local_facts,
            _http_local(),
            lambda o: o["fresh"].update({"tokens_empty": False}),
            "every scenario starts from freshly reset state with its own "
            "daemon, credential, tokens and project state",
        )
        self._assert_turns_red(
            self.driver.http_local_facts,
            _http_local(),
            lambda o: o["realtime"]["output"].update(
                {"first_before_completion": False}
            ),
            "the operation streams its documented text progress before the "
            "operation ends",
        )
        self._assert_turns_red(
            self.driver.http_local_facts,
            _http_local(),
            lambda o: o["realtime"]["stream_activity"].update(
                {"before_completion": False}
            ),
            "the live work-event stream reports the running activity while "
            "the request is in flight",
        )
        self._assert_turns_red(
            self.driver.http_local_facts,
            _http_local(),
            lambda o: o["realtime"]["interrupt"].update(
                {"accepted_while_running": False}
            ),
            "an in-flight request streams its partial answer and is "
            "interrupted at the client's request",
        )
        self._assert_turns_red(
            self.driver.http_local_facts,
            _http_local(),
            lambda o: o["realtime"]["stream"].update({"client_frames": 4}),
            "events arrive in the order the daemon produced them and by "
            "subscription alone",
        )
        self._assert_turns_red(
            self.driver.http_local_facts,
            _http_local(),
            lambda o: o["question"]["answer"].update({"choices_match": False}),
            "the answer the client gives is applied and the question leaves "
            "the pending list",
        )
        self._assert_turns_red(
            self.driver.http_local_facts,
            _http_local(),
            lambda o: o["question"]["continuation"].update({"has_tasks": False}),
            "the daemon continues after the client's answer with the answer "
            "reaching the agent",
        )

    def test_the_remote_access_facts_fail_on_a_regression(self) -> None:
        self._assert_turns_red(
            self.driver.http_remote_facts,
            _http_remote(),
            lambda o: o["token"].update({"secret_absent_from_store": False}),
            "the owner creates a token whose secret is shown only at creation "
            "and is never stored in the clear",
        )
        self._assert_turns_red(
            self.driver.http_remote_facts,
            _http_remote(),
            lambda o: o["token"].update({"list_secret_absent": False}),
            "a later listing shows the token's name, creation time and last "
            "use with no secret",
        )
        self._assert_turns_red(
            self.driver.http_remote_facts,
            _http_remote(),
            lambda o: o["token"].update({"last_used_recorded_after_use": False}),
            "no operation and no reply returns the secret again",
        )
        self._assert_turns_red(
            self.driver.http_remote_facts,
            _http_remote(),
            lambda o: o["proxy"]["daemon_handshake"].update(
                {"handshake": True}
            ),
            "the remote request reaches the daemon through a TLS-terminating "
            "reverse proxy while the daemon terminates no TLS connection",
        )
        self._assert_turns_red(
            self.driver.http_remote_facts,
            _http_remote(),
            lambda o: o["proxy"].update({"handshakes": 0}),
            "the remote request reaches the daemon through a TLS-terminating "
            "reverse proxy while the daemon terminates no TLS connection",
        )
        self._assert_turns_red(
            self.driver.http_remote_facts,
            _http_remote(),
            lambda o: o["remote"].update({"projects_ok": False}),
            "the forwarded remote request carrying a valid owner-created token "
            "is served by the daemon of this engine home",
        )
        self._assert_turns_red(
            self.driver.http_remote_facts,
            _http_remote(),
            lambda o: o["remote"].update({"local_ok": False}),
            "a same-machine client with no token keeps being served while the "
            "remote token is in use",
        )
        self._assert_turns_red(
            self.driver.http_remote_facts,
            _http_remote(),
            lambda o: o["realtime"]["say_result"].update(
                {"no_further_text": False}
            ),
            "the interrupted request ends interrupted with the delivered part "
            "and no further text",
        )

    def test_the_refusal_facts_fail_on_a_regression(self) -> None:
        self._assert_turns_red(
            self.driver.http_refusal_facts,
            _refusal(),
            lambda o: o["revoked"].update({"status": 200, "code": ""}),
            "a revoked token is refused with a clear structured error naming "
            "the refusal",
        )
        self._assert_turns_red(
            self.driver.http_refusal_facts,
            _refusal(),
            lambda o: o["revoked"].update({"no_work_started": False}),
            "the revoked-token refusal happens before any work starts and "
            "discloses no work, project or session information",
        )
        self._assert_turns_red(
            self.driver.http_refusal_facts,
            _refusal(),
            lambda o: o["missing"].update({"status": 200, "code": ""}),
            "a remote request with no token is refused with a clear "
            "structured error and starts no work",
        )
        self._assert_turns_red(
            self.driver.http_refusal_facts,
            _refusal(),
            lambda o: o["plaintext"].update({"store_unchanged": False}),
            "a direct plaintext request claiming a non-local origin without "
            "the protected channel is refused, serves nothing and produces no "
            "access token",
        )
        self._assert_turns_red(
            self.driver.http_refusal_facts,
            _refusal(),
            lambda o: o["default"].update({"remote_status": 200}),
            "a daemon with its default configuration listens only on the "
            "local interface and refuses remote access with a clear "
            "structured error",
        )
        self._assert_turns_red(
            self.driver.http_refusal_facts,
            _refusal(),
            lambda o: o["enabled"].update({"served": False}),
            "a remote client is served only after the owner explicitly enables "
            "network access",
        )
        self._assert_turns_red(
            self.driver.http_refusal_facts,
            _refusal(),
            lambda o: o["coexistence"].update({"local_ok": False}),
            "a same-machine client with no token keeps being served after the "
            "remote token is revoked",
        )

    def test_the_remote_target_facts_fail_on_a_regression(self) -> None:
        self._assert_turns_red(
            self.driver.remote_target_facts,
            _remote_target(),
            lambda o: o["address_only"].update({"no_daemon": False}),
            "a remote target with no token fails clearly naming the missing "
            "token and starts nothing locally",
        )
        self._assert_turns_red(
            self.driver.remote_target_facts,
            _remote_target(),
            lambda o: o["address_only"].update({"names_missing_token": False}),
            "a remote target with no token fails clearly naming the missing "
            "token and starts nothing locally",
        )
        self._assert_turns_red(
            self.driver.remote_target_facts,
            _remote_target(),
            lambda o: o["token_only"].update({"no_process": False}),
            "a remote target with no address fails clearly naming the missing "
            "address, discloses no supplied token and starts nothing locally",
        )
        self._assert_turns_red(
            self.driver.remote_target_facts,
            _remote_target(),
            lambda o: o["token_only"].update({"no_endpoint": False}),
            "a remote target with no address fails clearly naming the missing "
            "address, discloses no supplied token and starts nothing locally",
        )
        self._assert_turns_red(
            self.driver.remote_target_facts,
            _remote_target(),
            lambda o: o["local"].update({"code": 1}),
            "the same invocation with nothing configured still reaches the "
            "same-machine daemon path",
        )

    def test_the_new_scenarios_are_declared_under_the_daemon_api_gate(self) -> None:
        driver = self.driver
        environment = load_environment(ProjectLayout.detect(REPO_ROOT))
        assert environment is not None
        command = next(
            item for item in environment.e2e if SCRIPT in item
        )
        scenarios = list(dict(environment.e2e_scenarios).get(command, ()))
        for name in (
            "http_local_access",
            "http_remote_token_access",
            "http_access_refusals",
            "remote_target_validation",
        ):
            self.assertIn(name, driver.SCENARIO_ORDER)
            self.assertIn(name, scenarios)
            self.assertIn(name, driver.SCENARIO_RUNNERS)
        self.assertEqual(scenarios, list(driver.SCENARIO_ORDER))


def _parallel_projects_observed() -> dict[str, Any]:
    return {
        "both_started": True,
        "alpha_command_held": True,
        "beta_command_held": True,
        "beta_done_while_alpha_held": True,
        "beta_done": True,
        "alpha_status_running_while_held": True,
        "global": {
            "projects_ok": True,
            "status_ok": True,
            "use_ok": True,
            "session_ok": True,
            "while_held": True,
        },
        "beta_operation": {
            "ok": True,
            "text_matches": True,
            "alpha_still_held": True,
        },
        "invalid_request": {
            "ok": False,
            "code": "invalid_params",
            "message": True,
        },
        "protocol": {
            "ok": False,
            "code": "version_mismatch",
            "client_version": 2,
            "supported_versions": [1],
            "message_states_mismatch": True,
        },
        "daemon_serves_after_errors": True,
        "alpha_done_after_release": True,
        "alpha_done": True,
        "operations": {
            "alpha_started": True,
            "beta_started": True,
            "alpha_overlaps_beta": True,
            "beta_second_not_started_while_first_held": True,
            "beta_results_ordered": True,
            "alpha_result_ok": True,
            "beta_first_ok": True,
            "beta_second_ok": True,
            "beta_serial_ordered": True,
        },
        "events": {
            "ack_subscribed": True,
            "client_frames": 1,
            "single_subscription": True,
            "snapshot_first_for_both": True,
            "all_attributed": True,
            "both_projects_reported": True,
            "running_before_completed": True,
        },
        "provider": {
            "no_unexpected": True,
            "no_failures": True,
            "expected_coding_calls": True,
        },
    }


def _listing(ok: bool = True, count: int = 1) -> dict[str, Any]:
    return {
        "ok": ok,
        "count": count,
        "order": True,
        "forms": True,
        "documented": True,
        "project": True,
    }


def _parallel_questions_observed() -> dict[str, Any]:
    return {
        "plan_a_names_question": True,
        "plan_b_names_question": True,
        "plan_c_names_first_question": True,
        "listing_a": _listing(count=1),
        "listing_b": _listing(count=1),
        "listing_c": _listing(count=2),
        "answers": {
            "multi_select_choices": True,
            "multi_select_text": True,
            "single_select": True,
            "ordered_list_answers": True,
        },
        "continuation": {
            "a_ok": True,
            "b_ok": True,
            "c_ok": True,
            "prompt_a": True,
            "prompt_b": True,
            "prompt_c": True,
        },
        "beta_running_through_questions": True,
        "beta_done_after_release": True,
        "provider_clean": True,
    }


def _parallel_interruption_observed() -> dict[str, Any]:
    return {
        "partial_arrived": True,
        "in_flight": True,
        "interrupt_ok": True,
        "interrupt_project_matches": True,
        "say_interrupted": True,
        "partial_text_matches": True,
        "no_further_text": True,
        "history_recorded": True,
        "next_say_ok": True,
        "partial_in_next_prompt": True,
        "beta_running_untouched": True,
        "beta_done_after": True,
        "daemon_alive": True,
    }


def _parallel_preemption_observed() -> dict[str, Any]:
    return {
        "alpha_command_started": True,
        "alpha_message_held_while_step_ran": True,
        "message_handled_between_steps": True,
        "message_result_ok": True,
        "completed_step_recorded": True,
        "alpha_resumed_to_done": True,
        "alpha_expected_steps": True,
        "beta_held_through_alpha_preemption": True,
        "beta_done_after": True,
        "daemon_alive": True,
    }


def _sqlite_refusal_observed() -> dict[str, Any]:
    return {
        "stack": {
            "old_library_present": True,
            "libsqlite3_present": True,
            "library_real": True,
            "probe_loaded": "3.46.1",
            "probe_below_minimum": True,
            "probe_matches_pinned_old": True,
            "pinned_old": "3.46.1",
            "minimum": "3.51.3",
        },
        "old_start": {
            "code": 1,
            "output": "SQLite 3.46.1 is below 3.51.3; install or upgrade",
            "names_found_version": True,
            "names_loaded_version": True,
            "names_minimum": True,
            "names_instruction": True,
            "no_endpoint": True,
            "no_daemon": True,
            "project_data_unchanged": True,
            "supplied_version": False,
            "engine_from_repository": True,
        },
        "old_doctor": {
            "code": 1,
            "output": "WARN sqlite SQLite 3.46.1 is below 3.51.3; install or upgrade",
            "sqlite_warn": True,
            "names_found_version": True,
            "names_loaded_version": True,
            "names_minimum": True,
            "names_instruction": True,
            "project_data_unchanged": True,
            "supplied_version": False,
            "engine_from_repository": True,
        },
        "compliant": {
            "loaded": "3.55.0",
            "loaded_supported": True,
            "doctor_sqlite_ok": True,
            "doctor_names_loaded": True,
            "start_running": True,
            "projects_ok": True,
            "project_listed": True,
            "stopped": True,
            "no_daemon_after": True,
            "no_endpoint_after": True,
            "after_refusal_start_succeeds": True,
        },
    }


class ParallelScenarioDeclarationTest(unittest.TestCase):
    def test_the_parallel_and_sqlite_scenarios_are_declared_and_offered(
        self,
    ) -> None:
        driver = _load_driver()
        environment = load_environment(ProjectLayout.detect(REPO_ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        command = next(item for item in environment.e2e if SCRIPT in item)
        scenarios = list(dict(environment.e2e_scenarios).get(command, ()))
        for name in (
            "parallel_projects",
            "parallel_invariants",
            "sqlite_version_refusal",
        ):
            self.assertIn(name, driver.SCENARIO_ORDER)
            self.assertIn(name, driver.SCENARIO_RUNNERS)
            self.assertIn(name, scenarios)
        self.assertEqual(scenarios, list(driver.SCENARIO_ORDER))

    def test_the_sqlite_scenario_declares_the_older_library_stack_contract(
        self,
    ) -> None:
        driver = _load_driver()
        self.assertEqual(
            str(driver.SQLITE_OLD_LIB_DIR),
            "/opt/forgel-e2e/sqlite-old/lib",
        )
        self.assertEqual(
            driver.SQLITE_OLD_LOCAL_ROOT,
            driver.ROOT / "tmp" / "forgel-e2e" / "sqlite-old",
        )
        self.assertEqual(
            driver.SQLITE_OLD_LOCAL_LIB_DIR,
            driver.SQLITE_OLD_LOCAL_ROOT / "lib",
        )
        self.assertEqual(driver.SQLITE_MINIMUM_VERSION, "3.51.3")
        checker = driver._sqlite_checker()
        self.assertFalse(driver._supported(checker, "3.51.2"))
        self.assertTrue(driver._supported(checker, "3.51.3"))
        self.assertTrue(driver._below_minimum(checker, "3.46.1"))
        self.assertFalse(driver._below_minimum(checker, "3.55.0"))
        self.assertTrue(
            driver._version_supplied(
                {"FORGEL_SQLITE_VERSION": "3.46.1"}, "3.46.1", "3.51.3"
            )
        )
        self.assertFalse(
            driver._version_supplied(
                {"LD_LIBRARY_PATH": "/opt/forgel-e2e/sqlite-old/lib"},
                "3.46.1",
                "3.51.3",
            )
        )
        self.assertFalse(
            driver._version_supplied(
                {"PYTHON_VERSION": "3.12.12"}, "3.46.1", "3.51.3"
            )
        )
        self.assertTrue(
            driver._instruction_present(
                "Install or upgrade the SQLite library to 3.51.3 or newer"
            )
        )
        self.assertFalse(
            driver._instruction_present("SQLite 3.46.1 is below 3.51.3")
        )
        self.assertEqual(
            driver._doctor_sqlite_line("OK   sqlite 3.55.0"),
            "OK   sqlite 3.55.0",
        )
        self.assertEqual(
            driver._doctor_sqlite_line("WARN sqlite SQLite 3.46.1 is below"),
            "WARN sqlite SQLite 3.46.1 is below",
        )
        self.assertEqual(
            driver._doctor_sqlite_line(
                "OK   home writable          "
                "/tmp/forgel-daemon-api-sqlite_version_refusal\n"
                "WARN sqlite                 SQLite 3.46.1 is below\n"
                "OK   git                    /usr/local/bin/git\n"
            ),
            "WARN sqlite                 SQLite 3.46.1 is below",
        )
        library_env = driver._library_environment(
            {"LD_LIBRARY_PATH": "/usr/lib"},
            Path("/opt/forgel-e2e/sqlite-old/lib"),
        )
        self.assertEqual(
            library_env["LD_LIBRARY_PATH"],
            "/opt/forgel-e2e/sqlite-old/lib"
            + os.pathsep
            + "/usr/lib",
        )
        self.assertTrue(
            driver._engine_from_repository(
                {"PYTHONPATH": str(driver.ROOT / "src")}
            )
        )
        self.assertFalse(
            driver._engine_from_repository(
                {"PYTHONPATH": "/elsewhere:" + str(driver.ROOT / "src")}
            )
        )
        self.assertTrue(
            driver._sqlite_probe(dict(os.environ), driver.ROOT)
        )
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "file.txt").write_text("one", encoding="utf-8")
            before = driver._tree_state(root)
            (root / "file.txt").write_text("two", encoding="utf-8")
            self.assertNotEqual(before, driver._tree_state(root))

    def test_the_stack_library_is_found_for_both_host_library_names(
        self,
    ) -> None:
        driver = _load_driver()
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.assertEqual(driver._sqlite_library_files(root), [])
            (root / "libsqlite3.so.0").write_bytes(b"x")
            self.assertEqual(
                [item.name for item in driver._sqlite_library_files(root)],
                ["libsqlite3.so.0"],
            )
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "libsqlite3.0.dylib").write_bytes(b"x")
            self.assertEqual(
                [item.name for item in driver._sqlite_library_files(root)],
                ["libsqlite3.0.dylib"],
            )

    def test_the_stack_library_directory_prefers_a_present_stack(self) -> None:
        driver = _load_driver()
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            missing_image = root / "image-missing"
            missing_local = root / "local-missing"
            with mock.patch.object(
                driver, "SQLITE_OLD_LIB_DIR", missing_image
            ), mock.patch.object(
                driver, "SQLITE_OLD_LOCAL_LIB_DIR", missing_local
            ):
                self.assertEqual(
                    driver._sqlite_old_library_dir(), missing_image
                )
                missing_local.mkdir()
                (missing_local / "libsqlite3.so.0").write_bytes(b"x")
                self.assertEqual(
                    driver._sqlite_old_library_dir(), missing_local
                )

    def test_the_stack_preparation_builds_the_pinned_older_release(
        self,
    ) -> None:
        driver = _load_driver()
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            local_root = root / "sqlite-old"
            local_lib = local_root / "lib"
            with mock.patch.object(
                driver, "SQLITE_OLD_LIB_DIR", root / "image-missing"
            ), mock.patch.object(
                driver, "SQLITE_OLD_LOCAL_ROOT", local_root
            ), mock.patch.object(
                driver, "SQLITE_OLD_LOCAL_LIB_DIR", local_lib
            ), mock.patch.object(
                driver, "_sqlite_stack_ready", return_value=False
            ), mock.patch.object(driver.subprocess, "run") as run:
                run.return_value = mock.Mock(
                    returncode=0, stdout="built", stderr=""
                )
                driver._prepare_sqlite_stack()
                called = run.call_args
            self.assertEqual(
                called.args[0][1:4],
                [
                    str(driver.ROOT / "environment" / "build_sqlite.sh"),
                    "old",
                    str(local_root),
                ],
            )
            self.assertEqual(
                called.kwargs["env"].get("PYTHON"), sys.executable
            )
            self.assertTrue((local_root / "build.log").is_file())

    def test_a_ready_stack_is_reused_without_building(self) -> None:
        driver = _load_driver()
        with mock.patch.object(
            driver, "_sqlite_stack_ready", return_value=True
        ), mock.patch.object(driver.subprocess, "run") as run:
            directory = driver._prepare_sqlite_stack()
        run.assert_not_called()
        self.assertEqual(directory, driver.SQLITE_OLD_LIB_DIR)

    def test_the_declared_stack_is_prepared_before_scenarios_run(self) -> None:
        driver = _load_driver()
        order: list[str] = []
        with mock.patch.object(
            driver,
            "scenario_selection",
            return_value=["sqlite_version_refusal"],
        ), mock.patch.object(
            driver,
            "_prepare_sqlite_stack",
            side_effect=lambda: order.append("prepare"),
        ), mock.patch.object(
            driver,
            "_run_scenarios",
            side_effect=lambda selected: (
                order.append("run"),
                ([("ok", True, "")], ""),
            )[1],
        ):
            code = driver.main()
        self.assertEqual(code, 0)
        self.assertEqual(order, ["prepare", "run"])


class ParallelAndSqliteFactTest(unittest.TestCase):
    def setUp(self) -> None:
        self.driver = _load_driver()

    def _assert_fact_turns_red(
        self,
        facts: Any,
        observed: dict[str, Any],
        mutate: Any,
        fact: str,
    ) -> None:
        self.assertEqual(
            [name for name, held in facts(observed).items() if not held],
            [],
        )
        mutate(observed)
        after = facts(observed)
        self.assertFalse(after[fact], f"{fact} stayed green")

    def test_the_parallel_projects_facts_fail_on_regressions(self) -> None:
        facts = self.driver.parallel_projects_facts
        self._assert_fact_turns_red(
            facts,
            _parallel_projects_observed(),
            lambda o: o.update({"both_started": False}),
            "two projects run at the same time under the shipped default "
            "settings",
        )
        self._assert_fact_turns_red(
            facts,
            _parallel_projects_observed(),
            lambda o: o.update({"beta_done_while_alpha_held": False}),
            "a long-running command held in one project does not block the "
            "other project",
        )
        self._assert_fact_turns_red(
            facts,
            _parallel_projects_observed(),
            lambda o: o["global"].update({"use_ok": False}),
            "project list, status, project selection and sessions are answered "
            "while the held command is still running",
        )
        self._assert_fact_turns_red(
            facts,
            _parallel_projects_observed(),
            lambda o: o["events"].update({"all_attributed": False}),
            "one event stream attributes every event to its project and "
            "delivers events in order",
        )
        self._assert_fact_turns_red(
            facts,
            _parallel_projects_observed(),
            lambda o: o["events"].update(
                {"running_before_completed": False}
            ),
            "one event stream attributes every event to its project and "
            "delivers events in order",
        )
        self._assert_fact_turns_red(
            facts,
            _parallel_projects_observed(),
            lambda o: o["operations"].update({"beta_serial_ordered": False}),
            "operations of one project execute one at a time in the order they "
            "were accepted while operations of two projects overlap in time",
        )
        self._assert_fact_turns_red(
            facts,
            _parallel_projects_observed(),
            lambda o: o["protocol"].update({"code": "operation_failed"}),
            "an invalid request and an unsupported protocol version receive "
            "their clear statements while the daemon keeps serving both "
            "projects",
        )
        self._assert_fact_turns_red(
            facts,
            _parallel_projects_observed(),
            lambda o: o.update({"alpha_done_after_release": False}),
            "the held command ends only when the scenario releases it and both "
            "projects reach their own outcome",
        )
        self._assert_fact_turns_red(
            facts,
            _parallel_projects_observed(),
            lambda o: o["provider"].update({"expected_coding_calls": False}),
            "the deterministic provider answered every expected model role",
        )

    def test_the_parallel_invariant_facts_fail_on_regressions(self) -> None:
        questions = self.driver.parallel_questions_facts
        self._assert_fact_turns_red(
            questions,
            _parallel_questions_observed(),
            lambda o: o.update({"plan_b_names_question": False}),
            "owner questions of every supported form reach the addressed "
            "project while the other project's work runs",
        )
        self._assert_fact_turns_red(
            questions,
            _parallel_questions_observed(),
            lambda o: o["listing_c"].update({"forms": False}),
            "owner questions of every supported form reach the addressed "
            "project while the other project's work runs",
        )
        self._assert_fact_turns_red(
            questions,
            _parallel_questions_observed(),
            lambda o: o["answers"].update({"single_select": False}),
            "the recorded answers are applied and the agent continues with them "
            "while the other project's work continues undisturbed",
        )
        self._assert_fact_turns_red(
            questions,
            _parallel_questions_observed(),
            lambda o: o["continuation"].update({"prompt_c": False}),
            "the recorded answers are applied and the agent continues with them "
            "while the other project's work continues undisturbed",
        )
        interruption = self.driver.parallel_interruption_facts
        self._assert_fact_turns_red(
            interruption,
            _parallel_interruption_observed(),
            lambda o: o.update({"history_recorded": False}),
            "an in-flight request in one project is interrupted and the part "
            "already delivered is recorded",
        )
        self._assert_fact_turns_red(
            interruption,
            _parallel_interruption_observed(),
            lambda o: o.update({"beta_done_after": False}),
            "the interruption leaves the other project's work undisturbed to "
            "its own outcome",
        )
        preemption = self.driver.parallel_preemption_facts
        self._assert_fact_turns_red(
            preemption,
            _parallel_preemption_observed(),
            lambda o: o.update({"message_handled_between_steps": False}),
            "an owner message preempts background work in its own project after "
            "one completed step and the task resumes from the step it reached",
        )
        self._assert_fact_turns_red(
            preemption,
            _parallel_preemption_observed(),
            lambda o: o.update({"completed_step_recorded": False}),
            "an owner message preempts background work in its own project after "
            "one completed step and the task resumes from the step it reached",
        )
        self._assert_fact_turns_red(
            preemption,
            _parallel_preemption_observed(),
            lambda o: o.update({"beta_held_through_alpha_preemption": False}),
            "the owner message leaves the other project's work undisturbed to "
            "its own outcome",
        )
        merged = self.driver.parallel_invariants_facts
        observed = {
            "questions": _parallel_questions_observed(),
            "interruption": _parallel_interruption_observed(),
            "preemption": _parallel_preemption_observed(),
        }
        self._assert_fact_turns_red(
            merged,
            observed,
            lambda o: o["questions"]["answers"].update(
                {"ordered_list_answers": False}
            ),
            "the recorded answers are applied and the agent continues with them "
            "while the other project's work continues undisturbed",
        )
        self._assert_fact_turns_red(
            merged,
            {
                "questions": _parallel_questions_observed(),
                "interruption": _parallel_interruption_observed(),
                "preemption": _parallel_preemption_observed(),
            },
            lambda o: o["interruption"].update({"daemon_alive": False}),
            "the interruption leaves the other project's work undisturbed to "
            "its own outcome",
        )
        self._assert_fact_turns_red(
            merged,
            {
                "questions": _parallel_questions_observed(),
                "interruption": _parallel_interruption_observed(),
                "preemption": _parallel_preemption_observed(),
            },
            lambda o: o["preemption"].update({"beta_done_after": False}),
            "the owner message leaves the other project's work undisturbed to "
            "its own outcome",
        )

    def test_the_sqlite_refusal_facts_fail_on_regressions(self) -> None:
        facts = self.driver.sqlite_refusal_facts
        self._assert_fact_turns_red(
            facts,
            _sqlite_refusal_observed(),
            lambda o: o["stack"].update({"probe_below_minimum": False}),
            "the declared end-to-end stack carries a real SQLite library below "
            "the required minimum at the pinned older version",
        )
        self._assert_fact_turns_red(
            facts,
            _sqlite_refusal_observed(),
            lambda o: o["stack"].update({"library_real": False}),
            "the declared end-to-end stack carries a real SQLite library below "
            "the required minimum at the pinned older version",
        )
        self._assert_fact_turns_red(
            facts,
            _sqlite_refusal_observed(),
            lambda o: o["old_start"].update({"names_minimum": False}),
            "the unmodified engine start refuses the genuinely older library "
            "with the version it loaded, the required minimum and how to "
            "obtain a compliant library",
        )
        self._assert_fact_turns_red(
            facts,
            _sqlite_refusal_observed(),
            lambda o: o["old_doctor"].update({"sqlite_warn": False}),
            "the unmodified installation diagnostic refuses the same library "
            "with the same version, minimum and instruction",
        )
        self._assert_fact_turns_red(
            facts,
            _sqlite_refusal_observed(),
            lambda o: o["old_start"].update({"supplied_version": True}),
            "the version check reads the version its running process actually "
            "loaded and takes no supplied version value",
        )
        self._assert_fact_turns_red(
            facts,
            _sqlite_refusal_observed(),
            lambda o: o["old_start"].update(
                {"project_data_unchanged": False}
            ),
            "the refusal is clean: no daemon is left running and no project "
            "data is created or changed",
        )
        self._assert_fact_turns_red(
            facts,
            _sqlite_refusal_observed(),
            lambda o: o["compliant"].update({"doctor_sqlite_ok": False}),
            "with the compliant database library the engine starts, serves "
            "projects and the installation diagnostic reports the loaded "
            "version as passed",
        )
        self._assert_fact_turns_red(
            facts,
            _sqlite_refusal_observed(),
            lambda o: o["compliant"].update(
                {"after_refusal_start_succeeds": False}
            ),
            "a subsequent start with the compliant library succeeds after the "
            "refusal",
        )


if __name__ == "__main__":
    unittest.main()
