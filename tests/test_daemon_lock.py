from __future__ import annotations

import os
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

from forgel.config import Settings
from forgel.daemon import (
    DAEMON_STALE_SECONDS,
    acquire_daemon,
    ensure_daemon,
    release_daemon,
    run_daemon,
)
from forgel.ledger import Ledger

REPO_ROOT = Path(__file__).resolve().parents[1]


class DaemonLockTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.settings = Settings(
            home=Path(self._tmp.name),
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        self.host = socket.gethostname()

    def test_one_live_lock_holds_the_slot(self) -> None:
        self.assertTrue(
            self.ledger.acquire_daemon_lock(os.getpid(), self.host)
        )
        self.assertFalse(
            self.ledger.acquire_daemon_lock(os.getpid() + 1, self.host)
        )
        owner = self.ledger.daemon_lock_owner()
        assert owner is not None
        self.assertEqual(owner["pid"], os.getpid())

    def test_a_dead_process_does_not_hold_the_slot(self) -> None:
        self.assertTrue(
            self.ledger.acquire_daemon_lock(999_999, self.host)
        )
        self.assertTrue(
            self.ledger.acquire_daemon_lock(os.getpid(), self.host)
        )
        owner = self.ledger.daemon_lock_owner()
        assert owner is not None
        self.assertEqual(owner["pid"], os.getpid())

    def test_heartbeat_and_release_belong_to_the_owner(self) -> None:
        self.assertTrue(
            self.ledger.acquire_daemon_lock(os.getpid(), self.host)
        )
        self.assertTrue(
            self.ledger.heartbeat_daemon_lock(os.getpid(), self.host)
        )
        self.assertFalse(
            self.ledger.heartbeat_daemon_lock(os.getpid() + 1, self.host)
        )
        self.ledger.release_daemon_lock(os.getpid(), self.host)
        self.assertIsNone(self.ledger.daemon_lock_owner())

    def test_the_heartbeat_works_from_its_own_thread(self) -> None:
        self.assertTrue(
            self.ledger.acquire_daemon_lock(os.getpid(), self.host)
        )
        renewed: list[bool] = []

        def beat() -> None:
            renewed.append(
                self.ledger.heartbeat_daemon_lock(os.getpid(), self.host)
            )

        thread = threading.Thread(target=beat)
        thread.start()
        thread.join(5)
        self.assertEqual(renewed, [True])

    def test_a_heartbeat_failure_retries_instead_of_stopping(self) -> None:
        real = self.ledger.heartbeat_daemon_lock
        calls: list[int] = []

        def flaky(pid: int, host: str) -> bool:
            calls.append(1)
            if len(calls) == 1:
                raise RuntimeError("database is locked")
            return real(pid, host)

        with mock.patch.dict(
            os.environ, {"FORGEL_DAEMON_HEARTBEAT": "0.02"}
        ):
            with mock.patch.object(
                self.ledger, "heartbeat_daemon_lock", side_effect=flaky
            ):
                lease = acquire_daemon(
                    self.ledger, log=lambda _m: None
                )
                assert lease is not None
                time.sleep(0.2)
                _pid, _host, _stop, lost, thread = lease
                self.assertFalse(lost.is_set())
                self.assertTrue(thread.is_alive())
                release_daemon(self.ledger, lease)
        self.assertGreaterEqual(len(calls), 2)

    def test_the_stale_window_is_twenty_minutes(self) -> None:
        self.assertEqual(DAEMON_STALE_SECONDS, 1_200.0)

    def test_the_daemon_does_not_run_while_a_live_lock_exists(self) -> None:
        self.assertTrue(
            self.ledger.acquire_daemon_lock(os.getpid(), self.host)
        )
        logs: list[str] = []
        cycles = run_daemon(
            self.settings, self.ledger, once=True, log=logs.append
        )
        self.assertEqual(cycles, 0)
        self.assertTrue(any("another runtime" in line for line in logs))

    def test_ensure_reports_a_live_daemon_without_starting_another(self) -> None:
        self.assertTrue(
            self.ledger.acquire_daemon_lock(os.getpid(), self.host)
        )
        info = ensure_daemon(
            self.settings, self.ledger, log=lambda _m: None
        )
        self.assertTrue(info["running"])
        self.assertFalse(info["started"])
        self.assertEqual(info["pid"], os.getpid())

    def test_sigterm_stops_the_daemon_and_releases_the_lock(self) -> None:
        script = (
            "from pathlib import Path\n"
            "from forgel.config import Settings\n"
            "from forgel.ledger import Ledger\n"
            "from forgel.daemon import run_daemon\n"
            f"root = Path({str(REPO_ROOT)!r})\n"
            f"home = Path({str(self.settings.home)!r})\n"
            "settings = Settings(\n"
            "    home=home,\n"
            "    registry_path=root / 'registry' / 'recipes.json',\n"
            "    templates_path=root / 'src' / 'forgel' / 'templates',\n"
            "    jurisdiction_path=root / 'jurisdiction',\n"
            ")\n"
            "ledger = Ledger(settings.db_path)\n"
            "run_daemon(settings, ledger, interval=5.0, log=lambda _m: None)\n"
        )
        environment = {
            **os.environ,
            "PYTHONPATH": str(REPO_ROOT / "src"),
        }
        process = subprocess.Popen(
            [sys.executable, "-c", script],
            env=environment,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        def cleanup() -> None:
            if process.poll() is None:
                process.kill()
            process.wait(timeout=10)

        self.addCleanup(cleanup)
        deadline = time.monotonic() + 15
        owner = None
        while time.monotonic() < deadline:
            owner = self.ledger.daemon_lock_owner()
            if owner is not None or process.poll() is not None:
                break
            time.sleep(0.05)
        assert owner is not None
        self.assertEqual(owner["pid"], process.pid)

        process.terminate()

        self.assertEqual(process.wait(timeout=15), 0)
        self.assertIsNone(self.ledger.daemon_lock_owner())

    def _start_daemon_process(
        self, setup: str = "", verify: str = ""
    ) -> subprocess.Popen:
        script = (
            "import signal\n"
            "from pathlib import Path\n"
            "from forgel.config import Settings\n"
            "from forgel.ledger import Ledger\n"
            "from forgel.daemon import run_daemon\n"
            f"root = Path({str(REPO_ROOT)!r})\n"
            f"home = Path({str(self.settings.home)!r})\n"
            "settings = Settings(\n"
            "    home=home,\n"
            "    registry_path=root / 'registry' / 'recipes.json',\n"
            "    templates_path=root / 'src' / 'forgel' / 'templates',\n"
            "    jurisdiction_path=root / 'jurisdiction',\n"
            ")\n"
            f"{setup}"
            "ledger = Ledger(settings.db_path)\n"
            "run_daemon(settings, ledger, interval=5.0, log=lambda _m: None)\n"
            f"{verify}"
        )
        environment = {
            **os.environ,
            "PYTHONPATH": str(REPO_ROOT / "src"),
        }
        process = subprocess.Popen(
            [sys.executable, "-c", script],
            env=environment,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        def cleanup() -> None:
            if process.poll() is None:
                process.kill()
            process.wait(timeout=10)

        self.addCleanup(cleanup)
        return process

    def _wait_for_lock_owner(self, process: subprocess.Popen) -> None:
        deadline = time.monotonic() + 15
        owner = None
        while time.monotonic() < deadline:
            owner = self.ledger.daemon_lock_owner()
            if owner is not None or process.poll() is not None:
                break
            time.sleep(0.05)
        assert owner is not None
        self.assertEqual(owner["pid"], process.pid)

    def _assert_a_later_run_takes_the_slot(self) -> None:
        cycles = run_daemon(
            self.settings, self.ledger, once=True, log=lambda _m: None
        )
        self.assertEqual(cycles, 1)

    def test_sigint_stops_the_daemon_even_when_it_was_ignored(self) -> None:
        process = self._start_daemon_process(
            setup="signal.signal(signal.SIGINT, signal.SIG_IGN)\n"
        )
        self._wait_for_lock_owner(process)

        process.send_signal(signal.SIGINT)

        self.assertEqual(process.wait(timeout=15), 0)
        self.assertIsNone(self.ledger.daemon_lock_owner())

    def test_sigint_stops_the_daemon_and_releases_the_lock(self) -> None:
        process = self._start_daemon_process()
        self._wait_for_lock_owner(process)

        process.send_signal(signal.SIGINT)

        self.assertEqual(process.wait(timeout=15), 0)
        self.assertIsNone(self.ledger.daemon_lock_owner())
        self._assert_a_later_run_takes_the_slot()

    def test_sigterm_stops_the_daemon_even_when_it_was_ignored(self) -> None:
        process = self._start_daemon_process(
            setup="signal.signal(signal.SIGTERM, signal.SIG_IGN)\n"
        )
        self._wait_for_lock_owner(process)

        process.terminate()

        self.assertEqual(process.wait(timeout=15), 0)
        self.assertIsNone(self.ledger.daemon_lock_owner())
        self._assert_a_later_run_takes_the_slot()

    def test_the_inherited_signal_behaviour_is_restored_after_the_stop(
        self,
    ) -> None:
        setup = (
            "def custom(_signum, _frame):\n"
            "    pass\n"
            "\n"
            "signal.signal(signal.SIGINT, signal.SIG_IGN)\n"
            "signal.signal(signal.SIGTERM, custom)\n"
        )
        verify = (
            "restored_int = signal.getsignal(signal.SIGINT) == signal.SIG_IGN\n"
            "restored_term = signal.getsignal(signal.SIGTERM) is custom\n"
            "raise SystemExit(0 if restored_int and restored_term else 1)\n"
        )
        process = self._start_daemon_process(setup=setup, verify=verify)
        self._wait_for_lock_owner(process)

        process.send_signal(signal.SIGINT)

        self.assertEqual(process.wait(timeout=15), 0)
        self.assertIsNone(self.ledger.daemon_lock_owner())


if __name__ == "__main__":
    unittest.main()
