from __future__ import annotations

import argparse
import io
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from forgel import (
    cli,
    daemon_http,
    entry,
    forwarding,
    remote_client,
    sqlite_requirement,
)
from forgel.ledger import Ledger
from forgel.secrets import set_secret
from forgel.sqlite_requirement import (
    MINIMUM_VERSION,
    UnsupportedSqliteError,
    is_supported,
    refusal_message,
)

REPO_ROOT = Path(__file__).resolve().parents[1]


def _doctor_environment(home: Path) -> dict[str, str]:
    set_secret(home, "github.token", "ghp_test")
    set_secret(home, "model.api_key", "sk-test")
    (home / "model-script.json").write_text(
        '{"responses": []}', encoding="utf-8"
    )
    return {
        "FORGEL_MODEL_MODE": "script",
        "FORGEL_PEAK_POLICY": "always",
        "FORGEL_TOKENIZER": "heuristic",
        "FORGEL_MODEL_API_KEY": "",
    }


class ComparisonBoundaryTest(unittest.TestCase):
    def test_versions_compare_by_numeric_release_components(self) -> None:
        self.assertEqual(MINIMUM_VERSION, "3.51.3")
        self.assertFalse(is_supported("3.51.2"))
        for accepted in ("3.51.3", "3.51.10", "3.100.0", "3.52.0"):
            with self.subTest(accepted=accepted):
                self.assertTrue(is_supported(accepted))
        for refused in ("3.7.0", "3.46.1", "3.51.0", "3.51.2", "3.50.99"):
            with self.subTest(refused=refused):
                self.assertFalse(is_supported(refused))

    def test_an_uncomparable_version_is_refused(self) -> None:
        for text in ("", "3.51", "3.x.3", "unknown"):
            with self.subTest(text=text):
                self.assertFalse(is_supported(text))

    def test_the_refusal_names_the_version_the_minimum_and_the_action(self) -> None:
        message = refusal_message("3.46.1")
        self.assertIn("3.46.1", message)
        self.assertIn("3.51.3", message)
        self.assertIn("Install or upgrade", message)

    def test_both_comparison_cases_hold_regardless_of_the_host_library(
        self,
    ) -> None:
        with patch("sqlite3.sqlite_version", "3.51.2"):
            self.assertFalse(sqlite_requirement.is_supported())
            self.assertFalse(sqlite_requirement.version_report()[0])
        for version in ("3.51.3", "3.51.10", "3.100.0"):
            with self.subTest(version=version):
                with patch("sqlite3.sqlite_version", version):
                    self.assertTrue(sqlite_requirement.is_supported())
                    ok, reported = sqlite_requirement.version_report()
                    self.assertTrue(ok)
                    self.assertEqual(reported, version)


class EngineStartRefusalTest(unittest.TestCase):
    def test_an_old_library_refuses_work_before_any_database_exists(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            out, err = io.StringIO(), io.StringIO()
            with patch("sqlite3.sqlite_version", "3.51.2"):
                with redirect_stdout(out), redirect_stderr(err):
                    code = entry.execute(
                        ["projects", "--json", "--home", str(home)]
                    )
            self.assertEqual(code, 1)
            message = refusal_message("3.51.2")
            self.assertIn(message, err.getvalue())
            self.assertIn("3.51.2", err.getvalue())
            self.assertIn("3.51.3", err.getvalue())
            self.assertFalse((home / "ledger.sqlite3").exists())

    def test_the_ledger_refuses_to_create_or_open_a_database(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ledger.sqlite3"
            with patch("sqlite3.sqlite_version", "3.51.2"):
                with self.assertRaises(UnsupportedSqliteError) as caught:
                    Ledger(path)
            self.assertIn("3.51.2", str(caught.exception))
            self.assertIn("3.51.3", str(caught.exception))
            self.assertFalse(path.exists())

    def test_starting_the_background_service_is_refused_before_it_runs(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            out, err = io.StringIO(), io.StringIO()
            with patch("sqlite3.sqlite_version", "3.51.2"):
                with redirect_stdout(out), redirect_stderr(err):
                    cli_code = cli.main(
                        ["daemon", "--home", str(home), "--once"]
                    )
            self.assertEqual(cli_code, 1)
            self.assertIn(refusal_message("3.51.2"), err.getvalue())
            self.assertFalse((home / "ledger.sqlite3").exists())

            out, err = io.StringIO(), io.StringIO()
            with patch("sqlite3.sqlite_version", "3.51.2"):
                with redirect_stdout(out), redirect_stderr(err):
                    entry_code = entry.main(
                        ["daemon", "--home", str(home), "--once"]
                    )
            self.assertEqual(entry_code, 1)
            self.assertIn(refusal_message("3.51.2"), err.getvalue())
            self.assertFalse((home / "ledger.sqlite3").exists())

    def test_a_compliant_library_carries_the_operation_out(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            out, err = io.StringIO(), io.StringIO()
            with patch("sqlite3.sqlite_version", "3.51.3"):
                with redirect_stdout(out), redirect_stderr(err):
                    code = entry.execute(
                        ["projects", "--json", "--home", str(home)]
                    )
            self.assertEqual(code, 0, err.getvalue())
            payload = json.loads(out.getvalue())
            self.assertTrue(payload["ok"])
            self.assertTrue((home / "ledger.sqlite3").exists())

    def test_the_identity_report_stays_available_on_an_old_library(
        self,
    ) -> None:
        out, err = io.StringIO(), io.StringIO()
        with patch("sqlite3.sqlite_version", "3.51.2"):
            with redirect_stdout(out), redirect_stderr(err):
                code = entry.main(["version", "--json"])
        self.assertEqual(code, 0, err.getvalue())
        payload = json.loads(out.getvalue())
        self.assertTrue(payload["ok"])
        self.assertTrue(payload["version"])

    def test_flag_only_invocations_stay_available_on_an_old_library(
        self,
    ) -> None:
        for flag in ("--version", "--help"):
            with self.subTest(flag=flag):
                out, err = io.StringIO(), io.StringIO()
                with patch("sqlite3.sqlite_version", "3.51.2"):
                    with redirect_stdout(out), redirect_stderr(err):
                        with self.assertRaises(SystemExit) as caught:
                            entry.main([flag])
                self.assertEqual(caught.exception.code, 0)
                self.assertNotIn("SQLite", err.getvalue())
                self.assertTrue(out.getvalue().strip())


class RelayedOperationRefusalTest(unittest.TestCase):
    def test_a_relayed_operation_surfaces_the_refusal(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            out, err = io.StringIO(), io.StringIO()
            with patch("sqlite3.sqlite_version", "3.51.2"):
                with redirect_stdout(out), redirect_stderr(err):
                    code = forwarding.forward(
                        ["status", "--json", "--home", str(home)]
                    )
            self.assertEqual(code, 1)
            self.assertIn(refusal_message("3.51.2"), err.getvalue())
            payload = json.loads(out.getvalue())
            self.assertFalse(payload["ok"])
            self.assertIn(refusal_message("3.51.2"), payload["error"])
            self.assertFalse((home / "ledger.sqlite3").exists())

    def test_the_invoking_command_surface_surfaces_the_same_refusal(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            out, err = io.StringIO(), io.StringIO()
            with patch("sqlite3.sqlite_version", "3.51.2"):
                with redirect_stdout(out), redirect_stderr(err):
                    code = entry.main(
                        ["status", "--home", str(home)]
                    )
            self.assertEqual(code, 1)
            self.assertIn(refusal_message("3.51.2"), err.getvalue())
            self.assertFalse((home / "ledger.sqlite3").exists())


class RelayingClientLibraryTest(unittest.TestCase):
    def test_a_remote_daemon_is_reached_before_any_local_refusal(self) -> None:
        remote = remote_client.RemoteEndpoint(
            "https://example.test", "example.test", 443, "remote-token"
        )
        out, err = io.StringIO(), io.StringIO()
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            with patch("sqlite3.sqlite_version", "3.51.2"):
                with patch.object(
                    forwarding.remote_client,
                    "settings_from_env",
                    return_value=remote,
                ):
                    with patch.object(
                        forwarding,
                        "_verify_remote_daemon",
                        side_effect=remote_client.RemoteConnectionError(
                            "remote verification attempted"
                        ),
                    ):
                        with redirect_stdout(out), redirect_stderr(err):
                            code = entry.main(
                                ["projects", "--json", "--home", str(home)]
                            )
            self.assertEqual(code, 1)
            self.assertIn(
                "remote verification attempted", err.getvalue()
            )
            self.assertNotIn(
                refusal_message("3.51.2"), err.getvalue()
            )
            self.assertFalse((home / "ledger.sqlite3").exists())

    def test_a_running_daemon_serves_a_client_with_an_old_local_library(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            home = root / "home"
            home.mkdir()
            env = {
                **os.environ,
                "PYTHONPATH": str(REPO_ROOT / "src"),
                "FORGEL_HOME": str(home),
                "FORGEL_MODEL_MODE": "script",
                "FORGEL_MODEL_API_KEY": "",
                "FORGEL_PEAK_POLICY": "always",
                "FORGEL_PRODUCT_AGENT": "0",
                "FORGEL_DAEMON_STOP": "0.5",
            }
            process = subprocess.Popen(
                [
                    sys.executable,
                    "-m",
                    "forgel",
                    "daemon",
                    "--home",
                    str(home),
                ],
                cwd=str(REPO_ROOT),
                env=env,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
            try:
                deadline = time.monotonic() + 20
                endpoint = None
                while time.monotonic() < deadline:
                    try:
                        endpoint = daemon_http.read_local_access(home)
                    except daemon_http.AccessRefused:
                        endpoint = None
                    if endpoint is not None:
                        break
                    if process.poll() is not None:
                        self.fail(
                            "the daemon exited before serving "
                            f"(exit {process.returncode})"
                        )
                    time.sleep(0.05)
                self.assertIsNotNone(endpoint)
                out, err = io.StringIO(), io.StringIO()
                with patch("sqlite3.sqlite_version", "3.51.2"):
                    with redirect_stdout(out), redirect_stderr(err):
                        code = entry.main(
                            ["projects", "--json", "--home", str(home)]
                        )
                self.assertEqual(code, 0, err.getvalue())
                payload = json.loads(out.getvalue())
                self.assertTrue(payload["ok"])
            finally:
                if process.poll() is None:
                    process.terminate()
                    try:
                        process.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        process.kill()
                        process.wait(timeout=5)


class DoctorStorageLibraryCheckTest(unittest.TestCase):
    def _run_doctor(
        self, home: Path, version: str, *, through_entry: bool = False
    ) -> tuple[int, str, str]:
        env = _doctor_environment(home)
        args = argparse.Namespace(home=str(home))
        out, err = io.StringIO(), io.StringIO()
        with patch("sqlite3.sqlite_version", version):
            with patch.dict(os.environ, env, clear=False):
                with patch(
                    "forgel.cli.shutil.which", return_value="/usr/bin/tool"
                ):
                    with redirect_stdout(out), redirect_stderr(err):
                        if through_entry:
                            code = entry.main(
                                ["doctor", "--home", str(home)]
                            )
                        else:
                            code = cli.cmd_doctor(args)
        return code, out.getvalue(), err.getvalue()

    def test_a_compliant_library_passes_with_the_version_in_use(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            code, text, _ = self._run_doctor(home, "3.51.3")
            self.assertEqual(code, 0, text)
            self.assertIn("OK   sqlite", text)
            self.assertIn("3.51.3", text)
            self.assertNotIn("WARN sqlite", text)
            self.assertIn("RESULT: OK", text)

    def test_newer_versions_with_more_digits_pass(self) -> None:
        for version in ("3.51.10", "3.100.0"):
            with self.subTest(version=version):
                with tempfile.TemporaryDirectory() as tmp:
                    home = Path(tmp)
                    code, text, _ = self._run_doctor(home, version)
                    self.assertEqual(code, 0, text)
                    self.assertIn("OK   sqlite", text)
                    self.assertIn(version, text)

    def test_an_old_library_fails_the_report_without_touching_a_database(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            code, text, _ = self._run_doctor(home, "3.51.2")
            self.assertEqual(code, 1)
            self.assertIn("WARN sqlite", text)
            self.assertIn("3.51.2", text)
            self.assertIn("3.51.3", text)
            self.assertIn(refusal_message("3.51.2"), text)
            self.assertIn("RESULT: ISSUES", text)
            self.assertIn("tokenizer", text)
            self.assertIn("context window", text)
            self.assertFalse((home / "ledger.sqlite3").exists())

    def test_the_report_runs_locally_on_an_old_library(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            code, text, _ = self._run_doctor(
                home, "3.51.2", through_entry=True
            )
            self.assertEqual(code, 1)
            self.assertIn("WARN sqlite", text)
            self.assertIn(refusal_message("3.51.2"), text)
            self.assertIn("tokenizer", text)
            self.assertFalse((home / "ledger.sqlite3").exists())


if __name__ == "__main__":
    unittest.main()
