"""Project configuration from ``forgel.toml``.

TOML is used because it is explicit, readable, and parsed by the standard
library. The project file is the most specific configuration layer; explicit
runtime settings still win where they must. Every project setting, its
default and its validation rule come from :mod:`forgel.settings`, the
engine's one settings catalog.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from . import settings as settings_store
from .model_profiles import default_profile

_DEFAULT_PROFILE = default_profile()


def _default(key: str) -> Any:
    return settings_store.default_of(key)


def _choices(key: str) -> set[str]:
    return set(settings_store.find(key).value.choices)


VALID_QA_RUNTIMES = _choices("qa.runtime")
VALID_GIT_AUTH = _choices("git.auth")
VALID_GIT_MERGE = _choices("git.merge")


class ConfigError(RuntimeError):
    """Raised when ``forgel.toml`` is malformed or has invalid values."""


@dataclass(frozen=True)
class QAConfig:
    runtime: str = _default("qa.runtime")


@dataclass(frozen=True)
class JurisdictionConfig:
    pack: str = _default("jurisdiction.pack")


@dataclass(frozen=True)
class ModelsConfig:
    default: str = _default("models.default")
    architecture: str = _default("models.architecture")
    context_window: int = _default("models.context_window")
    peak_policy: str = _default("models.peak_policy")


@dataclass(frozen=True)
class BudgetConfig:
    per_feature_usd: float = _default("budget.per_feature_usd")
    per_project_usd: float = _default("budget.per_project_usd")


@dataclass(frozen=True)
class ReleaseConfig:
    auto_patch: bool = _default("release.auto_patch")
    propose_minor: bool = _default("release.propose_minor")


@dataclass(frozen=True)
class SimplicityConfig:
    enabled: bool = _default("simplicity.enabled")
    max_added_lines: int = _default("simplicity.max_added_lines")
    max_new_config_keys: int = _default("simplicity.max_new_config_keys")
    max_compat_markers: int = _default("simplicity.max_compat_markers")


@dataclass(frozen=True)
class RefactoringConfig:
    enabled: bool = _default("refactoring.enabled")
    budget_percent: int = _default("refactoring.budget_percent")
    allow_auto_targeted: bool = _default("refactoring.allow_auto_targeted")


@dataclass(frozen=True)
class E2EConfig:
    enabled: bool = _default("e2e.enabled")


@dataclass(frozen=True)
class GitConfig:
    provider: str = "github"
    auth: str = _default("git.auth")
    org: str = _default("git.org")
    base_branch: str = _default("git.base_branch")
    branch_prefix: str = _default("git.branch_prefix")
    draft_pr: bool = _default("git.draft_pr")
    require_ci: bool = _default("git.require_ci")
    merge: str = _default("git.merge")
    auto_revert_on_failure: bool = _default("git.auto_revert_on_failure")


@dataclass(frozen=True)
class ProjectConfig:
    name: str | None
    recipe: str | None
    qa: QAConfig
    jurisdiction: JurisdictionConfig
    models: ModelsConfig
    budget: BudgetConfig
    release: ReleaseConfig
    simplicity: SimplicityConfig
    refactoring: RefactoringConfig
    git: GitConfig = field(default_factory=GitConfig)
    e2e: E2EConfig = field(default_factory=E2EConfig)


def render_project_config(
    name: str,
    recipe: str = "",
    qa_runtime: str = "auto",
    jurisdiction_pack: str = "ru",
    model_default: str = _DEFAULT_PROFILE.default_model,
    model_architecture: str = _DEFAULT_PROFILE.default_model,
    model_context_window: int = _DEFAULT_PROFILE.context_window,
    model_peak_policy: str = _DEFAULT_PROFILE.peak_policy,
    per_feature_usd: float = 10.0,
    per_project_usd: float = 300.0,
    auto_patch: bool = False,
    propose_minor: bool = False,
    simplicity_enabled: bool = True,
    max_added_lines: int = 400,
    max_new_config_keys: int = 2,
    max_compat_markers: int = 0,
    refactoring_enabled: bool = True,
    refactor_budget_percent: int = 10,
    allow_auto_targeted: bool = True,
    e2e_enabled: bool = True,
    git_provider: str = "github",
    git_auth: str = "auto",
    git_org: str = "",
    git_base_branch: str = "main",
    git_branch_prefix: str = "forgel/",
    git_draft_pr: bool = True,
    git_require_ci: bool = True,
    git_merge: str = "auto",
    git_auto_revert_on_failure: bool = True,
) -> str:
    return f"""[project]
name = "{name}"
recipe = "{recipe}"

[qa]
runtime = "{qa_runtime}"

[jurisdiction]
pack = "{jurisdiction_pack}"

[models]
default = "{model_default}"
architecture = "{model_architecture}"
context_window = {model_context_window}
peak_policy = "{model_peak_policy}"

[budget]
per_feature_usd = {per_feature_usd:g}
per_project_usd = {per_project_usd:g}

[release]
auto_patch = {str(auto_patch).lower()}
propose_minor = {str(propose_minor).lower()}

[simplicity]
enabled = {str(simplicity_enabled).lower()}
max_added_lines = {max_added_lines}
max_new_config_keys = {max_new_config_keys}
max_compat_markers = {max_compat_markers}

[refactoring]
enabled = {str(refactoring_enabled).lower()}
budget_percent = {refactor_budget_percent}
allow_auto_targeted = {str(allow_auto_targeted).lower()}

[e2e]
enabled = {str(e2e_enabled).lower()}

[git]
provider = "{git_provider}"
auth = "{git_auth}"
org = "{git_org}"
base_branch = "{git_base_branch}"
branch_prefix = "{git_branch_prefix}"
draft_pr = {str(git_draft_pr).lower()}
require_ci = {str(git_require_ci).lower()}
merge = "{git_merge}"
auto_revert_on_failure = {str(git_auto_revert_on_failure).lower()}
"""


def e2e_enabled(control: Path) -> bool:
    """Whether the project runs its real e2e. Enabled by default."""

    config = load_project_config(control)
    return True if config is None else config.e2e.enabled


def _section(data: dict[str, object], name: str) -> dict[str, object]:
    value = data.get(name, {})
    if not isinstance(value, dict):
        raise ConfigError(f"forgel.toml: [{name}] must be a table")
    return value


def _toml_text(value: object) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return repr(value)
    return str(value)


def _field(section: str, values: dict[str, object], name: str) -> Any:
    """One project setting, validated by the engine settings catalog."""

    key = f"{section}.{name}"
    setting = settings_store.find(key)
    if name not in values:
        return setting.default
    raw = values[name]
    if setting.kind == "boolean":
        if not isinstance(raw, bool):
            raise ConfigError(f"forgel.toml: {key} must be a boolean")
        return raw
    if isinstance(raw, bool):
        raise ConfigError(f"forgel.toml: {key}: {setting.rule}")
    try:
        return setting.value.parse(_toml_text(raw))
    except ValueError as exc:
        raise ConfigError(f"forgel.toml: {key}: {exc}") from exc


def load_project_config(workspace: Path) -> ProjectConfig | None:
    path = workspace / "forgel.toml"
    if not path.exists():
        return None
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        raise ConfigError(f"Invalid forgel.toml: {exc}") from exc

    project = _section(data, "project")
    qa = _section(data, "qa")
    jurisdiction = _section(data, "jurisdiction")
    models = _section(data, "models")
    budget = _section(data, "budget")
    release = _section(data, "release")
    simplicity = _section(data, "simplicity")
    refactoring = _section(data, "refactoring")
    e2e = _section(data, "e2e")
    git = _section(data, "git")

    return ProjectConfig(
        name=str(project["name"]) if "name" in project else None,
        recipe=str(project["recipe"]) if "recipe" in project else None,
        qa=QAConfig(runtime=_field("qa", qa, "runtime")),
        jurisdiction=JurisdictionConfig(
            pack=_field("jurisdiction", jurisdiction, "pack")
        ),
        models=ModelsConfig(
            default=_field("models", models, "default"),
            architecture=_field("models", models, "architecture"),
            context_window=_field("models", models, "context_window"),
            peak_policy=_field("models", models, "peak_policy"),
        ),
        budget=BudgetConfig(
            per_feature_usd=_field("budget", budget, "per_feature_usd"),
            per_project_usd=_field("budget", budget, "per_project_usd"),
        ),
        release=ReleaseConfig(
            auto_patch=_field("release", release, "auto_patch"),
            propose_minor=_field("release", release, "propose_minor"),
        ),
        simplicity=SimplicityConfig(
            enabled=_field("simplicity", simplicity, "enabled"),
            max_added_lines=_field(
                "simplicity", simplicity, "max_added_lines"
            ),
            max_new_config_keys=_field(
                "simplicity", simplicity, "max_new_config_keys"
            ),
            max_compat_markers=_field(
                "simplicity", simplicity, "max_compat_markers"
            ),
        ),
        refactoring=RefactoringConfig(
            enabled=_field("refactoring", refactoring, "enabled"),
            budget_percent=_field(
                "refactoring", refactoring, "budget_percent"
            ),
            allow_auto_targeted=_field(
                "refactoring", refactoring, "allow_auto_targeted"
            ),
        ),
        e2e=E2EConfig(enabled=_field("e2e", e2e, "enabled")),
        git=GitConfig(
            provider=str(git.get("provider", "github")),
            auth=_field("git", git, "auth"),
            org=_field("git", git, "org"),
            base_branch=_field("git", git, "base_branch"),
            branch_prefix=_field("git", git, "branch_prefix"),
            draft_pr=_field("git", git, "draft_pr"),
            require_ci=_field("git", git, "require_ci"),
            merge=_field("git", git, "merge"),
            auto_revert_on_failure=_field(
                "git", git, "auto_revert_on_failure"
            ),
        ),
    )
