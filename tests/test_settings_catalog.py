"""The engine's one settings catalog and its validated settings store."""

from __future__ import annotations

import json
import os
import re
import tempfile
import threading
import types
import unittest
from pathlib import Path
from unittest.mock import patch

from forgel import (
    adopt,
    config_store,
    daemon_config,
    model,
    secrets,
    settings as settings_store,
    tokens,
    watchdog,
    web_tools,
)
from forgel.config import Settings
from forgel.providers.github_auth import GithubAuth
from forgel.project_config import (
    load_project_config,
    render_project_config,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE = REPO_ROOT / "src" / "forgel"


class CatalogShapeTest(unittest.TestCase):
    """AC-1: one catalog that describes every runtime setting it lists."""

    def test_every_entry_carries_its_full_description(self) -> None:
        for setting in settings_store.catalog():
            with self.subTest(key=setting.key):
                self.assertTrue(setting.key)
                self.assertEqual(setting.key, setting.key.strip().lower())
                self.assertEqual(setting.key.count("."), 1)
                self.assertIn(
                    setting.scope,
                    {
                        settings_store.ENGINE,
                        settings_store.PROJECT,
                        settings_store.SECRET,
                    },
                )
                self.assertIn(
                    setting.kind,
                    {"string", "boolean", "integer", "number", "choice", "list"},
                )
                self.assertTrue(setting.rule)
                self.assertGreaterEqual(len(setting.description), 12)
                self.assertNotIn("\n", setting.description)
                self.assertEqual(setting.secret, setting.scope == "secret")
                self.assertIsInstance(setting.restart, bool)
                self.assertIsInstance(setting.aliases, tuple)
                if setting.scope == settings_store.SECRET:
                    self.assertFalse(setting.has_default)

    def test_no_two_entries_describe_the_same_setting(self) -> None:
        keys = [setting.key for setting in settings_store.catalog()]
        self.assertEqual(len(keys), len(set(keys)))
        seen: dict[str, str] = {}
        for setting in settings_store.catalog():
            names = {setting.key.upper(), *(alias.upper() for alias in setting.aliases)}
            for name in names:
                with self.subTest(name=name):
                    self.assertNotIn(name, seen)
                    seen[name] = setting.key

    def test_every_alias_is_a_distinct_environment_name(self) -> None:
        for setting in settings_store.catalog():
            for alias in setting.aliases:
                with self.subTest(alias=alias):
                    self.assertRegex(alias, r"^[A-Z][A-Z0-9_]*$")

    def test_every_declared_default_satisfies_its_own_rule(self) -> None:
        for setting in settings_store.catalog():
            if not setting.has_default:
                continue
            with self.subTest(key=setting.key):
                parsed = setting.value.parse(
                    settings_store._as_text(setting.default)
                )
                self.assertEqual(
                    settings_store._as_text(parsed),
                    settings_store._as_text(setting.default),
                )

    def test_the_catalog_keeps_the_engine_defaults(self) -> None:
        expected = {
            "daemon.interval": 2.0,
            "daemon.network_access": False,
            "daemon.max_projects": 4,
            "daemon.heartbeat_seconds": 300.0,
            "daemon.stale_seconds": 1200.0,
            "daemon.stop_seconds": 10.0,
            "models.base_url": "https://api.deepseek.com/v1",
            "models.mode": "auto",
            "models.retries": 5,
            "models.retry_backoff": (1.0, 3.0, 9.0),
            "models.peak_hours": "1-4,6-10",
            "models.peak_policy": "off_peak",
            "models.context_window": 1_000_000,
            "models.default": "deepseek-flash",
            "sandbox.mode": "local",
            "sandbox.network": "none",
            "sandbox.cpus": "2",
            "sandbox.memory": "2g",
            "sandbox.pids": 512,
            "sandbox.images": (),
            "sandbox.require_digest": False,
            "sandbox.read_only": True,
            "task.qa": True,
            "task.review": True,
            "task.free_text_spec": True,
            "task.retry_backoff": (1, 5, 15, 30, 60),
            "product.agent": True,
            "runtime.timezone": "",
            "runtime.tokenizer": "auto",
            "watchdog.after_seconds": 600.0,
            "watchdog.interval_seconds": 600.0,
            "watchdog.no_verdict_checks": 5,
            "watchdog.sample_seconds": 30.0,
            "watchdog.samples": 40,
            "github.org": "",
            "github.api_base": "https://api.github.com",
            "qa.runtime": "auto",
            "jurisdiction.pack": "ru",
            "e2e.enabled": True,
            "git.base_branch": "main",
            "git.branch_prefix": "forgel/",
            "git.auth": "auto",
            "git.merge": "auto",
        }
        for key, default in expected.items():
            with self.subTest(key=key):
                self.assertEqual(settings_store.default_of(key), default)

    def test_secret_settings_have_no_default_and_live_in_the_secret_store(
        self,
    ) -> None:
        secret_settings = [
            setting
            for setting in settings_store.catalog()
            if setting.scope == settings_store.SECRET
        ]
        self.assertTrue(secret_settings)
        self.assertEqual(
            sorted(setting.key for setting in secret_settings),
            sorted(secrets.SECRET_KEYS),
        )
        for setting in secret_settings:
            with self.subTest(key=setting.key):
                self.assertTrue(setting.secret)
                self.assertFalse(setting.has_default)
                self.assertEqual(
                    secrets.SECRET_KEYS[setting.key], setting.aliases
                )


class CatalogBoundaryTest(unittest.TestCase):
    """AC-3: test-only and bootstrap settings stay out of the catalog."""

    def test_test_only_markers_are_not_settings(self) -> None:
        names = {
            name.upper()
            for setting in settings_store.catalog()
            for name in (setting.key, *setting.aliases)
        }
        for marker in (
            "FORGEL_TEST_EVENT",
            "FORGEL_RUNNER_EVENT",
            "FORGEL_SCENARIO_START",
            "FORGEL_SCENARIO_FINISH",
            "FORGEL_E2E_CALLS_LOG",
            "FORGEL_RUN_REPORT",
        ):
            with self.subTest(marker=marker):
                self.assertNotIn(marker, names)

    def test_bootstrap_and_connection_settings_are_not_settings(self) -> None:
        names = {
            name.upper()
            for setting in settings_store.catalog()
            for name in (setting.key, *setting.aliases)
        }
        for marker in (
            "FORGEL_HOME",
            "FORGEL_REGISTRY",
            "FORGEL_JURISDICTIONS",
            "FORGEL_INSTALL_ROOT",
            "FORGEL_BIN_DIR",
            "FORGEL_DAEMON_ADDRESS",
            "FORGEL_DAEMON_TOKEN",
            "FORGEL_DAEMON_CONNECT",
        ):
            with self.subTest(marker=marker):
                self.assertNotIn(marker, names)

    def test_no_runtime_setting_is_read_outside_the_catalog(self) -> None:
        # Environment names the engine reads directly that are bootstrap or
        # connection settings, outside configuration by decision.
        outside = {
            "FORGEL_HOME",
            "FORGEL_REGISTRY",
            "FORGEL_JURISDICTIONS",
            "FORGEL_DAEMON_ADDRESS",
            "FORGEL_DAEMON_TOKEN",
            "FORGEL_DAEMON_CONNECT",
        }
        known = {
            alias
            for setting in settings_store.catalog()
            for alias in setting.aliases
        } | outside
        pattern = re.compile(
            r"(?:environ|env|environment)\.get\(\s*[\"']"
            r"(FORGEL_[A-Z0-9_]+)[\"']"
        )
        found: set[str] = set()
        for path in sorted(SOURCE.glob("*.py")):
            text = path.read_text(encoding="utf-8")
            found.update(pattern.findall(text))
        for name in sorted(found):
            with self.subTest(name=name):
                self.assertIn(name, known)


class InstalledConfigurationTest(unittest.TestCase):
    """AC-15: configuration already present keeps working unchanged."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.control = self.root / "control"
        self.control.mkdir()
        self.environ = {"FORGEL_HOME": str(self.home)}

    def test_engine_configuration_written_by_an_older_install_loads(self) -> None:
        (self.home / "config.toml").write_text(
            "[daemon]\ninterval = 3.0\nmax_projects = 2\n"
            "network_access = true\n\n"
            '[models]\nbase_url = "https://api.example.test/v1"\n',
            encoding="utf-8",
        )
        with patch.dict(os.environ, self.environ, clear=True):
            self.assertEqual(
                daemon_config.get_value(self.home, "daemon.interval"), 3.0
            )
            self.assertEqual(
                daemon_config.value_source(self.home, "daemon.interval"),
                "daemon",
            )
            self.assertEqual(daemon_config.max_projects(self.home), 2)
            self.assertEqual(
                daemon_config.get_value(self.home, "daemon.network_access"),
                True,
            )
            self.assertEqual(
                daemon_config.get_value(self.home, "models.base_url"),
                "https://api.example.test/v1",
            )
            built = model.build_model_client(
                self.home,
                {**self.environ, "FORGEL_MODEL_API_KEY": "sk-test"},
                watch=False,
            )
        assert built is not None
        self.assertEqual(built.config.base_url, "https://api.example.test/v1")

    def test_environment_values_keep_their_meaning(self) -> None:
        env = {
            **self.environ,
            "FORGEL_SANDBOX": "docker",
            "FORGEL_SANDBOX_NETWORK": "bridge",
            "FORGEL_SANDBOX_CPUS": "1.5",
            "FORGEL_SANDBOX_MEMORY": "512m",
            "FORGEL_SANDBOX_PIDS": "128",
            "FORGEL_SANDBOX_IMAGES": "python:, ghcr.io/forgel-dev/",
            "FORGEL_CONTEXT_WINDOW": "65536",
            "FORGEL_PEAK_POLICY": "always",
            "FORGEL_PEAK_HOURS": "2-3",
            "FORGEL_TIMEZONE": "Europe/Moscow",
            "FORGEL_TASK_RETRY_BACKOFF": "2,10",
        }
        with patch.dict(os.environ, env, clear=True):
            settings = Settings.from_env(self.home)
        self.assertEqual(settings.sandbox, "docker")
        self.assertEqual(settings.sandbox_network, "bridge")
        self.assertEqual(settings.sandbox_cpus, "1.5")
        self.assertEqual(settings.sandbox_memory, "512m")
        self.assertEqual(settings.sandbox_pids, 128)
        self.assertEqual(
            settings.sandbox_images, ("python:", "ghcr.io/forgel-dev/")
        )
        self.assertEqual(settings.context_window, 65536)
        self.assertEqual(settings.peak_policy, "always")
        self.assertEqual(settings.peak_hours, "2-3")
        self.assertEqual(settings.timezone, "Europe/Moscow")
        self.assertEqual(settings.retry_backoff, (2, 10))

    def test_project_configuration_keeps_its_values_and_sources(self) -> None:
        (self.control / "forgel.toml").write_text(
            render_project_config(
                "demo",
                qa_runtime="docker",
                model_peak_policy="always",
                per_feature_usd=20.0,
            ),
            encoding="utf-8",
        )
        with patch.dict(os.environ, self.environ, clear=True):
            loaded = load_project_config(self.control)
            self.assertIsNotNone(loaded)
            assert loaded is not None
            self.assertEqual(loaded.qa.runtime, "docker")
            self.assertEqual(loaded.models.peak_policy, "always")
            self.assertEqual(loaded.budget.per_feature_usd, 20.0)
            view = config_store.effective_view(self.home, self.control)
        self.assertIn("qa.runtime = docker (project)", view)
        self.assertIn("daemon.interval = 2 (default)", view)

    def test_invalid_environment_values_are_still_refused(self) -> None:
        for env in (
            {"FORGEL_SANDBOX": "chroot"},
            {"FORGEL_PEAK_POLICY": "sometimes"},
            {"FORGEL_CONTEXT_WINDOW": "10"},
            {"FORGEL_TASK_RETRY_BACKOFF": "1,,5"},
        ):
            with self.subTest(env=env):
                with patch.dict(
                    os.environ, {**self.environ, **env}, clear=True
                ):
                    with self.assertRaises(ValueError):
                        Settings.from_env(self.home)


class StoreRefusalTest(unittest.TestCase):
    """AC-4 and AC-5: anything outside the catalog or invalid is refused."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.control = self.root / "control"
        self.control.mkdir()
        self.environ: dict[str, str] = {}

    def _stored_names(self) -> set[str]:
        import tomllib

        path = self.home / "config.toml"
        if not path.exists():
            return set()
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        names: set[str] = set()
        for section, values in data.items():
            if isinstance(values, dict):
                for name in values:
                    names.add(f"{section}.{name}")
        return names

    def test_an_unknown_setting_is_refused_and_changes_nothing(self) -> None:
        path = settings_store.engine_path(self.home)
        path.write_text(
            "[daemon]\ninterval = 3.0\n", encoding="utf-8"
        )
        before = path.read_bytes()
        with patch.dict(os.environ, self.environ, clear=True):
            for name in (
                "sandbox.nope",
                "FORGEL_NOT_A_SETTING",
                "FORGEL_SANDBOX_MODE",
                "model.api_key_extra",
            ):
                with self.subTest(name=name):
                    with self.assertRaises(
                        settings_store.UnknownSettingError
                    ) as caught:
                        settings_store.set_value(
                            name, "1", home=self.home
                        )
                    self.assertIn("unknown setting", str(caught.exception))
                    self.assertEqual(path.read_bytes(), before)
                    self.assertEqual(
                        settings_store.value(
                            "daemon.interval", home=self.home
                        ),
                        3.0,
                    )

    def test_stored_settings_contain_no_name_outside_the_catalog(self) -> None:
        catalog_engine = {
            setting.key
            for setting in settings_store.catalog()
            if setting.scope == settings_store.ENGINE
        }
        with patch.dict(os.environ, self.environ, clear=True):
            settings_store.set_value(
                "daemon.max_projects", "3", home=self.home
            )
            settings_store.set_value(
                "sandbox.mode", "docker", home=self.home
            )
            with self.assertRaises(settings_store.SettingsError):
                settings_store.set_value(
                    "secret.unknown", "x", home=self.home
                )
        self.assertEqual(
            self._stored_names() - catalog_engine, set()
        )

    def test_an_invalid_value_names_the_setting_and_the_rule(self) -> None:
        path = settings_store.engine_path(self.home)
        path.write_text("[daemon]\nmax_projects = 4\n", encoding="utf-8")
        before = path.read_bytes()
        with patch.dict(os.environ, self.environ, clear=True):
            cases = (
                ("daemon.max_projects", "0", "at least 1"),
                ("sandbox.mode", "chroot", "local, docker"),
                ("models.base_url", "ftp://x", "http://"),
                ("task.qa", "perhaps", "true or false"),
            )
            for key, raw, rule in cases:
                with self.subTest(key=key):
                    with self.assertRaises(
                        settings_store.InvalidSettingError
                    ) as caught:
                        settings_store.set_value(
                            key, raw, home=self.home
                        )
                    message = str(caught.exception)
                    self.assertIn(key, message)
                    self.assertIn(rule, message)
                    self.assertEqual(path.read_bytes(), before)
                    self.assertEqual(
                        settings_store.value(
                            key, home=self.home
                        ),
                        settings_store.resolve(key, home=self.home).value,
                    )
        with patch.dict(os.environ, self.environ, clear=True):
            self.assertEqual(
                settings_store.value(
                    "daemon.max_projects", home=self.home
                ),
                4,
            )


class StorePersistenceTest(unittest.TestCase):
    """AC-6, AC-7, AC-8: stored values, removal and precedence."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.control = self.root / "control"
        self.control.mkdir()
        self.environ: dict[str, str] = {}

    def test_a_stored_value_survives_a_restart(self) -> None:
        with patch.dict(os.environ, self.environ, clear=True):
            settings_store.set_value(
                "sandbox.mode", "docker", home=self.home
            )
            settings_store.set_value(
                "models.context_window", "32768", control=self.control
            )
            settings_store.set_value(
                "qa.runtime", "docker", control=self.control
            )
            settings_store.set_value(
                "model.api_key", "sk-stored-once", home=self.home
            )
        # A new engine process reads the same state.
        with patch.dict(os.environ, self.environ, clear=True):
            settings = Settings.from_env(self.home)
            self.assertEqual(settings.sandbox, "docker")
            self.assertEqual(
                settings_store.value(
                    "models.context_window", control=self.control
                ),
                32768,
            )
            self.assertEqual(
                secrets.get_secret(self.home, "model.api_key", {}),
                "sk-stored-once",
            )
            loaded = load_project_config(self.control)
            assert loaded is not None
            self.assertEqual(loaded.qa.runtime, "docker")
            self.assertEqual(loaded.models.context_window, 32768)

    def test_removing_a_stored_value_returns_its_default(self) -> None:
        with patch.dict(os.environ, self.environ, clear=True):
            settings_store.set_value(
                "daemon.max_projects", "9", home=self.home
            )
            self.assertEqual(
                settings_store.value(
                    "daemon.max_projects", home=self.home
                ),
                9,
            )
            changed = settings_store.unset_value(
                "daemon.max_projects", home=self.home
            )
            self.assertTrue(changed.removed)
            self.assertEqual(
                settings_store.value(
                    "daemon.max_projects", home=self.home
                ),
                4,
            )
            entry = settings_store.entry(
                "daemon.max_projects", home=self.home
            )
            self.assertEqual(entry.source, "default")
            self.assertFalse(entry.stored)

    def test_removing_a_value_that_is_not_stored_changes_nothing(
        self,
    ) -> None:
        with patch.dict(os.environ, self.environ, clear=True):
            outcome = settings_store.unset_value(
                "daemon.max_projects", home=self.home
            )
            self.assertFalse(outcome.changed)
            self.assertFalse(outcome.removed)
            self.assertIn("nothing was stored", outcome.message)
            self.assertIn("daemon.max_projects", outcome.message)
            self.assertFalse(settings_store.engine_path(self.home).exists())

    def test_precedence_is_environment_over_stored_over_default(self) -> None:
        with patch.dict(os.environ, self.environ, clear=True):
            entry = settings_store.entry(
                "daemon.max_projects", home=self.home
            )
            self.assertEqual(entry.value, 4)
            self.assertEqual(entry.source, "default")

            settings_store.set_value(
                "daemon.max_projects", "7", home=self.home
            )
            entry = settings_store.entry(
                "daemon.max_projects", home=self.home
            )
            self.assertEqual(entry.value, 7)
            self.assertEqual(entry.source, "stored")
        with patch.dict(
            os.environ,
            {"FORGEL_CONTEXT_WINDOW": "65536"},
            clear=True,
        ):
            settings_store.set_value(
                "models.context_window", "32768", control=self.control
            )
            entry = settings_store.entry(
                "models.context_window", control=self.control
            )
            self.assertEqual(entry.value, 65536)
            self.assertEqual(entry.source, "environment")
        with patch.dict(
            os.environ, {"FORGEL_CONTEXT_WINDOW": ""}, clear=True
        ):
            entry = settings_store.entry(
                "models.context_window", control=self.control
            )
            self.assertEqual(entry.value, 32768)
            self.assertEqual(entry.source, "stored")
        with patch.dict(os.environ, self.environ, clear=True):
            empty = self.root / "other"
            empty.mkdir()
            entry = settings_store.entry(
                "models.context_window", control=empty
            )
            self.assertEqual(entry.value, 1_000_000)
            self.assertEqual(entry.source, "default")

    def test_a_project_value_affects_only_its_own_project(self) -> None:
        other = self.root / "other"
        other.mkdir()
        with patch.dict(os.environ, self.environ, clear=True):
            settings_store.set_value(
                "qa.runtime", "local", control=self.control
            )
            self.assertEqual(
                settings_store.value("qa.runtime", control=self.control),
                "local",
            )
            self.assertEqual(
                settings_store.value("qa.runtime", control=other), "auto"
            )

    def test_an_engine_wide_value_affects_the_whole_engine(self) -> None:
        with patch.dict(os.environ, self.environ, clear=True):
            settings_store.set_value(
                "models.base_url",
                "https://model.example.test/v1",
                home=self.home,
            )
            built = model.build_model_client(
                self.home,
                {"FORGEL_MODEL_API_KEY": "sk-test"},
                watch=False,
            )
        assert built is not None
        self.assertEqual(
            built.config.base_url, "https://model.example.test/v1"
        )


class SourceVisibilityTest(unittest.TestCase):
    """AC-9: an environment override is explained, never silently ignored."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.control = self.root / "control"
        self.control.mkdir()

    def test_an_environment_override_names_the_stored_value_beneath(self) -> None:
        env = {"FORGEL_SANDBOX": "docker"}
        with patch.dict(os.environ, env, clear=True):
            settings_store.set_value(
                "sandbox.mode", "local", home=self.home
            )
            entry = settings_store.entry("sandbox.mode", home=self.home)
            self.assertEqual(entry.value, "docker")
            self.assertEqual(entry.source, "environment")
            self.assertTrue(entry.stored)
            self.assertTrue(entry.override)
            outcome = settings_store.set_value(
                "sandbox.mode", "local", home=self.home
            )
        self.assertTrue(outcome.entry.override)
        self.assertIn("environment value overrides", outcome.message)

    def test_listing_reports_every_source(self) -> None:
        env = {"FORGEL_SANDBOX": "docker"}
        with patch.dict(os.environ, env, clear=True):
            settings_store.set_value(
                "daemon.max_projects", "6", home=self.home
            )
            settings_store.set_value(
                "qa.runtime", "docker", control=self.control
            )
            entries = {
                entry.key: entry
                for entry in settings_store.list_entries(
                    home=self.home, control=self.control
                )
            }
        self.assertEqual(entries["sandbox.mode"].source, "environment")
        self.assertEqual(entries["daemon.max_projects"].source, "stored")
        self.assertEqual(entries["qa.runtime"].source, "stored")
        self.assertEqual(entries["daemon.interval"].source, "default")


class ApplyMarkerTest(unittest.TestCase):
    """AC-10: immediate settings apply now, restart settings say so."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.environ: dict[str, str] = {}

    def test_an_immediate_setting_changes_the_engine_without_a_restart(
        self,
    ) -> None:
        with patch.dict(os.environ, self.environ, clear=True):
            running = Settings.from_env(self.home)
            settings_store.set_value(
                "daemon.max_projects", "2", home=self.home
            )
            settings_store.set_value(
                "models.base_url",
                "https://changed.example.test/v1",
                home=self.home,
            )
            settings_store.set_value(
                "model.api_key", "sk-new-value", home=self.home
            )
            outcome = settings_store.set_value(
                "daemon.max_projects", "3", home=self.home
            )
            self.assertFalse(outcome.entry.restart)
            self.assertNotIn("restart", outcome.message)
            self.assertEqual(daemon_config.max_projects(self.home), 3)
            built = model.build_model_client(
                self.home, self.environ, watch=False
            )
        self.assertEqual(running.sandbox, "local")
        assert built is not None
        self.assertEqual(
            built.config.base_url, "https://changed.example.test/v1"
        )
        self.assertEqual(built.config.api_key, "sk-new-value")

    def test_a_restart_setting_says_so_and_the_running_engine_keeps_its_value(
        self,
    ) -> None:
        with patch.dict(os.environ, self.environ, clear=True):
            running = Settings.from_env(self.home)
            self.assertEqual(running.sandbox, "local")
            outcome = settings_store.set_value(
                "sandbox.mode", "docker", home=self.home
            )
            self.assertTrue(outcome.entry.restart)
            self.assertIn("restart", outcome.message)
            # The running engine keeps its value until it restarts.
            self.assertEqual(running.sandbox, "local")
            restarted = Settings.from_env(self.home)
        self.assertEqual(restarted.sandbox, "docker")

    def test_the_restart_marker_matches_what_the_readers_re_read(self) -> None:
        immediate = (
            "daemon.interval",
            "daemon.max_projects",
            "models.base_url",
            "models.mode",
            "models.retries",
            "runtime.tokenizer",
            "watchdog.after_seconds",
            "github.api_base",
            "model.api_key",
            "qa.runtime",
            "models.default",
            "e2e.enabled",
        )
        restart = (
            "daemon.network_access",
            "daemon.heartbeat_seconds",
            "sandbox.mode",
            "task.qa",
            "task.review",
            "runtime.timezone",
            "models.peak_hours",
            "models.input_price",
            "product.agent",
        )
        for key in immediate:
            with self.subTest(key=key):
                self.assertFalse(settings_store.find(key).restart)
        for key in restart:
            with self.subTest(key=key):
                self.assertTrue(settings_store.find(key).restart)


class AliasAddressingTest(unittest.TestCase):
    """AC-11: an alias and the canonical name are one setting."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()

    def test_reading_through_an_alias_yields_the_same_setting(self) -> None:
        with patch.dict(
            os.environ, {"FORGEL_SANDBOX": "docker"}, clear=True
        ):
            canonical = settings_store.entry(
                "sandbox.mode", home=self.home
            )
            alias = settings_store.entry("FORGEL_SANDBOX", home=self.home)
        self.assertEqual(alias, canonical)
        self.assertEqual(alias.key, "sandbox.mode")
        self.assertEqual(alias.value, "docker")
        self.assertEqual(alias.source, "environment")

    def test_writing_through_an_alias_stores_the_canonical_setting(
        self,
    ) -> None:
        with patch.dict(os.environ, {}, clear=True):
            outcome = settings_store.set_value(
                "FORGEL_DAEMON_HEARTBEAT", "120", home=self.home
            )
            self.assertEqual(outcome.entry.key, "daemon.heartbeat_seconds")
            canonical = settings_store.entry(
                "daemon.heartbeat_seconds", home=self.home
            )
            alias = settings_store.entry(
                "FORGEL_DAEMON_HEARTBEAT", home=self.home
            )
        self.assertEqual(canonical.value, 120.0)
        self.assertEqual(alias, canonical)
        self.assertEqual(alias.source, "stored")

    def test_every_alias_resolves_to_its_own_setting(self) -> None:
        for setting in settings_store.catalog():
            for alias in setting.aliases:
                with self.subTest(alias=alias):
                    self.assertIs(
                        settings_store.find(alias),
                        settings_store.find(setting.key),
                    )


class SecretViewTest(unittest.TestCase):
    """AC-12, AC-13, AC-14: secrets are masked, never echoed or stored elsewhere."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.secret = "sk-very-secret-value-12345"

    def test_no_view_or_message_contains_the_secret_value(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            stored = settings_store.set_value(
                "model.api_key", self.secret, home=self.home
            )
            read = settings_store.entry("model.api_key", home=self.home)
            listing = settings_store.list_entries(home=self.home)
            masked = settings_store.entry("model.api_key", home=self.home)
            removed = settings_store.unset_value(
                "model.api_key", home=self.home
            )
        payload = json.dumps(
            {
                "stored": stored.as_dict(),
                "read": read.as_dict(),
                "listing": [item.as_dict() for item in listing],
                "removed": removed.as_dict(),
            }
        )
        self.assertNotIn(self.secret, payload)
        self.assertEqual(read.value, settings_store.MASK)
        self.assertEqual(masked.value, settings_store.MASK)
        self.assertEqual(read.source, "stored")
        self.assertTrue(read.secret)
        for entry in listing:
            if entry.secret:
                self.assertIn(entry.value, (settings_store.MASK, None))
                self.assertNotIn(self.secret, str(entry))
        self.assertTrue(stored.changed)
        self.assertNotIn(self.secret, stored.message)
        self.assertTrue(removed.removed)
        self.assertNotIn(self.secret, removed.message)
        self.assertNotIn(
            self.secret, (self.home / "config.toml").read_text(encoding="utf-8")
            if (self.home / "config.toml").exists()
            else ""
        )

    def test_a_secret_lives_in_the_engine_secret_store(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            settings_store.set_value(
                "model.api_key", self.secret, home=self.home
            )
        self.assertFalse((self.home / "config.toml").exists())
        secrets_file = self.home / "secrets.toml"
        self.assertTrue(secrets_file.exists())
        self.assertEqual(secrets_file.stat().st_mode & 0o777, 0o600)
        self.assertEqual(
            secrets.get_secret(self.home, "model.api_key", {}), self.secret
        )
        self.assertNotIn(self.secret, str(self._listing_text()))

    def _listing_text(self) -> str:
        with patch.dict(os.environ, {}, clear=True):
            return json.dumps(
                [
                    entry.as_dict()
                    for entry in settings_store.list_entries(
                        home=self.home
                    )
                ]
            )

    def test_an_environment_secret_overrides_the_stored_one_masked(
        self,
    ) -> None:
        with patch.dict(os.environ, {}, clear=True):
            settings_store.set_value(
                "model.api_key", self.secret, home=self.home
            )
        with patch.dict(
            os.environ,
            {"FORGEL_MODEL_API_KEY": "sk-from-environment"},
            clear=True,
        ):
            entry = settings_store.entry("model.api_key", home=self.home)
        self.assertEqual(entry.value, settings_store.MASK)
        self.assertEqual(entry.source, "environment")
        self.assertTrue(entry.stored)
        self.assertTrue(entry.override)
        self.assertNotIn("sk-from-environment", json.dumps(entry.as_dict()))

    def test_secret_status_reports_presence_and_source_only(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            settings_store.set_value(
                "model.api_key", self.secret, home=self.home
            )
            status = secrets.secret_status(self.home, {})
        self.assertEqual(status["model.api_key"], "file")
        self.assertEqual(status["github.token"], "missing")

    def test_an_empty_or_multiline_secret_is_refused(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            for value in ("", "   ", "line1\nline2", "line1\r\nline2"):
                with self.subTest(value=value):
                    with self.assertRaises(
                        settings_store.SettingsError
                    ) as caught:
                        settings_store.set_value(
                            "model.api_key", value, home=self.home
                        )
                    self.assertIn("model.api_key", str(caught.exception))
                    if value.strip():
                        self.assertNotIn("line2", str(caught.exception))
        self.assertFalse((self.home / "secrets.toml").exists())

    def test_removing_a_stored_secret_returns_to_environment_or_unset(
        self,
    ) -> None:
        with patch.dict(os.environ, {}, clear=True):
            settings_store.set_value(
                "github.token", "ghp_stored", home=self.home
            )
            settings_store.unset_value("github.token", home=self.home)
            entry = settings_store.entry("github.token", home=self.home)
        self.assertTrue(entry.secret)
        self.assertIsNone(entry.value)
        self.assertEqual(entry.source, "none")
        self.assertEqual(secrets.get_secret(self.home, "github.token", {}), "")
        with patch.dict(
            os.environ,
            {"GITHUB_TOKEN": "ghp_from_env"},
            clear=True,
        ):
            entry = settings_store.entry("github.token", home=self.home)
            self.assertEqual(entry.value, settings_store.MASK)
            self.assertEqual(entry.source, "environment")
            self.assertEqual(
                secrets.get_secret(
                    self.home,
                    "github.token",
                    {"GITHUB_TOKEN": "ghp_from_env"},
                ),
                "ghp_from_env",
            )

    def test_a_refused_value_never_repeats_the_secret(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(settings_store.SettingsError) as caught:
                settings_store.set_value(
                    "model.api_key",
                    "sk-broken\nsecond-line-value",
                    home=self.home,
                )
        self.assertNotIn("sk-broken", str(caught.exception))
        self.assertNotIn("second-line-value", str(caught.exception))


class WorkerThreadResolutionTest(unittest.TestCase):
    """AC-2 and AC-10: stored values apply during the engine's real work."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.explicit = self.root / "explicit"
        self.explicit.mkdir()
        for key, raw in (
            ("watchdog.after_seconds", "45"),
            ("watchdog.interval_seconds", "50"),
            ("watchdog.no_verdict_checks", "3"),
            ("watchdog.sample_seconds", "12"),
            ("watchdog.samples", "7"),
            ("runtime.tokenizer", "heuristic"),
            ("runtime.research_provider", "deepseek"),
            ("models.mode", "script"),
            ("github.api_base", "https://process.example.test"),
            ("github.org", "process-owner"),
        ):
            settings_store.set_value(key, raw, home=self.home)
        settings_store.set_value(
            "model.api_key", "sk-process-value", home=self.home
        )
        for key, raw in (
            ("runtime.research_provider", "deepseek"),
            ("models.mode", "auto"),
            ("github.api_base", "https://explicit.example.test"),
            ("github.org", "explicit-owner"),
        ):
            settings_store.set_value(key, raw, home=self.explicit)
        settings_store.set_value(
            "model.api_key", "sk-explicit-value", home=self.explicit
        )

    def _in_worker(self, func):
        outcome: dict[str, object] = {}

        def run() -> None:
            try:
                outcome["value"] = func()
            except BaseException as exc:  # noqa: BLE001 - report in the test
                outcome["error"] = exc

        thread = threading.Thread(target=run)
        thread.start()
        thread.join(10)
        self.assertFalse(thread.is_alive())
        if "error" in outcome:
            raise outcome["error"]  # type: ignore[misc]
        return outcome.get("value")

    def _observe_process_home(self) -> dict[str, object]:
        observer = watchdog.ProcessObserver(os.getpid())
        client = types.SimpleNamespace(
            config=types.SimpleNamespace(base_url="", api_key="")
        )
        provider = web_tools.provider_for(
            types.SimpleNamespace(home=self.home), "generic-model", client
        )
        return {
            "after": watchdog.after_seconds(),
            "interval": watchdog.interval_seconds(),
            "no_verdict": watchdog.no_verdict_checks(),
            "sample": observer.interval,
            "samples": observer.history.maxlen,
            "heuristic": tokens._force_heuristic(),
            "research": type(provider).__name__,
            "local": model.answers_supplied_locally(None, environ={}),
            "api_base": GithubAuth(self.home, environ={}).api_base,
            "owner": adopt._resolve_owner(
                None,
                None,
                types.SimpleNamespace(kind="pat"),
                "",
                "",
                home=self.home,
            ),
        }

    def test_stored_engine_wide_values_resolve_in_worker_threads(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            with settings_store.use_home(self.home):
                observed = self._in_worker(self._observe_process_home)
        self.assertEqual(observed["after"], 45.0)
        self.assertEqual(observed["interval"], 50.0)
        self.assertEqual(observed["no_verdict"], 3)
        self.assertEqual(observed["sample"], 12.0)
        self.assertEqual(observed["samples"], 7)
        self.assertTrue(observed["heuristic"])
        self.assertEqual(observed["research"], "DeepSeekProvider")
        self.assertTrue(observed["local"])
        self.assertEqual(
            observed["api_base"], "https://process.example.test"
        )
        self.assertEqual(observed["owner"], "process-owner")

    def test_readers_with_a_home_use_their_own_home(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            with settings_store.use_home(self.home):
                api_base = GithubAuth(self.explicit, environ={}).api_base
                client = types.SimpleNamespace(
                    config=types.SimpleNamespace(base_url="", api_key="")
                )
                provider = web_tools.provider_for(
                    types.SimpleNamespace(home=self.explicit),
                    "generic-model",
                    client,
                )
                owner = adopt._resolve_owner(
                    None,
                    None,
                    types.SimpleNamespace(kind="pat"),
                    "",
                    "",
                    home=self.explicit,
                )
        self.assertEqual(api_base, "https://explicit.example.test")
        self.assertIsInstance(provider, web_tools.DeepSeekProvider)
        self.assertEqual(owner, "explicit-owner")

    def test_an_unbound_process_reads_the_configured_engine_home(self) -> None:
        with patch.dict(
            os.environ, {"FORGEL_HOME": str(self.home)}, clear=True
        ):
            with settings_store.use_home(None):
                observed = self._in_worker(
                    lambda: (
                        str(settings_store.current_home()),
                        watchdog.after_seconds(),
                    )
                )
        self.assertEqual(observed[0], str(self.home.resolve()))
        self.assertEqual(observed[1], 45.0)


class ModelEnvironmentToleranceTest(unittest.TestCase):
    """AC-15: existing model environment values keep their reading."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name) / "home"
        self.home.mkdir()
        self.base = {
            "FORGEL_MODEL_API_KEY": "sk-test",
            "FORGEL_MODEL_BASE_URL": "https://api.example.test/v1",
        }

    def _client(self, extra: dict[str, str]):
        return model.build_model_client(
            self.home, {**self.base, **extra}, watch=False
        )

    def test_an_unrecognised_mode_is_read_as_auto(self) -> None:
        built = self._client({"FORGEL_MODEL_MODE": "mystery"})
        self.assertIsNotNone(built)
        assert built is not None
        self.assertIsInstance(built, model.OpenAICompatibleClient)
        self.assertFalse(
            model.answers_supplied_locally(
                None, {"FORGEL_MODEL_MODE": "mystery"}
            )
        )

    def test_out_of_range_or_malformed_retries_keep_their_reading(self) -> None:
        for raw, expected in (("99", 10), ("-3", 0), ("abc", 5)):
            with self.subTest(raw=raw):
                built = self._client({"FORGEL_MODEL_RETRIES": raw})
                assert built is not None
                self.assertEqual(built.config.retries, expected)

    def test_malformed_or_negative_backoff_items_are_skipped(self) -> None:
        built = self._client(
            {"FORGEL_MODEL_RETRY_BACKOFF": "1,abc,-2,4"}
        )
        assert built is not None
        self.assertEqual(built.config.retry_backoff, (1.0, 4.0))
        only_bad = self._client(
            {"FORGEL_MODEL_RETRY_BACKOFF": "abc,-1"}
        )
        assert only_bad is not None
        self.assertEqual(only_bad.config.retry_backoff, (1.0,))


if __name__ == "__main__":
    unittest.main()
