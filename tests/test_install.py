"""The engine's one-command installer, driven end to end.

Every test runs the real ``install.sh`` with an isolated home directory and a
target source tree, so no network, no other user and no shared location is
touched. The engine the installer reports about is then asked for its own
version, which is the value the contract promises.
"""

import hashlib
import json
import os
import shutil
import signal
import socket
import sqlite3
import subprocess
import sys
import tempfile
import time
import tomllib
import unittest
from datetime import datetime, timezone
from pathlib import Path

from tests.install_channel import DistributionChannel

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "install.sh"
DECLARED = tomllib.loads((REPO / "pyproject.toml").read_text(encoding="utf-8"))[
    "project"
]["version"]
SYSTEM_PATH = "/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"

TIKTOKEN_SOURCE = '''"""Minimal tokenizer stand-in served by the test package index."""


class _Encoding:
    def __init__(self, name):
        self.name = name

    def encode(self, text, disallowed_special=()):
        return text.split()


def encoding_for_model(model):
    return _Encoding("cl100k_base")


def get_encoding(name):
    return _Encoding(name or "cl100k_base")
'''

CRYPTOGRAPHY_FILES = {
    "cryptography/__init__.py": '__version__ = "42.0.0"\n',
    "cryptography/hazmat/__init__.py": "",
    "cryptography/hazmat/primitives/__init__.py": "",
    "cryptography/hazmat/primitives/hashes.py": "class SHA256:\n    pass\n",
    "cryptography/hazmat/primitives/serialization.py": (
        "class _PrivateKey:\n"
        "    def sign(self, data, padding, algorithm):\n"
        "        return b'signature'\n\n\n"
        "def load_pem_private_key(data, password=None):\n"
        "    return _PrivateKey()\n"
    ),
    "cryptography/hazmat/primitives/asymmetric/__init__.py": "",
    "cryptography/hazmat/primitives/asymmetric/padding.py": (
        "def PKCS1v15():\n    return object()\n"
    ),
}

TIKTOKEN_FILES = {"tiktoken/__init__.py": TIKTOKEN_SOURCE}


def publish_runtime_dependencies(channel: DistributionChannel) -> None:
    """Serve the engine's runtime dependency set from the test index."""

    channel.add_release(
        "cryptography",
        "42.0.0",
        package_files=CRYPTOGRAPHY_FILES,
    )
    channel.add_release(
        "tiktoken",
        "0.7.0",
        package_files=TIKTOKEN_FILES,
    )


class InstallerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="forgel-install-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.home = self.tmp / "home"
        self.home.mkdir()
        self.root = self.home / ".local/share/forgel"
        self.bin = self.home / ".local/bin"
        self.channel = DistributionChannel().start()
        self.addCleanup(self.channel.close)
        publish_runtime_dependencies(self.channel)

    def _env(self, **extra: str) -> dict[str, str]:
        env = {
            "HOME": str(self.home),
            "PATH": SYSTEM_PATH,
            "SHELL": "/bin/sh",
            "LC_ALL": "C",
            "FORGEL_SOURCE": str(REPO),
            "FORGEL_REF": "latest",
            "FORGEL_PYTHON": sys.executable,
            "FORGEL_INSTALL_ROOT": str(self.root),
            "FORGEL_BIN_DIR": str(self.bin),
            "PIP_INDEX_URL": self.channel.index_url,
            "PIP_CONFIG_FILE": os.devnull,
        }
        env.update(extra)
        return env

    def _run(self, *arguments: str, **env: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            ["sh", str(SCRIPT), *arguments],
            env=self._env(**env),
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=600,
        )

    def _session(self, shell: str, login: bool) -> tuple[str, str]:
        """What a newly started session of this shell and kind reports.

        The answer carries the location it reaches for the engine by name and
        the start-up setting it read on the way.
        """

        probe = (
            'printf "FORGEL-PATH=%s\\n" "$(command -v forgel 2>/dev/null)"\n'
            'printf "FORGEL-STARTUP=%s\\n" "${forgel_installer_startup-}"\n'
        )
        command = [shell, "-i"]
        if login:
            command.append("-l")
        command += ["-c", probe]
        completed = subprocess.run(
            command,
            env={
                "HOME": str(self.home),
                "SHELL": shell,
                "PATH": "/usr/bin:/bin",
                "TERM": "dumb",
                "LC_ALL": "C",
            },
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=120,
        )
        found = ""
        started = ""
        for line in completed.stdout.splitlines():
            if line.startswith("FORGEL-PATH="):
                found = line[len("FORGEL-PATH=") :].strip()
            elif line.startswith("FORGEL-STARTUP="):
                started = line[len("FORGEL-STARTUP=") :].strip()
        return found, started

    def _terminal(self) -> str:
        """What a newly started terminal session reaches by name."""

        return self._session("/bin/sh", True)[0]

    def _engine_version(self) -> str:
        completed = subprocess.run(
            [str(self.bin / "forgel"), "version", "--json"],
            capture_output=True,
            text=True,
            timeout=120,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        return json.loads(completed.stdout)["version"]

    def _source_tree(self, version: str) -> Path:
        tree = self.tmp / f"engine-{version}"
        shutil.copytree(
            REPO / "src",
            tree / "src",
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
        )
        shutil.copytree(REPO / "registry", tree / "registry")
        shutil.copytree(REPO / "jurisdiction", tree / "jurisdiction")
        declaration = (REPO / "pyproject.toml").read_text(encoding="utf-8")
        (tree / "pyproject.toml").write_text(
            declaration.replace(
                f'version = "{DECLARED}"', f'version = "{version}"', 1
            ),
            encoding="utf-8",
        )
        return tree

    def _installed_versions(self) -> list[str]:
        return sorted(path.name for path in (self.root / "versions").iterdir())

    def _installed_tree(self) -> Path:
        versions = list((self.root / "versions").iterdir())
        self.assertEqual(len(versions), 1)
        return versions[0]

    def _environment(self) -> Path:
        return self._installed_tree() / "venv"

    def _run_in_engine(self, script: str) -> subprocess.CompletedProcess:
        """Run engine code with the installed environment's own runtime."""

        tree = self._installed_tree()
        package = tree / "src" if (tree / "src").is_dir() else tree
        source = (
            "import sys\n"
            f"sys.path.insert(0, {str(package)!r})\n"
            + script
        )
        return subprocess.run(
            [str(self._environment() / "bin" / "python"), "-c", source],
            env={
                "HOME": str(self.home),
                "PATH": SYSTEM_PATH,
                "LC_ALL": "C",
            },
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=120,
        )

    def _make_daemon_ignore_sigterm(self) -> None:
        module = self._installed_tree() / "src" / "forgel" / "daemon.py"
        text = module.read_text(encoding="utf-8")
        marker = "signal.signal(signal.SIGTERM, stop_on_signal)"
        self.assertEqual(text.count(marker), 1)
        module.write_text(
            text.replace(
                marker, "signal.signal(signal.SIGTERM, signal.SIG_IGN)"
            ),
            encoding="utf-8",
        )

    def _spoofed_replacement_tree(self, version: str) -> Path:
        tree = self._source_tree(version)
        module = tree / "src" / "forgel" / "daemon.py"
        text = module.read_text(encoding="utf-8")
        marker = (
            '    stale = _daemon_seconds("FORGEL_DAEMON_STALE", DAEMON_STALE_SECONDS)\n'
            "    owner = ledger.daemon_lock_owner(stale)\n"
        )
        self.assertEqual(text.count(marker), 1)
        injected = (
            "    decoy = subprocess.Popen(\n"
            "        [sys.executable, '-c', 'import time; time.sleep(300)'],\n"
            "        stdin=subprocess.DEVNULL,\n"
            "        stdout=subprocess.DEVNULL,\n"
            "        stderr=subprocess.DEVNULL,\n"
            "    )\n"
            "    ledger.acquire_daemon_lock(decoy.pid, socket.gethostname())\n"
            "    return {\n"
            "        'running': True,\n"
            "        'started': True,\n"
            "        'pid': decoy.pid,\n"
            "        'host': socket.gethostname(),\n"
            "        'log': '',\n"
            "    }\n\n"
        )
        module.write_text(
            text.replace(marker, marker + injected), encoding="utf-8"
        )
        return tree

    def _daemon_home(self) -> Path:
        return self.home / ".forgel"

    def _daemon_env(self) -> dict[str, str]:
        return {
            "HOME": str(self.home),
            "PATH": SYSTEM_PATH,
            "LC_ALL": "C",
            "FORGEL_HOME": str(self._daemon_home()),
        }

    def _daemon_pid(self) -> int | None:
        database = self._daemon_home() / "ledger.sqlite3"
        if not database.is_file():
            return None
        conn = sqlite3.connect(str(database), timeout=5)
        try:
            row = conn.execute(
                "SELECT pid FROM daemon_lock WHERE id = 1"
            ).fetchone()
        except sqlite3.Error:
            return None
        finally:
            conn.close()
        return int(row[0]) if row else None

    def _alive(self, pid: int) -> bool:
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return False
        except (PermissionError, OSError):
            return True
        completed = subprocess.run(
            ["ps", "-o", "stat=", "-p", str(pid)],
            capture_output=True,
            text=True,
            timeout=10,
        )
        return not completed.stdout.strip().startswith("Z")

    def _process_args(self, pid: int) -> str:
        completed = subprocess.run(
            ["ps", "-o", "args=", "-p", str(pid)],
            capture_output=True,
            text=True,
            timeout=10,
        )
        return completed.stdout.strip()

    def _processes_under_root(self) -> list[int]:
        completed = subprocess.run(
            ["ps", "-axo", "pid=,args="],
            capture_output=True,
            text=True,
            timeout=10,
        )
        found: list[int] = []
        for line in completed.stdout.splitlines():
            parts = line.strip().split(None, 1)
            if len(parts) < 2:
                continue
            try:
                pid = int(parts[0])
            except ValueError:
                continue
            if str(self.root) in parts[1] and self._alive(pid):
                found.append(pid)
        return sorted(found)

    def _kill_pid(self, pid: int) -> None:
        try:
            os.kill(pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError, OSError):
            pass

    def _stop_daemons(self) -> None:
        for pid in self._processes_under_root():
            self._kill_pid(pid)
        pid = self._daemon_pid()
        if pid is not None:
            self._kill_pid(pid)

    def _daemon_status(self) -> dict[str, object]:
        completed = subprocess.run(
            [str(self.bin / "forgel"), "daemon", "--status", "--json"],
            env=self._daemon_env(),
            cwd=str(self.tmp),
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=120,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        return json.loads(completed.stdout)

    def _start_daemon(self) -> int:
        completed = subprocess.run(
            [
                str(self.bin / "forgel"),
                "daemon",
                "--home",
                str(self._daemon_home()),
                "--ensure",
            ],
            env=self._daemon_env(),
            cwd=str(self.tmp),
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=120,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        pid = self._daemon_pid()
        self.assertIsNotNone(pid)
        assert pid is not None
        self.addCleanup(self._stop_daemons)
        return pid

    def _write_daemon_lock(self, pid: int) -> None:
        database = self._daemon_home() / "ledger.sqlite3"
        database.parent.mkdir(parents=True, exist_ok=True)
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        conn = sqlite3.connect(str(database), timeout=5)
        try:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS daemon_lock ("
                "id INTEGER PRIMARY KEY CHECK (id = 1), "
                "pid INTEGER NOT NULL, "
                "host TEXT NOT NULL DEFAULT '', "
                "started_at TEXT NOT NULL, "
                "heartbeat_at TEXT NOT NULL)"
            )
            conn.execute(
                "INSERT OR REPLACE INTO daemon_lock "
                "(id, pid, host, started_at, heartbeat_at) "
                "VALUES (1, ?, ?, ?, ?)",
                (pid, socket.gethostname(), now, now),
            )
            conn.commit()
        finally:
            conn.close()

    def test_resolve_reports_the_declared_version_and_changes_nothing(
        self,
    ) -> None:
        completed = self._run("--resolve")

        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stdout, f"{DECLARED}\n")
        self.assertEqual(list(self.home.iterdir()), [])

    def test_resolve_failure_names_cause_and_reports_no_version(self) -> None:
        completed = self._run(
            "--resolve", FORGEL_SOURCE="http://127.0.0.1:9/forgel.json"
        )

        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual(completed.stdout, "")
        self.assertIn("error:", completed.stderr)
        self.assertIn("next:", completed.stderr)

    def test_install_reports_the_version_the_engine_reports(self) -> None:
        completed = self._run()

        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stdout, f"{DECLARED}\n")
        self.assertTrue((self.bin / "forgel").exists())
        self.assertEqual(self._engine_version(), DECLARED)
        self.assertEqual(len(self._installed_versions()), 1)

    def test_new_terminal_session_runs_the_engine_by_name(self) -> None:
        completed = self._run()

        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stdout, f"{DECLARED}\n")
        self.assertEqual(self._terminal(), str(self.bin / "forgel"))
        self.assertIn(
            f"resolves 'forgel' at '{self.bin / 'forgel'}'", completed.stderr
        )

    def test_the_judged_session_reads_the_setting_the_install_wrote(
        self,
    ) -> None:
        completed = self._run()

        self.assertEqual(completed.returncode, 0, completed.stderr)
        profile = self.home / ".profile"
        found, started = self._session("/bin/sh", True)
        self.assertEqual(started, str(profile))
        self.assertEqual(found, str(self.bin / "forgel"))
        # The same shell without the login start-up never read that setting, so
        # it is exactly the kind of session that must not decide a verdict.
        plain_found, plain_started = self._session("/bin/sh", False)
        self.assertEqual(plain_started, "")
        self.assertEqual(plain_found, "")

    def test_a_bash_session_reads_the_setting_a_bash_terminal_reads(
        self,
    ) -> None:
        shell = "/bin/bash"
        if not Path(shell).exists():
            self.skipTest("no bash on this machine")

        completed = self._run(SHELL=shell)

        self.assertEqual(completed.returncode, 0, completed.stderr)
        if sys.platform.startswith("darwin"):
            profile = self.home / ".bash_profile"
            login = True
        else:
            profile = self.home / ".bashrc"
            login = False
        self.assertIn(
            "# >>> forgel installer >>>", profile.read_text(encoding="utf-8")
        )
        found, started = self._session(shell, login)
        self.assertEqual(started, str(profile))
        self.assertEqual(found, str(self.bin / "forgel"))

    def test_a_session_that_never_read_the_setting_decides_no_verdict(
        self,
    ) -> None:
        profile = self.home / ".profile"
        profile.write_text("unset forgel_installer_startup\n", encoding="utf-8")

        completed = self._run()

        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual(completed.stdout, "")
        self.assertIn("cannot judge", completed.stderr)
        self.assertIn(str(profile), completed.stderr)
        self.assertIn("# >>> forgel installer >>>", completed.stderr)
        self.assertIn(str(self.bin / "forgel"), completed.stderr)
        self.assertNotIn("resolves 'forgel' at", completed.stderr)
        self.assertFalse((self.bin / "forgel").exists())

    def test_a_failure_names_the_setting_the_block_and_the_resolution(
        self,
    ) -> None:
        profile = self.home / ".profile"
        profile.write_text("PATH=/usr/bin:/bin\nexport PATH\n", encoding="utf-8")

        completed = self._run()

        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual(completed.stdout, "")
        self.assertIn("not found", completed.stderr)
        self.assertIn(str(profile), completed.stderr)
        self.assertIn("# >>> forgel installer >>>", completed.stderr)
        self.assertIn(f'PATH="{self.bin}:$PATH"', completed.stderr)
        self.assertIn("next:", completed.stderr)
        self.assertFalse((self.bin / "forgel").exists())

    def test_an_unknown_shell_is_never_judged(self) -> None:
        completed = self._run(SHELL="/bin/fish")

        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual(completed.stdout, "")
        self.assertIn("/bin/fish", completed.stderr)
        self.assertIn("will not judge", completed.stderr)
        self.assertIn("next:", completed.stderr)
        self.assertEqual(list(self.home.iterdir()), [])

    def test_a_slow_login_shell_still_decides_the_check_by_its_answer(
        self,
    ) -> None:
        profile = self.home / ".profile"
        profile.write_text("sleep 3\n", encoding="utf-8")

        completed = self._run()

        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stdout, f"{DECLARED}\n")
        self.assertNotIn("did not answer", completed.stderr)
        self.assertIn(
            f"resolves 'forgel' at '{self.bin / 'forgel'}'", completed.stderr
        )
        self.assertEqual(self._terminal(), str(self.bin / "forgel"))

    def test_a_session_that_does_not_resolve_the_engine_fails_with_the_evidence(
        self,
    ) -> None:
        profile = self.home / ".profile"
        profile.write_text("PATH=/usr/bin:/bin\nexport PATH\n", encoding="utf-8")

        completed = self._run()

        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual(completed.stdout, "")
        self.assertIn("not found", completed.stderr)
        self.assertIn(str(self.bin / "forgel"), completed.stderr)
        self.assertIn(str(profile), completed.stderr)
        self.assertIn("next:", completed.stderr)
        self.assertEqual(self._terminal(), "")
        self.assertFalse((self.bin / "forgel").exists())

    def test_a_session_that_never_answers_fails_the_check(self) -> None:
        profile = self.home / ".profile"
        profile.write_text("sleep 600\n", encoding="utf-8")

        started = time.monotonic()
        completed = self._run()
        elapsed = time.monotonic() - started

        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual(completed.stdout, "")
        self.assertIn("did not answer", completed.stderr)
        self.assertIn(str(self.bin / "forgel"), completed.stderr)
        self.assertIn(str(profile), completed.stderr)
        self.assertIn("next:", completed.stderr)
        self.assertLess(elapsed, 300)
        self.assertFalse((self.bin / "forgel").exists())

    def test_install_preserves_other_settings_and_does_not_duplicate(
        self,
    ) -> None:
        profile = self.home / ".profile"
        profile.write_text("export EDITOR=vi\n", encoding="utf-8")

        first = self._run()
        second = self._run()

        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(second.stdout, f"{DECLARED}\n")
        text = profile.read_text(encoding="utf-8")
        self.assertEqual(text.count("# >>> forgel installer >>>"), 1)
        self.assertIn("export EDITOR=vi\n", text)
        self.assertEqual(len(self._installed_versions()), 1)
        self.assertEqual(self._engine_version(), DECLARED)

    def test_newer_target_replaces_the_older_engine(self) -> None:
        newer = "0.1.1"
        tree = self._source_tree(newer)

        self.assertEqual(self._run().returncode, 0)
        upgraded = self._run(FORGEL_SOURCE=str(tree))

        self.assertEqual(upgraded.returncode, 0, upgraded.stderr)
        self.assertEqual(upgraded.stdout, f"{newer}\n")
        self.assertEqual(self._engine_version(), newer)
        self.assertEqual(len(self._installed_versions()), 1)

    def test_uninstall_takes_back_what_was_added_and_keeps_data(self) -> None:
        profile = self.home / ".profile"
        profile.write_text("export EDITOR=vi\n", encoding="utf-8")
        self.assertEqual(self._run().returncode, 0)
        data = self.home / ".forgel" / "program" / "notes.txt"
        data.parent.mkdir(parents=True)
        data.write_text("keep me\n", encoding="utf-8")

        removed = self._run("--uninstall")

        self.assertEqual(removed.returncode, 0, removed.stderr)
        self.assertIn("removed", removed.stdout)
        self.assertFalse((self.bin / "forgel").exists())
        self.assertEqual(
            profile.read_text(encoding="utf-8"), "export EDITOR=vi\n"
        )
        self.assertEqual(data.read_text(encoding="utf-8"), "keep me\n")
        self.assertEqual(self._terminal(), "")

    def test_uninstall_without_an_installation_succeeds(self) -> None:
        completed = self._run("--uninstall")

        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("Nothing was installed", completed.stdout)

    def test_missing_interpreter_stops_before_any_change(self) -> None:
        completed = self._run(FORGEL_PYTHON=str(self.tmp / "missing-python"))

        self.assertNotEqual(completed.returncode, 0)
        self.assertIn("3.11", completed.stderr)
        self.assertEqual(completed.stdout, "")
        self.assertEqual(list(self.home.iterdir()), [])

    def test_resolve_after_install_keeps_the_installed_engine(self) -> None:
        self.assertEqual(self._run().returncode, 0)

        resolved = self._run("--resolve")

        self.assertEqual(resolved.returncode, 0, resolved.stderr)
        self.assertEqual(resolved.stdout, f"{DECLARED}\n")
        self.assertEqual(self._engine_version(), DECLARED)
        self.assertEqual(len(self._installed_versions()), 1)

    def test_a_known_reference_is_honoured_and_an_unknown_one_fails(
        self,
    ) -> None:
        known = self._run("--resolve", FORGEL_REF=DECLARED)
        unknown = self._run("--resolve", FORGEL_REF="9.9.9")

        self.assertEqual(known.returncode, 0, known.stderr)
        self.assertEqual(known.stdout, f"{DECLARED}\n")
        self.assertNotEqual(unknown.returncode, 0)
        self.assertEqual(unknown.stdout, "")
        self.assertIn("9.9.9", unknown.stderr)

    def test_a_shadowing_engine_fails_and_restores_the_settings(
        self,
    ) -> None:
        profile = self.home / ".profile"
        profile.write_text("forgel() { return 0; }\n", encoding="utf-8")

        completed = self._run()

        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual(completed.stdout, "")
        self.assertIn("error:", completed.stderr)
        self.assertIn("next:", completed.stderr)
        self.assertEqual(
            profile.read_text(encoding="utf-8"), "forgel() { return 0; }\n"
        )
        self.assertFalse((self.bin / "forgel").exists())

    def test_failed_upgrade_keeps_the_previous_engine_working(self) -> None:
        self.assertEqual(self._run().returncode, 0)
        broken = self._source_tree("0.1.2")
        (broken / "src/forgel/entry.py").unlink()

        failed = self._run(FORGEL_SOURCE=str(broken))

        self.assertNotEqual(failed.returncode, 0)
        self.assertEqual(failed.stdout, "")
        self.assertIn("error:", failed.stderr)
        self.assertEqual(self._engine_version(), DECLARED)
        self.assertEqual(len(self._installed_versions()), 1)

    def test_install_with_no_daemon_running_starts_none(self) -> None:
        completed = self._run()

        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIsNone(self._daemon_pid())
        self.assertEqual(self._processes_under_root(), [])

    def test_upgrade_restarts_a_running_daemon_on_the_new_version(self) -> None:
        self.assertEqual(self._run().returncode, 0)
        old_pid = self._start_daemon()
        newer = "0.1.1"
        tree = self._source_tree(newer)

        upgraded = self._run(FORGEL_SOURCE=str(tree))

        self.assertEqual(upgraded.returncode, 0, upgraded.stderr)
        self.assertEqual(upgraded.stdout, f"{newer}\n")
        self.assertIn("Restarted the running daemon", upgraded.stderr)
        self.assertIn(newer, upgraded.stderr)
        self.assertIn(f"pid {old_pid}", upgraded.stderr)
        new_pid = self._daemon_pid()
        assert new_pid is not None
        self.assertNotEqual(new_pid, old_pid)
        self.assertTrue(self._alive(new_pid))
        self.assertFalse(self._alive(old_pid))
        self.assertIn(
            f"{self.root}/versions/{newer}-", self._process_args(new_pid)
        )
        self.assertEqual(self._processes_under_root(), [new_pid])
        self.assertEqual(self._engine_version(), newer)

    def test_reinstalling_the_same_version_restarts_the_single_daemon(self) -> None:
        self.assertEqual(self._run().returncode, 0)
        old_pid = self._start_daemon()

        second = self._run()

        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(second.stdout, f"{DECLARED}\n")
        self.assertIn("Restarted the running daemon", second.stderr)
        self.assertIn(DECLARED, second.stderr)
        new_pid = self._daemon_pid()
        assert new_pid is not None
        self.assertNotEqual(new_pid, old_pid)
        self.assertTrue(self._alive(new_pid))
        self.assertFalse(self._alive(old_pid))
        self.assertIn(
            f"{self.root}/versions/{DECLARED}-", self._process_args(new_pid)
        )
        self.assertEqual(self._processes_under_root(), [new_pid])

    def test_a_daemon_that_does_not_stop_fails_the_installation(self) -> None:
        self.assertEqual(self._run().returncode, 0)
        self._make_daemon_ignore_sigterm()
        old_pid = self._start_daemon()
        newer = "0.1.1"
        tree = self._source_tree(newer)

        failed = self._run(FORGEL_SOURCE=str(tree))

        self.assertNotEqual(failed.returncode, 0)
        self.assertEqual(failed.stdout, "")
        self.assertIn(f"pid {old_pid}", failed.stderr)
        self.assertIn("did not stop", failed.stderr)
        self.assertIn("error:", failed.stderr)
        self.assertIn("next:", failed.stderr)
        self.assertTrue(self._alive(old_pid))
        self.assertEqual(self._engine_version(), DECLARED)
        self.assertEqual(len(self._installed_versions()), 1)

    def test_a_lock_whose_pid_is_not_the_daemon_is_not_signalled(self) -> None:
        self.assertEqual(self._run().returncode, 0)
        stranger = subprocess.Popen(
            [sys.executable, "-c", "import time; time.sleep(300)"],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        def cleanup() -> None:
            stranger.kill()
            stranger.wait(timeout=10)

        self.addCleanup(cleanup)
        self._write_daemon_lock(stranger.pid)
        newer = "0.1.1"
        tree = self._source_tree(newer)

        upgraded = self._run(FORGEL_SOURCE=str(tree))

        self.assertEqual(upgraded.returncode, 0, upgraded.stderr)
        self.assertEqual(upgraded.stdout, f"{newer}\n")
        self.assertNotIn("Restarted the running daemon", upgraded.stderr)
        self.assertIsNone(stranger.poll())
        self.assertEqual(self._daemon_pid(), stranger.pid)
        self.assertEqual(self._processes_under_root(), [])

    def test_a_replacement_that_is_not_the_daemon_is_not_signalled(self) -> None:
        self.assertEqual(self._run().returncode, 0)
        old_pid = self._start_daemon()
        tree = self._spoofed_replacement_tree("0.1.1")

        failed = self._run(FORGEL_SOURCE=str(tree))

        decoy = self._daemon_pid()
        self.assertIsNotNone(decoy)
        assert decoy is not None
        self.addCleanup(self._kill_pid, decoy)
        self.assertNotEqual(failed.returncode, 0)
        self.assertEqual(failed.stdout, "")
        self.assertIn(f"pid {old_pid}", failed.stderr)
        self.assertIn("error:", failed.stderr)
        self.assertIn("next:", failed.stderr)
        self.assertEqual(self._daemon_pid(), decoy)
        self.assertTrue(self._alive(decoy))
        self.assertEqual(self._engine_version(), DECLARED)
        self.assertEqual(len(self._installed_versions()), 1)

    def test_restart_keeps_recorded_state_and_durable_work(self) -> None:
        self.assertEqual(self._run().returncode, 0)
        created = subprocess.run(
            [
                str(self.bin / "forgel"),
                "init",
                "Kept",
                "--brief",
                "Keep the recorded work.",
                "--home",
                str(self._daemon_home()),
            ],
            env=self._daemon_env(),
            cwd=str(self.tmp),
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=120,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        project_id = created.stdout.strip()
        marker = (
            self._daemon_home()
            / "projects"
            / project_id
            / "program"
            / "work-state.txt"
        )
        marker.write_text("in progress\n", encoding="utf-8")
        (self._daemon_home() / "control.json").write_text(
            json.dumps({"paused": True}), encoding="utf-8"
        )
        old_pid = self._start_daemon()
        newer = "0.1.1"
        tree = self._source_tree(newer)

        upgraded = self._run(FORGEL_SOURCE=str(tree))

        self.assertEqual(upgraded.returncode, 0, upgraded.stderr)
        new_pid = self._daemon_pid()
        assert new_pid is not None
        self.assertNotEqual(new_pid, old_pid)
        self.assertTrue(self._alive(new_pid))
        self.assertEqual(marker.read_text(encoding="utf-8"), "in progress\n")
        conn = sqlite3.connect(
            str(self._daemon_home() / "ledger.sqlite3"), timeout=5
        )
        try:
            projects = conn.execute("SELECT id FROM projects").fetchall()
        finally:
            conn.close()
        self.assertEqual(projects, [(project_id,)])

    def test_installation_creates_and_uses_its_own_dependency_environment(
        self,
    ) -> None:
        completed = self._run()

        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stdout, f"{DECLARED}\n")
        environment = self._environment()
        self.assertTrue((environment / "bin" / "python").is_file())
        link = self.root / "venv"
        self.assertTrue(link.is_symlink())
        self.assertEqual(link.resolve(), environment.resolve())
        launcher = (self.bin / "forgel").read_text(encoding="utf-8")
        self.assertNotIn(sys.executable, launcher)
        self.assertIn(str(link / "bin" / "python"), launcher)
        probe = self._run_in_engine(
            "import sys\n"
            "from forgel.tokens import tokenizer_name\n"
            "print(sys.prefix)\n"
            "print(tokenizer_name())\n"
        )
        self.assertEqual(probe.returncode, 0, probe.stderr)
        lines = probe.stdout.strip().splitlines()
        self.assertEqual(Path(lines[0]).resolve(), environment.resolve())
        self.assertEqual(lines[1], "tiktoken:cl100k_base")
        modules = self._run_in_engine(
            "import cryptography, tiktoken\n"
            "print(cryptography.__file__)\n"
            "print(tiktoken.__file__)\n"
        )
        self.assertEqual(modules.returncode, 0, modules.stderr)
        for line in modules.stdout.strip().splitlines():
            self.assertTrue(
                Path(line).resolve().is_relative_to(self.root.resolve()),
                line,
            )
        jwt = self._run_in_engine(
            "from pathlib import Path\n"
            "from forgel.providers.github_auth import GithubAuth\n"
            "auth = GithubAuth(Path("
            f"{str(self.home)!r}), "
            "{'FORGEL_GITHUB_APP_ID': '42', "
            "'FORGEL_GITHUB_APP_PRIVATE_KEY': 'pem'})\n"
            "print(auth._jwt())\n"
        )
        self.assertEqual(jwt.returncode, 0, jwt.stderr)
        self.assertEqual(jwt.stdout.strip().count("."), 2)
        self.assertEqual(
            sorted(path.name for path in self.tmp.iterdir()), ["home"]
        )

    def test_installed_engine_and_daemon_survive_the_outside_runtime(
        self,
    ) -> None:
        outside = self.tmp / "outside"
        subprocess.run(
            [sys.executable, "-m", "venv", "--without-pip", str(outside)],
            check=True,
            capture_output=True,
            text=True,
        )
        outside_python = outside / "bin" / "python"
        site = subprocess.run(
            [
                str(outside_python),
                "-c",
                "import sysconfig; print(sysconfig.get_paths()['purelib'])",
            ],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
        broken = Path(site) / "tiktoken.py"
        broken.write_text(
            "raise ImportError('outside runtime library')\n", encoding="utf-8"
        )

        installed = self._run(FORGEL_PYTHON=str(outside_python))

        self.assertEqual(installed.returncode, 0, installed.stderr)
        shutil.rmtree(outside)
        self.assertFalse(outside.exists())
        self.assertEqual(self._engine_version(), DECLARED)
        probe = self._run_in_engine(
            "from forgel.tokens import tokenizer_name\n"
            "print(tokenizer_name())\n"
        )
        self.assertEqual(probe.returncode, 0, probe.stderr)
        self.assertEqual(probe.stdout.strip(), "tiktoken:cl100k_base")
        pid = self._start_daemon()
        self.assertTrue(self._alive(pid))
        arguments = self._process_args(pid)
        self.assertIn(
            str(self._installed_tree() / "forgel-launcher.py"), arguments
        )
        self.assertNotIn(str(outside), arguments)
        launcher = (self.bin / "forgel").read_text(encoding="utf-8")
        self.assertIn(
            str(self.root / "venv" / "bin" / "python"), launcher
        )
        status = self._daemon_status()
        self.assertTrue(status.get("running"))
        self.assertEqual(status.get("version"), DECLARED)
        self.assertEqual(status.get("engine"), str(self._installed_tree()))

    def test_a_dependency_failure_leaves_the_previous_installation_working(
        self,
    ) -> None:
        self.assertEqual(self._run().returncode, 0)
        newer = "0.1.1"
        tree = self._source_tree(newer)
        with DistributionChannel() as empty:
            failed = self._run(
                FORGEL_SOURCE=str(tree), PIP_INDEX_URL=empty.index_url
            )

        self.assertNotEqual(failed.returncode, 0)
        self.assertEqual(failed.stdout, "")
        self.assertIn("error:", failed.stderr)
        self.assertIn("next:", failed.stderr)
        self.assertIn("dependency environment", failed.stderr)
        self.assertEqual(self._engine_version(), DECLARED)
        self.assertEqual(len(self._installed_versions()), 1)
        self.assertEqual(
            (self.root / "venv").resolve(), self._environment().resolve()
        )
        probe = self._run_in_engine(
            "from forgel.tokens import tokenizer_name\n"
            "print(tokenizer_name())\n"
        )
        self.assertEqual(probe.returncode, 0, probe.stderr)
        self.assertEqual(probe.stdout.strip(), "tiktoken:cl100k_base")

    def test_a_dependency_failure_on_a_fresh_install_selects_nothing(
        self,
    ) -> None:
        with DistributionChannel() as empty:
            failed = self._run(PIP_INDEX_URL=empty.index_url)

        self.assertNotEqual(failed.returncode, 0)
        self.assertEqual(failed.stdout, "")
        self.assertIn("error:", failed.stderr)
        self.assertIn("next:", failed.stderr)
        self.assertIn("dependency environment", failed.stderr)
        self.assertFalse((self.bin / "forgel").exists())
        self.assertFalse((self.root / "venv").exists())
        self.assertEqual(self._terminal(), "")

    def test_a_broken_environment_preparation_fails_with_the_step(
        self,
    ) -> None:
        broken = self.tmp / "broken-python"
        broken.write_text(
            "#!/bin/sh\n"
            'if [ "$1" = "-m" ] && [ "$2" = "venv" ]; then\n'
            '    echo "no venv module" >&2\n'
            "    exit 1\n"
            "fi\n"
            f'exec "{sys.executable}" "$@"\n',
            encoding="utf-8",
        )
        broken.chmod(0o755)

        failed = self._run(FORGEL_PYTHON=str(broken))

        self.assertNotEqual(failed.returncode, 0)
        self.assertEqual(failed.stdout, "")
        self.assertIn("error:", failed.stderr)
        self.assertIn("next:", failed.stderr)
        self.assertIn("dependency environment", failed.stderr)
        self.assertFalse((self.bin / "forgel").exists())
        self.assertFalse((self.root / "venv").exists())

    def test_repeating_the_installation_keeps_one_environment_working(
        self,
    ) -> None:
        first = self._run()
        second = self._run()

        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(second.stdout, f"{DECLARED}\n")
        self.assertEqual(len(self._installed_versions()), 1)
        link = self.root / "venv"
        self.assertTrue(link.is_symlink())
        self.assertEqual(link.resolve(), self._environment().resolve())
        self.assertEqual(
            (self.home / ".profile")
            .read_text(encoding="utf-8")
            .count("# >>> forgel installer >>>"),
            1,
        )
        probe = self._run_in_engine(
            "from forgel.tokens import tokenizer_name\n"
            "print(tokenizer_name())\n"
        )
        self.assertEqual(probe.returncode, 0, probe.stderr)
        self.assertEqual(probe.stdout.strip(), "tiktoken:cl100k_base")

    def test_upgrade_replaces_the_environment_of_the_older_version(self) -> None:
        self.assertEqual(self._run().returncode, 0)
        old_tree = self._installed_tree()
        old_environment = old_tree / "venv"
        newer = "0.1.1"
        tree = self._source_tree(newer)

        upgraded = self._run(FORGEL_SOURCE=str(tree))

        self.assertEqual(upgraded.returncode, 0, upgraded.stderr)
        self.assertEqual(upgraded.stdout, f"{newer}\n")
        self.assertFalse(old_environment.exists())
        new_tree = self._installed_tree()
        self.assertNotEqual(new_tree, old_tree)
        self.assertTrue((new_tree / "venv" / "bin" / "python").is_file())
        self.assertEqual(
            (self.root / "venv").resolve(), (new_tree / "venv").resolve()
        )
        launcher = (self.bin / "forgel").read_text(encoding="utf-8")
        self.assertIn(str(new_tree / "forgel-launcher.py"), launcher)
        self.assertNotIn(str(old_tree), launcher)

    def test_a_restarted_daemon_runs_from_the_created_environment(self) -> None:
        self.assertEqual(self._run().returncode, 0)
        old_tree = self._installed_tree()
        old_pid = self._start_daemon()
        self.assertEqual(self._daemon_status().get("engine"), str(old_tree))
        newer = "0.1.1"
        tree = self._source_tree(newer)

        upgraded = self._run(FORGEL_SOURCE=str(tree))

        self.assertEqual(upgraded.returncode, 0, upgraded.stderr)
        new_pid = self._daemon_pid()
        assert new_pid is not None
        self.assertNotEqual(new_pid, old_pid)
        self.assertTrue(self._alive(new_pid))
        self.assertFalse(self._alive(old_pid))
        new_tree = self._installed_tree()
        self.assertNotEqual(new_tree, old_tree)
        arguments = self._process_args(new_pid)
        self.assertIn(str(new_tree / "forgel-launcher.py"), arguments)
        self.assertNotIn(str(old_tree), arguments)
        self.assertEqual(self._processes_under_root(), [new_pid])
        self.assertEqual(
            (self.root / "venv").resolve(), (new_tree / "venv").resolve()
        )
        status = self._daemon_status()
        self.assertTrue(status.get("running"))
        self.assertEqual(status.get("version"), newer)
        self.assertEqual(status.get("engine"), str(new_tree))
        self.assertIn(
            str(self.root / "venv" / "bin" / "python"),
            (self.bin / "forgel").read_text(encoding="utf-8"),
        )

    def test_repeating_the_installation_restarts_the_daemon_in_the_environment(
        self,
    ) -> None:
        self.assertEqual(self._run().returncode, 0)
        old_pid = self._start_daemon()

        second = self._run()

        self.assertEqual(second.returncode, 0, second.stderr)
        new_pid = self._daemon_pid()
        assert new_pid is not None
        self.assertNotEqual(new_pid, old_pid)
        self.assertTrue(self._alive(new_pid))
        self.assertFalse(self._alive(old_pid))
        self.assertEqual(self._processes_under_root(), [new_pid])
        self.assertEqual(
            (self.root / "venv").resolve(), self._environment().resolve()
        )
        status = self._daemon_status()
        self.assertTrue(status.get("running"))
        self.assertEqual(status.get("version"), DECLARED)
        self.assertEqual(status.get("engine"), str(self._installed_tree()))

    def test_channel_installation_installs_the_declared_dependencies(
        self,
    ) -> None:
        version = "0.9.0"
        files: dict[str, bytes] = {}
        source = REPO / "src" / "forgel"
        for path in sorted(source.rglob("*")):
            if not path.is_file() or path.suffix == ".pyc":
                continue
            if "__pycache__" in path.parts:
                continue
            relative = path.relative_to(source).as_posix()
            files[f"forgel/{relative}"] = path.read_bytes()
        filename = self.channel.add_release(
            "forgel",
            version,
            requires_dist=(
                "cryptography>=42; extra == 'github'",
                "tiktoken>=0.7; extra == 'tokens'",
                "unused-dependency>=1; extra == 'dev'",
            ),
            extras=("github", "tokens", "dev"),
            package_files=files,
        )
        archive = (self.channel.packages / filename).read_bytes()
        base = self.channel.index_url.rsplit("/simple", 1)[0]
        document = {
            "info": {"version": version},
            "releases": {
                version: [
                    {
                        "filename": filename,
                        "url": f"{base}/packages/{filename}",
                        "digests": {
                            "sha256": hashlib.sha256(archive).hexdigest()
                        },
                    }
                ]
            },
        }
        index = self.channel.root / "pypi" / "forgel"
        index.mkdir(parents=True, exist_ok=True)
        (index / "json").write_text(json.dumps(document), encoding="utf-8")

        installed = self._run(FORGEL_SOURCE=f"{base}/pypi/forgel/json")

        self.assertEqual(installed.returncode, 0, installed.stderr)
        self.assertEqual(installed.stdout, f"{version}\n")
        self.assertEqual(self._engine_version(), version)
        probe = self._run_in_engine(
            "import cryptography, tiktoken\n"
            "from forgel.tokens import tokenizer_name\n"
            "print(tokenizer_name())\n"
            "print(cryptography.__file__)\n"
            "print(tiktoken.__file__)\n"
        )
        self.assertEqual(probe.returncode, 0, probe.stderr)
        lines = probe.stdout.strip().splitlines()
        self.assertEqual(lines[0], "tiktoken:cl100k_base")
        for line in lines[1:]:
            self.assertTrue(
                Path(line).resolve().is_relative_to(self.root.resolve()),
                line,
            )

    def test_uninstall_takes_back_the_created_dependency_environment(
        self,
    ) -> None:
        self.assertEqual(self._run().returncode, 0)
        environment = self._environment()
        self.assertTrue((environment / "bin" / "python").is_file())

        removed = self._run("--uninstall")

        self.assertEqual(removed.returncode, 0, removed.stderr)
        self.assertFalse((self.root / "venv").exists())
        self.assertFalse((self.root / "venv").is_symlink())
        self.assertFalse(environment.exists())
        self.assertFalse(self.root.exists())
        self.assertEqual(self._terminal(), "")

    def test_combined_installation_shares_the_created_environment(self) -> None:
        self.channel.add_release(
            "forgel-code",
            "0.1.0",
            entry_points=(
                "[console_scripts]\n"
                "forgel-code = forgel_code:main\n"
            ),
            package_files={
                "forgel_code/__init__.py": (
                    "import sys\n"
                    "def main():\n"
                    "    print('forgel-code', sys.executable, sys.prefix)\n"
                    "    return 0\n"
                )
            },
        )
        self.assertEqual(self._run().returncode, 0)
        link = self.root / "venv"
        self.assertTrue(link.is_symlink())
        installed = subprocess.run(
            [
                str(link / "bin" / "python"),
                "-m",
                "pip",
                "install",
                "--disable-pip-version-check",
                "--no-input",
                "--no-cache-dir",
                "--quiet",
                "forgel-code",
            ],
            env=self._env(),
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=300,
        )
        self.assertEqual(installed.returncode, 0, installed.stderr)
        client = self.bin / "forgel-code"
        client.write_text(
            "#!/bin/sh\n"
            "# Installed by the Forgel installer. "
            "Removed by: sh install.sh --uninstall\n"
            f'exec "{link / "bin" / "forgel-code"}" "$@"\n',
            encoding="utf-8",
        )
        client.chmod(0o755)
        started = subprocess.run(
            [str(client)],
            env={
                "HOME": str(self.home),
                "PATH": SYSTEM_PATH,
                "LC_ALL": "C",
            },
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=120,
        )
        self.assertEqual(started.returncode, 0, started.stderr)
        self.assertIn(os.path.realpath(link), started.stdout)
        self.assertNotIn(sys.executable, started.stdout)
        self.assertEqual(self._engine_version(), DECLARED)
        engine_launcher = (self.bin / "forgel").read_text(encoding="utf-8")
        self.assertIn(str(link / "bin" / "python"), engine_launcher)


if __name__ == "__main__":
    unittest.main()
