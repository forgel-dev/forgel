"""Effective configuration and validated edits.

Two layers, one view:

* project: ``forgel.toml`` in the project's control directory;
* engine: ``$FORGEL_HOME/config.toml``.

Every setting, its default, its validation rule and the source of its
effective value come from :mod:`forgel.settings`, the engine's one settings
catalog. Only catalog settings can be changed; every write is validated
before the file changes and restored when the new value cannot be read back.
"""

from __future__ import annotations

import tomllib
from pathlib import Path
from typing import Any

from . import settings as settings_store
from .project_config import (
    BudgetConfig,
    ConfigError,
    E2EConfig,
    GitConfig,
    JurisdictionConfig,
    ModelsConfig,
    ProjectConfig,
    QAConfig,
    RefactoringConfig,
    ReleaseConfig,
    SimplicityConfig,
    load_project_config,
)

PROJECT_KINDS: dict[str, str] = {
    setting.key: setting.kind
    for setting in settings_store.catalog()
    if setting.scope == settings_store.PROJECT
}


def _default_config() -> ProjectConfig:
    return ProjectConfig(
        name=None,
        recipe=None,
        qa=QAConfig(),
        jurisdiction=JurisdictionConfig(),
        models=ModelsConfig(),
        budget=BudgetConfig(),
        release=ReleaseConfig(),
        simplicity=SimplicityConfig(),
        refactoring=RefactoringConfig(),
        git=GitConfig(),
        e2e=E2EConfig(),
    )


def project_values(control: Path) -> dict[str, Any]:
    config = load_project_config(control) or _default_config()
    return {
        "qa.runtime": config.qa.runtime,
        "jurisdiction.pack": config.jurisdiction.pack,
        "models.default": config.models.default,
        "models.architecture": config.models.architecture,
        "models.context_window": config.models.context_window,
        "models.peak_policy": config.models.peak_policy,
        "budget.per_feature_usd": config.budget.per_feature_usd,
        "budget.per_project_usd": config.budget.per_project_usd,
        "release.auto_patch": config.release.auto_patch,
        "release.propose_minor": config.release.propose_minor,
        "simplicity.enabled": config.simplicity.enabled,
        "simplicity.max_added_lines": config.simplicity.max_added_lines,
        "simplicity.max_new_config_keys": config.simplicity.max_new_config_keys,
        "simplicity.max_compat_markers": config.simplicity.max_compat_markers,
        "refactoring.enabled": config.refactoring.enabled,
        "refactoring.budget_percent": config.refactoring.budget_percent,
        "refactoring.allow_auto_targeted": (
            config.refactoring.allow_auto_targeted
        ),
        "e2e.enabled": config.e2e.enabled,
        "git.org": config.git.org,
        "git.base_branch": config.git.base_branch,
        "git.branch_prefix": config.git.branch_prefix,
        "git.auth": config.git.auth,
        "git.merge": config.git.merge,
        "git.require_ci": config.git.require_ci,
        "git.draft_pr": config.git.draft_pr,
        "git.auto_revert_on_failure": config.git.auto_revert_on_failure,
    }


def _raw_project(control: Path) -> dict[str, Any]:
    path = control / "forgel.toml"
    if not path.exists():
        return {}
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def project_source(control: Path, key: str) -> str:
    setting = _project_setting(key)
    resolved = settings_store.resolve(setting.key, control=control)
    if resolved.source == settings_store.ENVIRONMENT:
        return "environment"
    if resolved.source == settings_store.STORED:
        return "project"
    return "default"


def _project_setting(key: str) -> settings_store.Setting:
    try:
        setting = settings_store.find(key)
    except settings_store.UnknownSettingError as exc:
        raise ConfigError(f"unknown project setting {key!r}") from exc
    if setting.scope != settings_store.PROJECT:
        raise ConfigError(f"unknown project setting {key!r}")
    return setting


def parse_project_value(key: str, raw: str) -> Any:
    setting = _project_setting(key)
    try:
        return setting.value.parse(raw)
    except ValueError as exc:
        raise ConfigError(f"{setting.key}: {exc}") from exc


def set_project_value(control: Path, key: str, raw: str) -> Any:
    setting = _project_setting(key)
    try:
        settings_store.set_value(setting.key, raw, control=control)
    except settings_store.SettingsError as exc:
        raise ConfigError(str(exc)) from exc
    return setting.value.parse(raw)


def format_value(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, float):
        return f"{value:g}"
    if isinstance(value, (list, tuple)):
        return ",".join(format_value(item) for item in value)
    if value is None:
        return ""
    return str(value)


def _source_label(entry: settings_store.Entry, stored_name: str) -> str:
    if entry.source == settings_store.ENVIRONMENT:
        if entry.override:
            return f"environment over {stored_name}"
        return "environment"
    if entry.source == settings_store.STORED:
        return stored_name
    if entry.source == settings_store.DEFAULT:
        return "default"
    return "none"


def effective_view(home: Path, control: Path | None) -> str:
    lines = ["Project settings:"]
    if control is None:
        lines.append("  no project selected (use /use <id>)")
    else:
        for setting in settings_store.catalog():
            if setting.scope != settings_store.PROJECT:
                continue
            entry = settings_store.entry(setting.key, control=control)
            label = _source_label(entry, "project")
            lines.append(
                f"  {setting.key} = {format_value(entry.value)} ({label})"
            )
    lines.append("")
    lines.append("Daemon settings:")
    for setting in settings_store.catalog():
        if setting.scope != settings_store.ENGINE:
            continue
        entry = settings_store.entry(setting.key, home=home)
        label = _source_label(entry, "daemon")
        lines.append(
            f"  {setting.key} = {format_value(entry.value)} ({label})"
        )
    return "\n".join(lines)
