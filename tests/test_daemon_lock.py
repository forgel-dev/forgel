from __future__ import annotations

import os
import socket
import tempfile
import threading
import unittest
from pathlib import Path

from forgel.config import Settings
from forgel.daemon import ensure_daemon, run_daemon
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


if __name__ == "__main__":
    unittest.main()
