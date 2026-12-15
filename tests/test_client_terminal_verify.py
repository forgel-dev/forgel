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
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "e2e"))

from forgel.client_cli import (  # noqa: E402
    StepEvents,
    _ReleaseStageWatcher,
    task_view,
)
from forgel.environment import load_environment  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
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
        ok, _why = single_input_frame(INPUT_FRAME, 1)
        self.assertTrue(ok)
        twice = [*INPUT_FRAME, "", *INPUT_FRAME]
        ok, _why = single_input_frame(twice, 4)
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

    def test_the_requirements_marker_names_the_task(self) -> None:
        self.assertIn("AMETHYST-REQ-MARK", verify_requirement("amethyst"))


if __name__ == "__main__":
    unittest.main()
