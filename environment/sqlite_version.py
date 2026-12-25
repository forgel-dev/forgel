"""The SQLite source release pinned for both Forgel container images.

Both images compile this one release from its official source archive during
the image build and then ask the produced image's own runtime which SQLite
version it loaded. This file is the single source of the pin and of the
accept-or-reject decision: the image builds read the pin and run the decision
from here, and the repository tests exercise the same decision.

The pinned release is at or above the minimum: SQLite releases below 3.51.3
can corrupt a write-ahead-log database written and checkpointed concurrently
from different connections.
"""

from __future__ import annotations

import sys

MINIMUM_VERSION = "3.51.3"

# One published SQLite release at or above the minimum, shared by both images.
PINNED_VERSION = "3.55.0"

# The year directory on sqlite.org that carries the pinned source archive.
ARCHIVE_YEAR = "2026"


def parse_version(text: str) -> tuple[int, int, int]:
    parts = text.strip().split(".")
    if len(parts) != 3 or not all(part.isdigit() for part in parts):
        raise ValueError(f"not a SQLite release version: {text!r}")
    major, minor, patch = (int(part) for part in parts)
    return major, minor, patch


def source_id(version: str) -> str:
    """The SQLite source archive number of a release, e.g. 3.51.3 -> 3510300."""
    major, minor, patch = parse_version(version)
    return f"{major * 1_000_000 + minor * 10_000 + patch * 100}"


def archive_name(version: str = PINNED_VERSION) -> str:
    return f"sqlite-autoconf-{source_id(version)}.tar.gz"


def archive_url(
    version: str = PINNED_VERSION, year: str = ARCHIVE_YEAR
) -> str:
    return f"https://www.sqlite.org/{year}/{archive_name(version)}"


def decision(
    found: str,
    pinned: str = PINNED_VERSION,
    minimum: str = MINIMUM_VERSION,
) -> tuple[bool, str]:
    """Accept the version found in an image only when it is the pinned one.

    The decision rejects a version below the required minimum, rejects a
    version that differs from the pinned one even when it is above the
    minimum, and rejects a pin below the required minimum. Every rejection
    names the version found, the pinned version and the required minimum.
    """
    details = f"found {found}, pinned {pinned}, required minimum {minimum}"
    try:
        found_version = parse_version(found)
        pinned_version = parse_version(pinned)
        minimum_version = parse_version(minimum)
    except ValueError as error:
        return (
            False,
            f"sqlite version check failed: cannot compare versions "
            f"({error}); {details}",
        )
    if pinned_version < minimum_version:
        return (
            False,
            "sqlite version check failed: the pinned version is below the "
            f"required minimum; {details}",
        )
    if found_version < minimum_version:
        return (
            False,
            "sqlite version check failed: the library in force is below the "
            f"required minimum; {details}",
        )
    if found_version != pinned_version:
        return (
            False,
            "sqlite version check failed: the library in force differs from "
            f"the pinned version; {details}",
        )
    return True, f"sqlite version check ok: {details}"


def main(argv: list[str]) -> int:
    if not argv:
        print(
            "usage: sqlite_version.py pin|source-id|archive-name|archive-url|"
            "check FOUND",
            file=sys.stderr,
        )
        return 2
    command, *rest = argv
    if command == "pin" and not rest:
        print(PINNED_VERSION)
        return 0
    if command == "source-id" and not rest:
        print(source_id(PINNED_VERSION))
        return 0
    if command == "archive-name" and not rest:
        print(archive_name())
        return 0
    if command == "archive-url" and not rest:
        print(archive_url())
        return 0
    if command == "check" and len(rest) == 1:
        accepted, message = decision(rest[0])
        print(message, file=sys.stdout if accepted else sys.stderr)
        return 0 if accepted else 1
    print(f"invalid arguments: {argv}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
