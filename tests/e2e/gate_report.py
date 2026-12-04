"""Reporting of the client gate: every step is printed as it is judged."""

from __future__ import annotations


def tail(text: str, limit: int = 400) -> str:
    return " ".join(str(text).split())[-limit:]


def add(
    checks: list[tuple[str, bool, str]],
    name: str,
    ok: bool,
    detail: str = "",
) -> None:
    """Record one judged step and print its verdict with its evidence.

    The verdict is printed at once, so a gate that is still running shows what
    it has judged so far and where it stopped.
    """

    checks.append((name, bool(ok), detail))
    suffix = f" [{tail(detail, 400)}]" if detail else ""
    print(f"{'PASS' if ok else 'FAIL'} {name}{suffix}", flush=True)
