"""Console-script entry point.

``forgel`` dispatches four kinds of work: the reporting commands that read
only from the ledger (``forgel cost``), the engine's own identity report
(``forgel version``), the machine-readable client commands (``forgel say``,
``forgel status --json``, ...) and everything else, which stays in
``forgel.cli``. Keeping the split here means a reporting path never has to
start a model session or load settings, and the client parser never changes the
legacy commands.

Every other operation is handed to the engine daemon and carried out inside its
single main loop; this process only relays the outcome or the failure.
"""

from __future__ import annotations

import sys
from typing import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    arguments = list(sys.argv[1:] if argv is None else argv)
    from . import forwarding

    if forwarding.should_forward(arguments):
        return forwarding.forward(arguments)
    return execute(arguments)


def execute(arguments: Sequence[str]) -> int:
    """Carry out one operation in this process; used by the daemon loop."""

    from .model import ModelUnavailable

    try:
        return _dispatch(arguments)
    except ModelUnavailable as exc:
        print(f"forgel: {exc}", file=sys.stderr)
        print(
            "forgel: the run is stopped; start it again when the model "
            "is reachable.",
            file=sys.stderr,
        )
        return 1


def _dispatch(arguments: Sequence[str]) -> int:
    if arguments and arguments[0] == "cost":
        from .costs import cost_command

        return cost_command(arguments[1:])
    if arguments and arguments[0] == "version":
        from .engine_version import version_command

        return version_command(arguments[1:])
    from .client import maybe_dispatch

    handled = maybe_dispatch(arguments)
    if handled is not None:
        return handled
    from .cli import main as cli_main

    return cli_main(arguments)
