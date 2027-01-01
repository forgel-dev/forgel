"""Keep a run's own marker on the environments it hands to its children.

A run's processes are found, including those that detached from the run, by
the run marker in their environment. The end-to-end runs build isolated child
environments without the engine's own variables; this keeps the run marker so
the processes they start stay part of the run and end with it.
"""

from __future__ import annotations

import os

RUN_MARKER_ENV = "FORGEL_RUN_MARKER"


def keep_run_marker(environment: dict[str, str]) -> dict[str, str]:
    marker = os.environ.get(RUN_MARKER_ENV)
    if marker:
        environment[RUN_MARKER_ENV] = marker
    return environment
