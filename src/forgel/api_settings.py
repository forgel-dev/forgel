"""Runtime settings operations of the daemon API contract.

The daemon serves the engine's settings catalog through five structured
operations: list every catalog setting with its effective value and source,
read one setting, store a validated value, remove a stored value, and report
whether the engine is configured and what is still missing. The engine's
settings catalog owns the catalog itself, validation, defaults, precedence,
restart flags and secret storage; this module only answers contract requests
and turns a refusal into the contract's structured error.

Only canonical catalog setting names are accepted: an unknown name and a name
that is only an external override name of a declared setting are refused
without changing anything. A project-scoped setting is read and stored for the
project the request names or for the project selected in the request's
session. Secret values never appear in any result, message or error.
"""

from __future__ import annotations

import threading
from pathlib import Path
from typing import Any, Mapping

from . import api_questions, config_store, daemon_api, settings as settings_store
from .layout import ProjectLayout
from .ledger import Ledger

# The operations this module serves inside the daemon.
HANDLED_OPERATIONS = frozenset(
    {
        "settings-list",
        "settings-get",
        "settings-set",
        "settings-unset",
        "settings-state",
    }
)

# One change to the stored configuration at a time, so concurrent changes
# cannot interleave and the last completed change is what later reads report.
_CHANGE_LOCK = threading.Lock()


def _envelope(
    kind: str, text: str = "", **payload: Any
) -> dict[str, Any]:
    data: dict[str, Any] = {
        "ok": True,
        "kind": kind,
        "text": text,
        "error": "",
    }
    data.update(payload)
    return data


def _invalid(message: str, **details: Any) -> daemon_api.ApiError:
    return daemon_api.ApiError(daemon_api.INVALID_PARAMS, message, **details)


def _project_ref(project: Mapping[str, Any] | None) -> dict[str, str] | None:
    if project is None:
        return None
    return {"id": str(project["id"]), "name": str(project["name"])}


def _request_project(
    home: Path | str, params: Mapping[str, Any]
) -> dict[str, Any] | None:
    """The project the request addresses, or ``None`` when it names none."""

    db_path = Path(home) / "ledger.sqlite3"
    if not db_path.exists():
        return None
    ledger = Ledger(db_path, read_only=True)
    try:
        project, error = api_questions.scope_project(ledger, params)
    finally:
        ledger.close()
    if error:
        raise _invalid(error, parameter="project", reason="unknown_project")
    return project


def _control(project: Mapping[str, Any] | None) -> Path | None:
    if project is None:
        return None
    return ProjectLayout.detect(str(project["workspace"])).control


def _setting_for(name: Any, operation: str) -> settings_store.Setting:
    """The canonical catalog setting the request names."""

    if not isinstance(name, str) or not name.strip():
        raise _invalid(
            f"operation '{operation}' requires a non-empty 'key'",
            parameter="key",
        )
    key = name.strip()
    setting = settings_store.BY_KEY.get(key)
    if setting is not None:
        return setting
    upper = key.upper()
    for candidate in settings_store.catalog():
        if any(alias.upper() == upper for alias in candidate.aliases):
            raise _invalid(
                f"'{key}' is an external override name of the setting "
                f"'{candidate.key}'; name the setting itself",
                setting=key,
                reason="override_name",
            )
    raise _invalid(
        f"unknown setting '{key}'",
        setting=key,
        reason="unknown_setting",
    )


def _has_value(params: Mapping[str, Any]) -> bool:
    return "value" in params


def _listing_text(entries: list[settings_store.Entry]) -> str:
    return "\n".join(
        f"{entry.key} = {config_store.format_value(entry.value)} "
        f"({entry.source})"
        for entry in entries
    )


def _entry_text(entry: settings_store.Entry) -> str:
    return (
        f"{entry.key} = {config_store.format_value(entry.value)} "
        f"({entry.source})"
    )


def _change_envelope(
    change: settings_store.Change,
    setting: settings_store.Setting,
    project: Mapping[str, Any] | None,
) -> dict[str, Any]:
    restart_required = bool(setting.restart and change.changed)
    message = change.message
    if restart_required and "restart" not in message:
        message += "; restart the engine to apply it"
    return _envelope(
        "setting",
        message,
        changed=bool(change.changed),
        removed=bool(change.removed),
        restart_required=restart_required,
        setting=change.entry.as_dict(),
        project=_project_ref(project),
    )


def list_settings(
    home: Path | str, params: Mapping[str, Any]
) -> dict[str, Any]:
    """List every declared setting with its effective value and source."""

    project = _request_project(home, params)
    entries = settings_store.list_entries(
        home=home, control=_control(project)
    )
    return _envelope(
        "settings",
        _listing_text(entries),
        settings=[entry.as_dict() for entry in entries],
        project=_project_ref(project),
    )


def get_setting(
    home: Path | str, params: Mapping[str, Any]
) -> dict[str, Any]:
    """Read one declared setting with its effective value and source."""

    setting = _setting_for(params.get("key"), "settings-get")
    project = _request_project(home, params)
    control = (
        _control(project)
        if setting.scope == settings_store.PROJECT
        else None
    )
    entry = settings_store.entry(setting.key, home=home, control=control)
    return _envelope(
        "setting",
        _entry_text(entry),
        setting=entry.as_dict(),
        project=_project_ref(project),
    )


def settings_state(
    home: Path | str, params: Mapping[str, Any]
) -> dict[str, Any]:
    """Report whether the engine is configured and what is still missing."""

    project = _request_project(home, params)
    report = settings_store.configuration_report(
        home=home, control=_control(project)
    )
    return _envelope(
        "configuration",
        report.describe(),
        project=_project_ref(project),
        **report.as_dict(),
    )


def set_setting(
    home: Path | str, params: Mapping[str, Any]
) -> dict[str, Any]:
    """Validate, store and apply one declared setting."""

    setting = _setting_for(params.get("key"), "settings-set")
    if not _has_value(params):
        raise _invalid(
            "operation 'settings-set' requires a 'value'",
            parameter="value",
        )
    raw = params.get("value")
    if not isinstance(raw, str):
        raise _invalid(
            "parameter 'value' of operation 'settings-set' must be a string",
            parameter="value",
        )
    project = _request_project(home, params)
    if setting.scope == settings_store.PROJECT and project is None:
        raise _invalid(
            f"{setting.key} is a project setting; name a project or select "
            "one in the session",
            setting=setting.key,
            reason="no_project",
        )
    control = (
        _control(project)
        if setting.scope == settings_store.PROJECT
        else None
    )
    with _CHANGE_LOCK:
        try:
            change = settings_store.set_value(
                setting.key, raw, home=home, control=control
            )
        except settings_store.InvalidSettingError as exc:
            raise _invalid(
                str(exc), setting=setting.key, reason="invalid_value"
            ) from exc
        except settings_store.UnknownSettingError as exc:
            raise _invalid(
                str(exc), setting=setting.key, reason="unknown_setting"
            ) from exc
        except settings_store.SettingsError as exc:
            raise daemon_api.ApiError(
                daemon_api.OPERATION_FAILED, str(exc)
            ) from exc
    return _change_envelope(change, setting, project)


def unset_setting(
    home: Path | str, params: Mapping[str, Any]
) -> dict[str, Any]:
    """Remove the stored value of one declared setting."""

    setting = _setting_for(params.get("key"), "settings-unset")
    project = _request_project(home, params)
    if setting.scope == settings_store.PROJECT and project is None:
        raise _invalid(
            f"{setting.key} is a project setting; name a project or select "
            "one in the session",
            setting=setting.key,
            reason="no_project",
        )
    control = (
        _control(project)
        if setting.scope == settings_store.PROJECT
        else None
    )
    with _CHANGE_LOCK:
        try:
            change = settings_store.unset_value(
                setting.key, home=home, control=control
            )
        except settings_store.UnknownSettingError as exc:
            raise _invalid(
                str(exc), setting=setting.key, reason="unknown_setting"
            ) from exc
        except settings_store.SettingsError as exc:
            raise daemon_api.ApiError(
                daemon_api.OPERATION_FAILED, str(exc)
            ) from exc
    return _change_envelope(change, setting, project)


def execute(
    operation: str,
    home: Path | str,
    params: Mapping[str, Any],
) -> dict[str, Any]:
    """Carry out one settings operation the daemon serves."""

    if operation == "settings-list":
        return list_settings(home, params)
    if operation == "settings-get":
        return get_setting(home, params)
    if operation == "settings-set":
        return set_setting(home, params)
    if operation == "settings-unset":
        return unset_setting(home, params)
    if operation == "settings-state":
        return settings_state(home, params)
    raise daemon_api.ApiError(
        daemon_api.UNSUPPORTED_OPERATION,
        f"the daemon does not support the operation '{operation}'",
    )
