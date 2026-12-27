"""The real-terminal typing measurement and its bound, without a display.

These checks cover the elapsed-time arithmetic, the 100 millisecond boundary on
both sides, the failure evidence carrying the measured value, the exclusion of
the gate's own observation cost from the reported value, the failure of a
measurement whose observation cannot resolve the bound and the failure of a
character that never appears, with no display, terminal or running client.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests" / "e2e"))

from typing_latency import (  # noqa: E402
    MISSING,
    OBSERVATION_RESOLUTION_MS,
    TYPING_BOUND_MS,
    UNVERIFIABLE,
    KeystrokeMeasurement,
    ScreenReading,
    failure_evidence,
    judge_condition,
    measure_keystroke,
    slowest_measured,
    within_bound,
)


def measured(
    condition: str = "idle and settled",
    index: int = 1,
    character: str = "a",
    latency_ms: float = 40.0,
    cost_ms: float = 1.0,
) -> KeystrokeMeasurement:
    return KeystrokeMeasurement(
        condition=condition,
        index=index,
        character=character,
        outcome="measured",
        latency_ms=latency_ms,
        observation_cost_ms=cost_ms,
    )


class ElapsedTimeTest(unittest.TestCase):
    """The value is the time from the key event to the appearance."""

    def test_the_latency_runs_from_the_key_event_to_the_observation_start(
        self,
    ) -> None:
        readings = iter(
            [
                ScreenReading("", 1.010, 1.012),
                ScreenReading("Typ", 1.080, 1.085),
            ]
        )
        result = measure_keystroke(
            condition="idle and settled",
            index=2,
            character="p",
            expected="Typ",
            key_at=1.000,
            observe=lambda: next(readings),
        )
        self.assertEqual(result.outcome, "measured")
        self.assertEqual(result.condition, "idle and settled")
        self.assertEqual(result.index, 2)
        self.assertEqual(result.character, "p")
        self.assertAlmostEqual(result.latency_ms or 0.0, 80.0)
        self.assertAlmostEqual(result.observation_cost_ms or 0.0, 5.0)

    def test_only_the_deciding_observations_cost_is_recorded(self) -> None:
        readings = iter(
            [
                ScreenReading("", 1.001, 1.009),
                ScreenReading("", 1.009, 1.017),
                ScreenReading("Ty", 1.050, 1.052),
            ]
        )
        result = measure_keystroke(
            condition="idle and settled",
            index=2,
            character="y",
            expected="Ty",
            key_at=1.000,
            observe=lambda: next(readings),
        )
        self.assertEqual(result.outcome, "measured")
        self.assertAlmostEqual(result.latency_ms or 0.0, 50.0)
        self.assertAlmostEqual(result.observation_cost_ms or 0.0, 2.0)


class BoundTest(unittest.TestCase):
    """The accepted bound is 100 ms, inside passes and beyond fails."""

    def test_the_bound_is_one_hundred_milliseconds(self) -> None:
        self.assertEqual(TYPING_BOUND_MS, 100.0)

    def test_a_character_just_inside_the_bound_passes(self) -> None:
        reading = ScreenReading("Type", 0.0999, 0.1001)
        result = measure_keystroke(
            condition="idle and settled",
            index=4,
            character="e",
            expected="Type",
            key_at=0.0,
            observe=lambda: reading,
        )
        self.assertEqual(result.outcome, "measured")
        self.assertLessEqual(result.latency_ms or 0.0, TYPING_BOUND_MS)
        self.assertTrue(within_bound(result))

    def test_a_character_at_the_bound_passes(self) -> None:
        reading = ScreenReading("Type", 0.100, 0.101)
        result = measure_keystroke(
            condition="idle and settled",
            index=4,
            character="e",
            expected="Type",
            key_at=0.0,
            observe=lambda: reading,
        )
        self.assertEqual(result.outcome, "measured")
        self.assertAlmostEqual(result.latency_ms or 0.0, 100.0)
        self.assertTrue(within_bound(result))

    def test_a_character_beyond_the_bound_fails(self) -> None:
        reading = ScreenReading("Type", 0.1005, 0.1015)
        result = measure_keystroke(
            condition="idle and settled",
            index=4,
            character="e",
            expected="Type",
            key_at=0.0,
            observe=lambda: reading,
        )
        self.assertEqual(result.outcome, "measured")
        self.assertGreater(result.latency_ms or 0.0, TYPING_BOUND_MS)
        self.assertFalse(within_bound(result))

    def test_no_older_looser_bound_is_accepted(self) -> None:
        for latency_ms in (100.1, 143.2, 300.0):
            with self.subTest(latency_ms=latency_ms):
                result = measured(latency_ms=latency_ms)
                self.assertFalse(within_bound(result))


class ObservationCostTest(unittest.TestCase):
    """The gate's own reading cost never inflates the reported latency."""

    def test_a_slow_reading_does_not_add_its_duration_to_the_value(self) -> None:
        # The character is already visible when the reading begins; the
        # reading takes 20 ms, and its duration must not be in the value.
        reading = ScreenReading("Type", 1.010, 1.030)
        result = measure_keystroke(
            condition="answer arriving progressively",
            index=3,
            character="p",
            expected="Typ",
            key_at=1.000,
            observe=lambda: reading,
        )
        self.assertEqual(result.outcome, "measured")
        self.assertAlmostEqual(result.latency_ms or 0.0, 10.0)
        self.assertAlmostEqual(result.observation_cost_ms or 0.0, 20.0)
        self.assertTrue(within_bound(result))

    def test_an_observation_too_coarse_to_resolve_the_bound_fails_as_unverifiable(
        self,
    ) -> None:
        cost_s = (OBSERVATION_RESOLUTION_MS + 20.0) / 1000.0
        reading = ScreenReading("Type", 1.010, 1.010 + cost_s)
        result = measure_keystroke(
            condition="live work events with a populated session",
            index=3,
            character="p",
            expected="Typ",
            key_at=1.000,
            observe=lambda: reading,
        )
        self.assertEqual(result.outcome, UNVERIFIABLE)
        self.assertAlmostEqual(result.latency_ms or 0.0, 10.0)
        self.assertFalse(within_bound(result))
        evidence = failure_evidence(result)
        self.assertIn("unverifiable", evidence)
        self.assertIn("too coarse", evidence)
        self.assertIn("#3", evidence)
        self.assertIn("'p'", evidence)
        self.assertIn("live work events with a populated session", evidence)

    def test_an_observation_inside_the_resolution_is_not_unverifiable(
        self,
    ) -> None:
        cost_s = (OBSERVATION_RESOLUTION_MS - 5.0) / 1000.0
        reading = ScreenReading("Type", 1.010, 1.010 + cost_s)
        result = measure_keystroke(
            condition="idle and settled",
            index=1,
            character="T",
            expected="T",
            key_at=1.000,
            observe=lambda: reading,
        )
        self.assertEqual(result.outcome, "measured")
        self.assertTrue(within_bound(result))

    def test_a_coarse_intermediate_observation_makes_the_measurement_unverifiable(
        self,
    ) -> None:
        coarse = (OBSERVATION_RESOLUTION_MS + 10.0) / 1000.0
        readings = iter(
            [
                ScreenReading("", 1.005, 1.005 + coarse),
                ScreenReading("T", 1.050, 1.051),
            ]
        )
        result = measure_keystroke(
            condition="idle and settled",
            index=1,
            character="T",
            expected="T",
            key_at=1.000,
            observe=lambda: next(readings),
        )
        self.assertEqual(result.outcome, UNVERIFIABLE)
        self.assertFalse(within_bound(result))


class MissingCharacterTest(unittest.TestCase):
    """A keystroke whose character never appears is a failed measurement."""

    def test_a_character_that_never_appears_is_reported_failed(self) -> None:
        ticks = [0.900]

        def observe() -> ScreenReading:
            started = ticks[0]
            finished = started + 0.010
            ticks[0] = finished
            return ScreenReading("", started, finished)

        result = measure_keystroke(
            condition="idle and settled",
            index=3,
            character="p",
            expected="Typ",
            key_at=1.000,
            observe=observe,
            timeout=0.5,
        )
        self.assertEqual(result.outcome, MISSING)
        self.assertIsNone(result.latency_ms)
        self.assertFalse(within_bound(result))
        evidence = failure_evidence(result)
        self.assertIn("never appeared", evidence)
        self.assertIn("idle and settled", evidence)
        self.assertIn("#3", evidence)
        self.assertIn("'p'", evidence)


class ConditionVerdictTest(unittest.TestCase):
    """The failing verdict carries the measured delay and the slowest value."""

    def test_a_failing_verdict_carries_the_value_condition_and_keystroke(
        self,
    ) -> None:
        condition = "live work events with a populated session"
        slow = measured(
            condition=condition,
            index=4,
            character="W",
            latency_ms=143.2,
        )
        verdict = judge_condition(
            condition,
            [
                measured(condition=condition, index=1, character="L", latency_ms=12.3),
                slow,
            ],
        )
        self.assertFalse(verdict.ok)
        self.assertEqual(verdict.failing, (slow,))
        self.assertIs(verdict.slowest, slow)
        self.assertIn("143.2 ms", verdict.detail)
        self.assertIn(condition, verdict.detail)
        self.assertIn("#4", verdict.detail)
        self.assertIn("'W'", verdict.detail)
        self.assertIn("12.3 ms", verdict.detail)
        self.assertIn("100.0 ms", verdict.detail)
        evidence = failure_evidence(slow)
        self.assertIn("143.2 ms", evidence)
        self.assertIn(condition, evidence)
        self.assertIn("#4", evidence)
        self.assertIn("'W'", evidence)

    def test_every_keystroke_is_reported_and_the_slowest_is_named(self) -> None:
        measurements = [
            measured(index=1, character="a", latency_ms=12.3),
            measured(index=2, character="b", latency_ms=45.6),
            measured(index=3, character="c", latency_ms=78.9),
        ]
        verdict = judge_condition("idle and settled", measurements)
        self.assertTrue(verdict.ok)
        self.assertEqual(verdict.failing, ())
        self.assertIs(verdict.slowest, measurements[-1])
        for value in ("12.3 ms", "45.6 ms", "78.9 ms"):
            self.assertIn(value, verdict.detail)
        self.assertIn("slowest 78.9 ms", verdict.detail)
        self.assertIn("#3", verdict.detail)
        self.assertIn("'c'", verdict.detail)

    def test_the_boundary_holds_on_both_sides_of_the_verdict(self) -> None:
        inside = judge_condition(
            "idle and settled", [measured(latency_ms=100.0)]
        )
        beyond = judge_condition(
            "idle and settled", [measured(latency_ms=100.1)]
        )
        self.assertTrue(inside.ok)
        self.assertFalse(beyond.ok)

    def test_a_missing_or_unverifiable_keystroke_fails_the_condition(self) -> None:
        for outcome in (MISSING, UNVERIFIABLE):
            with self.subTest(outcome=outcome):
                failed = KeystrokeMeasurement(
                    condition="idle and settled",
                    index=2,
                    character="y",
                    outcome=outcome,
                    latency_ms=15.0 if outcome == UNVERIFIABLE else None,
                    observation_cost_ms=80.0 if outcome == UNVERIFIABLE else 1.0,
                )
                verdict = judge_condition(
                    "idle and settled",
                    [measured(index=1, character="T", latency_ms=10.0), failed],
                )
                self.assertFalse(verdict.ok)
                self.assertIn(failed, verdict.failing)
                self.assertIn("#2", verdict.detail)
                self.assertIn("'y'", verdict.detail)

    def test_a_condition_with_no_measured_keystroke_is_not_ok(self) -> None:
        verdict = judge_condition("answer arriving progressively", [])
        self.assertFalse(verdict.ok)
        self.assertIsNone(verdict.slowest)
        self.assertIn("no keystroke", verdict.detail)
        self.assertIn("not verified", verdict.detail)

    def test_the_slowest_measured_keystroke_is_the_largest_value(self) -> None:
        measurements = [
            measured(index=1, character="a", latency_ms=15.0),
            measured(index=2, character="b", latency_ms=95.0),
            measured(index=3, character="c", latency_ms=30.0),
        ]
        self.assertIs(slowest_measured(measurements), measurements[1])
        self.assertIsNone(slowest_measured([]))


if __name__ == "__main__":
    unittest.main()
