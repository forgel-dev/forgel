"""Secret storage for the daemon.

The secret settings are the ones the engine's settings catalog marks as
secrets; the environment names that override each one are the catalog's
aliases. Environment variables win over the local file. The file lives in
``$FORGEL_HOME/secrets.toml``, is written with mode ``0600`` and is never
read into an artifact or a log. Use ``forgel secret set`` over SSH or
environment variables in production.
"""

from __future__ import annotations

from pathlib import Path
from typing import Mapping

from . import settings as settings_store

SECRET_KEYS: dict[str, tuple[str, ...]] = settings_store.secret_aliases()

SECRETS_FILENAME = settings_store.SECRETS_FILENAME


class SecretError(RuntimeError):
    """A secret cannot be stored or is not in the known set."""


def secrets_path(home: Path) -> Path:
    return settings_store.secret_path(home)


def _secret_setting(key: str) -> settings_store.Setting:
    try:
        setting = settings_store.find(key)
    except settings_store.UnknownSettingError as exc:
        raise SecretError(f"unknown secret {key!r}") from exc
    if setting.scope != settings_store.SECRET:
        raise SecretError(f"unknown secret {key!r}")
    return setting


def get_secret(
    home: Path,
    key: str,
    environ: Mapping[str, str] | None = None,
) -> str:
    """Return a secret from the environment first, then the file."""

    try:
        setting = settings_store.find(key)
    except settings_store.UnknownSettingError:
        return ""
    if setting.scope != settings_store.SECRET:
        return ""
    resolved = settings_store.resolve(
        setting.key, home=home, environ=environ
    )
    return str(resolved.value or "")


def secret_status(
    home: Path, environ: Mapping[str, str] | None = None
) -> dict[str, str]:
    """Return ``env``, ``file`` or ``missing`` for every known secret."""

    status: dict[str, str] = {}
    for key in SECRET_KEYS:
        resolved = settings_store.resolve(
            key, home=home, environ=environ
        )
        if resolved.source == settings_store.ENVIRONMENT:
            status[key] = "env"
        elif resolved.source == settings_store.STORED:
            status[key] = "file"
        else:
            status[key] = "missing"
    return status


def set_secret(home: Path, key: str, value: str) -> Path:
    setting = _secret_setting(key)
    try:
        settings_store.write_secret(home, setting.key, value)
    except (settings_store.SettingsError, ValueError) as exc:
        raise SecretError(str(exc)) from exc
    return secrets_path(home)


def delete_secret(home: Path, key: str) -> bool:
    setting = _secret_setting(key)
    return settings_store.remove_secret(home, setting.key)
