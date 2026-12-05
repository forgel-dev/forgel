from __future__ import annotations

import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from forgel import model_adapters as adapters
from forgel.config import Settings
from forgel.project_config import render_project_config

UTC = timezone.utc


class WindowTest(unittest.TestCase):
    def test_parse_hours(self) -> None:
        self.assertEqual(adapters.parse_hours("1-4,6-10"), [(1, 4), (6, 10)])
        for bad in ("", "4-1", "a-b", "0-25"):
            with self.subTest(spec=bad):
                with self.assertRaises(ValueError):
                    adapters.parse_hours(bad)

    def test_weekday_windows(self) -> None:
        hour = adapters.parse_hours("1-4")
        self.assertFalse(adapters.is_off_peak(datetime(2026, 11, 16, 2, 0, tzinfo=UTC), "1-4"))
        self.assertTrue(adapters.is_off_peak(datetime(2026, 11, 16, 5, 0, tzinfo=UTC), "1-4"))
        # 2026-11-14 is a Saturday: always off-adapters.
        self.assertTrue(adapters.is_off_peak(datetime(2026, 11, 14, 2, 0, tzinfo=UTC), "1-4"))

    def test_next_off_peak_is_the_window_close(self) -> None:
        self.assertEqual(
            adapters.next_off_peak(datetime(2026, 11, 16, 2, 30, tzinfo=UTC), "1-4"),
            datetime(2026, 11, 16, 4, 0, tzinfo=UTC),
        )
        self.assertEqual(
            adapters.seconds_until_off_peak(
                datetime(2026, 11, 16, 2, 30, tzinfo=UTC), "1-4"
            ),
            5400,
        )

    def test_next_peak_starts_at_the_window(self) -> None:
        # Monday 00:30 → peak starts at 01:00.
        self.assertEqual(
            adapters.next_peak(datetime(2026, 11, 16, 0, 30, tzinfo=UTC), "1-4"),
            datetime(2026, 11, 16, 1, 0, tzinfo=UTC),
        )

    def test_policy_decides(self) -> None:
        now = datetime(2026, 11, 16, 2, 0, tzinfo=UTC)
        self.assertTrue(adapters.should_defer("off_peak", now, "1-4"))
        self.assertFalse(adapters.should_defer("always", now, "1-4"))
        self.assertFalse(
            adapters.should_defer("off_peak", datetime(2026, 11, 16, 12, 0, tzinfo=UTC), "1-4")
        )

    def test_defer_message_names_the_boundary_and_the_override(self) -> None:
        message = adapters.defer_message(
            datetime(2026, 11, 16, 2, 30, tzinfo=UTC), "1-4"
        )
        self.assertIn("04:00 UTC", message)
        self.assertIn("/peak always", message)
        self.assertIn("01:00-04:00 UTC", message)

    def test_status_text(self) -> None:
        text = adapters.status_text(
            "off_peak", datetime(2026, 11, 16, 2, 30, tzinfo=UTC), "1-4"
        )
        self.assertIn("Peak policy: off_peak", text)
        self.assertIn("Now: peak", text)
        self.assertIn("Next off-peak: 04:00 UTC", text)


class ProjectPolicyTest(unittest.TestCase):
    def test_falls_back_to_the_runtime_setting(self) -> None:
        settings = Settings(home=Path("/tmp/x"), registry_path=Path("/x"),
                            templates_path=Path("/x"), jurisdiction_path=Path("/x"),
                            peak_policy="off_peak")
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(
                adapters.project_policy(settings, Path(tmp)), "off_peak"
            )

    def test_project_config_wins(self) -> None:
        settings = Settings(home=Path("/tmp/x"), registry_path=Path("/x"),
                            templates_path=Path("/x"), jurisdiction_path=Path("/x"),
                            peak_policy="off_peak")
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text(
                render_project_config("demo", model_peak_policy="always"),
                encoding="utf-8",
            )
            self.assertEqual(
                adapters.project_policy(settings, Path(tmp)), "always"
            )


class StepGateTest(unittest.TestCase):
    def test_a_step_waits_until_the_window_closes(self) -> None:
        moment = [datetime(2026, 11, 16, 2, 30, tzinfo=UTC)]
        sleeps: list[float] = []

        def sleep(seconds: float) -> None:
            sleeps.append(seconds)
            moment[0] = moment[0] + timedelta(seconds=seconds)

        adapters.wait_until_off_peak(
            "off_peak", "1-4", now=lambda: moment[0], sleep=sleep
        )
        self.assertEqual(moment[0], datetime(2026, 11, 16, 4, 0, tzinfo=UTC))
        self.assertTrue(sleeps)
        self.assertTrue(all(item <= adapters.SLICE_SECONDS for item in sleeps))

    def test_a_step_does_nothing_off_peak_or_when_always(self) -> None:
        moment = [datetime(2026, 11, 16, 12, 0, tzinfo=UTC)]
        sleeps: list[float] = []
        adapters.wait_until_off_peak(
            "off_peak",
            "1-4",
            now=lambda: moment[0],
            sleep=sleeps.append,
        )
        adapters.wait_until_off_peak(
            "always",
            "1-4",
            now=lambda: datetime(2026, 11, 16, 2, 0, tzinfo=UTC),
            sleep=sleeps.append,
        )
        self.assertEqual(sleeps, [])

    def test_a_long_task_is_gated_again_after_another_window(self) -> None:
        # Each step asks the gate again: a task that leaves the window at
        # 04:00 and re-enters it at 06:00 waits twice.
        moment = [datetime(2026, 11, 16, 2, 0, tzinfo=UTC)]
        sleeps: list[float] = []

        def sleep(seconds: float) -> None:
            sleeps.append(seconds)
            moment[0] = moment[0] + timedelta(seconds=seconds)

        adapters.wait_until_off_peak(
            "off_peak", "1-4,6-10", now=lambda: moment[0], sleep=sleep
        )
        self.assertEqual(moment[0], datetime(2026, 11, 16, 4, 0, tzinfo=UTC))
        moment[0] = datetime(2026, 11, 16, 6, 30, tzinfo=UTC)
        adapters.wait_until_off_peak(
            "off_peak", "1-4,6-10", now=lambda: moment[0], sleep=sleep
        )
        self.assertEqual(moment[0], datetime(2026, 11, 16, 10, 0, tzinfo=UTC))

    def test_the_gate_follows_the_project_policy(self) -> None:
        from forgel.model_profiles import adapter_for

        settings = Settings(
            home=Path("/tmp/x"),
            registry_path=Path("/x"),
            templates_path=Path("/x"),
            jurisdiction_path=Path("/x"),
            peak_policy="always",
        )
        adapter = adapter_for("")
        self.assertIsNone(
            adapter.step_gate("always", settings.peak_hours)
        )


if __name__ == "__main__":
    unittest.main()
