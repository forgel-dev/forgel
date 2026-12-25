from __future__ import annotations

import io
import json
import os
import signal
import socket
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

from forgel import cli, engine_version, entry, forwarding
from forgel.config import Settings
from forgel.daemon import (
    DAEMON_STALE_SECONDS,
    daemon_status,
    stop_daemon,
)
from forgel.ledger import Ledger

REPO_ROOT = Path(__file__).resolve().parents[1]
ENVELOPE = {"ok", "kind", "text", "error"}
ENGINE_VERSION = engine_version.engine_version()


class DaemonLifecycleTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        self.env = {
            **os.environ,
            "PYTHONPATH": str(REPO_ROOT / "src"),
            "FORGEL_HOME": str(self.home),
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_MODEL_API_KEY": "",
            "FORGEL_PEAK_POLICY": "always",
            "FORGEL_PRODUCT_AGENT": "0",
            "FORGEL_DAEMON_STOP": "0.5",
        }
        self._workers: list[subprocess.Popen] = []
        self.addCleanup(self._cleanup_workers)

    def _cleanup_workers(self) -> None:
        for process in self._workers:
            if process.poll() is None:
                try:
                    process.send_signal(signal.SIGCONT)
                except OSError:
                    pass
                try:
                    process.terminate()
                except OSError:
                    pass
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=5)
            else:
                process.wait(timeout=5)

    def _kill_pid(self, pid: int) -> None:
        try:
            os.kill(pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError, OSError):
            pass

    def _signal_pid(self, pid: int, signum: int) -> None:
        try:
            os.kill(pid, signum)
        except (ProcessLookupError, PermissionError, OSError):
            pass

    def _forgel(
        self, *argv: str, home: Path | None = None, timeout: float = 30
    ) -> subprocess.CompletedProcess[str]:
        target = home or self.home
        env = {**self.env, "FORGEL_HOME": str(target)}
        return subprocess.run(
            [
                sys.executable,
                "-m",
                "forgel",
                *argv,
                "--home",
                str(target),
            ],
            cwd=str(REPO_ROOT),
            env=env,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=timeout,
        )

    def _json(
        self, *argv: str, home: Path | None = None
    ) -> tuple[int, dict, str]:
        completed = self._forgel(*argv, "--json", home=home)
        lines = [
            line
            for line in completed.stdout.splitlines()
            if line.strip()
        ]
        self.assertEqual(
            len(lines),
            1,
            completed.stdout + completed.stderr,
        )
        data = json.loads(lines[0])
        self.assertIsInstance(data, dict)
        return completed.returncode, data, completed.stderr

    def _assert_envelope(self, data: dict) -> None:
        self.assertTrue(ENVELOPE.issubset(data.keys()), data)
        self.assertIsInstance(data["ok"], bool)
        self.assertIsInstance(data["kind"], str)
        self.assertIsInstance(data["text"], str)
        self.assertIsInstance(data["error"], str)

    def _start_worker(
        self, home: Path | None = None
    ) -> subprocess.Popen:
        target = home or self.home
        target.mkdir(parents=True, exist_ok=True)
        env = {**self.env, "FORGEL_HOME": str(target)}
        process = subprocess.Popen(
            [
                sys.executable,
                "-m",
                "forgel",
                "daemon",
                "--home",
                str(target),
            ],
            cwd=str(REPO_ROOT),
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        self._workers.append(process)
        ledger = (
            self.ledger
            if target == self.home
            else Ledger(target / "ledger.sqlite3")
        )
        deadline = time.monotonic() + 20
        owner = None
        try:
            while time.monotonic() < deadline:
                owner = ledger.daemon_lock_owner()
                if owner is not None and int(owner["pid"]) == process.pid:
                    break
                if process.poll() is not None:
                    self.fail(
                        "the worker exited before taking the lock "
                        f"(exit {process.returncode})"
                    )
                time.sleep(0.05)
        finally:
            if target != self.home:
                ledger.close()
        self.assertIsNotNone(owner)
        assert owner is not None
        self.assertEqual(int(owner["pid"]), process.pid)
        return process

    def _ensure_worker(
        self, home: Path | None = None
    ) -> dict:
        code, data, error = self._json("daemon", "--ensure", home=home)
        self.assertEqual(code, 0, (error, data))
        self._assert_envelope(data)
        self.assertTrue(data["ok"], data)
        self.assertTrue(data["running"], data)
        pid = int(data["pid"])
        self.addCleanup(self._kill_pid, pid)
        return data

    def test_state_with_no_worker_is_a_successful_not_running_answer(self) -> None:
        code, data, _ = self._json("daemon", "--status")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertTrue(data["ok"])
        self.assertEqual(data["kind"], "daemon")
        self.assertEqual(data["operation"], "status")
        self.assertFalse(data["running"])
        self.assertEqual(data["pid"], 0)
        self.assertEqual(data["version"], "")
        self.assertIn("no daemon is running", data["text"].lower())
        self.assertIsNone(self.ledger.daemon_lock_owner())
        self.assertFalse((self.home / "daemon.log").exists())

        code, text = self._raw("daemon", "--status")
        self.assertEqual(code, 0)
        self.assertIn("no daemon is running", text.lower())
        self.assertNotIn("{", text)
        self.assertIsNone(self.ledger.daemon_lock_owner())

    def _raw(
        self, *argv: str, home: Path | None = None
    ) -> tuple[int, str]:
        completed = self._forgel(*argv, home=home)
        self.assertEqual(completed.stderr, "")
        return completed.returncode, completed.stdout

    def test_state_with_running_worker_names_version_and_leaves_it_running(
        self,
    ) -> None:
        worker = self._start_worker()
        before = self.ledger.daemon_lock_owner()
        assert before is not None

        code, data, _ = self._json("daemon", "--status")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertTrue(data["ok"])
        self.assertEqual(data["kind"], "daemon")
        self.assertEqual(data["operation"], "status")
        self.assertTrue(data["running"])
        self.assertEqual(data["pid"], worker.pid)
        self.assertEqual(data["version"], ENGINE_VERSION)
        self.assertEqual(data["host"], socket.gethostname())
        self.assertIn(str(worker.pid), data["text"])
        self.assertIn(ENGINE_VERSION, data["text"])

        self.assertIsNone(worker.poll())
        after = self.ledger.daemon_lock_owner()
        assert after is not None
        self.assertEqual(int(after["pid"]), worker.pid)
        self.assertEqual(after["version"], ENGINE_VERSION)
        self.assertEqual(after["started_at"], before["started_at"])

        code, text = self._raw("daemon", "--status")
        self.assertEqual(code, 0)
        self.assertIn(str(worker.pid), text)
        self.assertIn(ENGINE_VERSION, text)
        self.assertIsNone(worker.poll())

    def test_state_reports_running_with_unknown_version_for_an_older_worker(
        self,
    ) -> None:
        worker = self._start_worker()
        conn = sqlite3.connect(str(self.settings.db_path), timeout=5)
        try:
            conn.execute("UPDATE daemon_lock SET version = '' WHERE id = 1")
            conn.commit()
        finally:
            conn.close()

        code, data, _ = self._json("daemon", "--status")
        self.assertEqual(code, 0)
        self.assertTrue(data["ok"])
        self.assertTrue(data["running"])
        self.assertEqual(data["pid"], worker.pid)
        self.assertEqual(data["version"], "")
        self.assertIn("unknown", data["text"].lower())
        self.assertIsNone(worker.poll())

    def test_state_does_not_start_a_worker_when_none_runs(self) -> None:
        for _ in range(2):
            code, data, _ = self._json("daemon", "--status")
            self.assertEqual(code, 0)
            self.assertFalse(data["running"])
        time.sleep(0.2)
        self.assertIsNone(self.ledger.daemon_lock_owner())
        self.assertFalse((self.home / "daemon.log").exists())

    def test_state_and_stop_answer_in_a_completely_empty_home(self) -> None:
        fresh = self.root / "fresh-home"
        self.assertFalse(fresh.exists())

        code, status, _ = self._json("daemon", "--status", home=fresh)
        self.assertEqual(code, 0)
        self._assert_envelope(status)
        self.assertTrue(status["ok"])
        self.assertFalse(status["running"])
        self.assertIn("no daemon is running", status["text"].lower())

        code, stop, _ = self._json("daemon", "--stop", home=fresh)
        self.assertEqual(code, 0)
        self._assert_envelope(stop)
        self.assertTrue(stop["ok"])
        self.assertFalse(stop["stopped"])
        self.assertIn("nothing was stopped", stop["text"].lower())
        self.assertFalse((fresh / "daemon.log").exists())

    def test_failures_carry_their_reason_and_a_non_success_outcome(self) -> None:
        for command, target in (
            ("--status", "forgel.client_cli.daemon_status"),
            ("--stop", "forgel.client_cli.stop_daemon"),
        ):
            out = io.StringIO()
            err = io.StringIO()
            with mock.patch(target, side_effect=RuntimeError("boom")):
                with redirect_stdout(out), redirect_stderr(err):
                    code = entry.main(
                        [
                            "daemon",
                            command,
                            "--json",
                            "--home",
                            str(self.home),
                        ]
                    )
            self.assertNotEqual(code, 0)
            lines = [
                line for line in out.getvalue().splitlines() if line.strip()
            ]
            self.assertEqual(len(lines), 1, out.getvalue())
            data = json.loads(lines[0])
            self._assert_envelope(data)
            self.assertFalse(data["ok"])
            self.assertEqual(data["kind"], "daemon")
            self.assertEqual(data["operation"], command[2:])
            self.assertIn("boom", data["error"])
            self.assertIn("boom", data["text"])
            self.assertIn("error:", err.getvalue())

        with mock.patch(
            "forgel.cli.daemon_status",
            side_effect=RuntimeError("boom"),
        ):
            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = cli.main(
                    ["daemon", "--status", "--home", str(self.home)]
                )
        self.assertNotEqual(code, 0)
        self.assertIn("boom", err.getvalue())
        self.assertIn("could not be read", err.getvalue())

    def test_stop_with_running_worker_ends_it_and_status_reports_none(self) -> None:
        worker = self._start_worker()

        code, data, _ = self._json("daemon", "--stop")
        self.assertEqual(code, 0)
        self._assert_envelope(data)
        self.assertTrue(data["ok"])
        self.assertEqual(data["kind"], "daemon")
        self.assertEqual(data["operation"], "stop")
        self.assertTrue(data["stopped"])
        self.assertFalse(data["running"])
        self.assertEqual(data["pid"], worker.pid)
        self.assertIn("stopped", data["text"].lower())
        self.assertEqual(worker.wait(timeout=10), 0)
        self.assertIsNone(self.ledger.daemon_lock_owner())

        code, data, _ = self._json("daemon", "--status")
        self.assertEqual(code, 0)
        self.assertTrue(data["ok"])
        self.assertFalse(data["running"])
        self.assertIn("no daemon is running", data["text"].lower())

        code, text = self._raw("daemon", "--stop")
        self.assertEqual(code, 0)
        self.assertIn("nothing was stopped", text.lower())

    def test_stop_with_no_worker_succeeds_repeats_and_starts_nothing(self) -> None:
        first = self._json("daemon", "--stop")
        second = self._json("daemon", "--stop")
        for code, data, _ in (first, second):
            self.assertEqual(code, 0)
            self._assert_envelope(data)
            self.assertTrue(data["ok"])
            self.assertEqual(data["kind"], "daemon")
            self.assertEqual(data["operation"], "stop")
            self.assertFalse(data["stopped"])
            self.assertFalse(data["running"])
            self.assertEqual(data["pid"], 0)
            self.assertIn("nothing was stopped", data["text"].lower())
        time.sleep(0.2)
        self.assertIsNone(self.ledger.daemon_lock_owner())
        self.assertFalse((self.home / "daemon.log").exists())

        code, text = self._raw("daemon", "--stop")
        self.assertEqual(code, 0)
        self.assertIn("nothing was stopped", text.lower())

    def test_start_after_stop_starts_a_fresh_worker(self) -> None:
        old = self._start_worker()
        code, data, _ = self._json("daemon", "--stop")
        self.assertEqual(code, 0)
        self.assertTrue(data["stopped"])
        self.assertEqual(old.wait(timeout=10), 0)

        data = self._ensure_worker()
        self.assertTrue(data["started"])
        new_pid = int(data["pid"])
        self.assertNotEqual(new_pid, old.pid)
        self.assertTrue(data["ok"])

        deadline = time.monotonic() + 10
        owner = None
        while time.monotonic() < deadline:
            owner = self.ledger.daemon_lock_owner()
            if owner is not None and int(owner["pid"]) == new_pid:
                break
            time.sleep(0.05)
        assert owner is not None
        self.assertEqual(int(owner["pid"]), new_pid)
        self.assertEqual(owner["version"], ENGINE_VERSION)

        code, data, _ = self._json("daemon", "--status")
        self.assertEqual(code, 0)
        self.assertTrue(data["running"])
        self.assertEqual(data["pid"], new_pid)
        self.assertEqual(data["version"], ENGINE_VERSION)

    def test_stop_does_not_end_another_engine_worker(self) -> None:
        other_home = self.root / "other"
        other = self._start_worker(home=other_home)
        worker = self._start_worker()

        code, data, _ = self._json("daemon", "--stop")
        self.assertEqual(code, 0)
        self.assertTrue(data["stopped"])
        self.assertEqual(worker.wait(timeout=10), 0)
        self.assertIsNone(self.ledger.daemon_lock_owner())

        self.assertIsNone(other.poll())
        code, data, _ = self._json("daemon", "--status", home=other_home)
        self.assertEqual(code, 0)
        self.assertTrue(data["running"])
        self.assertEqual(data["pid"], other.pid)
        self.assertEqual(data["version"], ENGINE_VERSION)

    def test_stop_does_not_end_an_unrelated_process(self) -> None:
        decoy = subprocess.Popen(
            [sys.executable, "-c", "import time; time.sleep(300)"],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        def cleanup_decoy() -> None:
            if decoy.poll() is None:
                decoy.kill()
            decoy.wait(timeout=10)

        self.addCleanup(cleanup_decoy)
        self.addCleanup(
            self.ledger.release_daemon_lock,
            decoy.pid,
            socket.gethostname(),
        )
        self.assertTrue(
            self.ledger.acquire_daemon_lock(
                decoy.pid,
                socket.gethostname(),
                DAEMON_STALE_SECONDS,
                "0.0.1",
            )
        )

        code, data, _ = self._json("daemon", "--stop")
        self.assertNotEqual(code, 0)
        self._assert_envelope(data)
        self.assertFalse(data["ok"])
        self.assertEqual(data["kind"], "daemon")
        self.assertEqual(data["operation"], "stop")
        self.assertFalse(data["stopped"])
        self.assertTrue(data["error"])
        self.assertIn("not this engine", data["error"])
        self.assertIsNone(decoy.poll())

    def test_stop_does_not_end_the_process_that_issued_the_request(self) -> None:
        self.addCleanup(
            self.ledger.release_daemon_lock,
            os.getpid(),
            socket.gethostname(),
        )
        self.assertTrue(
            self.ledger.acquire_daemon_lock(
                os.getpid(),
                socket.gethostname(),
                DAEMON_STALE_SECONDS,
                ENGINE_VERSION,
            )
        )
        status = daemon_status(self.settings, self.ledger)
        self.assertTrue(status["running"])
        self.assertEqual(status["pid"], os.getpid())

        outcome = stop_daemon(self.settings, self.ledger)
        self.assertFalse(outcome["ok"])
        self.assertFalse(outcome["stopped"])
        self.assertIn("issued the request", outcome["reason"])
        self.assertIsNotNone(self.ledger.daemon_lock_owner())

    def test_a_stop_that_cannot_end_the_worker_fails_with_its_reason(self) -> None:
        worker = self._start_worker()
        os.kill(worker.pid, signal.SIGSTOP)
        self.addCleanup(self._signal_pid, worker.pid, signal.SIGCONT)

        code, data, error = self._json("daemon", "--stop")
        try:
            self.assertNotEqual(code, 0)
            self._assert_envelope(data)
            self.assertFalse(data["ok"])
            self.assertEqual(data["kind"], "daemon")
            self.assertEqual(data["operation"], "stop")
            self.assertFalse(data["stopped"])
            self.assertTrue(data["running"])
            self.assertIn("did not stop", data["error"])
            self.assertIn("did not stop", data["text"])
            self.assertIn("error:", error)
            self.assertIsNone(worker.poll())
        finally:
            os.kill(worker.pid, signal.SIGCONT)

    def test_stop_removes_only_the_endpoint_of_the_worker_it_ends(self) -> None:
        other_home = self.root / "endpoint-other"
        other = self._start_worker(home=other_home)
        worker = self._start_worker()
        own_endpoint = forwarding.endpoint_record_path(self.home)
        other_endpoint = forwarding.endpoint_record_path(other_home)
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            if own_endpoint.exists() and other_endpoint.exists():
                break
            self.assertIsNone(worker.poll())
            self.assertIsNone(other.poll())
            time.sleep(0.05)
        self.assertTrue(own_endpoint.exists())
        self.assertTrue(other_endpoint.exists())

        code, data, _ = self._json("daemon", "--stop")
        self.assertEqual(code, 0, data)
        self.assertTrue(data["stopped"], data)
        self.assertEqual(worker.wait(timeout=10), 0)
        self.assertFalse(own_endpoint.exists())
        self.assertIsNone(other.poll())
        self.assertTrue(other_endpoint.exists())

    def test_stop_skips_cleanup_that_would_hold_the_worker_past_its_limit(
        self,
    ) -> None:
        launcher = self.root / "forgel-launcher.py"
        marker = self.root / "slow-cleanup-called"
        launcher.write_text(
            "import sys\n"
            "import time\n"
            "from pathlib import Path\n"
            "from forgel import forwarding\n"
            "from forgel.ledger import Ledger\n"
            f"marker = Path({str(marker)!r})\n"
            "def slow(*_args, **_kwargs):\n"
            "    marker.write_text('called')\n"
            "    time.sleep(30)\n"
            "Ledger.close = slow\n"
            "Ledger.release_daemon_lock = slow\n"
            "forwarding.DaemonRequestServer.close = slow\n"
            "from forgel.cli import main\n"
            "raise SystemExit(main(sys.argv[1:]))\n",
            encoding="utf-8",
        )
        self.home.mkdir(parents=True, exist_ok=True)
        worker = subprocess.Popen(
            [
                sys.executable,
                str(launcher),
                "daemon",
                "--home",
                str(self.home),
            ],
            cwd=str(REPO_ROOT),
            env={**self.env},
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        self._workers.append(worker)
        deadline = time.monotonic() + 20
        owner = None
        while time.monotonic() < deadline:
            owner = self.ledger.daemon_lock_owner()
            if owner is not None and int(owner["pid"]) == worker.pid:
                break
            if worker.poll() is not None:
                self.fail(
                    "the worker exited before taking the lock "
                    f"(exit {worker.returncode})"
                )
            time.sleep(0.05)
        assert owner is not None

        code, data, _ = self._json("daemon", "--stop")
        self.assertEqual(code, 0, data)
        self.assertTrue(data["stopped"], data)
        self.assertEqual(worker.wait(timeout=10), 0)
        self.assertFalse(
            marker.exists(),
            "cleanup that can hold the stop was invoked",
        )

    def test_all_three_lifecycle_operations_are_recognised(self) -> None:
        code, status, _ = self._json("daemon", "--status")
        self.assertEqual(code, 0, status)
        self.assertNotIn("invalid", status["error"].lower())
        code, stop, _ = self._json("daemon", "--stop")
        self.assertEqual(code, 0, stop)
        self.assertNotIn("invalid", stop["error"].lower())

        started = self._ensure_worker()
        self.assertTrue(started["ok"])
        self.assertTrue(started["running"])

        code, again, _ = self._json("daemon", "--ensure")
        self.assertEqual(code, 0, again)
        self.assertTrue(again["ok"])
        self.assertFalse(again["started"])
        self.assertEqual(again["pid"], started["pid"])
        self.assertNotIn("invalid", again["error"].lower())

        code, text = self._raw("daemon", "--status")
        self.assertEqual(code, 0)
        self.assertIn(str(started["pid"]), text)
        self.assertIn(ENGINE_VERSION, text)


if __name__ == "__main__":
    unittest.main()
