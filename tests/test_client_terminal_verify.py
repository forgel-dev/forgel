"""Judgements and declarations of the real-terminal verification.

The client terminal gate judges the five behaviours of this release on what
the real terminal shows: successive live actions and state transitions, the
persistent in-flight indicator, clean redraws on resize, a bounded startup
history and the structured task list with a selected task's detail. These
checks keep those judgements honest and keep the new scenarios declared in the
project's real-terminal gate alongside the earlier ones.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "e2e"))

from forgel.agent import ProjectAgent  # noqa: E402
from forgel.chat import CommandRouter  # noqa: E402
from forgel.client_cli import (  # noqa: E402
    StepEvents,
    _ReleaseStageWatcher,
    task_view,
)
from forgel.config import Settings  # noqa: E402
from forgel.environment import load_environment  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from forgel.ledger import Ledger  # noqa: E402
from forgel.model import ScriptedModelClient  # noqa: E402
from forgel.projects import create_project  # noqa: E402
from forgel.tasks import create_task  # noqa: E402
from run_client_terminal_e2e import (  # noqa: E402
    action_entries,
    detail_text,
    indicator_text,
    single_input_frame,
    task_entries,
    transition_rows,
    verify_requirement,
    visible_history_bound,
)

IDENTITY_ROWS = [
    "      .",
    "     / \\",
    "    / . \\",
    "   / / \\ \\",
    "  /_/   \\_\\",
    "",
    "Forgel Code 0.10.0-alpha.5",
    "Engine 0.8.0-alpha.1",
]
INPUT_FRAME = [
    "\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510",
    "\u2502 forgel>       \u2502",
    "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518",
]


def screen(rows: list[str], height: int = 30) -> str:
    return "\n".join(rows + [""] * max(0, height - len(rows)))


class HelperTest(unittest.TestCase):
    """The gate's readings refuse screens that do not carry the behaviour."""

    def test_indicator_text_reads_the_current_action_and_absent_is_empty(self) -> None:
        self.assertEqual(
            indicator_text("state: ready\n\u2026 current action: read_file app/x\n"),
            "read_file app/x",
        )
        self.assertEqual(indicator_text("state: ready\nforgel> "), "")

    def test_action_entries_hold_a_tool_and_its_result(self) -> None:
        rows = [
            "  \u2022 read_file app/x  done",
            "  \u2022 task_qa 20260102_task  failed",
            "  \u2022 read_file app/x",
        ]
        entries = action_entries("\n".join(rows))
        self.assertEqual(
            [(item["tool"], item["state"]) for item in entries],
            [("read_file", "done"), ("task_qa", "failed")],
        )

    def test_transition_rows_keep_only_arrow_entries(self) -> None:
        rows = [
            "\u25b8 task 20260102_amy the amethyst task: running \u2192 done",
            "\u25b8 release 20260102_rel the release: running \u2192 finalizing",
            "\u25b8 task without an arrow",
            "plain dialog row",
        ]
        found = transition_rows("\n".join(rows))
        self.assertEqual(
            [item["work"] for item in found], ["task", "release"]
        )

    def test_task_entries_parse_compact_list_rows(self) -> None:
        rows = [
            "\u2500\u2500 tasks \u2500\u2500\u2500\u2500\u2500\u2500",
            "\u276f 20260102_amy the amethyst task  done",
            "  \u25cf active 20260102_ber the beryl task  running",
            "\u2191/\u2193 move \u00b7 enter open task \u00b7 esc close list",
            *INPUT_FRAME,
        ]
        entries = task_entries("\n".join(rows))
        self.assertEqual(
            [
                (item["id"], item["status"], item["active"], item["selected"])
                for item in entries
            ],
            [
                ("20260102_amy", "done", False, True),
                ("20260102_ber", "running", True, False),
            ],
        )
        self.assertEqual(task_entries("\n".join(INPUT_FRAME)), [])

    def test_detail_sections_read_one_task_only(self) -> None:
        rows = [
            "\u2500\u2500 name \u2500\u2500\u2500\u2500",
            "20260102_amy the amethyst task",
            "\u2500\u2500 status \u2500\u2500\u2500",
            "done",
            "\u2500\u2500 requirements document \u2500\u2500",
            "The amethyst requirement must hold.",
            *INPUT_FRAME,
        ]
        joined = "\n".join(rows)
        self.assertEqual(
            detail_text(joined, "name"), "20260102_amy the amethyst task"
        )
        self.assertEqual(detail_text(joined, "status"), "done")
        self.assertIn(
            "amethyst requirement", detail_text(joined, "requirements document")
        )

    def test_single_input_frame_rejects_a_second_border(self) -> None:
        block = [
            "project: acme · no release under way",
            "no task under way",
        ]
        ok, _why = single_input_frame([*INPUT_FRAME, *block], 1)
        self.assertTrue(ok)
        twice = [*INPUT_FRAME, *block, "", *INPUT_FRAME, *block]
        ok, _why = single_input_frame(twice, 7)
        self.assertFalse(ok)

    def test_visible_history_bound_rejects_a_flooded_screen(self) -> None:
        message = "Describe the fixture briefly."
        bounded_rows = [
            *IDENTITY_ROWS,
            *[
                row
                for _turn in range(4)
                for row in (
                    f"you {message}",
                    "\u2500\u2500 answer \u2500\u2500\u2500\u2500",
                    "The fixture is a single repository with two files.",
                )
            ],
            "\u2500\u2500 state \u2500\u2500\u2500\u2500",
            "project: acme",
            "state: ready for the next message",
            *INPUT_FRAME,
        ]
        bounded, visible, _rows = visible_history_bound(
            screen(bounded_rows), message, 16
        )
        self.assertTrue(bounded)
        self.assertEqual(len(visible), 4)
        flooded = [
            row
            for _turn in range(16)
            for row in (f"you {message}", "an answer")
        ]
        bounded, _visible, _rows = visible_history_bound(
            screen(flooded), message, 16
        )
        self.assertFalse(bounded)


class EngineTaskPayloadTest(unittest.TestCase):
    """The engine task payload carries what the client list and detail show."""

    def test_the_task_payload_carries_release_and_requirements(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            layout = ProjectLayout(root=Path(tmp), kind="legacy")
            task = create_task(
                layout,
                title="the amethyst task",
                requirements=["The amethyst requirement must hold."],
                acceptance=["The amethyst acceptance must hold."],
                task_id="20260102_amy",
                repo_id="main",
                release_id="20260102_rel",
                plan_id="20260102_rel",
                spec="docs/program/specs/amy.md",
                summary="the amethyst summary",
            )
            view = task_view(task)
        self.assertEqual(view["release_id"], "20260102_rel")
        self.assertEqual(
            view["requirements"], ["The amethyst requirement must hold."]
        )
        self.assertEqual(view["spec"], "docs/program/specs/amy.md")


class RequestActivityTest(unittest.TestCase):
    """A request reports its runtime steps and release stage changes live."""

    def test_step_events_print_the_start_and_result_of_an_action(self) -> None:
        out = io.StringIO()
        events = StepEvents()
        with contextlib.redirect_stdout(out):
            events("read_file", "app/notes.md", "running", "")
            events("read_file", "app/notes.md", "completed", "")
        lines = [
            json.loads(line)
            for line in out.getvalue().splitlines()
            if line.strip()
        ]
        self.assertEqual(
            [(item["kind"], item["state"], item["tool"]) for item in lines],
            [
                ("tool", "started", "read_file"),
                ("tool_result", "completed", "read_file"),
            ],
        )
        self.assertEqual(lines[1]["target"], "app/notes.md")

    def test_concurrent_sources_pair_each_step_with_its_own_start(self) -> None:
        out = io.StringIO()
        events = StepEvents()
        with contextlib.redirect_stdout(out):
            events("read_file", "app/notes.py", "running", "")

            def report_stage() -> None:
                events("release stage", "r1: running \u2192 finalizing", "running", "")
                events(
                    "release stage",
                    "r1: running \u2192 finalizing",
                    "completed",
                    "",
                )

            worker = threading.Thread(target=report_stage)
            worker.start()
            worker.join()
            events("read_file", "app/notes.py", "completed", "")
        lines = [
            json.loads(line)
            for line in out.getvalue().splitlines()
            if line.strip()
        ]
        started = {
            item["id"]
            for item in lines
            if item["kind"] == "tool" and item["tool"] == "read_file"
        }
        results = [
            item["id"]
            for item in lines
            if item["kind"] == "tool_result" and item["tool"] == "read_file"
        ]
        self.assertEqual(len(started), 1)
        self.assertEqual(results, list(started))
        all_started = {item["id"] for item in lines if item["kind"] == "tool"}
        all_results = [
            item["id"] for item in lines if item["kind"] == "tool_result"
        ]
        self.assertEqual(sorted(all_results), sorted(all_started))
        self.assertEqual(len(all_results), len(set(all_results)))

    def test_the_release_stage_watcher_reports_a_stage_change(self) -> None:
        reports: list[tuple[str, str, str]] = []
        snapshots = [
            [],
            [
                {
                    "id": "r1",
                    "title": "Release",
                    "status": "running",
                }
            ],
            [
                {
                    "id": "r1",
                    "title": "Release",
                    "status": "finalizing",
                }
            ],
        ]
        with patch(
            "forgel.client_cli.release_train.list_releases",
            side_effect=snapshots,
        ):
            watcher = _ReleaseStageWatcher(
                layout=None,
                report=lambda action, target, state, _detail: reports.append(
                    (action, target, state)
                ),
            )
            watcher.poll()
            watcher.poll()
        finalizing = [
            item for item in reports if "finalizing" in item[1]
        ]
        self.assertTrue(finalizing)
        self.assertEqual({item[2] for item in finalizing}, {"running", "completed"})

    def test_the_release_stage_watcher_stop_event_keeps_thread_methods(self) -> None:
        with patch(
            "forgel.client_cli.release_train.list_releases",
            return_value=[],
        ):
            watcher = _ReleaseStageWatcher(
                layout=None,
                report=lambda _action, _target, _state, _detail: None,
            )
            self.assertNotIn("_stop", vars(watcher))
            watcher.start()
            watcher.stop()
            watcher.join(2)
            self.assertFalse(watcher.is_alive())

    def test_a_failing_reader_never_breaks_a_step_report(self) -> None:
        class BrokenReader(io.StringIO):
            def write(self, _text: str) -> int:
                raise OSError("the reader is gone")

            def flush(self) -> None:
                raise OSError("the reader is gone")

        events = StepEvents()
        with contextlib.redirect_stdout(BrokenReader()):
            events("read_file", "app/notes.md", "running", "")
            events("read_file", "app/notes.md", "completed", "")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            events("search_files", "pattern", "running", "")
            events("search_files", "pattern", "completed", "")
        lines = [
            json.loads(line)
            for line in out.getvalue().splitlines()
            if line.strip()
        ]
        self.assertEqual(
            [(item["tool"], item["state"]) for item in lines],
            [("search_files", "started"), ("search_files", "completed")],
        )
        self.assertEqual(lines[0]["id"], lines[1]["id"])

    def test_the_release_stage_watcher_survives_a_failing_read_and_report(
        self,
    ) -> None:
        reports: list[tuple[str, str, str]] = []
        snapshots: list[object] = [
            OSError("the releases cannot be read"),
            [{"id": "r1", "title": "Release", "status": "running"}],
            [{"id": "r1", "title": "Release", "status": "finalizing"}],
        ]
        with patch(
            "forgel.client_cli.release_train.list_releases",
            side_effect=snapshots,
        ):
            watcher = _ReleaseStageWatcher(
                layout=None,
                report=lambda action, target, state, _detail: reports.append(
                    (action, target, state)
                ),
            )
            watcher.poll()
        self.assertEqual(reports, [])
        with patch(
            "forgel.client_cli.release_train.list_releases",
            side_effect=[
                [{"id": "r1", "title": "Release", "status": "finalizing"}]
            ],
        ):
            watcher.poll()
        finalizing = [
            item for item in reports if "finalizing" in item[1]
        ]
        self.assertEqual(len(finalizing), 2)
        self.assertEqual(
            {item[2] for item in finalizing}, {"running", "completed"}
        )
        with patch(
            "forgel.client_cli.release_train.list_releases",
            side_effect=[[
                {"id": "r1", "title": "Release", "status": "released"}
            ]],
        ):
            watcher.report = lambda *_args: (_ for _ in ()).throw(
                OSError("the reader is gone")
            )
            watcher.poll()

    def test_a_failing_step_observer_never_stops_the_work(self) -> None:
        def broken(*_args: object) -> None:
            raise OSError("the reader is gone")

        agent = SimpleNamespace(on_step=broken)
        ProjectAgent._step_taken(
            agent, "read_file", "app/notes.md", "running", ""
        )


class RuntimeOperationReportingTest(unittest.TestCase):
    """A chat request reports each runtime operation it performs live."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.settings = Settings(
            home=Path(self._tmp.name),
            registry_path=ROOT / "registry" / "recipes.json",
            templates_path=ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=ROOT / "jurisdiction",
            qa_runtime="local",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        self.project_id = create_project(
            self.settings, self.ledger, "Live", "A brief."
        )
        self.ledger.set_session(7, self.project_id)

    def _router(
        self, timeline: list[tuple[str, ...]], action: dict, answer: bool = True
    ) -> CommandRouter:
        responses = [json.dumps({"kind": "action", "reply": "", **action})]
        if answer:
            responses.append(
                json.dumps({"kind": "answer", "reply": "The work advanced."})
            )
        client = ScriptedModelClient(responses)
        agent = ProjectAgent(self.settings, self.ledger, client)
        agent.on_step = (
            lambda name, target, state, detail: timeline.append(
                ("step", name, target, state, detail)
            )
        )
        return CommandRouter(self.settings, self.ledger, agent=agent)

    def test_each_runtime_operation_reports_running_then_completed(self) -> None:
        cases = (
            (
                {
                    "action": "runtime",
                    "action_args": {
                        "operation": "task_process",
                        "task_id": "t1",
                    },
                },
                "task_process",
                "t1",
            ),
            (
                {
                    "action": "release_stop",
                    "action_args": {"release_id": "r1"},
                },
                "release_stop",
                "r1",
            ),
            (
                {
                    "action": "release_replan",
                    "action_args": {"release_id": "r1"},
                },
                "release_replan",
                "r1",
            ),
        )
        for action, operation, target in cases:
            with self.subTest(operation=operation):
                self.ledger.set_session(7, self.project_id)
                timeline: list[tuple[str, ...]] = []

                def run(*_args, **_kwargs):
                    timeline.append(("ran", operation))
                    return "The runtime advanced."

                router = self._router(timeline, action)
                with patch("forgel.chat.run_operation", side_effect=run):
                    reply = router.handle(7, "advance the work", "@tester")
                self.assertFalse(reply.failed, reply.text)
                self.assertEqual(
                    timeline,
                    [
                        ("step", operation, target, "running", ""),
                        ("ran", operation),
                        ("step", operation, target, "completed", ""),
                    ],
                )

    def test_a_failed_runtime_operation_reports_failed(self) -> None:
        timeline: list[tuple[str, ...]] = []
        router = self._router(
            timeline,
            {
                "action": "runtime",
                "action_args": {"operation": "task_process", "task_id": "t1"},
            },
            answer=False,
        )
        with patch(
            "forgel.chat.run_operation",
            side_effect=ValueError("the task is not runnable"),
        ):
            reply = router.handle(7, "advance the work", "@tester")
        self.assertTrue(reply.failed)
        self.assertIn("the task is not runnable", reply.text)
        self.assertEqual(
            timeline,
            [
                ("step", "task_process", "t1", "running", ""),
                (
                    "step",
                    "task_process",
                    "t1",
                    "failed",
                    "the task is not runnable",
                ),
            ],
        )

    def test_a_failing_step_reporter_never_changes_the_work(self) -> None:
        timeline: list[tuple[str, ...]] = []
        router = self._router(
            timeline,
            {
                "action": "runtime",
                "action_args": {"operation": "task_process", "task_id": "t1"},
            },
        )
        agent = router.agent
        assert agent is not None

        def broken(*_args: object) -> None:
            raise OSError("the reader is gone")

        agent.on_step = broken
        with patch(
            "forgel.chat.run_operation",
            return_value="The runtime advanced.",
        ) as operation:
            reply = router.handle(7, "advance the work", "@tester")
        self.assertFalse(reply.failed, reply.text)
        self.assertIn("The work advanced.", reply.text)
        operation.assert_called_once()


class ScenarioDeclarationTest(unittest.TestCase):
    """The new scenarios are declared in the real-terminal gate."""

    def _scenarios(self) -> set[str]:
        environment = load_environment(ProjectLayout.detect(ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        named: set[str] = set()
        for command in environment.commands("e2e"):
            if "run_client_terminal_e2e.py" in str(command):
                named.update(environment.scenarios(str(command)))
        return named

    def test_the_new_and_previous_scenarios_are_declared(self) -> None:
        named = self._scenarios()
        self.assertTrue(
            {
                "live_activity",
                "in_flight_indicator",
                "task_list",
                "bounded_history",
                "resize_live",
            }
            <= named
        )
        for added in (
            "message_visibility",
            "pickup_planning",
            "pickup_requirements",
            "pickup_coding",
            "pickup_quality",
            "pickup_review",
            "pickup_audit",
            "pickup_finalization",
            "work_block_live",
            "oversized_diff",
            "release_history_actions",
            "status_answers",
        ):
            with self.subTest(scenario=added):
                self.assertIn(added, named)
        for previous in (
            "startup_identity",
            "screen_regions",
            "work_state",
            "work_movement",
            "live_progress",
            "resize_cleanup",
            "details",
            "diff",
            "task_accept",
            "task_send_back",
        ):
            with self.subTest(scenario=previous):
                self.assertIn(previous, named)

    def test_the_removed_no_project_scenarios_are_not_declared(self) -> None:
        named = self._scenarios()
        self.assertNotIn("no_project", named)
        self.assertNotIn("project_unfiltered", named)

    def test_the_requirements_marker_names_the_task(self) -> None:
        self.assertIn("AMETHYST-REQ-MARK", verify_requirement("amethyst"))


if __name__ == "__main__":
    unittest.main()
