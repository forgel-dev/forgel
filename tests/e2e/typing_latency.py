"""Typing-latency arithmetic for the real-terminal client gate.

The measurement and its bound live apart from the display, the terminal and
the client, so the arithmetic, the bound boundary, the failure evidence, the
exclusion of the gate's own observation cost and the unverifiable-resolution
failure are covered by the repository's unit suite.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Sequence

# The accepted typing bound: a typed character must be visible on the
# terminal's own screen within this many milliseconds of its key event.
TYPING_BOUND_MS = 100.0

# The gate's own observation of the terminal screen must be fine enough to
# resolve the bound. An observation whose cost exceeds this share of the bound
# cannot tell an inside-bound appearance from a beyond-bound one, so the
# affected keystroke fails as unverifiable instead of passing.
OBSERVATION_RESOLUTION_MS = TYPING_BOUND_MS / 4.0

# How long a keystroke's character may take to appear before the keystroke is
# reported as a failed measurement rather than waited for forever.
APPEARANCE_TIMEOUT_SECONDS = 5.0

MEASURED = "measured"
MISSING = "missing"
UNVERIFIABLE = "unverifiable"


@dataclass(frozen=True)
class ScreenReading:
    """One observation of the terminal's input window and the gate's cost."""

    text: str
    started: float
    finished: float
    prompt_present: bool = True
    observed: str = ""

    @property
    def cost_ms(self) -> float:
        """How long the gate spent observing the screen, in milliseconds."""

        return max(0.0, (self.finished - self.started) * 1000.0)


@dataclass(frozen=True)
class KeystrokeMeasurement:
    """The measured appearance of one synthesized keystroke's character."""

    condition: str
    index: int
    character: str
    outcome: str
    latency_ms: float | None = None
    observation_cost_ms: float | None = None


def within_bound(
    measurement: KeystrokeMeasurement, bound_ms: float = TYPING_BOUND_MS
) -> bool:
    """Whether a measured keystroke appeared within the accepted bound."""

    return (
        measurement.outcome == MEASURED
        and measurement.latency_ms is not None
        and measurement.latency_ms <= bound_ms
    )


def measure_keystroke(
    *,
    condition: str,
    index: int,
    character: str,
    expected: str,
    key_at: float,
    observe: Callable[[], ScreenReading],
    timeout: float = APPEARANCE_TIMEOUT_SECONDS,
    resolution_ms: float = OBSERVATION_RESOLUTION_MS,
) -> KeystrokeMeasurement:
    """Measure one keystroke until its character is visible on the screen.

    The elapsed time is taken from the key event to the moment the observation
    that first shows the character began, never to the moment that observation
    finished, so the gate's own reading cost cannot inflate the value. The
    cost of that deciding observation is recorded; when it is too coarse to
    resolve the bound, the keystroke is unverifiable and fails instead of
    passing. A character that never appears before the timeout is a failed
    measurement, not a skipped one.
    """

    deadline = key_at + timeout
    coarsest_ms = 0.0
    while True:
        reading = observe()
        coarsest_ms = max(coarsest_ms, reading.cost_ms)
        if expected in reading.text:
            latency_ms = max(0.0, (reading.started - key_at) * 1000.0)
            cost_ms = reading.cost_ms
            if coarsest_ms > resolution_ms:
                return KeystrokeMeasurement(
                    condition=condition,
                    index=index,
                    character=character,
                    outcome=UNVERIFIABLE,
                    latency_ms=latency_ms,
                    observation_cost_ms=coarsest_ms,
                )
            return KeystrokeMeasurement(
                condition=condition,
                index=index,
                character=character,
                outcome=MEASURED,
                latency_ms=latency_ms,
                observation_cost_ms=cost_ms,
            )
        if reading.finished >= deadline:
            return KeystrokeMeasurement(
                condition=condition,
                index=index,
                character=character,
                outcome=MISSING,
                latency_ms=None,
                observation_cost_ms=coarsest_ms,
            )


def failure_evidence(
    measurement: KeystrokeMeasurement, bound_ms: float = TYPING_BOUND_MS
) -> str:
    """The evidence a failing verdict carries for one keystroke."""

    where = (
        "the keystroke %r (#%d) typed in the %s condition"
        % (measurement.character, measurement.index, measurement.condition)
    )
    if measurement.outcome == MISSING:
        return (
            "%s never appeared on the terminal screen in the input window"
            % where
        )
    if measurement.outcome == UNVERIFIABLE:
        cost = measurement.observation_cost_ms or 0.0
        seen = (
            " (its character was first seen after %.1f ms)"
            % measurement.latency_ms
            if measurement.latency_ms is not None
            else ""
        )
        return (
            "%s is unverifiable: the gate's own observation of the terminal "
            "screen took %.1f ms, too coarse to resolve the %.1f ms bound%s"
            % (where, cost, bound_ms, seen)
        )
    latency = measurement.latency_ms or 0.0
    return (
        "%s appeared on the terminal screen after %.1f ms, beyond the %.1f ms "
        "bound" % (where, latency, bound_ms)
    )


def slowest_measured(
    measurements: Sequence[KeystrokeMeasurement],
) -> KeystrokeMeasurement | None:
    """The slowest keystroke that was actually measured."""

    timed = [
        measurement
        for measurement in measurements
        if measurement.outcome == MEASURED
        and measurement.latency_ms is not None
    ]
    if not timed:
        return None
    return max(timed, key=lambda measurement: measurement.latency_ms or 0.0)


@dataclass(frozen=True)
class ConditionVerdict:
    """The verdict of one measured typing condition."""

    condition: str
    measurements: tuple[KeystrokeMeasurement, ...]
    slowest: KeystrokeMeasurement | None
    failing: tuple[KeystrokeMeasurement, ...]
    ok: bool
    detail: str


def judge_condition(
    condition: str,
    measurements: Sequence[KeystrokeMeasurement],
    bound_ms: float = TYPING_BOUND_MS,
) -> ConditionVerdict:
    """Judge every keystroke of one condition against the bound.

    The detail states every keystroke's own latency, the slowest measured
    value and, for a failing verdict, the measured value together with the
    condition and the keystroke of each failure.
    """

    items = tuple(measurements)
    failing = tuple(
        measurement
        for measurement in items
        if not within_bound(measurement, bound_ms)
    )
    slowest = slowest_measured(items)
    ok = bool(items) and not failing
    described: list[str] = []
    for measurement in items:
        if measurement.outcome == MEASURED:
            described.append(
                "#%d %r %.1f ms (observation %.1f ms)"
                % (
                    measurement.index,
                    measurement.character,
                    measurement.latency_ms or 0.0,
                    measurement.observation_cost_ms or 0.0,
                )
            )
        elif measurement.outcome == MISSING:
            described.append(
                "#%d %r never appeared"
                % (measurement.index, measurement.character)
            )
        else:
            described.append(
                "#%d %r unverifiable observation %.1f ms"
                % (
                    measurement.index,
                    measurement.character,
                    measurement.observation_cost_ms or 0.0,
                )
            )
    parts: list[str] = []
    if slowest is not None:
        parts.append(
            "slowest %.1f ms at keystroke #%d (%r) in the %s condition"
            % (
                slowest.latency_ms or 0.0,
                slowest.index,
                slowest.character,
                condition,
            )
        )
    else:
        parts.append("no keystroke of the %s condition was measured" % condition)
    if described:
        parts.append("every keystroke: " + ", ".join(described))
    if failing:
        parts.append(
            "failed: "
            + "; ".join(
                failure_evidence(measurement, bound_ms)
                for measurement in failing
            )
        )
    elif items:
        parts.append("every keystroke is within the %.1f ms bound" % bound_ms)
    else:
        parts.append("no keystroke was measured, so the condition is not verified")
    return ConditionVerdict(
        condition=condition,
        measurements=items,
        slowest=slowest,
        failing=failing,
        ok=ok,
        detail="; ".join(parts),
    )
