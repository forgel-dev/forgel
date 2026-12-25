"""The minimum SQLite library version the engine is allowed to run on.

SQLite releases below 3.51.3 carry the write-ahead-log reset defect: two
connections writing or checkpointing the same database at the same instant can
overwrite pages and corrupt it. The engine therefore refuses to create, open or
modify a database on such a library, and the installation health report shows
the version in use together with the same refusal.

The comparison uses the numeric release components rather than text, so
3.51.10 and 3.100.0 are newer than 3.51.3 while 3.51.2 is older.
"""

from __future__ import annotations

import sqlite3
from typing import Sequence

MINIMUM_VERSION = "3.51.3"

# Commands that read no database and write nothing stay available on a
# non-compliant machine so the installation can be diagnosed.
EXEMPT_COMMANDS = frozenset({"version", "doctor"})


class UnsupportedSqliteError(RuntimeError):
    """The SQLite library in use is below the required minimum."""


def found_version() -> str:
    """The SQLite library version the running process actually loaded."""

    return str(sqlite3.sqlite_version)


def parse_version(text: str) -> tuple[int, ...] | None:
    """The numeric release components of ``text``, or ``None`` when invalid."""

    parts = str(text).strip().split(".")
    if not parts or any(not part.isdigit() for part in parts):
        return None
    return tuple(int(part) for part in parts)


def _padded(version: tuple[int, ...], width: int) -> tuple[int, ...]:
    return version + (0,) * (width - len(version))


def compare_versions(found: str, minimum: str = MINIMUM_VERSION) -> int | None:
    """Compare two release versions by their numeric components.

    Returns a negative value when ``found`` is older than ``minimum``, zero
    when they are equal, a positive value when it is newer, and ``None`` when
    either version cannot be compared.
    """

    parsed_found = parse_version(found)
    parsed_minimum = parse_version(minimum)
    if parsed_found is None or parsed_minimum is None:
        return None
    width = max(len(parsed_found), len(parsed_minimum))
    left = _padded(parsed_found, width)
    right = _padded(parsed_minimum, width)
    return (left > right) - (left < right)


def is_supported(
    found: str | None = None, minimum: str = MINIMUM_VERSION
) -> bool:
    """Whether ``found`` meets the minimum supported SQLite version."""

    version = found_version() if found is None else found
    result = compare_versions(version, minimum)
    return result is not None and result >= 0


def refusal_message(found: str | None = None) -> str:
    """The plain refusal naming the version found, the minimum and the action."""

    version = found_version() if found is None else found
    return (
        f"SQLite {version} is below the required minimum {MINIMUM_VERSION}; "
        "older releases can corrupt the engine's databases when they are "
        "written concurrently. Install or upgrade the SQLite library used by "
        f"the engine's Python runtime to {MINIMUM_VERSION} or newer, then try "
        "again."
    )


def version_report(found: str | None = None) -> tuple[bool, str]:
    """The installation health report outcome: passed version or the refusal."""

    version = found_version() if found is None else found
    if is_supported(version):
        return True, version
    return False, refusal_message(version)


def require_supported(found: str | None = None) -> str:
    """Return the library version in use, or refuse to work on an old one."""

    version = found_version() if found is None else found
    if not is_supported(version):
        raise UnsupportedSqliteError(refusal_message(version))
    return version


def refuse(arguments: Sequence[str]) -> int:
    """Report the refusal on the invoking surface and return a failure status."""

    from .forwarding import _failure_envelope

    _failure_envelope(list(arguments), refusal_message())
    return 1
