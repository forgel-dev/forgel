"""The daemon API runtime settings operations.

These checks drive a real running daemon through the versioned daemon contract:
the four runtime settings operations list, read, store and remove settings of
the engine's settings catalog with the same structured results and structured
errors as every other client operation, both locally and under the remote
access the owner grants. The engine's catalog stays the single owner of
validation, precedence, restart flags and secret storage; secret content never
appears in any result, error, record or log.
"""

from __future__ import annotations

import contextlib
import json
import os
import tempfile
import threading
import time
import unittest
from pathlib import Path
from typing import Any, Iterator
from unittest import mock

from forgel import (
    access_tokens,
    daemon as daemon_module,
    daemon_api,
    daemon_config,
    daemon_http,
    forwarding,
    preemption,
    settings as settings_store,
)
from forgel.config import Settings
from forgel.daemon import run_daemon
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.projects import create_project
from forgel.session import set_session_project
from tests import http_support

REPO_ROOT = Path(__file__).resolve().parents[1]
REMOTE_ADDRESS = "203.0.113.9"

SETTING_FIELDS = {
    "key",
    "kind",
    "validation",
    "scope",
    "description",
    "secret",
    "restart",
    "aliases",
    "default",
    "has_default",
    "value",
    "source",
    "stored",
    "override",
    "stored_value",
    "present",
}


def _settings(home: Path) -> Settings:
    return Settings(
        home=home,
        registry_path=REPO_ROOT / "registry" / "recipes.json",
        templates_path=REPO_ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=REPO_ROOT / "jurisdiction",
        qa_runtime="local",
        peak_policy="always",
    )


def _request(
    operation: str,
    params: dict[str, Any] | None = None,
    context: dict[str, Any] | None = None,
    api_version: int = daemon_api.API_VERSION,
) -> dict[str, Any]:
    frame: dict[str, Any] = {
        "api_version": api_version,
        "type": "request",
        "operation": operation,
    }
    if params is not None:
        frame["params"] = params
    if context is not None:
        frame["context"] = context
    return frame


def _bounded_exchange(
    home: Path,
    frame: dict[str, Any],
    *,
    headers: dict[str, str] | None = None,
    timeout: float = 30.0,
) -> tuple[dict[str, Any] | None, list[dict[str, Any]], int]:
    connection = http_support.open_operation(
        home, frame, headers=headers, timeout=timeout
    )
    try:
        reader = daemon_http.HttpResponseReader(connection)
        if reader.status != 200:
            body = reader.read_body()
            try:
                payload = json.loads(body.decode("utf-8"))
            except (UnicodeDecodeError, ValueError):
                payload = None
            return (
                payload if isinstance(payload, dict) else None,
                [],
                int(reader.status),
            )
        frames: list[dict[str, Any]] = []
        result: dict[str, Any] | None = None
        while True:
            line = reader.read_line()
            if line is None:
                break
            if not line.strip():
                continue
            reply = json.loads(line.decode("utf-8"))
            frames.append(reply)
            if reply.get("type") == "result":
                result = reply
                break
        return result, frames, int(reader.status)
    finally:
        connection.close()


@contextlib.contextmanager
def _running_daemon(home: Path) -> Iterator[tuple[Path, list[str]]]:
    """A real daemon loop serving requests; its log lines are collected."""

    settings = _settings(home)
    stop = threading.Event()
    errors: list[BaseException] = []
    log_lines: list[str] = []

    def log(message: str) -> None:
        log_lines.append(str(message))

    def run_once(
        _settings: Settings,
        _ledger: Ledger,
        _log: Any,
        _client: Any = None,
    ) -> list[Any]:
        if stop.is_set():
            raise daemon_module._DaemonStopped()
        return []

    def loop() -> None:
        ledger = Ledger(settings.db_path)
        try:
            run_daemon(
                settings,
                ledger,
                interval=0.03,
                log=log,
                client=None,
            )
        except BaseException as exc:  # noqa: BLE001 - surfaced by the check
            errors.append(exc)
        finally:
            ledger.close()

    with mock.patch("forgel.daemon.run_once", side_effect=run_once):
        thread = threading.Thread(
            target=loop, name="forgel-daemon-api-settings", daemon=True
        )
        thread.start()
        path = forwarding.endpoint_record_path(home)
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            path = forwarding.endpoint_record_path(home)
            if path.exists():
                break
            time.sleep(0.02)
        try:
            if not path.exists():
                raise AssertionError("the daemon did not open its endpoint")
            yield path, log_lines
        finally:
            stop.set()
            thread.join(20)
    if errors:
        raise errors[0]


class _SettingsDaemonCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.work = self.root / "work"
        for path in (self.home, self.work):
            path.mkdir(parents=True, exist_ok=True)
        self.settings = _settings(self.home)
        ledger = Ledger(self.settings.db_path)
        try:
            self.project = create_project(
                self.settings, ledger, "demo", "A demo project."
            )
            self.other = create_project(
                self.settings, ledger, "other", "Another project."
            )
        finally:
            ledger.close()
        self.control = self._control(self.project)
        self.other_control = self._control(self.other)

    def _control(self, project_id: str) -> Path:
        ledger = Ledger(self.home / "ledger.sqlite3")
        try:
            project = ledger.get_project(project_id)
        finally:
            ledger.close()
        assert project is not None
        return ProjectLayout.detect(str(project["workspace"])).control

    def _call(
        self,
        path: Path,
        operation: str,
        params: dict[str, Any] | None = None,
        *,
        env: dict[str, str] | None = None,
        api_version: int = daemon_api.API_VERSION,
        headers: dict[str, str] | None = None,
    ) -> tuple[dict[str, Any], list[dict[str, Any]]]:
        context = {
            "cwd": str(self.work),
            "env": {} if env is None else dict(env),
            "surface": "json",
            "stdin": {"present": False},
        }
        result, frames, status = _bounded_exchange(
            path,
            _request(operation, params, context, api_version),
            headers=headers,
        )
        self.assertEqual(status, 200, (status, result))
        self.assertIsNotNone(result, frames)
        assert result is not None
        return result, frames

    def _payload(
        self,
        path: Path,
        operation: str,
        params: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]:
        result, _frames = self._call(path, operation, params, **kwargs)
        self.assertTrue(result["ok"], result)
        self.assertEqual(result["api_version"], daemon_api.API_VERSION)
        self.assertEqual(result["type"], "result")
        self.assertEqual(result["operation"], operation)
        self.assertEqual(result["exit_code"], 0)
        self.assertNotIn("error", result)
        payload = result["result"]
        self.assertTrue(payload["ok"], payload)
        self.assertEqual(payload["error"], "")
        return payload

    def _refusal(
        self,
        path: Path,
        operation: str,
        params: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]:
        result, frames = self._call(path, operation, params, **kwargs)
        self.assertFalse(result["ok"], result)
        self.assertEqual(result["api_version"], daemon_api.API_VERSION)
        self.assertIn(result["operation"], ("", operation))
        self.assertEqual(result["exit_code"], 1)
        error = result["error"]
        self.assertEqual(error["code"], "invalid_params", error)
        self.assertTrue(error["message"], error)
        return error


class SettingsOperationsTest(_SettingsDaemonCase):
    def test_the_four_operations_answer_with_the_contract_version(self) -> None:
        with _running_daemon(self.home) as (path, _log):
            listing = self._payload(path, "settings-list")
            self.assertEqual(listing["kind"], "settings")
            self.assertEqual(
                [item["key"] for item in listing["settings"]],
                [setting.key for setting in settings_store.catalog()],
            )
            for item in listing["settings"]:
                self.assertEqual(set(item), SETTING_FIELDS, item["key"])
                self.assertIn(item["scope"], {"engine", "project", "secret"})
                self.assertTrue(item["validation"])
                self.assertTrue(item["description"])
                self.assertIsInstance(item["aliases"], list)

            reading = self._payload(
                path, "settings-get", {"key": "daemon.max_projects"}
            )
            self.assertEqual(reading["kind"], "setting")
            by_key = {item["key"]: item for item in listing["settings"]}
            self.assertEqual(
                reading["setting"], by_key["daemon.max_projects"]
            )

            stored = self._payload(
                path,
                "settings-set",
                {"key": "daemon.max_projects", "value": "7"},
            )
            self.assertEqual(stored["kind"], "setting")
            self.assertTrue(stored["changed"])
            self.assertFalse(stored["removed"])
            self.assertFalse(stored["restart_required"])
            self.assertEqual(stored["setting"]["value"], 7)
            self.assertEqual(stored["setting"]["source"], "stored")
            again = self._payload(
                path, "settings-get", {"key": "daemon.max_projects"}
            )
            self.assertEqual(again["setting"]["value"], 7)
            self.assertEqual(again["setting"]["source"], "stored")

            removed = self._payload(
                path, "settings-unset", {"key": "daemon.max_projects"}
            )
            self.assertEqual(removed["kind"], "setting")
            self.assertTrue(removed["changed"])
            self.assertTrue(removed["removed"])
            self.assertFalse(removed["restart_required"])
            self.assertEqual(removed["setting"]["value"], 4)
            self.assertEqual(removed["setting"]["source"], "default")

            noop = self._payload(
                path, "settings-unset", {"key": "daemon.max_projects"}
            )
            self.assertFalse(noop["changed"])
            self.assertFalse(noop["removed"])
            self.assertEqual(noop["setting"]["value"], 4)
            self.assertEqual(noop["setting"]["source"], "default")

    def test_the_catalog_lists_no_test_only_or_bootstrap_setting(self) -> None:
        with _running_daemon(self.home) as (path, _log):
            listing = self._payload(path, "settings-list")
        keys = {item["key"] for item in listing["settings"]}
        names = {
            name.upper()
            for item in listing["settings"]
            for name in (item["key"], *item["aliases"])
        }
        for forbidden in (
            "FORGEL_HOME",
            "FORGEL_REGISTRY",
            "FORGEL_JURISDICTIONS",
            "FORGEL_TEST_EVENT",
            "FORGEL_RUNNER_EVENT",
            "FORGEL_SCENARIO_START",
            "FORGEL_SCENARIO_FINISH",
            "FORGEL_E2E_CALLS_LOG",
            "FORGEL_RUN_REPORT",
        ):
            self.assertNotIn(forbidden, names)
            self.assertNotIn(forbidden, keys)
        self.assertNotIn("daemon.address", keys)
        self.assertNotIn("daemon.token", keys)

    def test_an_incompatible_contract_version_is_refused_and_changes_nothing(
        self,
    ) -> None:
        with _running_daemon(self.home) as (path, _log):
            refused, _frames = self._call(
                path, "settings-set", {"key": "daemon.max_projects", "value": "9"},
                api_version=2,
            )
            self.assertFalse(refused["ok"])
            self.assertEqual(refused["error"]["code"], "version_mismatch")
            self.assertEqual(refused["error"]["client_version"], 2)
            self.assertEqual(refused["error"]["supported_versions"], [1])
            reading = self._payload(
                path, "settings-get", {"key": "daemon.max_projects"}
            )
            self.assertEqual(reading["setting"]["value"], 4)
            self.assertEqual(reading["setting"]["source"], "default")
            self.assertFalse(reading["setting"]["stored"])

    def test_unknown_settings_and_override_names_are_refused_and_change_nothing(
        self,
    ) -> None:
        with _running_daemon(self.home) as (path, _log):
            before = settings_store.engine_path(self.home).read_bytes() if (
                settings_store.engine_path(self.home).exists()
            ) else None

            missing = self._refusal(
                path, "settings-get", {"key": "no.such.setting"}
            )
            self.assertEqual(missing["setting"], "no.such.setting")
            self.assertEqual(missing["reason"], "unknown_setting")

            bootstrap = self._refusal(
                path, "settings-get", {"key": "FORGEL_HOME"}
            )
            self.assertEqual(bootstrap["setting"], "FORGEL_HOME")
            self.assertEqual(bootstrap["reason"], "unknown_setting")

            arbitrary = self._refusal(
                path,
                "settings-set",
                {"key": "TELEPORT_MODE", "value": "on"},
            )
            self.assertEqual(arbitrary["setting"], "TELEPORT_MODE")
            self.assertEqual(arbitrary["reason"], "unknown_setting")

            override = self._refusal(
                path,
                "settings-set",
                {"key": "FORGEL_SANDBOX", "value": "docker"},
            )
            self.assertEqual(override["setting"], "FORGEL_SANDBOX")
            self.assertEqual(override["reason"], "override_name")
            self.assertIn("sandbox.mode", override["message"])

            removed = self._refusal(
                path, "settings-unset", {"key": "FORGEL_SANDBOX"}
            )
            self.assertEqual(removed["reason"], "override_name")

            reading = self._payload(path, "settings-get", {"key": "sandbox.mode"})
            self.assertEqual(reading["setting"]["value"], "local")
            self.assertEqual(reading["setting"]["source"], "default")
            self.assertFalse(reading["setting"]["stored"])
            after = settings_store.engine_path(self.home).read_bytes() if (
                settings_store.engine_path(self.home).exists()
            ) else None
            self.assertEqual(after, before)

    def test_a_value_failing_validation_is_refused_and_changes_nothing(
        self,
    ) -> None:
        with _running_daemon(self.home) as (path, _log):
            self._payload(
                path,
                "settings-set",
                {"key": "daemon.max_projects", "value": "7"},
            )
            before = settings_store.engine_path(self.home).read_bytes()
            refused = self._refusal(
                path,
                "settings-set",
                {"key": "daemon.max_projects", "value": "many"},
            )
            self.assertEqual(refused["setting"], "daemon.max_projects")
            self.assertEqual(refused["reason"], "invalid_value")
            self.assertIn("daemon.max_projects", refused["message"])
            self.assertIn("whole number", refused["message"])
            self.assertNotIn("many", refused["message"])
            self.assertEqual(
                settings_store.engine_path(self.home).read_bytes(), before
            )
            reading = self._payload(
                path, "settings-get", {"key": "daemon.max_projects"}
            )
            self.assertEqual(reading["setting"]["value"], 7)
            self.assertEqual(reading["setting"]["source"], "stored")

    def test_missing_and_unknown_parameters_are_refused(self) -> None:
        with _running_daemon(self.home) as (path, _log):
            missing_key = self._refusal(path, "settings-get", {})
            self.assertEqual(missing_key["parameter"], "key")
            missing_value = self._refusal(
                path, "settings-set", {"key": "daemon.max_projects"}
            )
            self.assertEqual(missing_value["parameter"], "value")
            unknown = self._refusal(
                path,
                "settings-list",
                {"bogus": "value"},
            )
            self.assertEqual(unknown["code"], "invalid_params")
            wrong_type = self._refusal(
                path,
                "settings-set",
                {"key": "daemon.max_projects", "value": 5},
            )
            self.assertIn("must be a string", wrong_type["message"])

    def test_an_environment_override_is_the_source_with_the_stored_value_beneath(
        self,
    ) -> None:
        with _running_daemon(self.home) as (path, _log):
            self._payload(
                path,
                "settings-set",
                {"key": "sandbox.mode", "value": "docker"},
            )
            env = {"FORGEL_SANDBOX": "local"}
            listing = self._payload(path, "settings-list", env=env)
            item = {
                entry["key"]: entry for entry in listing["settings"]
            }["sandbox.mode"]
            self.assertEqual(item["value"], "local")
            self.assertEqual(item["source"], "environment")
            self.assertTrue(item["stored"])
            self.assertTrue(item["override"])
            self.assertEqual(item["stored_value"], "docker")

            reading = self._payload(
                path, "settings-get", {"key": "sandbox.mode"}, env=env
            )
            self.assertEqual(reading["setting"], item)

            removed = self._payload(
                path, "settings-unset", {"key": "sandbox.mode"}, env=env
            )
            self.assertTrue(removed["removed"])
            self.assertEqual(removed["setting"]["value"], "local")
            self.assertEqual(removed["setting"]["source"], "environment")
            self.assertFalse(removed["setting"]["stored"])

            fallback = self._payload(
                path, "settings-unset", {"key": "sandbox.mode"}
            )
            self.assertFalse(fallback["removed"])
            self.assertFalse(fallback["changed"])
            self.assertEqual(fallback["setting"]["value"], "local")
            self.assertEqual(fallback["setting"]["source"], "default")

    def test_a_restart_requiring_setting_says_so_and_an_immediate_one_does_not(
        self,
    ) -> None:
        with _running_daemon(self.home) as (path, _log):
            restarting = self._payload(
                path,
                "settings-set",
                {"key": "sandbox.mode", "value": "docker"},
            )
            self.assertTrue(restarting["restart_required"])
            self.assertIn("restart", restarting["text"].lower())
            self.assertTrue(restarting["setting"]["restart"])
            self.assertEqual(restarting["setting"]["value"], "docker")
            self.assertEqual(restarting["setting"]["source"], "stored")

            immediate = self._payload(
                path,
                "settings-set",
                {"key": "daemon.max_projects", "value": "6"},
            )
            self.assertFalse(immediate["restart_required"])
            self.assertNotIn("restart", immediate["text"].lower())
            self.assertEqual(immediate["setting"]["value"], 6)
            self.assertEqual(immediate["setting"]["source"], "stored")

            removed = self._payload(
                path, "settings-unset", {"key": "sandbox.mode"}
            )
            self.assertTrue(removed["restart_required"])
            self.assertIn("restart", removed["text"].lower())

    def test_a_project_scoped_setting_uses_the_named_or_session_project(
        self,
    ) -> None:
        ledger = Ledger(self.home / "ledger.sqlite3")
        try:
            set_session_project(ledger, "alpha", self.project)
        finally:
            ledger.close()
        with _running_daemon(self.home) as (path, _log):
            without = self._payload(path, "settings-list")
            default_item = {
                entry["key"]: entry for entry in without["settings"]
            }["qa.runtime"]
            self.assertEqual(default_item["value"], "auto")
            self.assertEqual(default_item["source"], "default")
            self.assertIsNone(without["project"])

            unknown_project = self._refusal(
                path, "settings-list", {"project": "no-such-project"}
            )
            self.assertEqual(unknown_project["parameter"], "project")
            self.assertEqual(unknown_project["reason"], "unknown_project")

            refused = self._refusal(
                path,
                "settings-set",
                {"key": "qa.runtime", "value": "local"},
            )
            self.assertEqual(refused["setting"], "qa.runtime")
            self.assertEqual(refused["reason"], "no_project")

            named = self._payload(
                path,
                "settings-set",
                {"key": "qa.runtime", "value": "local", "project": self.project},
            )
            self.assertEqual(named["project"]["id"], self.project)
            self.assertEqual(named["setting"]["value"], "local")
            self.assertEqual(named["setting"]["source"], "stored")

            reading = self._payload(
                path,
                "settings-get",
                {"key": "qa.runtime", "project": self.project},
            )
            self.assertEqual(reading["setting"]["value"], "local")
            self.assertEqual(reading["setting"]["source"], "stored")

            session_reading = self._payload(
                path,
                "settings-get",
                {"key": "qa.runtime", "session": "alpha"},
            )
            self.assertEqual(session_reading["setting"]["value"], "local")
            self.assertEqual(session_reading["setting"]["source"], "stored")

            other_reading = self._payload(
                path,
                "settings-get",
                {"key": "qa.runtime", "project": self.other},
            )
            self.assertEqual(other_reading["setting"]["value"], "auto")
            self.assertEqual(other_reading["setting"]["source"], "default")

            listing = self._payload(
                path, "settings-list", {"project": self.project}
            )
            self.assertEqual(
                {
                    entry["key"]: entry for entry in listing["settings"]
                }["qa.runtime"]["value"],
                "local",
            )
            self.assertTrue((self.control / "forgel.toml").exists())

            session_store = self._payload(
                path,
                "settings-set",
                {"key": "qa.runtime", "value": "docker", "session": "alpha"},
            )
            self.assertEqual(session_store["setting"]["value"], "docker")
            self.assertEqual(session_store["project"]["id"], self.project)

            refused_unset = self._refusal(
                path, "settings-unset", {"key": "qa.runtime"}
            )
            self.assertEqual(refused_unset["reason"], "no_project")
            removed = self._payload(
                path,
                "settings-unset",
                {"key": "qa.runtime", "project": self.project},
            )
            self.assertTrue(removed["removed"])
            self.assertEqual(removed["setting"]["value"], "auto")
            self.assertEqual(removed["setting"]["source"], "default")

    def test_listing_and_reading_complete_while_project_work_is_running(
        self,
    ) -> None:
        with _running_daemon(self.home) as (path, _log):
            with preemption.project_work(self.project):
                started = time.monotonic()
                listing = self._payload(
                    path, "settings-list", {"project": self.project}
                )
                reading = self._payload(
                    path,
                    "settings-get",
                    {"key": "qa.runtime", "project": self.project},
                )
                elapsed = time.monotonic() - started
            self.assertEqual(listing["project"]["id"], self.project)
            self.assertEqual(reading["setting"]["key"], "qa.runtime")
            self.assertLess(elapsed, 10.0)

    def test_a_secret_is_masked_and_never_leaks_into_answers_records_or_logs(
        self,
    ) -> None:
        secret = "sk-super-secret-value-98765"
        env_secret = "sk-environment-secret-55555"
        with _running_daemon(self.home) as (path, logs):
            stored, stored_frames = self._call(
                path,
                "settings-set",
                {"key": "model.api_key", "value": secret},
            )
            self.assertTrue(stored["ok"], stored)
            payload = stored["result"]
            self.assertTrue(payload["changed"])
            self.assertEqual(payload["setting"]["value"], settings_store.MASK)
            self.assertEqual(
                payload["setting"]["stored_value"], settings_store.MASK
            )
            self.assertEqual(payload["setting"]["source"], "stored")
            self.assertTrue(payload["setting"]["secret"])
            self.assertTrue(payload["setting"]["present"])
            self.assertEqual(payload["setting"]["scope"], "secret")
            self.assertIsNone(payload["setting"]["default"])
            self.assertIn(
                "FORGEL_MODEL_API_KEY", payload["setting"]["aliases"]
            )
            self.assertNotIn(secret, json.dumps(stored_frames))

            reading, read_frames = self._call(
                path, "settings-get", {"key": "model.api_key"}
            )
            self.assertTrue(reading["ok"], reading)
            item = reading["result"]["setting"]
            self.assertEqual(item["value"], settings_store.MASK)
            self.assertEqual(item["source"], "stored")
            self.assertTrue(item["present"])
            self.assertNotIn(secret, json.dumps(read_frames))

            listing, listing_frames = self._call(path, "settings-list")
            self.assertTrue(listing["ok"], listing)
            listed = {
                entry["key"]: entry
                for entry in listing["result"]["settings"]
            }["model.api_key"]
            self.assertEqual(listed["value"], settings_store.MASK)
            self.assertEqual(listed["source"], "stored")
            self.assertTrue(listed["present"])
            self.assertNotIn(secret, json.dumps(listing_frames))

            secrets_file = settings_store.secret_path(self.home)
            self.assertTrue(secrets_file.exists())
            self.assertEqual(secrets_file.stat().st_mode & 0o777, 0o600)
            self.assertIn(secret, secrets_file.read_text(encoding="utf-8"))
            config_file = settings_store.engine_path(self.home)
            if config_file.exists():
                self.assertNotIn(
                    secret, config_file.read_text(encoding="utf-8")
                )
            for root in (self.home, self.control):
                for found in root.rglob("*"):
                    if not found.is_file() or found == secrets_file:
                        continue
                    try:
                        text = found.read_text(encoding="utf-8", errors="ignore")
                    except OSError:
                        continue
                    self.assertNotIn(secret, text, str(found))
            self.assertNotIn(secret, "\n".join(logs))

            refused, refused_frames = self._call(
                path,
                "settings-set",
                {"key": "model.api_key", "value": "sk-broken\nsecond-line"},
            )
            self.assertFalse(refused["ok"])
            self.assertEqual(refused["error"]["code"], "invalid_params")
            self.assertEqual(refused["error"]["setting"], "model.api_key")
            self.assertEqual(refused["error"]["reason"], "invalid_value")
            self.assertNotIn("sk-broken", refused["error"]["message"])
            self.assertNotIn("second-line", refused["error"]["message"])
            self.assertNotIn("sk-broken", json.dumps(refused_frames))
            still = self._payload(path, "settings-get", {"key": "model.api_key"})
            self.assertEqual(still["setting"]["value"], settings_store.MASK)
            self.assertEqual(still["setting"]["source"], "stored")

            override = self._payload(
                path,
                "settings-get",
                {"key": "model.api_key"},
                env={"FORGEL_MODEL_API_KEY": env_secret},
            )
            self.assertEqual(override["setting"]["value"], settings_store.MASK)
            self.assertEqual(override["setting"]["stored_value"], settings_store.MASK)
            self.assertEqual(override["setting"]["source"], "environment")
            self.assertTrue(override["setting"]["override"])
            self.assertNotIn(env_secret, json.dumps(override))

            removed, removed_frames = self._call(
                path,
                "settings-unset",
                {"key": "model.api_key"},
                env={"FORGEL_MODEL_API_KEY": env_secret},
            )
            self.assertTrue(removed["ok"], removed)
            self.assertTrue(removed["result"]["removed"])
            self.assertEqual(
                removed["result"]["setting"]["source"], "environment"
            )
            self.assertEqual(
                removed["result"]["setting"]["value"], settings_store.MASK
            )
            self.assertTrue(removed["result"]["setting"]["present"])
            self.assertNotIn(env_secret, json.dumps(removed_frames))
            self.assertNotIn(secret, json.dumps(removed_frames))

            absent = self._payload(
                path, "settings-unset", {"key": "model.api_key"}
            )
            self.assertFalse(absent["removed"])
            self.assertEqual(absent["setting"]["value"], None)
            self.assertEqual(absent["setting"]["source"], "none")
            self.assertFalse(absent["setting"]["present"])
            self.assertNotIn(
                secret, secrets_file.read_text(encoding="utf-8")
            )


def _remote_headers(token: str) -> dict[str, str]:
    return {
        "Content-Type": "application/json",
        daemon_http.VERSION_HEADER: str(daemon_api.API_VERSION),
        daemon_http.AUTH_HEADER: "Bearer " + token,
        "X-Forwarded-For": REMOTE_ADDRESS,
        "X-Forwarded-Proto": "https",
    }


class SettingsRemoteParityTest(_SettingsDaemonCase):
    def test_remote_token_access_serves_the_same_content_and_refusals(
        self,
    ) -> None:
        daemon_config.set_value(
            self.home, "daemon.network_access", "true"
        )
        with _running_daemon(self.home) as (path, _log):
            created = access_tokens.create_token(self.home, "remote-client")
            token = str(created["secret"])
            headers = _remote_headers(token)

            local_list, _frames = self._call(path, "settings-list")
            remote_list, _frames = self._call(
                path, "settings-list", headers=headers
            )
            self.assertTrue(local_list["ok"], local_list)
            self.assertEqual(remote_list, local_list)

            local_get, _frames = self._call(
                path, "settings-get", {"key": "daemon.max_projects"}
            )
            remote_get, _frames = self._call(
                path,
                "settings-get",
                {"key": "daemon.max_projects"},
                headers=headers,
            )
            self.assertEqual(remote_get, local_get)

            local_refusal, _frames = self._call(
                path, "settings-get", {"key": "no.such.setting"}
            )
            remote_refusal, _frames = self._call(
                path,
                "settings-get",
                {"key": "no.such.setting"},
                headers=headers,
            )
            self.assertEqual(remote_refusal, local_refusal)
            self.assertEqual(remote_refusal["error"]["reason"], "unknown_setting")

            local_set, _frames = self._call(
                path,
                "settings-set",
                {"key": "daemon.max_projects", "value": "8"},
            )
            remote_set, _frames = self._call(
                path,
                "settings-set",
                {"key": "daemon.max_projects", "value": "9"},
                headers=headers,
            )
            self.assertTrue(local_set["ok"], local_set)
            self.assertTrue(remote_set["ok"], remote_set)
            remote_get, _frames = self._call(
                path,
                "settings-get",
                {"key": "daemon.max_projects"},
                headers=headers,
            )
            self.assertEqual(remote_get["result"]["setting"]["value"], 9)
            remote_unset, _frames = self._call(
                path,
                "settings-unset",
                {"key": "daemon.max_projects"},
                headers=headers,
            )
            self.assertTrue(remote_unset["result"]["removed"])

            refused_payload, _frames, refused_status = _bounded_exchange(
                path,
                _request(
                    "settings-list",
                    {},
                    {"cwd": str(self.work), "env": {}},
                ),
                headers={
                    "Content-Type": "application/json",
                    daemon_http.VERSION_HEADER: str(daemon_api.API_VERSION),
                    "X-Forwarded-For": REMOTE_ADDRESS,
                    "X-Forwarded-Proto": "https",
                },
            )
            self.assertEqual(refused_status, 401)
            assert refused_payload is not None
            self.assertEqual(refused_payload["error"]["code"], "unauthorized")


if __name__ == "__main__":
    unittest.main()
