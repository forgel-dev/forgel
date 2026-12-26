"""The SQLite source releases pinned for Forgel's container images.

Both product and end-to-end images compile the compliant release from its
official source archive during the image build, verify the downloaded archive
against its recorded digest before extracting it, and then ask the produced
image's own runtime which SQLite version it loaded. The end-to-end image also
builds the pinned older release beside it, without installing that library as
the runtime's library, so the refusal path is exercised with a genuinely older
library. This file is the single source of the pins and of both decisions: the
image builds read the pins and run the decisions from here, and the repository
tests exercise the same decisions.

The compliant release is at or above the minimum while the older release is
below it: SQLite releases below 3.51.3 can corrupt a write-ahead-log database
written and checkpointed concurrently from different connections.
"""

from __future__ import annotations

import hashlib
import sys

MINIMUM_VERSION = "3.51.3"

# One published SQLite release at or above the minimum, shared by both images.
PINNED_VERSION = "3.55.0"

# The year directory on sqlite.org that carries the pinned source archive.
ARCHIVE_YEAR = "2026"

# A published SQLite release below the minimum, built into the end-to-end stack
# next to the compliant library so the refusal path runs against a genuine
# older library instead of a substituted or reported version.
OLD_VERSION = "3.46.1"

# The year directory on sqlite.org that carries the older source archive.
OLD_ARCHIVE_YEAR = "2024"

# The recorded digests of the two official source archives. Both image builds
# verify the downloaded archive against these digests before extracting or
# compiling it and stop when the digests do not match.
PINNED_SHA256 = (
    "1d9c4569215c99f8e8e1c4a8aa405a89105de45bb1ce010a6bfba9dfa74049e8"
)
OLD_SHA256 = (
    "67d3fe6d268e6eaddcae3727fce58fcc8e9c53869bdd07a0c61e38ddf2965071"
)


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


def old_archive_name(version: str = OLD_VERSION) -> str:
    return archive_name(version)


def old_archive_url(
    version: str = OLD_VERSION, year: str = OLD_ARCHIVE_YEAR
) -> str:
    return archive_url(version, year)


def file_sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def digest_decision(
    found: str, expected: str, archive: str
) -> tuple[bool, str]:
    """Accept a downloaded archive only when its digest is the recorded one."""
    found = found.strip().lower()
    expected = expected.strip().lower()
    details = (
        f"archive {archive}: found sha256 {found}, "
        f"expected sha256 {expected}"
    )
    if found != expected:
        return (
            False,
            f"sqlite source archive digest check failed: {details}",
        )
    return True, f"sqlite source archive digest check ok: {details}"


def verify_archive(path: str, expected: str) -> tuple[bool, str]:
    try:
        found = file_sha256(path)
    except OSError as error:
        return (
            False,
            f"sqlite source archive digest check failed: cannot read "
            f"{path} ({error}); expected sha256 {expected}",
        )
    return digest_decision(found, expected, path)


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


def old_decision(
    found: str,
    old: str = OLD_VERSION,
    minimum: str = MINIMUM_VERSION,
) -> tuple[bool, str]:
    """Accept the version loaded from the older library only when it is pinned.

    The check rejects a pin that is not below the required minimum, a found
    version different from the pinned older one and therefore a version that is
    not genuinely below the minimum. Every rejection names the version found,
    the pinned older version and the required minimum.
    """

    details = f"found {found}, pinned old {old}, required minimum {minimum}"
    try:
        found_version = parse_version(found)
        old_version = parse_version(old)
        minimum_version = parse_version(minimum)
    except ValueError as error:
        return (
            False,
            f"old sqlite version check failed: cannot compare versions "
            f"({error}); {details}",
        )
    if old_version >= minimum_version:
        return (
            False,
            "old sqlite version check failed: the pinned old version is not "
            f"below the required minimum; {details}",
        )
    if found_version != old_version:
        return (
            False,
            "old sqlite version check failed: the library in force differs "
            f"from the pinned old version; {details}",
        )
    return True, f"old sqlite version check ok: {details}"


def main(argv: list[str]) -> int:
    if not argv:
        print(
            "usage: sqlite_version.py pin|source-id|archive-name|archive-url|"
            "archive-sha256|verify-archive PATH|check FOUND|old-pin|"
            "old-archive-name|old-archive-url|old-archive-sha256|"
            "old-verify-archive PATH|old-check FOUND",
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
    if command == "archive-sha256" and not rest:
        print(PINNED_SHA256)
        return 0
    if command == "verify-archive" and len(rest) == 1:
        accepted, message = verify_archive(rest[0], PINNED_SHA256)
        print(message, file=sys.stdout if accepted else sys.stderr)
        return 0 if accepted else 1
    if command == "old-pin" and not rest:
        print(OLD_VERSION)
        return 0
    if command == "old-archive-name" and not rest:
        print(old_archive_name())
        return 0
    if command == "old-archive-url" and not rest:
        print(old_archive_url())
        return 0
    if command == "old-archive-sha256" and not rest:
        print(OLD_SHA256)
        return 0
    if command == "old-verify-archive" and len(rest) == 1:
        accepted, message = verify_archive(rest[0], OLD_SHA256)
        print(message, file=sys.stdout if accepted else sys.stderr)
        return 0 if accepted else 1
    if command == "check" and len(rest) == 1:
        accepted, message = decision(rest[0])
        print(message, file=sys.stdout if accepted else sys.stderr)
        return 0 if accepted else 1
    if command == "old-check" and len(rest) == 1:
        accepted, message = old_decision(rest[0])
        print(message, file=sys.stdout if accepted else sys.stderr)
        return 0 if accepted else 1
    print(f"invalid arguments: {argv}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
