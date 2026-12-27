"""The installed client path and the engine-executable boundary of the gates.

These checks keep the provisioned client and its real library honest, keep the
engine executable limited to the local daemon's life cycle and the engine's own
version report, and keep the run's own inspections apart from the client's
recorded invocations.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "e2e"))

import client_path  # noqa: E402
from forgel import client_cli, daemon_api, forwarding  # noqa: E402
from run_client_terminal_e2e import (  # noqa: E402
    GateError,
    environment,
    sdk_root,
)


def _entry(argv: list[str], stdout: str = "", code: int = 0) -> dict:
    return {"argv": argv, "exit": code, "stdout": stdout, "stderr": ""}


class InvocationKindTest(unittest.TestCase):
    """Only the local daemon's life cycle and the version report are allowed."""

    def test_lifecycle_and_version_invocations_are_permitted(self) -> None:
        for argv in (
            ["version"],
            ["version", "--json"],
            ["daemon", "--ensure", "--json"],
            ["daemon", "--stop", "--json"],
            ["daemon", "--status", "--json"],
            ["--home", "/tmp/home", "daemon", "--ensure", "--json"],
        ):
            with self.subTest(argv=argv):
                self.assertIn(
                    client_path.invocation_kind(argv),
                    {
                        client_path.VERSION_REPORT,
                        client_path.DAEMON_LIFECYCLE,
                    },
                )

    def test_client_operations_on_the_engine_command_line_are_forbidden(
        self,
    ) -> None:
        for argv in (
            ["say", "--text", "hello", "--json"],
            ["projects", "--json"],
            ["status", "--json"],
            ["session", "--json"],
            ["use", "project", "--json"],
            ["tasks", "--json"],
            ["daemon", "--interval", "5"],
            ["daemon", "--ensure", "--stop", "--json"],
            ["version", "extra"],
            ["--json"],
        ):
            with self.subTest(argv=argv):
                self.assertEqual(
                    client_path.invocation_kind(argv),
                    client_path.FORBIDDEN,
                )


class InvocationVerdictTest(unittest.TestCase):
    """A fallback operation or a second daemon turns the scenario red."""

    def test_lifecycle_and_version_with_one_started_daemon_are_green(
        self,
    ) -> None:
        entries = [
            _entry(["version", "--json"], '{"ok": true, "version": "1.0.0"}'),
            _entry(
                ["daemon", "--ensure", "--json"],
                json.dumps(
                    {
                        "ok": True,
                        "kind": "daemon",
                        "started": True,
                        "running": True,
                        "pid": 42,
                    }
                ),
            ),
            _entry(
                ["daemon", "--ensure", "--json"],
                json.dumps(
                    {
                        "ok": True,
                        "kind": "daemon",
                        "started": False,
                        "running": True,
                        "pid": 42,
                    }
                ),
            ),
        ]
        verdict = client_path.judge_engine_invocations(entries)
        self.assertTrue(verdict.ok)
        self.assertEqual(verdict.started_pids, (42,))
        self.assertTrue(
            client_path.one_local_daemon_served(
                [],
                verdict,
                {"running": True, "pid": 42},
                [42],
            )
        )

    def test_a_client_operation_on_the_engine_command_line_is_red(
        self,
    ) -> None:
        entries = [
            _entry(["version", "--json"], "{}"),
            _entry(
                ["daemon", "--ensure", "--json"],
                json.dumps({"started": True, "running": True, "pid": 42}),
            ),
            _entry(["say", "--text", "hello", "--json"], "answer"),
        ]
        verdict = client_path.judge_engine_invocations(entries)
        self.assertFalse(verdict.ok)
        self.assertIn("say", " ".join(verdict.forbidden))

    def test_a_daemon_before_or_two_started_daemons_are_red(self) -> None:
        one = client_path.judge_engine_invocations(
            [
                _entry(
                    ["daemon", "--ensure", "--json"],
                    json.dumps({"started": True, "running": True, "pid": 42}),
                )
            ]
        )
        self.assertFalse(
            client_path.one_local_daemon_served(
                [7], one, {"running": True, "pid": 42}, [42]
            )
        )
        self.assertFalse(
            client_path.one_local_daemon_served(
                [], one, {"running": True, "pid": 43}, [42]
            )
        )
        self.assertFalse(
            client_path.one_local_daemon_served(
                [], one, {"running": True, "pid": 42}, [42, 43]
            )
        )
        two = client_path.judge_engine_invocations(
            [
                _entry(
                    ["daemon", "--ensure", "--json"],
                    json.dumps({"started": True, "running": True, "pid": 42}),
                ),
                _entry(
                    ["daemon", "--ensure", "--json"],
                    json.dumps({"started": True, "running": True, "pid": 43}),
                ),
            ]
        )
        self.assertEqual(two.started_pids, (42, 43))
        self.assertFalse(
            client_path.one_local_daemon_served(
                [], two, {"running": True, "pid": 43}, [43]
            )
        )

    def test_no_invocation_or_a_malformed_record_is_red(self) -> None:
        empty = client_path.judge_engine_invocations([])
        self.assertFalse(empty.ok)
        malformed = client_path.read_calls(None)
        self.assertEqual(malformed, [])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "calls.log"
            path.write_text("not json\n", encoding="utf-8")
            entries = client_path.read_calls(path)
        self.assertEqual(len(entries), 1)
        self.assertFalse(client_path.judge_engine_invocations(entries).ok)


class _FrameConnection:
    def __init__(self) -> None:
        self.frames: list[dict[str, Any]] = []

    def send_frame(self, frame: dict[str, Any]) -> None:
        self.frames.append(dict(frame))


class DaemonClientContractTest(unittest.TestCase):
    """The daemon side of the contract the installed client relies on."""

    def test_a_progress_record_and_its_newline_arrive_as_one_output_frame(
        self,
    ) -> None:
        connection = _FrameConnection()
        output = forwarding._ReplyOutput(
            forwarding._Sender(connection), "stdout"
        )
        record = json.dumps(
            {
                "kind": "text",
                "text": "Answer.",
                "live": False,
                "project": "project-a",
            }
        )
        output.write(record)
        output.write("\n")
        output.flush()
        self.assertEqual(len(connection.frames), 1)
        self.assertEqual(connection.frames[0]["data"], record + "\n")
        self.assertEqual(
            json.loads(connection.frames[0]["data"]),
            {
                "kind": "text",
                "text": "Answer.",
                "live": False,
                "project": "project-a",
            },
        )

    def test_a_forwarded_command_runs_in_machine_readable_form_on_the_home(
        self,
    ) -> None:
        argv = daemon_api.argv_for_operation(
            daemon_api.COMMAND_OPERATION,
            {"argv": ["resume"]},
            {"surface": "json"},
            "/tmp/engine-home",
        )
        self.assertIn("--json", argv)
        self.assertEqual(
            argv[argv.index("--home") + 1], "/tmp/engine-home"
        )
        legacy = ["list", "--home", "/tmp/engine-home"]
        self.assertEqual(
            daemon_api.argv_for_operation(
                daemon_api.COMMAND_OPERATION,
                {"argv": legacy},
                {"surface": "json"},
                "/tmp/engine-home",
            ),
            legacy,
        )

    def test_a_failing_forwarded_command_reports_the_stated_reason(self) -> None:
        failed = daemon_api.terminal_frame(
            daemon_api.COMMAND_OPERATION,
            result=None,
            code=1,
            reason="unknown project 'gone'",
            client_operation=False,
        )
        self.assertFalse(failed["ok"])
        self.assertEqual(
            failed["error"],
            {
                "code": daemon_api.OPERATION_FAILED,
                "message": "unknown project 'gone'",
            },
        )
        succeeded = daemon_api.terminal_frame(
            daemon_api.COMMAND_OPERATION,
            result=None,
            code=0,
            client_operation=False,
        )
        self.assertTrue(succeeded["ok"])
        self.assertEqual(
            succeeded["result"],
            {"kind": "command", "exit_code": 0},
        )

    def test_a_forwarded_command_answer_is_printed_and_recorded(self) -> None:
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            with client_cli.reported_result() as captured:
                client_cli.write(
                    client_cli.envelope(
                        True, "control", "Daemon resumed."
                    )
                )
        self.assertIn("Daemon resumed.", printed.getvalue())
        self.assertEqual(captured.result["kind"], "control")


class ProvisioningTest(unittest.TestCase):
    """The real client and its real library are provisioned and verified."""

    def test_missing_repositories_are_refused_naming_the_missing_one(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            home = root / "home"
            home.mkdir()
            missing_client = root / "missing-code"
            missing_sdk = root / "missing-sdk"
            with self.assertRaises(client_path.ClientInstallError) as caught:
                client_path.install_client(home, missing_client, missing_sdk)
            self.assertIn("Forgel Code repository", str(caught.exception))
            client_root = root / "code"
            (client_root / "forgel_code").mkdir(parents=True)
            with self.assertRaises(client_path.ClientInstallError) as caught:
                client_path.install_client(home, client_root, missing_sdk)
            self.assertIn("client library repository", str(caught.exception))

    def test_the_sdk_root_names_the_missing_library_repository(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "missing-sdk"
            with mock.patch.dict(
                os.environ, {"FORGEL_REPO_SDK": str(missing)}, clear=False
            ):
                with self.assertRaises(GateError) as caught:
                    sdk_root()
                self.assertIn("client library repository", str(caught.exception))

    def _valid_report(
        self, venv: Path, client_root: Path, sdk_root: Path
    ) -> dict:
        sdk_file = venv / "lib" / "site-packages" / "sdk" / "__init__.py"
        client_file = (
            venv / "lib" / "site-packages" / "forgel_code" / "__init__.py"
        )
        sdk_file.parent.mkdir(parents=True, exist_ok=True)
        client_file.parent.mkdir(parents=True, exist_ok=True)
        sdk_file.write_text("", encoding="utf-8")
        client_file.write_text("", encoding="utf-8")
        return {
            "sdk": {
                "version": "0.1.0",
                "file": str(sdk_file),
                "source": sdk_root.as_uri(),
            },
            "client": {
                "version": "0.14.0-alpha.5",
                "file": str(client_file),
                "source": client_root.as_uri(),
            },
        }

    def test_real_reports_from_the_run_environment_are_accepted(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            venv = root / "venv"
            client_root = root / "code"
            sdk_root_path = root / "sdk"
            client_root.mkdir()
            sdk_root_path.mkdir()
            report = self._valid_report(venv, client_root, sdk_root_path)
            self.assertEqual(
                client_path.verify_installation(
                    report, venv, client_root, sdk_root_path
                ),
                "",
            )

    def test_a_missing_or_stand_in_library_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            venv = root / "venv"
            client_root = root / "code"
            sdk_root_path = root / "sdk"
            other_sdk = root / "stand-in-sdk"
            client_root.mkdir()
            sdk_root_path.mkdir()
            other_sdk.mkdir()
            report = self._valid_report(venv, client_root, sdk_root_path)
            report["sdk"]["source"] = other_sdk.as_uri()
            problem = client_path.verify_installation(
                report, venv, client_root, sdk_root_path
            )
            self.assertIn("SDK repository", problem)

            report = self._valid_report(venv, client_root, sdk_root_path)
            stand_in = root / "stand-in" / "sdk" / "__init__.py"
            stand_in.parent.mkdir(parents=True)
            stand_in.write_text("", encoding="utf-8")
            report["sdk"]["file"] = str(stand_in)
            problem = client_path.verify_installation(
                report, venv, client_root, sdk_root_path
            )
            self.assertIn("does not come from the run's environment", problem)

            report = self._valid_report(venv, client_root, sdk_root_path)
            report["sdk"]["file"] = str(root / "absent" / "sdk" / "__init__.py")
            problem = client_path.verify_installation(
                report, venv, client_root, sdk_root_path
            )
            self.assertIn("absent", problem)

            report = self._valid_report(venv, client_root, sdk_root_path)
            report["client"]["source"] = other_sdk.as_uri()
            problem = client_path.verify_installation(
                report, venv, client_root, sdk_root_path
            )
            self.assertIn("client repository", problem)


class EnvironmentTest(unittest.TestCase):
    """A same-machine run supplies no access configuration."""

    def test_the_environment_sets_the_engine_home_and_no_access(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            engine = home / "forgel"
            launcher = home / "client" / "bin" / "forgel-code"
            with mock.patch.dict(
                os.environ,
                {
                    "FORGEL_CODE_REMOTE": "https://remote",
                    "FORGEL_CODE_TOKEN": "secret",
                    "FORGEL_DAEMON_ADDRESS": "https://remote",
                    "FORGEL_DAEMON_TOKEN": "secret",
                    "FORGEL_CODE_NO_DAEMON": "1",
                    "FORGEL_HOME": str(home / "wrong"),
                    "PYTHONPATH": "src",
                },
                clear=False,
            ):
                values = environment(home, engine, launcher)
            self.assertEqual(values["FORGEL_HOME"], str(home))
            self.assertEqual(values["FORGEL_ENGINE"], str(engine))
            self.assertNotIn("FORGEL_CODE_NO_DAEMON", values)
            self.assertNotIn("PYTHONPATH", values)
            self.assertEqual(client_path.access_keys_in(values), [])


class WrapperTest(unittest.TestCase):
    """The recorded wrapper keeps inspections apart and logs real calls."""

    def test_the_wrapper_records_a_version_report_and_nothing_inspected(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            wrapper = client_path.write_engine_wrapper(home, ROOT)
            self.assertTrue(wrapper.is_file())
            calls = home / "client.log"
            env = {
                key: value
                for key, value in os.environ.items()
                if not key.startswith(("FORGEL_", "GITHUB_"))
                and key not in {"PYTHONPATH", "PYTHONHOME", "VIRTUAL_ENV"}
            }
            env.update(
                {
                    "FORGEL_HOME": str(home),
                    "FORGEL_E2E_CALLS_LOG": str(calls),
                }
            )
            completed = subprocess.run(
                [str(wrapper), "version", "--json"],
                env=env,
                capture_output=True,
                text=True,
                timeout=60,
                check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertIn("version", completed.stdout)
            entries = client_path.read_calls(calls)
            self.assertEqual(len(entries), 1)
            self.assertEqual(entries[0]["argv"], ["version", "--json"])
            verdict = client_path.judge_engine_invocations(entries)
            self.assertTrue(verdict.ok)

            inspection = client_path.inspection_values(env)
            self.assertNotIn(client_path.CALLS_LOG_KEY, inspection)
            before = len(client_path.read_calls(calls))
            inspected = subprocess.run(
                [str(wrapper), "version", "--json"],
                env=inspection,
                capture_output=True,
                text=True,
                timeout=60,
                check=False,
            )
            self.assertEqual(inspected.returncode, 0, inspected.stderr)
            self.assertEqual(
                len(client_path.read_calls(calls)),
                before,
                "the run's own inspection was recorded as a client invocation",
            )


class ReleaseSessionLibraryTest(unittest.TestCase):
    """The release-session client installation gets the real library offline."""

    def test_the_client_installation_is_given_the_real_library_repository(
        self,
    ) -> None:
        import run_release_session_e2e as driver

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            code = root / "code"
            sdk_path = root / "sdk"
            (code / "forgel_code").mkdir(parents=True)
            (code / "install.sh").write_text("", encoding="utf-8")
            (sdk_path / "sdk").mkdir(parents=True)
            (sdk_path / "sdk" / "__init__.py").write_text(
                "", encoding="utf-8"
            )
            captured: dict[str, str] = {}

            def fake_run(argv: list[str], **kwargs: object) -> Any:
                environment = kwargs.get("env")
                if isinstance(environment, dict):
                    captured.update(environment)
                return subprocess.CompletedProcess(
                    argv, 0, stdout="", stderr=""
                )

            with mock.patch.dict(
                os.environ,
                {
                    "FORGEL_REPO_CODE": str(code),
                    "FORGEL_REPO_SDK": str(sdk_path),
                },
            ):
                run = driver.DaemonCommandSurfaceRun("unit")
                self.addCleanup(run.close)
                with mock.patch.object(
                    driver.subprocess, "run", side_effect=fake_run
                ):
                    run.install_client()
            self.assertEqual(
                captured.get("FORGEL_CODE_SOURCE"), str(code.resolve())
            )
            self.assertEqual(
                captured.get("FORGEL_SDK_SOURCE"), str(sdk_path.resolve())
            )
            self.assertEqual(
                captured.get("FORGEL_ENGINE_SOURCE"), str(ROOT.resolve())
            )

    def test_a_missing_real_library_repository_is_named(self) -> None:
        import run_release_session_e2e as driver

        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "missing-sdk"
            with mock.patch.dict(
                os.environ, {"FORGEL_REPO_SDK": str(missing)}, clear=False
            ):
                with self.assertRaises(AssertionError) as caught:
                    driver._daemon_surface_sdk_root()
                self.assertIn(
                    "client library repository", str(caught.exception)
                )


if __name__ == "__main__":
    unittest.main()
