"""Native progress of the project's own end-to-end scenarios.

The declared end-to-end scripts report each scenario they run: when it starts
and, carrying its status and duration, when it ends. The project's test
wrapper adapter translates these reports into the structured progress events,
and the same reports show a reader what is running while the gate goes on.
"""

from __future__ import annotations

import sys
import time

START_PREFIX = "FORGEL_SCENARIO_START "
FINISH_PREFIX = "FORGEL_SCENARIO_FINISH "

_STARTED: dict[str, float] = {}


def start(test: str) -> None:
    """Report one scenario's start before it runs."""

    _STARTED[test] = time.monotonic()
    print(f"SCENARIO {test} ... started", file=sys.stderr, flush=True)
    print(f"{START_PREFIX}{test}", flush=True)


def finish(test: str, passed: bool) -> None:
    """Report one scenario's outcome and duration as soon as it ends."""

    started = _STARTED.pop(test, None)
    elapsed = 0.0 if started is None else max(0.0, time.monotonic() - started)
    status = "passed" if passed else "failed"
    print(
        f"SCENARIO {test} ... {status} in {elapsed:.3f}s",
        file=sys.stderr,
        flush=True,
    )
    print(f"{FINISH_PREFIX}{test} {status} {elapsed:.6f}", flush=True)
