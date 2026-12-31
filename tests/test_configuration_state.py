"""The engine's configured-state report and its diagnostic agreement."""

from __future__ import annotations

import argparse
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from forgel import (
    access_tokens,
    cli,
    settings as settings_store,
)
from tests.test_daemon_api_settings import (
    _bounded_exchange,
    _remote_headers,
    _request,
    _running_daemon,
)


class ConfiguredStateReportTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name) / "home"
        self.home.mkdir()

    def _report(self, environ=None, control=None):
        return settings_store.configuration_report(
            home=self.home,
            control=control,
            environ={} if environ is None else environ,
        )

    def _requirement(self, report, key):
        return next(
            item for item in report.requirements if item.key == key
        )

    def test_no_model_key_is_unconfigured_and_names_only_the_key(self) -> None:
        report = self._report()
        self.assertFalse(report.configured)
        self.assertEqual(list(report.missing), ["model.api_key"])
        key = self._requirement(report, "model.api_key")
        self.assertFalse(key.satisfied)
        self.assertTrue(key.secret)
        address = self._requirement(report, "models.base_url")
        self.assertTrue(address.satisfied)
        self.assertEqual(address.source, "default")
        self.assertFalse(address.secret)
        name = self._requirement(report, "models.default")
        self.assertTrue(name.satisfied)
        self.assertEqual(name.source, "default")
        text = report.describe()
        self.assertIn("not configured", text)
        self.assertIn("model.api_key", text)
        self.assertIn("models.base_url", text)
        self.assertIn("models.default", text)
        self.assertIn("satisfied", text)

    def test_key_present_is_configured_without_a_model_call(self) -> None:
        with patch(
            "urllib.request.urlopen",
            side_effect=AssertionError("a model call was made"),
        ), patch(
            "forgel.model.build_model_client",
            side_effect=AssertionError("a model client was built"),
        ):
            report = self._report(
                {"FORGEL_MODEL_API_KEY": "sk-present"}
            )
        self.assertTrue(report.configured)
        self.assertEqual(report.missing, ())
        key = self._requirement(report, "model.api_key")
        self.assertTrue(key.satisfied)
        self.assertEqual(key.source, "environment")
        self.assertTrue(key.secret)
        self.assertEqual(
            self._requirement(report, "models.base_url").source, "default"
        )
        self.assertEqual(
            self._requirement(report, "models.default").source, "default"
        )
        self.assertEqual(report.describe(), "the engine is configured")

    def test_secret_value_never_appears_in_the_report(self) -> None:
        secret = "sk-never-shown-12345"
        report = self._report({"FORGEL_MODEL_API_KEY": secret})
        text = json.dumps(report.as_dict()) + "\n" + report.describe()
        self.assertNotIn(secret, text)

    def test_a_key_with_an_unusable_environment_address_names_the_address(
        self,
    ) -> None:
        report = self._report(
            {
                "FORGEL_MODEL_API_KEY": "sk-present",
                "FORGEL_MODEL_BASE_URL": "ftp://bad.example/v1",
            }
        )
        self.assertFalse(report.configured)
        self.assertEqual(list(report.missing), ["models.base_url"])
        self.assertTrue(
            self._requirement(report, "model.api_key").satisfied
        )
        address = self._requirement(report, "models.base_url")
        self.assertFalse(address.satisfied)
        self.assertEqual(address.source, "environment")
        self.assertTrue(
            self._requirement(report, "models.default").satisfied
        )

    def test_a_key_with_an_unusable_stored_address_names_the_address(
        self,
    ) -> None:
        (self.home / "config.toml").write_text(
            '[models]\nbase_url = "not-an-address"\n',
            encoding="utf-8",
        )
        report = self._report({"FORGEL_MODEL_API_KEY": "sk-present"})
        self.assertFalse(report.configured)
        self.assertEqual(list(report.missing), ["models.base_url"])
        address = self._requirement(report, "models.base_url")
        self.assertFalse(address.satisfied)
        self.assertEqual(address.source, "stored")

    def test_a_key_with_an_unusable_model_name_names_the_name(self) -> None:
        report = self._report(
            {
                "FORGEL_MODEL_API_KEY": "sk-present",
                "FORGEL_MODEL_NAME": "bad\nname",
            }
        )
        self.assertFalse(report.configured)
        self.assertEqual(list(report.missing), ["models.default"])
        self.assertTrue(
            self._requirement(report, "models.base_url").satisfied
        )
        name = self._requirement(report, "models.default")
        self.assertFalse(name.satisfied)
        self.assertEqual(name.source, "environment")


class DiagnosticAgreementTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name) / "home"
        self.home.mkdir()

    def _doctor(self, env: dict[str, str]) -> tuple[int, str]:
        args = argparse.Namespace(home=str(self.home))
        out = io.StringIO()
        with patch.dict(os.environ, env, clear=True):
            with patch(
                "forgel.cli.shutil.which", return_value="/usr/bin/tool"
            ):
                with redirect_stdout(out):
                    code = cli.cmd_doctor(args)
        return code, out.getvalue()

    def _model_line(self, text: str) -> str:
        return next(
            line
            for line in text.splitlines()
            if line.startswith(("WARN model", "OK   model"))
            and line[5:27].strip() == "model"
        )

    def test_doctor_reports_unconfigured_with_the_same_missing_setting(
        self,
    ) -> None:
        code, text = self._doctor(
            {
                "PATH": os.environ.get("PATH", ""),
                "FORGEL_MODEL_API_KEY": "",
                "FORGEL_SANDBOX": "local",
            }
        )
        self.assertEqual(code, 1)
        line = self._model_line(text)
        self.assertIn("WARN model", line)
        self.assertIn("not configured", line)
        self.assertIn("model.api_key", line)
        report = settings_store.configuration_report(
            home=self.home, environ={}
        )
        self.assertEqual(report.missing, ("model.api_key",))

    def test_doctor_reports_a_configured_engine_agreeing_with_the_report(
        self,
    ) -> None:
        code, text = self._doctor(
            {
                "PATH": os.environ.get("PATH", ""),
                "FORGEL_MODEL_API_KEY": "sk-present",
                "FORGEL_MODEL_BASE_URL": "https://api.example.test/v1",
                "FORGEL_MODEL_NAME": "example-model",
                "FORGEL_SANDBOX": "local",
            }
        )
        self.assertIn("OK   model", text)
        self.assertIn("configured", self._model_line(text))
        report = settings_store.configuration_report(
            home=self.home,
            environ={
                "FORGEL_MODEL_API_KEY": "sk-present",
                "FORGEL_MODEL_BASE_URL": "https://api.example.test/v1",
                "FORGEL_MODEL_NAME": "example-model",
            },
        )
        self.assertTrue(report.configured)
        self.assertIn(code, (0, 1))

    def test_doctor_names_an_unusable_address_as_the_missing_part(
        self,
    ) -> None:
        _code, text = self._doctor(
            {
                "PATH": os.environ.get("PATH", ""),
                "FORGEL_MODEL_API_KEY": "sk-present",
                "FORGEL_MODEL_BASE_URL": "ftp://bad.example/v1",
                "FORGEL_SANDBOX": "local",
            }
        )
        line = self._model_line(text)
        self.assertIn("WARN model", line)
        self.assertIn("models.base_url", line)
        report = settings_store.configuration_report(
            home=self.home,
            environ={
                "FORGEL_MODEL_API_KEY": "sk-present",
                "FORGEL_MODEL_BASE_URL": "ftp://bad.example/v1",
            },
        )
        self.assertEqual(report.missing, ("models.base_url",))


class SettingsStateOperationTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()

    def _call(
        self,
        path: Path,
        operation: str,
        env: dict[str, str],
        headers: dict[str, str] | None = None,
    ) -> tuple[dict, list[dict]]:
        result, frames, status = _bounded_exchange(
            path,
            _request(
                operation,
                {},
                {
                    "cwd": str(self.root),
                    "env": dict(env),
                    "surface": "json",
                    "stdin": {"present": False},
                },
            ),
            headers=headers,
        )
        self.assertEqual(status, 200)
        self.assertIsNotNone(result)
        assert result is not None
        return result, frames

    def _payload(self, path, operation, env, headers=None) -> dict:
        result, _frames = self._call(
            path, operation, env, headers=headers
        )
        self.assertTrue(result["ok"], result)
        payload = result["result"]
        self.assertTrue(payload["ok"], payload)
        return payload

    def test_the_configured_state_is_reported_locally_and_remotely(
        self,
    ) -> None:
        settings_store.set_value(
            "daemon.network_access", "true", home=self.home
        )
        with _running_daemon(self.home) as (path, _log):
            token = str(
                access_tokens.create_token(self.home, "remote")["secret"]
            )
            headers = _remote_headers(token)

            unconfigured = self._payload(
                path,
                "settings-state",
                {"FORGEL_MODEL_API_KEY": ""},
            )
            self.assertEqual(unconfigured["kind"], "configuration")
            self.assertFalse(unconfigured["configured"])
            self.assertEqual(unconfigured["missing"], ["model.api_key"])
            self.assertIn("not configured", unconfigured["text"])
            by_key = {
                item["key"]: item
                for item in unconfigured["requirements"]
            }
            self.assertTrue(by_key["models.base_url"]["satisfied"])
            self.assertEqual(
                by_key["models.base_url"]["source"], "default"
            )
            self.assertTrue(by_key["models.default"]["satisfied"])
            self.assertEqual(by_key["models.default"]["source"], "default")

            listing = self._payload(
                path,
                "settings-list",
                {"FORGEL_MODEL_API_KEY": ""},
            )
            self.assertEqual(listing["kind"], "settings")
            self.assertTrue(
                any(
                    item["key"] == "model.api_key"
                    for item in listing["settings"]
                )
            )

            remote_unconfigured = self._payload(
                path,
                "settings-state",
                {"FORGEL_MODEL_API_KEY": ""},
                headers=headers,
            )
            self.assertEqual(remote_unconfigured, unconfigured)

            secret = "sk-configured-secret-98765"
            configured = self._payload(
                path, "settings-state", {"FORGEL_MODEL_API_KEY": secret}
            )
            self.assertTrue(configured["configured"])
            self.assertEqual(configured["missing"], [])
            self.assertNotIn(
                secret, json.dumps(configured) + configured["text"]
            )
            self.assertTrue(
                {
                    item["key"]: item for item in configured["requirements"]
                }["model.api_key"]["satisfied"]
            )

            remote_configured = self._payload(
                path,
                "settings-state",
                {"FORGEL_MODEL_API_KEY": secret},
                headers=headers,
            )
            self.assertEqual(remote_configured, configured)

            unusable = self._payload(
                path,
                "settings-state",
                {
                    "FORGEL_MODEL_API_KEY": "sk-present",
                    "FORGEL_MODEL_BASE_URL": "ftp://bad.example/v1",
                },
            )
            self.assertFalse(unusable["configured"])
            self.assertEqual(unusable["missing"], ["models.base_url"])

    def test_a_secret_value_never_appears_in_the_answer_or_frames(
        self,
    ) -> None:
        secret = "sk-operation-secret-55555"
        with _running_daemon(self.home) as (path, _log):
            result, frames = self._call(
                path, "settings-state", {"FORGEL_MODEL_API_KEY": secret}
            )
        self.assertTrue(result["ok"])
        self.assertNotIn(secret, json.dumps(result))
        self.assertNotIn(secret, json.dumps(frames))
        self.assertNotIn(
            secret, json.dumps(result["result"]["requirements"])
        )


if __name__ == "__main__":
    unittest.main()
