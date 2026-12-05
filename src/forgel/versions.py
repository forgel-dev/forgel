"""Version parsing and ordering, including internal pre-releases.

A version is ``major.minor.patch`` with an optional pre-release suffix in the
semver form ``-alpha.N``, ``-beta.N`` or ``-rc.N``, or in the PEP 440 form
``aN``, ``bN`` or ``rcN``. A leading ``v``/``V`` marker and a ``+build``
suffix carry no ordering. A pre-release sorts below the final version with the
same components; alpha sorts below beta, and beta below rc.

One parser and one ordering live here so the engine, the release train, the
recipe registry and the installed version report cannot disagree about what a
version is.
"""

from __future__ import annotations

import re
from typing import Any

_PATTERN = re.compile(
    r"^(?P<base>\d+(?:\.\d+)*)"
    r"(?:-(?P<kind>alpha|beta|rc)\.?(?P<number>\d+)"
    r"|(?P<pep>a|b|rc)(?P<pep_number>\d+))?"
    r"(?:\+[0-9A-Za-z.-]+)?$"
)

# The stage a version carries. A final release has no number and sorts above
# every pre-release of the same components.
_FINAL_STAGE = 3
_STAGES = {"alpha": 0, "a": 0, "beta": 1, "b": 1, "rc": 2}


def normalize(value: Any) -> str:
    """The version text without its leading marker."""

    text = str(value or "").strip()
    if text[:1] in ("v", "V"):
        text = text[1:]
    return text


def _parse(
    value: Any,
) -> tuple[tuple[int, ...], int, int] | None:
    """Components, stage and pre-release number, or ``None``."""

    match = _PATTERN.match(normalize(value))
    if match is None:
        return None
    components = tuple(
        int(part) for part in match.group("base").split(".")
    )
    kind = match.group("kind") or match.group("pep")
    if kind is None:
        return components, _FINAL_STAGE, 0
    number = match.group("number") or match.group("pep_number")
    return components, _STAGES[kind], int(number or 0)


def parse(value: Any) -> tuple[tuple[int, ...], int, int] | None:
    """The parsed form of ``value``: components, stage and number."""

    return _parse(value)


def is_version(value: Any) -> bool:
    """Whether ``value`` is a version this module can order."""

    return _parse(value) is not None


def is_final(value: Any) -> bool:
    """Whether ``value`` is a final release, with no pre-release suffix."""

    parsed = _parse(value)
    return parsed is not None and parsed[1] == _FINAL_STAGE


def is_prerelease(value: Any) -> bool:
    """Whether ``value`` is a release that sorts below its final version."""

    parsed = _parse(value)
    return parsed is not None and parsed[1] != _FINAL_STAGE


def components(value: Any) -> tuple[int, ...] | None:
    """The numeric components of ``value``, or ``None``."""

    parsed = _parse(value)
    return parsed[0] if parsed is not None else None


def final_of(value: Any) -> str:
    """The final version a pre-release belongs to, or the final itself."""

    parsed = _parse(value)
    if parsed is None:
        return ""
    return ".".join(str(part) for part in parsed[0])


def key(value: Any) -> tuple[int, ...] | None:
    """A sortable key: components, stage and pre-release number.

    Components are padded to three, so ``1.2`` and ``1.2.0`` are the same
    final version, and every pre-release sorts below its final.
    """

    parsed = _parse(value)
    if parsed is None:
        return None
    parts = list(parsed[0])
    while len(parts) < 3:
        parts.append(0)
    return tuple(parts) + (parsed[1], parsed[2])


def compare(left: Any, right: Any) -> int | None:
    """Order two versions; ``None`` when either cannot be ordered."""

    first = _parse(left)
    second = _parse(right)
    if first is None or second is None:
        return None
    width = max(len(first[0]), len(second[0]), 3)
    one = list(first[0]) + [0] * (width - len(first[0]))
    other = list(second[0]) + [0] * (width - len(second[0]))
    one_key = tuple(one) + (first[1], first[2])
    other_key = tuple(other) + (second[1], second[2])
    if one_key == other_key:
        return 0
    return 1 if one_key > other_key else -1
