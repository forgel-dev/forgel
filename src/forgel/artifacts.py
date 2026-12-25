"""Artifact and template helpers."""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any


def ensure_dir(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def write_text(path: Path, text: str) -> Path:
    ensure_dir(path.parent)
    path.write_text(text, encoding="utf-8")
    return path


def write_json(path: Path, data: Any) -> Path:
    """Write JSON atomically so a concurrent reader sees a complete record."""

    ensure_dir(path.parent)
    text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    handle, temporary = tempfile.mkstemp(
        dir=path.parent, prefix=f".{path.name}.", suffix=".tmp"
    )
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            stream.write(text)
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise
    return path


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def copy_template(
    source: Path, destination: Path, substitutions: dict[str, str]
) -> None:
    """Copy a text-only template tree, replacing placeholders in every file."""

    for item in sorted(source.rglob("*")):
        if "__pycache__" in item.parts or "node_modules" in item.parts:
            continue
        relative = item.relative_to(source)
        target = destination / relative
        if item.is_dir():
            ensure_dir(target)
            continue
        text = item.read_text(encoding="utf-8")
        for key, value in substitutions.items():
            text = text.replace(key, value)
        write_text(target, text)
