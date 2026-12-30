"""The client terminal gate's accept request and send-back decisions.

The gate carries asking to accept a finished task and sending a finished task
back through the installed client in a real terminal and judges the screen the
terminal shows. These checks keep that judgement honest: a reported outcome is
recognised however the terminal wrapped it, a refusal of the request as unknown
is never a pass, and the runs declare both scenarios among the set they can be
driven on alone.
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
from forgel.tasks import create_task, get_task, update_task  # noqa: E402
from run_client_terminal_e2e import (  # noqa: E402
    ACCEPT_TASK_ID,
    SEND_BACK_REASON,
    SEND_BACK_TASK_ID,
    acceptance_outcome_reported,
    decision_reported,
    drawn_text,
    engine_task_actions,
    refused_as_unknown,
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
    """A request the engine does not know, as the terminal draws it."""

    answer = json.dumps(
        {
            "command": "task",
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


class DecisionReportTest(unittest.TestCase):
    """A carried decision is read from what the terminal shows."""

    def test_a_wrapped_successful_acceptance_report_is_read_as_carried_out(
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
