from __future__ import annotations

import argparse
import io
import os
import re
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from forgel.cli import _DOCTOR_LABELS, build_parser, cmd_doctor
from forgel.i18n import t
from forgel.secrets import set_secret


class DoctorTest(unittest.TestCase):
    def test_doctor_reports_a_configured_installation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            set_secret(home, "github.token", "ghp_test")
            set_secret(home, "model.api_key", "sk-test")
            (home / "model-script.json").write_text(
                '{"responses": []}', encoding="utf-8"
            )
            env = {
                "TELEGRAM_BOT_TOKEN": "token",
                "TELEGRAM_ALLOWED_CHAT_IDS": "1",
                "FORGEL_MODEL_MODE": "script",
            }
            args = argparse.Namespace(home=str(home))
            out = io.StringIO()
            with patch.dict(os.environ, env, clear=False):
                with patch(
                    "forgel.cli.shutil.which", return_value="/usr/bin/tool"
                ):
                    with redirect_stdout(out):
                        code = cmd_doctor(args)
            text = out.getvalue()
            self.assertEqual(code, 0, text)
            self.assertIn("RESULT: OK", text)
            self.assertIn("ledger", text)
            self.assertNotIn("telegram", text.lower())
            self.assertIn("model", text)
            self.assertIn("task pipeline", text)
            self.assertIn("qa=", text)
            self.assertIn("review=", text)
            self.assertNotIn("accept=", text)
            self.assertNotIn("{accept}", text)
            self.assertNotIn("acceptance", text.casefold())

    def test_doctor_warns_without_model_and_ignores_former_bot_settings(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = {
                "TELEGRAM_BOT_TOKEN": "token",
                "TELEGRAM_ALLOWED_CHAT_IDS": "1",
                "FORGEL_MODEL_MODE": "off",
                "FORGEL_MODEL_API_KEY": "",
            }
            args = argparse.Namespace(home=tmp)
            out = io.StringIO()
            with patch.dict(os.environ, env, clear=False):
                with redirect_stdout(out):
                    code = cmd_doctor(args)
            self.assertEqual(code, 1)
            self.assertNotIn("telegram", out.getvalue().lower())
            self.assertIn("WARN model", out.getvalue())

    def test_doctor_description_names_local_installation_not_deployment(
        self,
    ) -> None:
        text = build_parser().format_help()
        line = next(
            item
            for item in text.splitlines()
            if item.strip().startswith("doctor ")
        )
        self.assertIn("installation", line.casefold())
        self.assertNotIn("deploy", line.casefold())

    def _run_doctor(
        self, home: Path, env: dict[str, str]
    ) -> tuple[int, str]:
        args = argparse.Namespace(home=str(home))
        out = io.StringIO()
        with patch.dict(os.environ, env, clear=False):
            with patch(
                "forgel.cli.shutil.which", return_value="/usr/bin/tool"
            ):
                with redirect_stdout(out):
                    code = cmd_doctor(args)
        return code, out.getvalue()

    def test_doctor_report_names_only_performed_checks_with_values(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            set_secret(home, "github.token", "ghp_test")
            set_secret(home, "model.api_key", "sk-test")
            (home / "model-script.json").write_text(
                '{"responses": []}', encoding="utf-8"
            )
            code, text = self._run_doctor(
                home,
                {
                    "FORGEL_MODEL_MODE": "script",
                    "FORGEL_SANDBOX": "local",
                },
            )
            self.assertEqual(code, 0, text)
            entries: list[str] = []
            for line in text.splitlines():
                if not line.startswith(("OK  ", "WARN")):
                    continue
                parts = re.split(r"\s{2,}", line[4:].strip(), maxsplit=1)
                self.assertEqual(len(parts), 2, line)
                name, value = parts
                self.assertTrue(value.strip(), line)
                entries.append(name)
            expected = {
                t("en", key)
                for key in _DOCTOR_LABELS.values()
                if key
                not in {
                    "cli_doctor_sandbox_images",
                    "cli_doctor_sandbox_limits",
                }
            } | {"git", "docker", "node", "npm"}
            self.assertEqual(set(entries), expected)
            lowered = text.casefold()
            for word in ("deploy", "telegram", "accept", "acceptance"):
                self.assertNotIn(word, lowered)

    def test_doctor_report_includes_sandbox_checks_when_enabled(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            set_secret(home, "github.token", "ghp_test")
            set_secret(home, "model.api_key", "sk-test")
            (home / "model-script.json").write_text(
                '{"responses": []}', encoding="utf-8"
            )
            with patch(
                "forgel.cli.DockerSandbox.available",
                return_value=(True, "24.0"),
            ):
                code, text = self._run_doctor(
                    home,
                    {
                        "FORGEL_MODEL_MODE": "script",
                        "FORGEL_SANDBOX": "docker",
                    },
                )
            self.assertEqual(code, 0, text)
            self.assertIn(t("en", "cli_doctor_sandbox_images"), text)
            self.assertIn(t("en", "cli_doctor_sandbox_limits"), text)
            for word in ("deploy", "telegram", "accept", "acceptance"):
                self.assertNotIn(word, text.casefold())

    def test_doctor_wording_mentions_no_removed_capability(self) -> None:
        for lang in ("en", "ru"):
            for key in _DOCTOR_LABELS.values():
                with self.subTest(lang=lang, key=key):
                    value = t(lang, key).casefold()
                    for word in (
                        "deploy",
                        "telegram",
                        "accept",
                        "acceptance",
                        "принят",
                    ):
                        self.assertNotIn(word, value)


if __name__ == "__main__":
    unittest.main()
