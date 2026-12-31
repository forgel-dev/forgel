"""The engine's settings catalog and validated settings store.

One table describes every runtime setting the engine reads: its canonical
key, the value it accepts, its default, its scope, a readable description,
whether it is a secret, whether a change needs a restart, and the
environment-variable names the engine already honours for it. Every reader
in the engine resolves a value through this module, so the effective value
of a setting is the environment value over the stored value over the
default, and the source of that value is always known.

Storage stays where it already is:

* engine-wide values in ``$FORGEL_HOME/config.toml``;
* project values in a project's ``forgel.toml``;
* secrets in ``$FORGEL_HOME/secrets.toml``.

Only settings in the catalog can be stored or changed. A name outside the
catalog — an environment-variable name included — is refused with a clear
message and nothing changes. A secret value is stored in the engine secret
store, is never returned by any view of this module and never appears in an
error message.

Outside the catalog on purpose: the bootstrap and connection settings that
say where the engine, its bundled data or a daemon lives (``FORGEL_HOME``,
``FORGEL_REGISTRY``, ``FORGEL_JURISDICTIONS``, the daemon address and token)
and the internal markers that exist only to drive tests. They stay with the
command line and the installer.
"""

from __future__ import annotations

import contextlib
import contextvars
import json
import os
import re
import tomllib
import urllib.parse
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterator, Mapping

from . import toml_edit
from .model_profiles import default_profile

# Scopes -------------------------------------------------------------------

ENGINE = "engine"
PROJECT = "project"
SECRET = "secret"

# Sources of an effective value --------------------------------------------

ENVIRONMENT = "environment"
STORED = "stored"
DEFAULT = "default"
UNSET = "none"

# A secret is never shown back; this placeholder stands in for its value.
MASK = "********"

# The sentinel for a setting that has no default at all.
NO_DEFAULT = object()

# The settings that decide whether the engine is configured.
MODEL_KEY_SETTING = "model.api_key"
MODEL_ADDRESS_SETTING = "models.base_url"
MODEL_NAME_SETTING = "models.default"

# Wildcard-import guard.
__all__ = [
    "CATALOG",
    "Change",
    "ConfigurationReport",
    "DEFAULT",
    "ENGINE",
    "ENVIRONMENT",
    "Entry",
    "InvalidSettingError",
    "MASK",
    "MODEL_ADDRESS_SETTING",
    "MODEL_KEY_SETTING",
    "MODEL_NAME_SETTING",
    "NO_DEFAULT",
    "PROJECT",
    "Requirement",
    "Resolved",
    "SECRET",
    "STORED",
    "Setting",
    "SettingsError",
    "UNSET",
    "UnknownSettingError",
    "ValueKind",
    "bind_home",
    "catalog",
    "configuration_report",
    "current_home",
    "default_of",
    "engine_path",
    "entry",
    "find",
    "list_entries",
    "project_path",
    "remove_secret",
    "resolve",
    "secret_aliases",
    "secret_path",
    "secret_values",
    "set_value",
    "unset_value",
    "usable_address",
    "use_home",
    "value",
    "write_secret",
]


# Errors -------------------------------------------------------------------


class SettingsError(RuntimeError):
    """A settings operation that cannot be carried out."""


class UnknownSettingError(SettingsError):
    """The name is not a setting in the catalog."""


class InvalidSettingError(SettingsError):
    """The value does not satisfy the setting's validation."""


# Value kinds --------------------------------------------------------------


@dataclass(frozen=True)
class ValueKind:
    """What a setting accepts and how a text value is validated."""

    kind: str
    rule: str
    parse: Callable[[str], Any]
    choices: tuple[str, ...] = ()


def text(allow_empty: bool = False) -> ValueKind:
    rule = (
        "a line of text"
        if allow_empty
        else "a non-empty line of text with no line break"
    )

    def parse(raw: str) -> str:
        value = raw.strip()
        if not allow_empty and not value:
            raise ValueError(rule)
        if any(char in value for char in "\r\n"):
            raise ValueError(rule)
        return value

    return ValueKind("string", rule, parse)


def boolean() -> ValueKind:
    rule = "true or false"

    def parse(raw: str) -> bool:
        lowered = raw.strip().lower()
        if lowered in {"true", "1", "yes", "on"}:
            return True
        if lowered in {"false", "0", "no", "off"}:
            return False
        raise ValueError(rule)

    return ValueKind("boolean", rule, parse)


def integer(
    minimum: int | None = None, maximum: int | None = None
) -> ValueKind:
    if minimum is not None and maximum is not None:
        rule = f"a whole number from {minimum} to {maximum}"
    elif minimum is not None:
        rule = f"a whole number of at least {minimum}"
    elif maximum is not None:
        rule = f"a whole number of at most {maximum}"
    else:
        rule = "a whole number"

    def parse(raw: str) -> int:
        try:
            value = int(raw.strip())
        except ValueError as exc:
            raise ValueError(rule) from exc
        if minimum is not None and value < minimum:
            raise ValueError(rule)
        if maximum is not None and value > maximum:
            raise ValueError(rule)
        return value

    return ValueKind("integer", rule, parse)


def number(
    minimum: float | None = None,
    maximum: float | None = None,
    *,
    above_zero: bool = False,
) -> ValueKind:
    if above_zero:
        rule = "a number greater than zero"
    elif minimum is not None and maximum is not None:
        rule = f"a number from {minimum:g} to {maximum:g}"
    elif minimum is not None:
        rule = f"a number of at least {minimum:g}"
    elif maximum is not None:
        rule = f"a number of at most {maximum:g}"
    else:
        rule = "a number"

    def parse(raw: str) -> float:
        try:
            value = float(raw.strip())
        except ValueError as exc:
            raise ValueError(rule) from exc
        if value != value:  # NaN breaks every comparison and is never a value
            raise ValueError(rule)
        if above_zero and value <= 0:
            raise ValueError(rule)
        if minimum is not None and value < minimum:
            raise ValueError(rule)
        if maximum is not None and value > maximum:
            raise ValueError(rule)
        return value

    return ValueKind("number", rule, parse)


def choice(*values: str) -> ValueKind:
    rule = "one of: " + ", ".join(values)

    def parse(raw: str) -> str:
        value = raw.strip().lower()
        if value not in values:
            raise ValueError(rule)
        return value

    return ValueKind("choice", rule, parse, choices=values)


def url() -> ValueKind:
    rule = "an address starting with http:// or https://"

    def parse(raw: str) -> str:
        value = raw.strip()
        if not value.startswith(("http://", "https://")):
            raise ValueError(rule)
        return value

    return ValueKind("string", rule, parse)


def words() -> ValueKind:
    rule = "a comma-separated list"

    def parse(raw: str) -> tuple[str, ...]:
        return tuple(
            item.strip() for item in raw.split(",") if item.strip()
        )

    return ValueKind("list", rule, parse)


def positive_integers() -> ValueKind:
    rule = "positive whole numbers separated by commas, e.g. 1,5,15,30,60"

    def parse(raw: str) -> tuple[int, ...]:
        values: list[int] = []
        for part in raw.split(","):
            part = part.strip()
            if not part.isdigit() or int(part) <= 0:
                raise ValueError(rule)
            values.append(int(part))
        if not values:
            raise ValueError(rule)
        return tuple(values)

    return ValueKind("list", rule, parse)


def non_negative_numbers() -> ValueKind:
    rule = "non-negative numbers separated by commas, e.g. 1,3,9"

    def parse(raw: str) -> tuple[float, ...]:
        values: list[float] = []
        for part in raw.split(","):
            part = part.strip()
            if not part:
                continue
            try:
                value = float(part)
            except ValueError as exc:
                raise ValueError(rule) from exc
            if value < 0:
                raise ValueError(rule)
            values.append(value)
        if not values:
            raise ValueError(rule)
        return tuple(values)

    return ValueKind("list", rule, parse)


def memory_size() -> ValueKind:
    rule = "a memory size such as 512m or 2g"

    def parse(raw: str) -> str:
        value = raw.strip()
        if not re.fullmatch(r"\d+(\.\d+)?[bkmgBKMG]?", value):
            raise ValueError(rule)
        return value

    return ValueKind("string", rule, parse)


def positive_number_text() -> ValueKind:
    rule = "a number greater than zero"

    def parse(raw: str) -> str:
        value = raw.strip()
        try:
            parsed = float(value)
        except ValueError as exc:
            raise ValueError(rule) from exc
        if parsed <= 0:
            raise ValueError(rule)
        return value

    return ValueKind("string", rule, parse)


def peak_hours() -> ValueKind:
    rule = "peak windows such as 1-4,6-10"

    def parse(raw: str) -> str:
        from .model_adapters import parse_hours

        value = raw.strip()
        try:
            parse_hours(value)
        except ValueError as exc:
            raise ValueError(rule) from exc
        return value

    return ValueKind("string", rule, parse)


def branch_name() -> ValueKind:
    rule = "a branch name with no spaces"

    def parse(raw: str) -> str:
        value = raw.strip()
        if not value or any(char.isspace() for char in value):
            raise ValueError(rule)
        return value

    return ValueKind("string", rule, parse)


def branch_prefix() -> ValueKind:
    rule = "a prefix with no spaces"

    def parse(raw: str) -> str:
        value = raw.strip()
        if " " in value or "\t" in value:
            raise ValueError(rule)
        return value

    return ValueKind("string", rule, parse)


def owner_name() -> ValueKind:
    rule = "a GitHub owner name, or empty"

    def parse(raw: str) -> str:
        value = raw.strip()
        if value and not re.fullmatch(r"[A-Za-z0-9_.-]+", value):
            raise ValueError(rule)
        return value

    return ValueKind("string", rule, parse)


def secret_value() -> ValueKind:
    rule = "a single non-empty line"

    def parse(raw: str) -> str:
        value = raw.strip()
        if not value:
            raise ValueError("the value must not be empty")
        if any(char in value for char in "\r\n"):
            raise ValueError("the value must be a single line")
        return value

    return ValueKind("string", rule, parse)


# The catalog --------------------------------------------------------------


@dataclass(frozen=True)
class Setting:
    """One runtime setting the engine reads."""

    key: str
    value: ValueKind
    description: str
    scope: str
    default: Any = NO_DEFAULT
    secret: bool = False
    restart: bool = False
    aliases: tuple[str, ...] = ()

    @property
    def kind(self) -> str:
        """The kind of value the setting accepts."""

        return self.value.kind

    @property
    def rule(self) -> str:
        """The validation rule stated in readable text."""

        return self.value.rule

    @property
    def has_default(self) -> bool:
        return self.default is not NO_DEFAULT

    @property
    def section(self) -> str:
        return self.key.partition(".")[0]

    @property
    def name(self) -> str:
        return self.key.partition(".")[2]


def _build_catalog() -> tuple[Setting, ...]:
    profile = default_profile()
    entries: list[Setting] = [
        # ------------------------------------------------------- daemon
        Setting(
            key="daemon.interval",
            value=number(0.1, 3600.0),
            description=(
                "how long the daemon waits between control cycles, in seconds"
            ),
            scope=ENGINE,
            default=2.0,
        ),
        Setting(
            key="daemon.network_access",
            value=boolean(),
            description=(
                "whether the daemon serves clients that are not on this "
                "machine"
            ),
            scope=ENGINE,
            default=False,
            restart=True,
        ),
        Setting(
            key="daemon.max_projects",
            value=integer(1),
            description=(
                "how many projects the daemon works on at the same time"
            ),
            scope=ENGINE,
            default=4,
        ),
        Setting(
            key="daemon.heartbeat_seconds",
            value=number(above_zero=True),
            description="how often the running daemon renews its lock",
            scope=ENGINE,
            default=300.0,
            restart=True,
            aliases=("FORGEL_DAEMON_HEARTBEAT",),
        ),
        Setting(
            key="daemon.stale_seconds",
            value=number(above_zero=True),
            description=(
                "how long a daemon lock may miss its heartbeat before "
                "another engine takes it over"
            ),
            scope=ENGINE,
            default=1_200.0,
            aliases=("FORGEL_DAEMON_STALE",),
        ),
        Setting(
            key="daemon.stop_seconds",
            value=number(above_zero=True),
            description=(
                "how long a stop request waits for the daemon to exit"
            ),
            scope=ENGINE,
            default=10.0,
            aliases=("FORGEL_DAEMON_STOP",),
        ),
        # ------------------------------------------------------- models
        Setting(
            key="models.base_url",
            value=url(),
            description="the address of the model endpoint",
            scope=ENGINE,
            default="https://api.deepseek.com/v1",
            aliases=("FORGEL_MODEL_BASE_URL",),
        ),
        Setting(
            key="models.mode",
            value=choice("auto", "off", "bridge", "subagent", "script"),
            description=(
                "where model answers come from: the provider, no model, or "
                "a local driver"
            ),
            scope=ENGINE,
            default="auto",
            aliases=("FORGEL_MODEL_MODE",),
        ),
        Setting(
            key="models.bridge_dir",
            value=text(allow_empty=True),
            description=(
                "the directory the local model bridge exchanges files in; "
                "empty uses model-bridge in the engine home"
            ),
            scope=ENGINE,
            default="",
            aliases=("FORGEL_MODEL_BRIDGE_DIR",),
        ),
        Setting(
            key="models.retries",
            value=integer(0, 10),
            description="how many times a failed model request is tried again",
            scope=ENGINE,
            default=5,
            aliases=("FORGEL_MODEL_RETRIES",),
        ),
        Setting(
            key="models.retry_backoff",
            value=non_negative_numbers(),
            description="the wait in seconds before each model retry",
            scope=ENGINE,
            default=(1.0, 3.0, 9.0),
            aliases=("FORGEL_MODEL_RETRY_BACKOFF",),
        ),
        Setting(
            key="models.input_price",
            value=number(0.0),
            description=(
                "the model price per million input tokens in US dollars"
            ),
            scope=ENGINE,
            default=profile.input_price,
            restart=True,
            aliases=("FORGEL_MODEL_INPUT_PRICE",),
        ),
        Setting(
            key="models.cache_input_price",
            value=number(0.0),
            description=(
                "the model price per million cached input tokens in US "
                "dollars"
            ),
            scope=ENGINE,
            default=0.0,
            restart=True,
            aliases=("FORGEL_MODEL_CACHE_INPUT_PRICE",),
        ),
        Setting(
            key="models.output_price",
            value=number(0.0),
            description=(
                "the model price per million output tokens in US dollars"
            ),
            scope=ENGINE,
            default=profile.output_price,
            restart=True,
            aliases=("FORGEL_MODEL_OUTPUT_PRICE",),
        ),
        Setting(
            key="models.peak_hours",
            value=peak_hours(),
            description=(
                "the weekday peak windows of the model provider, in UTC"
            ),
            scope=ENGINE,
            default=profile.peak_windows,
            restart=True,
            aliases=("FORGEL_PEAK_HOURS", "DEEPSEEK_PEAK_HOURS"),
        ),
        # ------------------------------------------------------- sandbox
        Setting(
            key="sandbox.mode",
            value=choice("local", "docker"),
            description="where project commands run: on this machine or in Docker",
            scope=ENGINE,
            default="local",
            restart=True,
            aliases=("FORGEL_SANDBOX",),
        ),
        Setting(
            key="sandbox.host",
            value=text(allow_empty=True),
            description="the Docker endpoint the docker sandbox talks to",
            scope=ENGINE,
            default="",
            restart=True,
            aliases=("FORGEL_SANDBOX_HOST",),
        ),
        Setting(
            key="sandbox.image",
            value=text(allow_empty=True),
            description="the Docker image the sandbox runs project commands in",
            scope=ENGINE,
            default="",
            restart=True,
            aliases=("FORGEL_SANDBOX_IMAGE",),
        ),
        Setting(
            key="sandbox.projects_root",
            value=text(allow_empty=True),
            description=(
                "the directory the sandbox mounts projects under"
            ),
            scope=ENGINE,
            default="",
            restart=True,
            aliases=("FORGEL_SANDBOX_PROJECTS_ROOT",),
        ),
        Setting(
            key="sandbox.network",
            value=choice("none", "bridge"),
            description="the network the sandbox container may use",
            scope=ENGINE,
            default="none",
            restart=True,
            aliases=("FORGEL_SANDBOX_NETWORK",),
        ),
        Setting(
            key="sandbox.cpus",
            value=positive_number_text(),
            description="how many CPUs the sandbox container may use",
            scope=ENGINE,
            default="2",
            restart=True,
            aliases=("FORGEL_SANDBOX_CPUS",),
        ),
        Setting(
            key="sandbox.memory",
            value=memory_size(),
            description="how much memory the sandbox container may use",
            scope=ENGINE,
            default="2g",
            restart=True,
            aliases=("FORGEL_SANDBOX_MEMORY",),
        ),
        Setting(
            key="sandbox.pids",
            value=integer(1),
            description="how many processes the sandbox container may start",
            scope=ENGINE,
            default=512,
            restart=True,
            aliases=("FORGEL_SANDBOX_PIDS",),
        ),
        Setting(
            key="sandbox.images",
            value=words(),
            description="the Docker images the sandbox may run",
            scope=ENGINE,
            default=(),
            restart=True,
            aliases=("FORGEL_SANDBOX_IMAGES",),
        ),
        Setting(
            key="sandbox.require_digest",
            value=boolean(),
            description="whether a sandbox image must be pinned to a digest",
            scope=ENGINE,
            default=False,
            restart=True,
            aliases=("FORGEL_SANDBOX_REQUIRE_DIGEST",),
        ),
        Setting(
            key="sandbox.read_only",
            value=boolean(),
            description="whether the sandbox container runs read-only",
            scope=ENGINE,
            default=True,
            restart=True,
            aliases=("FORGEL_SANDBOX_READ_ONLY",),
        ),
        # ---------------------------------------------------------- task
        Setting(
            key="task.qa",
            value=boolean(),
            description="whether a completed task gets an independent QA pass",
            scope=ENGINE,
            default=True,
            restart=True,
            aliases=("FORGEL_TASK_QA",),
        ),
        Setting(
            key="task.review",
            value=boolean(),
            description="whether a completed task gets an independent review",
            scope=ENGINE,
            default=True,
            restart=True,
            aliases=("FORGEL_TASK_REVIEW",),
        ),
        Setting(
            key="task.free_text_spec",
            value=boolean(),
            description=(
                "whether a free-text task gets a formal specification"
            ),
            scope=ENGINE,
            default=True,
            restart=True,
            aliases=("FORGEL_FREE_TEXT_SPEC",),
        ),
        Setting(
            key="task.retry_backoff",
            value=positive_integers(),
            description=(
                "the wait in minutes before each retry of a failed task"
            ),
            scope=ENGINE,
            default=(1, 5, 15, 30, 60),
            restart=True,
            aliases=("FORGEL_TASK_RETRY_BACKOFF",),
        ),
        # ------------------------------------------------------- product
        Setting(
            key="product.agent",
            value=boolean(),
            description=(
                "whether the product agent maintains the product description"
            ),
            scope=ENGINE,
            default=True,
            restart=True,
            aliases=("FORGEL_PRODUCT_AGENT",),
        ),
        # ------------------------------------------------------- runtime
        Setting(
            key="runtime.timezone",
            value=text(allow_empty=True),
            description=(
                "the timezone the engine shows times in; empty shows UTC"
            ),
            scope=ENGINE,
            default="",
            restart=True,
            aliases=("FORGEL_TIMEZONE",),
        ),
        Setting(
            key="runtime.tokenizer",
            value=choice("auto", "heuristic"),
            description="how prompts are counted against the context window",
            scope=ENGINE,
            default="auto",
            aliases=("FORGEL_TOKENIZER",),
        ),
        Setting(
            key="runtime.research_provider",
            value=text(allow_empty=True),
            description=(
                "the web research provider; empty uses the model family's "
                "own provider"
            ),
            scope=ENGINE,
            default="",
            aliases=("FORGEL_RESEARCH_PROVIDER",),
        ),
        # ------------------------------------------------------ watchdog
        Setting(
            key="watchdog.after_seconds",
            value=number(above_zero=True),
            description=(
                "how long a call may run before the liveness judge is asked"
            ),
            scope=ENGINE,
            default=600.0,
            aliases=("FORGEL_WATCHDOG_AFTER",),
        ),
        Setting(
            key="watchdog.interval_seconds",
            value=number(above_zero=True),
            description="how often the liveness judge is asked while a call runs",
            scope=ENGINE,
            default=600.0,
            aliases=("FORGEL_WATCHDOG_INTERVAL",),
        ),
        Setting(
            key="watchdog.no_verdict_checks",
            value=integer(1),
            description=(
                "how many judge calls in a row may give no answer before "
                "the call stops"
            ),
            scope=ENGINE,
            default=5,
            aliases=("FORGEL_WATCHDOG_NO_VERDICT",),
        ),
        Setting(
            key="watchdog.sample_seconds",
            value=number(above_zero=True),
            description="how often a watched call's process tree is sampled",
            scope=ENGINE,
            default=30.0,
            aliases=("FORGEL_WATCHDOG_SAMPLE",),
        ),
        Setting(
            key="watchdog.samples",
            value=integer(1),
            description=(
                "how many samples of a watched call are kept for the judge"
            ),
            scope=ENGINE,
            default=40,
            aliases=("FORGEL_WATCHDOG_SAMPLES",),
        ),
        # -------------------------------------------------------- github
        Setting(
            key="github.org",
            value=owner_name(),
            description=(
                "the GitHub owner repositories are created under; empty "
                "resolves it from the credentials"
            ),
            scope=ENGINE,
            default="",
            aliases=("FORGEL_GITHUB_ORG",),
        ),
        Setting(
            key="github.api_base",
            value=url(),
            description="the address of the GitHub API",
            scope=ENGINE,
            default="https://api.github.com",
            aliases=("FORGEL_GITHUB_API_BASE",),
        ),
        # ------------------------------------------------ project: qa etc
        Setting(
            key="qa.runtime",
            value=choice("auto", "docker", "local"),
            description="where the project's QA commands run",
            scope=PROJECT,
            default="auto",
            aliases=("FORGEL_QA_RUNTIME",),
        ),
        Setting(
            key="jurisdiction.pack",
            value=text(),
            description="the advisory jurisdiction pack of the project",
            scope=PROJECT,
            default="ru",
        ),
        Setting(
            key="models.default",
            value=text(),
            description="the model the project's roles use by default",
            scope=PROJECT,
            default=profile.default_model,
            aliases=("FORGEL_MODEL_NAME",),
        ),
        Setting(
            key="models.architecture",
            value=text(),
            description="the model the planning roles use",
            scope=PROJECT,
            default=profile.default_model,
        ),
        Setting(
            key="models.context_window",
            value=integer(4096),
            description="the context window of the project's models, in tokens",
            scope=PROJECT,
            default=profile.context_window,
            aliases=("FORGEL_CONTEXT_WINDOW",),
        ),
        Setting(
            key="models.peak_policy",
            value=choice("off_peak", "always"),
            description=(
                "whether project model work waits outside the provider's "
                "peak windows"
            ),
            scope=PROJECT,
            default=profile.peak_policy,
            aliases=("FORGEL_PEAK_POLICY",),
        ),
        Setting(
            key="budget.per_feature_usd",
            value=number(0.0),
            description="the budget of one feature in US dollars",
            scope=PROJECT,
            default=10.0,
        ),
        Setting(
            key="budget.per_project_usd",
            value=number(0.0),
            description="the budget of the whole project in US dollars",
            scope=PROJECT,
            default=300.0,
        ),
        Setting(
            key="release.auto_patch",
            value=boolean(),
            description="whether a patch release is published automatically",
            scope=PROJECT,
            default=False,
        ),
        Setting(
            key="release.propose_minor",
            value=boolean(),
            description="whether a minor release is proposed automatically",
            scope=PROJECT,
            default=False,
        ),
        Setting(
            key="simplicity.enabled",
            value=boolean(),
            description="whether the simplicity checks run on a task",
            scope=PROJECT,
            default=True,
        ),
        Setting(
            key="simplicity.max_added_lines",
            value=integer(0),
            description="how many lines a task may add at most",
            scope=PROJECT,
            default=400,
        ),
        Setting(
            key="simplicity.max_new_config_keys",
            value=integer(0),
            description="how many new configuration keys a task may add at most",
            scope=PROJECT,
            default=2,
        ),
        Setting(
            key="simplicity.max_compat_markers",
            value=integer(0),
            description="how many compatibility markers a task may keep at most",
            scope=PROJECT,
            default=0,
        ),
        Setting(
            key="refactoring.enabled",
            value=boolean(),
            description="whether refactoring work is allowed for the project",
            scope=PROJECT,
            default=True,
        ),
        Setting(
            key="refactoring.budget_percent",
            value=integer(0),
            description="the share of a release allowed for refactoring",
            scope=PROJECT,
            default=10,
        ),
        Setting(
            key="refactoring.allow_auto_targeted",
            value=boolean(),
            description="whether the engine may start a targeted refactoring",
            scope=PROJECT,
            default=True,
        ),
        Setting(
            key="e2e.enabled",
            value=boolean(),
            description="whether the project runs its real end-to-end checks",
            scope=PROJECT,
            default=True,
        ),
        Setting(
            key="git.org",
            value=owner_name(),
            description="the GitHub owner of the project's repositories",
            scope=PROJECT,
            default="",
        ),
        Setting(
            key="git.base_branch",
            value=branch_name(),
            description="the branch a task starts from and merges into",
            scope=PROJECT,
            default="main",
        ),
        Setting(
            key="git.branch_prefix",
            value=branch_prefix(),
            description="the prefix of a task's branch name",
            scope=PROJECT,
            default="forgel/",
        ),
        Setting(
            key="git.auth",
            value=choice("auto", "github_app", "pat", "deploy_key"),
            description="which GitHub credential the project prefers",
            scope=PROJECT,
            default="auto",
        ),
        Setting(
            key="git.merge",
            value=choice("auto", "human"),
            description="whether a pull request merges automatically or waits",
            scope=PROJECT,
            default="auto",
        ),
        Setting(
            key="git.require_ci",
            value=boolean(),
            description="whether a pull request needs green checks before merging",
            scope=PROJECT,
            default=True,
        ),
        Setting(
            key="git.draft_pr",
            value=boolean(),
            description="whether a task's pull request opens as a draft",
            scope=PROJECT,
            default=True,
        ),
        Setting(
            key="git.auto_revert_on_failure",
            value=boolean(),
            description="whether a failed merge is reverted automatically",
            scope=PROJECT,
            default=True,
        ),
        # ------------------------------------------------------- secrets
        Setting(
            key="model.api_key",
            value=secret_value(),
            description="the API key of the model provider",
            scope=SECRET,
            secret=True,
            aliases=("FORGEL_MODEL_API_KEY",),
        ),
        Setting(
            key="github.token",
            value=secret_value(),
            description="a GitHub personal access token",
            scope=SECRET,
            secret=True,
            aliases=("FORGEL_GITHUB_TOKEN", "GITHUB_TOKEN", "GH_TOKEN"),
        ),
        Setting(
            key="github.app_id",
            value=secret_value(),
            description="the GitHub App identifier",
            scope=SECRET,
            secret=True,
            aliases=("FORGEL_GITHUB_APP_ID", "GITHUB_APP_ID"),
        ),
        Setting(
            key="github.app_private_key",
            value=secret_value(),
            description="the GitHub App private key",
            scope=SECRET,
            secret=True,
            aliases=("FORGEL_GITHUB_APP_PRIVATE_KEY",),
        ),
        Setting(
            key="github.app_private_key_path",
            value=secret_value(),
            description="the path of the file holding the GitHub App private key",
            scope=SECRET,
            secret=True,
            aliases=("FORGEL_GITHUB_APP_PRIVATE_KEY_PATH",),
        ),
        Setting(
            key="github.installation_id",
            value=secret_value(),
            description="the GitHub App installation identifier",
            scope=SECRET,
            secret=True,
            aliases=("FORGEL_GITHUB_INSTALLATION_ID",),
        ),
    ]
    return tuple(entries)


CATALOG: tuple[Setting, ...] = _build_catalog()
BY_KEY: dict[str, Setting] = {setting.key: setting for setting in CATALOG}
_ALIASES: dict[str, Setting] = {
    alias.upper(): setting
    for setting in CATALOG
    for alias in setting.aliases
}


def catalog() -> tuple[Setting, ...]:
    """Every setting the engine reads, in catalog order."""

    return CATALOG


def find(name: str) -> Setting:
    """The setting addressed by its canonical key or an environment alias."""

    text_key = str(name).strip()
    setting = BY_KEY.get(text_key) or _ALIASES.get(text_key.upper())
    if setting is None:
        raise UnknownSettingError(f"unknown setting {text_key!r}")
    return setting


def default_of(key: str) -> Any:
    """The declared default of a setting; ``None`` when it has none."""

    setting = find(key)
    return None if not setting.has_default else setting.default


def secret_aliases() -> dict[str, tuple[str, ...]]:
    """The secret settings and the environment names that override them."""

    return {
        setting.key: setting.aliases
        for setting in CATALOG
        if setting.scope == SECRET
    }


# Storage locations --------------------------------------------------------

CONFIG_FILENAME = "config.toml"
PROJECT_FILENAME = "forgel.toml"
SECRETS_FILENAME = "secrets.toml"


def engine_path(home: Path | str) -> Path:
    return Path(home) / CONFIG_FILENAME


def project_path(control: Path | str) -> Path:
    return Path(control) / PROJECT_FILENAME


def secret_path(home: Path | str) -> Path:
    return Path(home) / SECRETS_FILENAME


# The engine home in force for readers that have none of their own ---------

_CURRENT_HOME: contextvars.ContextVar[Path | None] = contextvars.ContextVar(
    "forgel_engine_home", default=None
)
# The home bound for the whole process, so worker threads without a bound
# context resolve stored values from the same engine home as the caller.
_PROCESS_HOME: Path | None = None


def _normalise_home(home: Path | str | None) -> Path | None:
    if home is None:
        return None
    return Path(home).expanduser().resolve()


def _default_home() -> Path:
    """The engine home an unconfigured process works in."""

    configured = os.environ.get("FORGEL_HOME", "").strip()
    base = Path(configured) if configured else Path.home() / ".forgel"
    return base.expanduser().resolve()


def bind_home(home: Path | str | None) -> None:
    """Bind the engine home for readers that have none of their own."""

    global _PROCESS_HOME

    resolved = _normalise_home(home)
    _CURRENT_HOME.set(resolved)
    _PROCESS_HOME = resolved


@contextlib.contextmanager
def use_home(home: Path | str | None) -> Iterator[None]:
    """Resolve stored values from ``home`` for readers without one."""

    global _PROCESS_HOME

    resolved = _normalise_home(home)
    token = _CURRENT_HOME.set(resolved)
    previous = _PROCESS_HOME
    _PROCESS_HOME = resolved
    try:
        yield
    finally:
        _CURRENT_HOME.reset(token)
        _PROCESS_HOME = previous


def current_home() -> Path:
    """The engine home bound to the process or the configured default."""

    bound = _CURRENT_HOME.get()
    if bound is not None:
        return bound
    if _PROCESS_HOME is not None:
        return _PROCESS_HOME
    return _default_home()


# Reading and writing stored values ---------------------------------------


def _read_toml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def _as_text(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return repr(value)
    if isinstance(value, (list, tuple)):
        return ",".join(_as_text(item) for item in value)
    return str(value)


def _stored_raw(
    setting: Setting,
    *,
    home: Path | None,
    control: Path | None,
) -> Any:
    """The stored value of a setting, or ``None`` when nothing is stored."""

    if setting.scope == SECRET:
        if home is None:
            return None
        values = _read_secret_file(home)
        return values.get(setting.key)
    if setting.scope == PROJECT:
        if control is None:
            return None
        data = _read_toml(project_path(control))
    else:
        if home is None:
            return None
        data = _read_toml(engine_path(home))
    section = data.get(setting.section)
    if not isinstance(section, dict) or setting.name not in section:
        return None
    return section[setting.name]


def _read_secret_file(home: Path) -> dict[str, str]:
    path = secret_path(home)
    if not path.exists():
        return {}
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        return {}
    values: dict[str, str] = {}
    for section, entries in data.items():
        if not isinstance(entries, dict):
            continue
        for key, value in entries.items():
            if isinstance(value, str):
                values[f"{section}.{key}"] = value
    return values


def secret_values(home: Path | str) -> dict[str, str]:
    """The stored secret values; internal to the engine."""

    return _read_secret_file(Path(home))


def _render_secrets(values: Mapping[str, str]) -> str:
    lines = [
        "# Forgel secrets. Never commit this file.",
        "# Values in the environment override this file.",
    ]
    sections: dict[str, list[tuple[str, str]]] = {}
    for key, value in values.items():
        section, _, name = key.partition(".")
        sections.setdefault(section, []).append((name, value))
    for section in sorted(sections):
        lines.append("")
        lines.append(f"[{section}]")
        for name, value in sorted(sections[section]):
            lines.append(f"{name} = {json.dumps(value)}")
    return "\n".join(lines) + "\n"


def _write_secret_file(home: Path, values: Mapping[str, str]) -> Path:
    path = secret_path(home)
    path.parent.mkdir(parents=True, exist_ok=True)
    os.chmod(path.parent, 0o700)
    temporary = path.with_suffix(".toml.tmp")
    descriptor = os.open(
        temporary, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600
    )
    with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
        handle.write(_render_secrets(values))
    os.chmod(temporary, 0o600)
    temporary.replace(path)
    os.chmod(path, 0o600)
    return path


def write_secret(home: Path | str, key: str, value: str) -> None:
    """Store one secret in the engine secret store."""

    home_path = Path(home)
    setting = find(key)
    if setting.scope != SECRET:
        raise SettingsError(f"{setting.key} is not a secret setting")
    try:
        parsed = setting.value.parse(value)
    except ValueError as exc:
        raise InvalidSettingError(f"{setting.key}: {exc}") from exc
    values = _read_secret_file(home_path)
    values[setting.key] = parsed
    _write_secret_file(home_path, values)


def remove_secret(home: Path | str, key: str) -> bool:
    """Remove one stored secret; true when a stored value was there."""

    home_path = Path(home)
    setting = find(key)
    if setting.scope != SECRET:
        raise SettingsError(f"{setting.key} is not a secret setting")
    values = _read_secret_file(home_path)
    if setting.key not in values:
        return False
    del values[setting.key]
    _write_secret_file(home_path, values)
    return True


# Resolution ---------------------------------------------------------------


@dataclass(frozen=True)
class Resolved:
    """The effective value of a setting and where it came from."""

    setting: Setting
    value: Any
    source: str
    stored: bool
    environment: bool
    stored_value: Any = None

    @property
    def override(self) -> bool:
        """An environment value is in force above a stored value."""

        return self.source == ENVIRONMENT and self.stored


def _environment_raw(
    setting: Setting, env: Mapping[str, str]
) -> str | None:
    for name in setting.aliases:
        raw = env.get(name)
        if raw is None:
            continue
        value = str(raw).strip()
        if value:
            return value
    return None


def resolve(
    key: str,
    *,
    home: Path | str | None = None,
    control: Path | str | None = None,
    environ: Mapping[str, str] | None = None,
    default: Any = NO_DEFAULT,
) -> Resolved:
    """Resolve one setting as environment over stored over default."""

    setting = find(key)
    env = environ if environ is not None else os.environ
    home_path: Path | None = None
    if home is not None:
        home_path = Path(home)
    elif setting.scope != PROJECT:
        home_path = current_home()
    control_path = Path(control) if control is not None else None

    stored_raw = _stored_raw(setting, home=home_path, control=control_path)
    stored = stored_raw is not None
    stored_value: Any = None
    if stored:
        if setting.scope == SECRET:
            stored_value = str(stored_raw).strip()
        else:
            try:
                stored_value = setting.value.parse(_as_text(stored_raw))
            except ValueError:
                stored_value = _as_text(stored_raw)
    env_raw = _environment_raw(setting, env)

    if setting.scope == SECRET:
        if env_raw is not None:
            return Resolved(
                setting,
                env_raw,
                ENVIRONMENT,
                stored,
                True,
                stored_value=stored_value,
            )
        if stored:
            return Resolved(
                setting,
                str(stored_raw).strip(),
                STORED,
                True,
                False,
                stored_value=stored_value,
            )
        return Resolved(setting, "", UNSET, False, False)

    if env_raw is not None:
        value = _parse(setting, env_raw, "environment value")
        return Resolved(
            setting,
            value,
            ENVIRONMENT,
            stored,
            True,
            stored_value=stored_value,
        )
    if stored:
        value = _parse(setting, _as_text(stored_raw), "stored value")
        return Resolved(
            setting, value, STORED, True, False, stored_value=stored_value
        )
    if default is not NO_DEFAULT:
        return Resolved(setting, default, DEFAULT, False, False)
    if setting.has_default:
        return Resolved(setting, setting.default, DEFAULT, False, False)
    return Resolved(setting, None, UNSET, False, False)


def _parse(setting: Setting, raw: str, origin: str) -> Any:
    try:
        return setting.value.parse(raw)
    except ValueError as exc:
        raise InvalidSettingError(
            f"{setting.key}: {exc} ({origin})"
        ) from exc


def value(
    key: str,
    *,
    home: Path | str | None = None,
    control: Path | str | None = None,
    environ: Mapping[str, str] | None = None,
    default: Any = NO_DEFAULT,
) -> Any:
    """The effective value of one setting."""

    resolved = resolve(
        key,
        home=home,
        control=control,
        environ=environ,
        default=default,
    )
    return resolved.value


# Configured state ---------------------------------------------------------


def usable_address(value: Any) -> bool:
    """Whether a value can be used as a model endpoint address."""

    if not isinstance(value, str):
        return False
    text_value = value.strip()
    if not text_value:
        return False
    try:
        parsed = urllib.parse.urlsplit(text_value)
    except ValueError:
        return False
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


@dataclass(frozen=True)
class Requirement:
    """One setting the configured state depends on, without its value."""

    key: str
    satisfied: bool
    source: str
    secret: bool

    def as_dict(self) -> dict[str, Any]:
        return {
            "key": self.key,
            "satisfied": self.satisfied,
            "source": self.source,
            "secret": self.secret,
        }


@dataclass(frozen=True)
class ConfigurationReport:
    """Whether the engine is configured and what is still missing."""

    configured: bool
    missing: tuple[str, ...]
    requirements: tuple[Requirement, ...]

    def as_dict(self) -> dict[str, Any]:
        return {
            "configured": self.configured,
            "missing": list(self.missing),
            "requirements": [
                item.as_dict() for item in self.requirements
            ],
        }

    def describe(self) -> str:
        if self.configured:
            return "the engine is configured"
        missing = ", ".join(self.missing) or "the model settings"
        text = f"the engine is not configured: set {missing}"
        satisfied = [
            item.key for item in self.requirements if item.satisfied
        ]
        if satisfied:
            text += (
                "; "
                + ", ".join(satisfied)
                + " already satisfied by defaults or stored values"
            )
        return text


def _origin(
    setting: Setting,
    *,
    home: Path | None,
    control: Path | None,
    environ: Mapping[str, str],
) -> str:
    if _environment_raw(setting, environ) is not None:
        return ENVIRONMENT
    if _stored_raw(setting, home=home, control=control) is not None:
        return STORED
    return UNSET


def _requirement(
    key: str,
    *,
    home: Path | None,
    control: Path | None,
    environ: Mapping[str, str],
    usable: Callable[[Any], bool],
) -> Requirement:
    setting = find(key)
    try:
        resolved = resolve(
            key, home=home, control=control, environ=environ
        )
    except SettingsError:
        return Requirement(
            key,
            False,
            _origin(
                setting, home=home, control=control, environ=environ
            ),
            setting.secret,
        )
    satisfied = bool(usable(resolved.value))
    source = resolved.source if satisfied else _origin(
        setting, home=home, control=control, environ=environ
    )
    return Requirement(key, satisfied, source, setting.secret)


def configuration_report(
    *,
    home: Path | str | None = None,
    control: Path | str | None = None,
    environ: Mapping[str, str] | None = None,
) -> ConfigurationReport:
    """Whether the engine is configured, and which minimal data is missing.

    Configuration needs a model key with a usable model address and model
    name, each from a stored, declared or environment value. No model call is
    made and no secret value appears in the report.
    """

    env = environ if environ is not None else os.environ
    home_path = Path(home) if home is not None else current_home()
    control_path = Path(control) if control is not None else None
    requirements = (
        _requirement(
            MODEL_KEY_SETTING,
            home=home_path,
            control=control_path,
            environ=env,
            usable=lambda value: bool(
                isinstance(value, str) and value.strip()
            ),
        ),
        _requirement(
            MODEL_ADDRESS_SETTING,
            home=home_path,
            control=control_path,
            environ=env,
            usable=usable_address,
        ),
        _requirement(
            MODEL_NAME_SETTING,
            home=home_path,
            control=control_path,
            environ=env,
            usable=lambda value: bool(
                isinstance(value, str) and value.strip()
            ),
        ),
    )
    missing = tuple(
        item.key for item in requirements if not item.satisfied
    )
    return ConfigurationReport(not missing, missing, requirements)


# Views --------------------------------------------------------------------


@dataclass(frozen=True)
class Entry:
    """What a listing or a single read reports about one setting."""

    key: str
    kind: str
    rule: str
    scope: str
    description: str
    secret: bool
    restart: bool
    aliases: tuple[str, ...]
    default: Any
    has_default: bool
    value: Any
    source: str
    stored: bool
    override: bool
    stored_value: Any
    present: bool

    def as_dict(self) -> dict[str, Any]:
        return {
            "key": self.key,
            "kind": self.kind,
            "validation": self.rule,
            "scope": self.scope,
            "description": self.description,
            "secret": self.secret,
            "restart": self.restart,
            "aliases": list(self.aliases),
            "default": self.default,
            "has_default": self.has_default,
            "value": self.value,
            "source": self.source,
            "stored": self.stored,
            "override": self.override,
            "stored_value": self.stored_value,
            "present": self.present,
        }


def _shown(setting: Setting, resolved: Resolved) -> Any:
    if not setting.secret:
        return resolved.value
    if resolved.source == UNSET:
        return None
    return MASK


def entry(
    key: str,
    *,
    home: Path | str | None = None,
    control: Path | str | None = None,
    environ: Mapping[str, str] | None = None,
) -> Entry:
    """The full answer about one setting."""

    setting = find(key)
    resolved = resolve(
        setting.key, home=home, control=control, environ=environ
    )
    return _entry_of(setting, resolved)


def _entry_of(setting: Setting, resolved: Resolved) -> Entry:
    default = setting.default if setting.has_default else None
    if setting.secret:
        default = None
    stored_value: Any = None
    if resolved.stored:
        stored_value = MASK if setting.secret else resolved.stored_value
    return Entry(
        key=setting.key,
        kind=setting.kind,
        rule=setting.rule,
        scope=setting.scope,
        description=setting.description,
        secret=setting.secret,
        restart=setting.restart,
        aliases=setting.aliases,
        default=default,
        has_default=setting.has_default,
        value=_shown(setting, resolved),
        source=resolved.source,
        stored=resolved.stored,
        override=resolved.override,
        stored_value=stored_value,
        present=resolved.source != UNSET,
    )


def list_entries(
    *,
    home: Path | str | None = None,
    control: Path | str | None = None,
    environ: Mapping[str, str] | None = None,
) -> list[Entry]:
    """Every catalog setting with its effective value and source."""

    entries: list[Entry] = []
    for setting in CATALOG:
        resolved = resolve(
            setting.key, home=home, control=control, environ=environ
        )
        entries.append(_entry_of(setting, resolved))
    return entries


# Changes ------------------------------------------------------------------


@dataclass(frozen=True)
class Change:
    """The outcome of storing or removing a value."""

    entry: Entry
    changed: bool
    removed: bool
    message: str

    def as_dict(self) -> dict[str, Any]:
        return {
            "changed": self.changed,
            "removed": self.removed,
            "message": self.message,
            "setting": self.entry.as_dict(),
        }


def _home_for_operation(home: Path | str | None) -> Path:
    if home is not None:
        return Path(home)
    current = current_home()
    if current is None:
        raise SettingsError("the engine home is not known")
    return current


def set_value(
    key: str,
    raw: str,
    *,
    home: Path | str | None = None,
    control: Path | str | None = None,
    environ: Mapping[str, str] | None = None,
) -> Change:
    """Validate and store one catalog setting; nothing else is ever stored."""

    setting = find(key)
    try:
        parsed = setting.value.parse(str(raw))
    except ValueError as exc:
        raise InvalidSettingError(f"{setting.key}: {exc}") from exc

    if setting.scope == SECRET:
        home_path = _home_for_operation(home)
        write_secret(home_path, setting.key, str(raw))
        return _change(
            setting,
            home=home_path,
            control=None,
            environ=environ,
            message="stored in the engine secret store",
        )

    if setting.scope == ENGINE:
        home_path = _home_for_operation(home)
        path = engine_path(home_path)
        toml_edit.set_value(
            path,
            setting.section,
            setting.name,
            toml_edit.toml_literal(parsed),
        )
        return _change(
            setting,
            home=home_path,
            control=None,
            environ=environ,
            message="stored",
        )

    if control is None:
        raise SettingsError(
            f"{setting.key} is a project setting; select a project first"
        )
    control_path = Path(control)
    path = project_path(control_path)
    previous = path.read_text(encoding="utf-8") if path.exists() else None
    if previous is None:
        path.write_text("# Project settings\n", encoding="utf-8")
    toml_edit.set_value(
        path, setting.section, setting.name, toml_edit.toml_literal(parsed)
    )
    stored_raw = _stored_raw(setting, home=None, control=control_path)
    if stored_raw is None or _as_text(stored_raw) != _as_text(parsed):
        if previous is None:
            path.unlink(missing_ok=True)
        else:
            path.write_text(previous, encoding="utf-8")
        raise InvalidSettingError(
            f"{setting.key}: the stored value could not be read back"
        )
    return _change(
        setting,
        home=None,
        control=control_path,
        environ=environ,
        message="stored",
    )


def unset_value(
    key: str,
    *,
    home: Path | str | None = None,
    control: Path | str | None = None,
    environ: Mapping[str, str] | None = None,
) -> Change:
    """Remove a stored value so the default or the environment applies again."""

    setting = find(key)
    if setting.scope == SECRET:
        home_path = _home_for_operation(home)
        removed = remove_secret(home_path, setting.key)
        entry_now = entry(setting.key, home=home_path, environ=environ)
        if not removed:
            return Change(
                entry_now,
                False,
                False,
                f"nothing was stored for {setting.key}",
            )
        return Change(
            entry_now,
            True,
            True,
            _after_removal(setting, entry_now),
        )

    if setting.scope == PROJECT:
        if control is None:
            raise SettingsError(
                f"{setting.key} is a project setting; select a project first"
            )
        path = project_path(control)
        removed = toml_edit.remove_value(path, setting.section, setting.name)
        entry_now = entry(
            setting.key, control=control, environ=environ
        )
        if not removed:
            return Change(
                entry_now,
                False,
                False,
                f"nothing was stored for {setting.key}",
            )
        return Change(
            entry_now,
            True,
            True,
            _after_removal(setting, entry_now),
        )

    home_path = _home_for_operation(home)
    path = engine_path(home_path)
    removed = toml_edit.remove_value(path, setting.section, setting.name)
    entry_now = entry(setting.key, home=home_path, environ=environ)
    if not removed:
        return Change(
            entry_now, False, False, f"nothing was stored for {setting.key}"
        )
    return Change(
        entry_now, True, True, _after_removal(setting, entry_now)
    )


def _after_removal(setting: Setting, entry_now: Entry) -> str:
    if entry_now.source == ENVIRONMENT:
        return (
            f"{setting.key} is no longer stored; the environment value "
            "applies now"
        )
    if entry_now.source == DEFAULT:
        return (
            f"{setting.key} is no longer stored; the default applies again"
        )
    return f"{setting.key} is no longer stored"


def _change(
    setting: Setting,
    *,
    home: Path | str | None,
    control: Path | str | None,
    environ: Mapping[str, str] | None,
    message: str,
) -> Change:
    entry_now = entry(
        setting.key, home=home, control=control, environ=environ
    )
    notes = [message]
    if entry_now.override:
        notes.append("an environment value overrides the stored value")
    if setting.restart:
        notes.append("restart the engine to apply it")
    elif setting.secret:
        notes.append("the value is never echoed")
    return Change(entry_now, True, False, "; ".join(notes))
