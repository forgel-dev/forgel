"""Engine-wide configuration.

Engine-wide settings live in ``$FORGEL_HOME/config.toml`` and are described,
validated and resolved by :mod:`forgel.settings`, the engine's one settings
catalog. Project settings live in a project's ``forgel.toml`` and secrets in
:mod:`forgel.secrets`.

This module keeps the reading and writing helpers the engine and the console
use; every rule, default and description comes from the catalog.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from . import settings as settings_store

CONFIG_FILENAME = settings_store.CONFIG_FILENAME

DEFAULT_MAX_PROJECTS = int(settings_store.default_of("daemon.max_projects"))


class DaemonConfigError(RuntimeError):
    """A daemon setting is unknown or invalid."""


def _engine_settings() -> tuple[settings_store.Setting, ...]:
    return tuple(
        setting
        for setting in settings_store.catalog()
        if setting.scope == settings_store.ENGINE
    )


# dotted key -> (kind, minimum, maximum); kept for callers that list the
# engine-wide settings.
SCHEMA: dict[str, tuple[str, float | None, float | None]] = {
    setting.key: (setting.kind, None, None)
    for setting in _engine_settings()
}


def config_path(home: Path) -> Path:
    return settings_store.engine_path(home)


def _engine_setting(key: str) -> settings_store.Setting:
    try:
        setting = settings_store.find(key)
    except settings_store.UnknownSettingError as exc:
        raise DaemonConfigError(f"unknown daemon setting {key!r}") from exc
    if setting.scope != settings_store.ENGINE:
        raise DaemonConfigError(f"unknown daemon setting {key!r}")
    return setting


def get_value(home: Path, key: str) -> Any:
    """The effective value of an engine-wide setting."""

    setting = _engine_setting(key)
    try:
        return settings_store.value(setting.key, home=home)
    except settings_store.SettingsError as exc:
        raise DaemonConfigError(str(exc)) from exc


def max_projects(home: Path) -> int:
    """How many projects the daemon works on at the same time."""

    value = get_value(home, "daemon.max_projects")
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise DaemonConfigError(
            "daemon.max_projects must be a positive whole number; "
            f"got {value!r}"
        )
    return value


def value_source(home: Path, key: str) -> str:
    """Where the effective value comes from: the environment, the file or
    the catalog default."""

    setting = _engine_setting(key)
    try:
        resolved = settings_store.resolve(setting.key, home=home)
    except settings_store.SettingsError as exc:
        raise DaemonConfigError(str(exc)) from exc
    if resolved.source == settings_store.ENVIRONMENT:
        return "environment"
    if resolved.source == settings_store.STORED:
        return "daemon"
    if resolved.source == settings_store.DEFAULT:
        return "default"
    return "none"


def parse_value(key: str, raw: str) -> Any:
    setting = _engine_setting(key)
    try:
        return setting.value.parse(raw)
    except ValueError as exc:
        raise DaemonConfigError(f"{setting.key}: {exc}") from exc


def set_value(home: Path, key: str, raw: str) -> Path:
    setting = _engine_setting(key)
    try:
        settings_store.set_value(setting.key, raw, home=home)
    except settings_store.SettingsError as exc:
        raise DaemonConfigError(str(exc)) from exc
    return config_path(home)
