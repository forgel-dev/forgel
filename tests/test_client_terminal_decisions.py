"""The client terminal gate's accept-request refusal and send-back decisions.

The gate drives asking the client to accept a finished task and sending a
finished task back through the installed client in a real terminal and judges
the screen the terminal shows and the engine's own task store. These checks
keep that judgement honest: the installed client's own refusal of an accept
request is recognised, an engine refusal of a forwarded request or typed text
merely remaining in the input window is never read as a client refusal, no
offered suggestion entry is mistaken for one, an acceptance outcome on the
terminal is caught, a refusal is never read as a carried decision outcome, and
the runs declare both scenarios among the set they can be driven on alone.
"""

from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from typing import Any
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "e2e"))

from forgel import entry  # noqa: E402
from forgel.config import Settings  # noqa: E402
from forgel.environment import load_environment  # noqa: E402
from forgel.i18n import t  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from forgel.ledger import Ledger  # noqa: E402
from forgel.program_manifest import set_entries  # noqa: E402
from forgel.projects import create_project  # noqa: E402
from forgel.runtime_ops import run_operation  # noqa: E402
from forgel.tasks import create_task, get_task, update_task  # noqa: E402
from run_client_terminal_e2e import (  # noqa: E402
    ACCEPT_PROMPT_TEXT,
    ACCEPT_TASK_ID,
    SEND_BACK_REASON,
    SEND_BACK_TASK_ID,
    accept_command_not_carried_out,
    accept_prompt_not_carried_out,
    acceptance_outcome_reported,
    client_command_refused,
    decision_exit_code,
    decision_reported,
    drawn_text,
    engine_task_actions,
    input_window_text,
    no_offered_command_stated,
    offers_suggestion_entry,
    refused_as_unknown,
    structured_failure_count,
)

SEND_BACK = t(
    "en",
    "client_task_sent_back",
    task=SEND_BACK_TASK_ID,
    reason=SEND_BACK_REASON,
)


def reported(
    text: str, task: str, status: str, columns: int = 60
) -> str:
    """One carried decision's answer as the terminal draws it, wrapped."""

    answer = json.dumps(
        {
            "command": "task",
            "project": "fixture",
            "ok": True,
            "result": {
                "ok": True,
                "kind": "task",
                "text": text,
                "error": "",
                "project": {"id": "fixture", "name": "fixture"},
                "task": {"id": task, "title": "a task", "status": status},
            },
        },
        ensure_ascii=False,
    )
    rows = [
        answer[index : index + columns]
        for index in range(0, len(answer), columns)
    ]
    return "\n".join(rows) + "\ndecision exit 0\n"


def refused(what: str, columns: int = 40) -> str:
    """A request the client or the engine refuses, as the terminal draws it."""

    answer = json.dumps(
        {
            "command": None,
            "project": "fixture",
            "ok": False,
            "error": what,
        }
    )
    rows = [
        answer[index : index + columns]
        for index in range(0, len(answer), columns)
    ]
    return "\n".join(rows) + "\ndecision exit 2\n"


def wrapped(text: str, columns: int = 22) -> str:
    """One statement as the terminal draws it over several rows."""

    return "\n".join(
        text[index : index + columns]
        for index in range(0, len(text), columns)
    )


def window_screen(above: list[str], held: str = "") -> str:
    """A terminal screen with a suggestion area above the input window."""

    return "\n".join(
        [
            *above,
            "\u250c" + "\u2500" * 30 + "\u2510",
            "\u2502 forgel> " + held + " \u2502",
            "\u2514" + "\u2500" * 30 + "\u2518",
        ]
    )


class DecisionReportTest(unittest.TestCase):
    """A carried decision is read from what the terminal shows."""

    def test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome(
        self,
    ) -> None:
        screen = reported("Task accepted.", ACCEPT_TASK_ID, "done")
        self.assertTrue(acceptance_outcome_reported(screen))
        self.assertFalse(refused_as_unknown(screen))

    def test_a_wrapped_send_back_report_carries_the_stated_reason(self) -> None:
        screen = reported(SEND_BACK, SEND_BACK_TASK_ID, "pending")
        self.assertTrue(decision_reported(screen, SEND_BACK, "pending"))
        self.assertFalse(refused_as_unknown(screen))
        self.assertFalse(acceptance_outcome_reported(screen))
        self.assertIn(
            drawn_text(SEND_BACK_REASON), drawn_text(screen)
        )

    def test_a_report_in_another_state_is_not_this_decision_outcome(self) -> None:
        screen = reported(SEND_BACK, SEND_BACK_TASK_ID, "pending")
        self.assertFalse(decision_reported(screen, SEND_BACK, "done"))

    def test_an_unknown_request_is_never_a_reported_outcome(self) -> None:
        for what in (
            "unrecognized arguments: accept",
            "argument action: invalid choice: 'accept'",
            "unknown action accept",
            "the engine reports no engine command for this action",
        ):
            with self.subTest(what=what):
                screen = refused(what)
                self.assertTrue(refused_as_unknown(screen))
                self.assertFalse(
                    decision_reported(screen, "Task accepted.", "done")
                )
                self.assertFalse(acceptance_outcome_reported(screen))

    def test_a_failed_answer_is_never_a_reported_outcome(self) -> None:
        screen = reported(SEND_BACK, SEND_BACK_TASK_ID, "pending").replace(
            '"ok": true', '"ok": false'
        )
        self.assertFalse(decision_reported(screen, SEND_BACK, "pending"))
        self.assertFalse(acceptance_outcome_reported(screen))


class ClientRefusalTest(unittest.TestCase):
    """The client's own refusal of the accept command is read from the screen."""

    def test_a_command_choice_refusal_is_recognised(self) -> None:
        screen = refused(
            "argument command: invalid choice: 'accept' (choose from say, "
            "status, tasks, task, rework, resume, pause, plan, history, "
            "projects, session, use)",
            columns=52,
        )
        self.assertTrue(client_command_refused(screen, "accept"))
        self.assertEqual(decision_exit_code(screen), 2)
        self.assertFalse(acceptance_outcome_reported(screen))

    def test_a_refusal_naming_what_is_offered_is_recognised(self) -> None:
        screen = refused(
            "The client does not offer the command 'accept'. Available "
            "commands: status, tasks, rework, resume, pause, plan, use.",
            columns=48,
        )
        self.assertTrue(client_command_refused(screen, "accept"))
        self.assertEqual(decision_exit_code(screen), 2)

    def test_a_refusal_without_the_offered_commands_is_not_read_as_one(self) -> None:
        screen = refused("invalid choice: 'accept'")
        self.assertFalse(client_command_refused(screen, "accept"))
        self.assertEqual(decision_exit_code(screen), 2)

    def test_a_successful_task_report_is_not_a_client_refusal(self) -> None:
        screen = reported("Task accepted.", ACCEPT_TASK_ID, "done")
        self.assertFalse(client_command_refused(screen, "accept"))
        self.assertEqual(decision_exit_code(screen), 0)
        self.assertTrue(acceptance_outcome_reported(screen))

    def test_a_screen_without_an_exit_status_states_none(self) -> None:
        self.assertIsNone(decision_exit_code("forgel> a typed message"))

    def test_a_client_refusal_of_the_accept_command_is_not_carried_out(
        self,
    ) -> None:
        screen = refused(
            "The client does not offer the command 'accept'. Available "
            "commands: status, tasks, rework, resume, pause, plan, use.",
            columns=48,
        )
        self.assertTrue(
            accept_command_not_carried_out(screen, decision_exit_code(screen))
        )

    def test_an_engine_refusal_of_the_accept_action_is_not_a_client_refusal(
        self,
    ) -> None:
        screen = refused("unknown task action accept", columns=30)
        self.assertFalse(client_command_refused(screen, "accept"))
        self.assertFalse(
            accept_command_not_carried_out(screen, decision_exit_code(screen))
        )

    def test_a_client_refusal_carries_one_structured_failure(self) -> None:
        screen = refused(
            "The client does not offer the command 'accept'. Available "
            "commands: status, tasks, rework, resume, pause, plan, use.",
            columns=200,
        )
        self.assertEqual(structured_failure_count(screen), 1)
        self.assertTrue(
            accept_command_not_carried_out(screen, decision_exit_code(screen))
        )
        without = screen.replace('"ok": false', '"unsaved": true')
        self.assertEqual(structured_failure_count(without), 0)
        self.assertFalse(
            accept_command_not_carried_out(without, decision_exit_code(without))
        )

    def test_a_carried_out_acceptance_is_never_a_refusal(self) -> None:
        screen = reported("Task accepted.", ACCEPT_TASK_ID, "done")
        self.assertFalse(
            accept_command_not_carried_out(screen, decision_exit_code(screen))
        )


class PromptRefusalTest(unittest.TestCase):
    """The prompt's own refusal of the typed text is read from the screen."""

    def test_a_prompt_saying_no_offered_command_matches_is_recognised(self) -> None:
        for phrase in (
            "no command begins with this text",
            'No offered command begins with "/accept".',
            'No command matches "/accept".',
            "None of the commands it offers matches the typed text.",
            "Nothing matches what was typed.",
        ):
            with self.subTest(phrase=phrase):
                self.assertTrue(no_offered_command_stated(wrapped(phrase)))

    def test_an_ordinary_screen_states_no_command_matching(self) -> None:
        screen = "\n".join(
            [
                "project: acme",
                "state: ready for the next message",
                "in progress: 20260101000101_quill-task quill",
                "forgel> hello",
            ]
        )
        self.assertFalse(no_offered_command_stated(screen))

    def test_no_offered_command_statement_is_not_a_suggestion_entry(self) -> None:
        statement = 'No offered command begins with "/accept".'
        screen = window_screen([statement], ACCEPT_PROMPT_TEXT)
        self.assertTrue(no_offered_command_stated(screen))
        self.assertFalse(offers_suggestion_entry(screen, "accept"))

    def test_a_suggestion_entry_for_accept_is_recognised(self) -> None:
        screen = window_screen(["\u276f accept  accept a task"], "/acc")
        self.assertFalse(no_offered_command_stated(screen))
        self.assertTrue(offers_suggestion_entry(screen, "accept"))

    def test_the_typed_text_is_read_back_from_the_input_window(self) -> None:
        screen = window_screen([], ACCEPT_PROMPT_TEXT)
        self.assertEqual(input_window_text(screen), ACCEPT_PROMPT_TEXT)

    def test_the_prompt_refusal_is_never_a_carried_acceptance_outcome(self) -> None:
        screen = window_screen(
            ['No offered command begins with "/accept".'], ACCEPT_PROMPT_TEXT
        )
        self.assertFalse(acceptance_outcome_reported(screen))

    def test_a_client_prompt_refusal_is_not_carried_out(self) -> None:
        screen = window_screen(
            ['No offered command begins with "/accept".'], ACCEPT_PROMPT_TEXT
        )
        self.assertTrue(accept_prompt_not_carried_out(screen))

    def test_an_engine_prompt_refusal_is_not_a_client_refusal(self) -> None:
        screen = "\n".join(
            [
                '{"ok": false, "kind": "task", "error": "unknown task',
                ' action accept"}',
                "forgel> ",
            ]
        )
        self.assertFalse(accept_prompt_not_carried_out(screen))

    def test_the_typed_text_merely_staying_in_the_input_is_not_a_refusal(
        self,
    ) -> None:
        screen = window_screen([], ACCEPT_PROMPT_TEXT)
        self.assertEqual(input_window_text(screen), ACCEPT_PROMPT_TEXT)
        self.assertFalse(accept_prompt_not_carried_out(screen))

    def test_an_acceptance_outcome_at_the_prompt_is_carried_out(self) -> None:
        screen = reported("Task accepted.", ACCEPT_TASK_ID, "done")
        self.assertFalse(accept_prompt_not_carried_out(screen))


class DecisionContractTest(unittest.TestCase):
    """The gate's judgement reads the outcome the engine really reports."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name)
        self.settings = Settings(
            home=self.home,
            registry_path=ROOT / "registry" / "recipes.json",
            templates_path=ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=ROOT / "jurisdiction",
            qa_runtime="local",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        self.project_id = create_project(
            self.settings,
            self.ledger,
            "Decisions",
            "A brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(self.project_id)
        assert project is not None
        self.layout = ProjectLayout.detect(project["workspace"])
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
        self.env = {
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_PEAK_POLICY": "always",
            "FORGEL_PRODUCT_AGENT": "0",
        }

    def _finished_task(self, token: str) -> str:
        task = create_task(
            self.layout,
            f"the {token} task",
            [f"The {token} requirement."],
            [f"The {token} acceptance."],
            repo_id="main",
        )
        update_task(
            self.layout,
            str(task["id"]),
            status="done",
            started_at="2026-01-01T00:00:00+00:00",
            finished_at="2026-01-01T00:00:00+00:00",
        )
        return str(task["id"])

    def _carried(self, *argv: str) -> tuple[str, str, int]:
        """The engine's answer, printed the way the client prints it."""

        out = io.StringIO()
        with patch.dict(os.environ, self.env, clear=False):
            with redirect_stdout(out), redirect_stderr(io.StringIO()):
                code = entry.execute([*argv, "--home", str(self.home)])
        answer = json.loads(out.getvalue())
        printed = json.dumps(
            {
                "command": "task",
                "project": self.project_id,
                "ok": True,
                "result": answer,
            },
            ensure_ascii=False,
        )
        rows = [
            printed[index : index + 60]
            for index in range(0, len(printed), 60)
        ]
        screen = "\n".join(rows) + "\ndecision exit %d\n" % code
        return screen, str(answer.get("text") or ""), code

    def test_the_engine_refuses_accepting_a_task_and_changes_nothing(
        self,
    ) -> None:
        task_id = self._finished_task("accepted")
        before = get_task(self.layout, task_id)
        assert before is not None
        screen, text, code = self._carried(
            "task",
            "accept",
            "--task",
            task_id,
            "--project",
            self.project_id,
            "--json",
        )
        self.assertNotEqual(code, 0)
        self.assertTrue(refused_as_unknown(screen))
        self.assertFalse(decision_reported(screen, text, "done"))
        self.assertFalse(acceptance_outcome_reported(screen))
        stored = get_task(self.layout, task_id)
        assert stored is not None
        self.assertEqual(stored["status"], before["status"])
        self.assertEqual(stored["finished_at"], before["finished_at"])
        self.assertEqual(
            stored.get("state_history") or [],
            before.get("state_history") or [],
        )
        self.assertEqual(
            stored.get("result") or {}, before.get("result") or {}
        )
        self.assertNotIn("acceptance", stored.get("result") or {})
        self.assertNotIn(
            "task_accept",
            [event["stage"] for event in self.ledger.events(self.project_id)],
        )

    def test_the_engine_reports_the_send_back_the_gate_reads(self) -> None:
        task_id = self._finished_task("sent back")
        screen, text, code = self._carried(
            "task",
            "reject",
            "--task",
            task_id,
            "--notes",
            SEND_BACK_REASON,
            "--project",
            self.project_id,
            "--json",
        )
        self.assertEqual(code, 0)
        self.assertTrue(decision_reported(screen, text, "pending"))
        self.assertIn(drawn_text(SEND_BACK_REASON), drawn_text(screen))
        stored = get_task(self.layout, task_id)
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertEqual(
            stored["result"]["feedback"], [SEND_BACK_REASON]
        )
        self.assertNotIn("acceptance", stored["result"])

    def test_the_rework_from_the_same_prompt_returns_the_finished_task(
        self,
    ) -> None:
        task_id = self._finished_task("reworked")
        project = self.ledger.get_project(self.project_id)
        assert project is not None
        run_operation(
            self.settings,
            self.ledger,
            project,
            "task_rework",
            {"task_id": task_id, "feedback": [SEND_BACK_REASON]},
        )
        stored = get_task(self.layout, task_id)
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertEqual(stored["finished_at"], "")
        self.assertEqual(stored["result"]["feedback"], [SEND_BACK_REASON])

    def test_an_engine_usage_error_is_never_a_reported_outcome(self) -> None:
        screen, text, code = self._carried(
            "task",
            "nonsense",
            "--project",
            self.project_id,
            "--json",
        )
        self.assertNotEqual(code, 0)
        self.assertFalse(decision_reported(screen, text, "done"))
        self.assertTrue(refused_as_unknown(screen))


class DecisionScenarioTest(unittest.TestCase):
    """Both decisions are scenarios a run can be driven on alone."""

    def test_the_engine_task_surface_offers_no_accept_action(self) -> None:
        actions = engine_task_actions()
        self.assertNotIn("accept", actions)
        self.assertIn("reject", actions)

    def test_the_terminal_gate_names_both_decisions(self) -> None:
        environment = load_environment(ProjectLayout.detect(ROOT))
        self.assertIsNotNone(environment)
        commands = [
            str(command)
            for command in (environment.commands("e2e") if environment else ())
            if "run_client_terminal_e2e.py" in str(command)
        ]
        self.assertTrue(commands)
        named: list[Any] = []
        for command in commands:
            named.extend(
                environment.scenarios(command) if environment else ()
            )
        for scenario in ("task_accept", "task_send_back"):
            with self.subTest(scenario=scenario):
                self.assertIn(scenario, named)


if __name__ == "__main__":
    unittest.main()
