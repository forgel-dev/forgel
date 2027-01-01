"""Resources a test or end-to-end run starts end with it.

Every check here uses real processes: the supervision of a test run, the
liveness watchdog and the engine daemon are exercised with descendants that
detach themselves from the run and one that ignores the request to stop. A
temporary home and the run's own working directories must be gone when the run
ends, and what an earlier aborted run left behind is reaped by the next run
without touching a run that is still alive.
"""

from __future__ import annotations

import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from forgel import test_wrapper, watchdog
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.tasks import create_task, get_task, update_task

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"


def _alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except OSError:
        return False
    result = subprocess.run(
        ["ps", "-o", "stat=", "-p", str(pid)],
        capture_output=True,
        text=True,
        check=False,
    )
    state = result.stdout.strip()
    return bool(state) and not state.startswith("Z")


def _wait_gone(pid: int, seconds: float = 10.0) -> bool:
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if not _alive(pid):
            return True
        time.sleep(0.05)
    return not _alive(pid)


def _wait_for_path(path: Path, seconds: float = 20.0) -> bool:
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if path.exists() and path.read_text(encoding="utf-8").strip():
            return True
        time.sleep(0.05)
    return path.exists()


def _base_env(extra: dict[str, str] | None = None) -> dict[str, str]:
    env = dict(os.environ)
    parts = [
        item for item in env.get("PYTHONPATH", "").split(os.pathsep) if item
    ]
    if str(SRC_ROOT) not in parts:
        parts.insert(0, str(SRC_ROOT))
    env["PYTHONPATH"] = os.pathsep.join(parts)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    if extra:
        env.update(extra)
    return env


def _marked_env(marker: str) -> dict[str, str]:
    """An environment that carries one run marker and nothing inherited."""

    env = {
        "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
        "HOME": os.environ.get("HOME", "/tmp"),
        "TMPDIR": tempfile.gettempdir(),
        test_wrapper.RUN_MARKER_ENV: marker,
    }
    return env


def _wrapper_argv(command: list[str], adapter: str = "overall") -> list[str]:
    return [
        sys.executable,
        "-m",
        "forgel.test_wrapper",
        "--adapter",
        adapter,
        "--",
        *command,
    ]


def _run_wrapper(
    cwd: Path,
    command: list[str],
    *,
    adapter: str = "overall",
    env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        _wrapper_argv(command, adapter),
        cwd=cwd,
        env=env or _base_env(),
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )


def _events(text: str) -> list[dict]:
    return [
        event
        for line in text.splitlines()
        if (event := test_wrapper.parse_event(line)) is not None
    ]


def _leftover_temp_entries() -> set[str]:
    temp = Path(tempfile.gettempdir())
    return {
        path.name
        for path in temp.iterdir()
        if path.name.startswith(test_wrapper.RUN_TEMP_PREFIX)
    }


class SupervisedRunContainmentTest(unittest.TestCase):
    def _detached_test_module(self, root: Path) -> None:
        tests = root / "tests"
        tests.mkdir(parents=True, exist_ok=True)
        if not (tests / "__init__.py").exists():
            (tests / "__init__.py").write_text("", encoding="utf-8")
        (tests / "test_detached.py").write_text(
            "import os\n"
            "import subprocess\n"
            "import sys\n"
            "import time\n"
            "import unittest\n"
            "from pathlib import Path\n"
            "\n"
            "PID_FILE = Path(os.environ['FORGEL_TEST_PID_FILE'])\n"
            "\n"
            "\n"
            "class Detached(unittest.TestCase):\n"
            "    def test_spawns_detached_children(self):\n"
            "        first = subprocess.Popen(\n"
            "            [sys.executable, '-c',"
            " 'import time; time.sleep(300)'],\n"
            "            start_new_session=True,\n"
            "            stdin=subprocess.DEVNULL,\n"
            "            stdout=subprocess.DEVNULL,\n"
            "            stderr=subprocess.DEVNULL,\n"
            "        )\n"
            "        second = subprocess.Popen(\n"
            "            [sys.executable, '-c',\n"
            "             'import signal, time;"
            " signal.signal(signal.SIGTERM, signal.SIG_IGN);"
            " time.sleep(300)'],\n"
            "            start_new_session=True,\n"
            "            stdin=subprocess.DEVNULL,\n"
            "            stdout=subprocess.DEVNULL,\n"
            "            stderr=subprocess.DEVNULL,\n"
            "        )\n"
            "        guard = [\n"
            "            item\n"
            "            for item in os.environ.get('PYTHONPATH', '').split(\n"
            "                os.pathsep\n"
            "            )\n"
            "            if item.endswith('guard')\n"
            "        ]\n"
            "        PID_FILE.write_text(\n"
            "            '%d %d %s %s' % (\n"
            "                first.pid,\n"
            "                second.pid,\n"
            "                os.environ.get('TMPDIR', ''),\n"
            "                guard[-1] if guard else '',\n"
            "            ),\n"
            "            encoding='utf-8',\n"
            "        )\n"
            "        self.assertTrue(first.poll() is None)\n"
            "\n"
            "\n"
            "if __name__ == '__main__':\n"
            "    unittest.main()\n",
            encoding="utf-8",
        )

    def _state(self, path: Path) -> tuple[int, int, Path, Path]:
        parts = path.read_text(encoding="utf-8").split()
        return int(parts[0]), int(parts[1]), Path(parts[2]), Path(parts[3])

    def test_a_supervised_command_ends_its_detached_descendants(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            root = base / "project"
            root.mkdir()
            self._detached_test_module(root)
            pid_file = base / "pids.txt"
            before = _leftover_temp_entries()
            result = _run_wrapper(
                root,
                [
                    sys.executable,
                    "-m",
                    "unittest",
                    "tests.test_detached",
                ],
                adapter="unittest",
                env=_base_env({"FORGEL_TEST_PID_FILE": str(pid_file)}),
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            summary = _events(result.stdout)[-1]
            self.assertEqual(summary["status"], "passed")
            first, second, temp_dir, guard_dir = self._state(pid_file)
            for pid in (first, second):
                self.assertTrue(
                    _wait_gone(pid),
                    f"detached descendant {pid} survived the run",
                )
            self.assertFalse(
                temp_dir.exists(), f"run temp dir {temp_dir} survived"
            )
            self.assertFalse(
                guard_dir.exists(), f"test guard dir {guard_dir} survived"
            )
            self.assertEqual(_leftover_temp_entries(), before)

    def test_interrupted_supervision_ends_descendants_and_removes_temp_dirs(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            root = base / "project"
            root.mkdir()
            self._detached_test_module(root)
            pid_file = base / "pids.txt"
            before = _leftover_temp_entries()
            proc = subprocess.Popen(
                _wrapper_argv(
                    [
                        sys.executable,
                        "-m",
                        "unittest",
                        "tests.test_detached",
                    ],
                    adapter="unittest",
                ),
                cwd=root,
                env=_base_env({"FORGEL_TEST_PID_FILE": str(pid_file)}),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
            )
            self.assertTrue(
                _wait_for_path(pid_file),
                "the supervised command never reported its descendants",
            )
            proc.send_signal(signal.SIGTERM)
            stdout, _stderr = proc.communicate(timeout=30)
            self.assertEqual(proc.returncode, 130, stdout)
            summary = _events(stdout)[-1]
            self.assertEqual(summary["status"], "terminated")
            first, second, temp_dir, guard_dir = self._state(pid_file)
            for pid in (first, second):
                self.assertTrue(
                    _wait_gone(pid),
                    f"detached descendant {pid} survived the interruption",
                )
            self.assertFalse(
                temp_dir.exists(), f"run temp dir {temp_dir} survived"
            )
            self.assertFalse(
                guard_dir.exists(), f"test guard dir {guard_dir} survived"
            )
            self.assertEqual(_leftover_temp_entries(), before)


class WatchdogContainmentTest(unittest.TestCase):
    def test_the_watchdog_ends_a_stopped_commands_detached_and_stubborn_tree(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            pid_file = base / "pids.txt"
            script = (
                "import signal, subprocess, sys, time\n"
                "from pathlib import Path\n"
                "first = subprocess.Popen(\n"
                "    [sys.executable, '-c', 'import time; time.sleep(300)'],\n"
                "    start_new_session=True,\n"
                "    stdin=subprocess.DEVNULL,\n"
                "    stdout=subprocess.DEVNULL,\n"
                "    stderr=subprocess.DEVNULL,\n"
                ")\n"
                "second = subprocess.Popen(\n"
                "    [sys.executable, '-c',\n"
                "     'import signal, time;"
                " signal.signal(signal.SIGTERM, signal.SIG_IGN);"
                " time.sleep(300)'],\n"
                "    start_new_session=True,\n"
                "    stdin=subprocess.DEVNULL,\n"
                "    stdout=subprocess.DEVNULL,\n"
                "    stderr=subprocess.DEVNULL,\n"
                ")\n"
                "Path(%r).write_text('%%d %%d' %% (first.pid, second.pid))\n"
                "time.sleep(300)\n"
            ) % str(pid_file)
            before = sorted(
                path.name
                for path in Path(tempfile.gettempdir()).glob(
                    "forgel-watchdog-*.log"
                )
            )

            class HungJudge:
                def __call__(self, context, evidence):
                    if pid_file.exists():
                        return watchdog.Verdict(hung=True, reason="stuck")
                    return watchdog.Verdict(hung=False, reason="starting")

            env = _marked_env("fr-test-watchdog-owner")
            env.pop(test_wrapper.RUN_MARKER_ENV)
            with mock.patch.dict(
                os.environ,
                {
                    "FORGEL_WATCHDOG_AFTER": "0.05",
                    "FORGEL_WATCHDOG_INTERVAL": "0.05",
                },
            ):
                code, output = watchdog.run_command(
                    [sys.executable, "-c", script],
                    cwd=base,
                    env=env,
                    context=watchdog.CallContext(
                        kind="command",
                        caller="test",
                        detail="detached tree",
                        cwd=str(base),
                    ),
                    diagnoser=HungJudge(),
                )
            self.assertEqual(code, 137, output)
            self.assertTrue(pid_file.exists())
            first, second = (
                int(item) for item in pid_file.read_text().split()
            )
            for pid in (first, second):
                self.assertTrue(
                    _wait_gone(pid),
                    f"descendant {pid} survived the watchdog stop",
                )
            after = sorted(
                path.name
                for path in Path(tempfile.gettempdir()).glob(
                    "forgel-watchdog-*.log"
                )
            )
            self.assertEqual(after, before)


class DaemonStopContainmentTest(unittest.TestCase):
    def _settings(self, home: Path) -> Settings:
        return Settings(
            home=home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            task_qa=True,
            task_review=False,
        )

    def _project_with_task(
        self,
        home: Path,
        name: str,
        script: Path,
        pid_file: Path,
    ) -> tuple[Path, str]:
        settings = self._settings(home)
        ledger = Ledger(settings.db_path)
        try:
            project_id = create_project(
                settings, ledger, name, "A brief.", mode="brownfield"
            )
            project = ledger.get_project(project_id)
            assert project is not None
            layout = ProjectLayout.detect(project["workspace"])
            set_entries(
                layout,
                [
                    {
                        "id": "main",
                        "role": "application",
                        "provider": "local",
                        "url": "",
                        "depends_on": [],
                    }
                ],
            )
            repo = layout.repo_path("main")
            repo.mkdir(parents=True, exist_ok=True)
            task = create_task(
                layout,
                "Run the command",
                ["Do the work"],
                ["The work is done"],
                repo_id="main",
                test_command=[sys.executable, str(script), str(pid_file)],
            )
            update_task(
                layout,
                task["id"],
                status="pending",
                result={
                    "resume_stage": "qa",
                    "files_changed": [],
                    "summary": "done",
                },
            )
            return Path(project["workspace"]), str(task["id"])
        finally:
            ledger.close()

    def _daemon_env(self, home: Path) -> dict[str, str]:
        env = _base_env(
            {
                "FORGEL_HOME": str(home),
                "FORGEL_MODEL_MODE": "script",
                "FORGEL_MODEL_API_KEY": "",
                "FORGEL_TASK_QA": "1",
                "FORGEL_TASK_REVIEW": "0",
                "FORGEL_PEAK_POLICY": "always",
                "FORGEL_PRODUCT_AGENT": "0",
                "FORGEL_DAEMON_STOP": "30",
            }
        )
        return env

    def _start_daemon(
        self, home: Path, env: dict[str, str], log_path: Path
    ) -> subprocess.Popen[str]:
        handle = log_path.open("w", encoding="utf-8")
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
            stdout=handle,
            stderr=subprocess.STDOUT,
            text=True,
            start_new_session=True,
        )
        handle.close()
        self.addCleanup(self._stop_process, process)
        return process

    def _stop_process(self, process: subprocess.Popen[str]) -> None:
        if process.poll() is not None:
            return
        try:
            process.terminate()
        except OSError:
            pass
        try:
            process.wait(timeout=15)
        except subprocess.TimeoutExpired:
            try:
                process.kill()
            except OSError:
                pass
            process.wait(timeout=5)

    def _stop_daemon(self, home: Path, env: dict[str, str]) -> dict:
        completed = subprocess.run(
            [
                sys.executable,
                "-m",
                "forgel",
                "daemon",
                "--stop",
                "--json",
                "--home",
                str(home),
            ],
            cwd=str(REPO_ROOT),
            env=env,
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        self.assertEqual(
            completed.returncode, 0, completed.stdout + completed.stderr
        )
        lines = [
            line for line in completed.stdout.splitlines() if line.strip()
        ]
        self.assertTrue(lines, completed.stdout + completed.stderr)
        return json.loads(lines[-1])

    def test_stopping_the_daemon_ends_the_active_tasks_process_tree(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            home = base / "home"
            home.mkdir()
            (home / "model-script.json").write_text(
                '{"responses": []}', encoding="utf-8"
            )
            pid_file = base / "pids.txt"
            script = base / "spawn_children.py"
            script.write_text(
                "import os, signal, subprocess, sys, time\n"
                "from pathlib import Path\n"
                "first = subprocess.Popen(\n"
                "    [sys.executable, '-c', 'import time; time.sleep(300)'],\n"
                "    start_new_session=True,\n"
                "    stdin=subprocess.DEVNULL,\n"
                "    stdout=subprocess.DEVNULL,\n"
                "    stderr=subprocess.DEVNULL,\n"
                ")\n"
                "second = subprocess.Popen(\n"
                "    [sys.executable, '-c',\n"
                "     'import signal, time;"
                " signal.signal(signal.SIGTERM, signal.SIG_IGN);"
                " time.sleep(300)'],\n"
                "    start_new_session=True,\n"
                "    stdin=subprocess.DEVNULL,\n"
                "    stdout=subprocess.DEVNULL,\n"
                "    stderr=subprocess.DEVNULL,\n"
                ")\n"
                "Path(%r).write_text(\n"
                "    '%%d %%d %%d' %% (first.pid, second.pid, os.getpid())\n"
                ")\n"
                "time.sleep(300)\n" % str(pid_file),
                encoding="utf-8",
            )
            self._project_with_task(home, "Cleanup", script, pid_file)
            env = self._daemon_env(home)
            log_path = base / "daemon.log"
            process = self._start_daemon(home, env, log_path)
            self.assertTrue(
                _wait_for_path(pid_file, seconds=30.0),
                "the daemon never started the task's command: "
                + log_path.read_text(encoding="utf-8", errors="replace"),
            )
            collected = [int(item) for item in pid_file.read_text().split()]
            stopped = self._stop_daemon(home, env)
            self.assertTrue(stopped.get("ok"), stopped)
            self.assertTrue(stopped.get("stopped"), stopped)
            self.assertTrue(
                _wait_gone(process.pid),
                "the daemon did not exit after the stop reported success",
            )
            for pid in collected:
                self.assertTrue(
                    _wait_gone(pid),
                    f"process {pid} of the stopped task survived the stop",
                )

    def test_an_engine_started_after_the_stop_takes_up_work_again(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            home = base / "home"
            home.mkdir()
            (home / "model-script.json").write_text(
                '{"responses": []}', encoding="utf-8"
            )
            pid_file = base / "pids.txt"
            slow_script = base / "spawn_then_sleep.py"
            slow_script.write_text(
                "import os, subprocess, sys, time\n"
                "from pathlib import Path\n"
                "first = subprocess.Popen(\n"
                "    [sys.executable, '-c', 'import time; time.sleep(300)'],\n"
                "    start_new_session=True,\n"
                "    stdin=subprocess.DEVNULL,\n"
                "    stdout=subprocess.DEVNULL,\n"
                "    stderr=subprocess.DEVNULL,\n"
                ")\n"
                "Path(%r).write_text('%%d %%d' %% (first.pid, os.getpid()))\n"
                "time.sleep(300)\n" % str(pid_file),
                encoding="utf-8",
            )
            workspace, first_task = self._project_with_task(
                home, "First", slow_script, pid_file
            )
            env = self._daemon_env(home)
            log_path = base / "daemon.log"
            process = self._start_daemon(home, env, log_path)
            self.assertTrue(
                _wait_for_path(pid_file, seconds=30.0),
                "the daemon never started the first task: "
                + log_path.read_text(encoding="utf-8", errors="replace"),
            )
            stopped = self._stop_daemon(home, env)
            self.assertTrue(stopped.get("ok"), stopped)
            self.assertTrue(
                _wait_gone(process.pid), "the daemon did not stop"
            )
            collected = [int(item) for item in pid_file.read_text().split()]
            for pid in collected:
                self.assertTrue(
                    _wait_gone(pid),
                    f"process {pid} of the stopped task survived",
                )

            settings = self._settings(home)
            ledger = Ledger(settings.db_path)
            try:
                layout = ProjectLayout.detect(workspace)
                update_task(layout, first_task, status="cancelled")
                quick = base / "quick.py"
                quick.write_text("raise SystemExit(0)\n", encoding="utf-8")
                next_task = create_task(
                    layout,
                    "Quick work",
                    ["Do it"],
                    ["It is done"],
                    repo_id="main",
                    test_command=[sys.executable, str(quick)],
                )
                update_task(
                    layout,
                    next_task["id"],
                    status="pending",
                    result={
                        "resume_stage": "qa",
                        "files_changed": [],
                        "summary": "done",
                    },
                )
                next_id = next_task["id"]
            finally:
                ledger.close()
            second_log = base / "daemon-2.log"
            second = self._start_daemon(home, env, second_log)
            deadline = time.monotonic() + 40.0
            status = ""
            ledger = Ledger(settings.db_path)
            try:
                layout = ProjectLayout.detect(workspace)
                while time.monotonic() < deadline:
                    stored = get_task(layout, next_id)
                    status = str((stored or {}).get("status") or "")
                    if status == "done":
                        break
                    if second.poll() is not None:
                        break
                    time.sleep(0.1)
            finally:
                ledger.close()
            self.assertEqual(
                status,
                "done",
                "the engine started after the stop did not take up work: "
                + second_log.read_text(encoding="utf-8", errors="replace"),
            )
            stopped_again = self._stop_daemon(home, env)
            self.assertTrue(stopped_again.get("ok"), stopped_again)
            self.assertTrue(
                _wait_gone(second.pid), "the second daemon did not stop"
            )


class RunLeftoverCleanupTest(unittest.TestCase):
    def _e2e_like_script(self, path: Path, pid_file: Path, home_file: Path) -> None:
        path.write_text(
            "import os, subprocess, sys, tempfile, time\n"
            "from pathlib import Path\n"
            "first = subprocess.Popen(\n"
            "    [sys.executable, '-c', 'import time; time.sleep(300)'],\n"
            "    start_new_session=True,\n"
            "    stdin=subprocess.DEVNULL,\n"
            "    stdout=subprocess.DEVNULL,\n"
            "    stderr=subprocess.DEVNULL,\n"
            ")\n"
            "home = tempfile.mkdtemp(prefix='forgel-fake-e2e-home-')\n"
            "Path(%r).write_text('%%d' %% first.pid)\n"
            "Path(%r).write_text(home)\n"
            "if os.environ.get('FORGEL_E2E_LIKE_SLEEP'):\n"
            "    time.sleep(300)\n" % (str(pid_file), str(home_file)),
            encoding="utf-8",
        )

    def test_a_run_that_completes_leaves_no_process_or_temp_home(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            script = base / "fake_e2e.py"
            pid_file = base / "pid.txt"
            home_file = base / "home.txt"
            self._e2e_like_script(script, pid_file, home_file)
            before = _leftover_temp_entries()
            result = _run_wrapper(base, [sys.executable, str(script)])
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(
                _events(result.stdout)[-1]["status"], "passed"
            )
            pid = int(pid_file.read_text(encoding="utf-8"))
            home = Path(home_file.read_text(encoding="utf-8"))
            self.assertTrue(_wait_gone(pid))
            self.assertFalse(
                home.exists(), f"temporary home {home} survived the run"
            )
            self.assertEqual(_leftover_temp_entries(), before)

    def test_an_interrupted_run_leaves_no_process_or_temp_home(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            script = base / "fake_e2e.py"
            pid_file = base / "pid.txt"
            home_file = base / "home.txt"
            self._e2e_like_script(script, pid_file, home_file)
            before = _leftover_temp_entries()
            proc = subprocess.Popen(
                _wrapper_argv([sys.executable, str(script)]),
                cwd=base,
                env=_base_env({"FORGEL_E2E_LIKE_SLEEP": "1"}),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
            )
            self.assertTrue(_wait_for_path(pid_file))
            self.assertTrue(_wait_for_path(home_file))
            proc.send_signal(signal.SIGTERM)
            stdout, _stderr = proc.communicate(timeout=30)
            self.assertEqual(proc.returncode, 130, stdout)
            self.assertEqual(
                _events(stdout)[-1]["status"], "terminated"
            )
            pid = int(pid_file.read_text(encoding="utf-8"))
            home = Path(home_file.read_text(encoding="utf-8"))
            self.assertTrue(_wait_gone(pid))
            self.assertFalse(
                home.exists(), f"temporary home {home} survived"
            )
            self.assertEqual(_leftover_temp_entries(), before)

    def test_a_run_after_an_aborted_one_sees_the_same_starting_state(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            script = base / "fake_e2e.py"
            pid_file = base / "pid.txt"
            home_file = base / "home.txt"
            self._e2e_like_script(script, pid_file, home_file)
            clean = base / "clean_run.py"
            clean.write_text("print('clean')\n", encoding="utf-8")
            before = _leftover_temp_entries()
            first = _run_wrapper(base, [sys.executable, str(clean)])
            self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
            expected = _events(first.stdout)[-1]
            proc = subprocess.Popen(
                _wrapper_argv([sys.executable, str(script)]),
                cwd=base,
                env=_base_env({"FORGEL_E2E_LIKE_SLEEP": "1"}),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
            )
            self.assertTrue(_wait_for_path(pid_file))
            self.assertTrue(_wait_for_path(home_file))
            proc.send_signal(signal.SIGTERM)
            proc.communicate(timeout=30)
            self.assertNotEqual(proc.returncode, 0)
            second = _run_wrapper(base, [sys.executable, str(clean)])
            self.assertEqual(second.returncode, first.returncode)
            self.assertEqual(_events(second.stdout)[-1], expected)
            self.assertEqual(_leftover_temp_entries(), before)

    def test_repeated_runs_accumulate_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            script = base / "fake_e2e.py"
            pid_file = base / "pid.txt"
            home_file = base / "home.txt"
            self._e2e_like_script(script, pid_file, home_file)
            before = _leftover_temp_entries()
            for _ in range(3):
                result = _run_wrapper(base, [sys.executable, str(script)])
                self.assertEqual(
                    result.returncode, 0, result.stdout + result.stderr
                )
                self.assertEqual(
                    _events(result.stdout)[-1]["status"], "passed"
                )
                pid = int(pid_file.read_text(encoding="utf-8"))
                home = Path(home_file.read_text(encoding="utf-8"))
                self.assertTrue(_wait_gone(pid))
                self.assertFalse(home.exists())
            self.assertEqual(_leftover_temp_entries(), before)


class ReapingTest(unittest.TestCase):
    def _workspace(self, base: Path) -> Path:
        workspace = base / "workspace"
        workspace.mkdir()
        (workspace / ".git").mkdir()
        return workspace

    def _abandoned_run(
        self,
        workspace: Path,
        base: Path,
        token: str,
    ) -> tuple[int, Path, Path]:
        temp_root = Path(tempfile.mkdtemp(prefix=test_wrapper.RUN_TEMP_PREFIX))
        home = temp_root / "home"
        home.mkdir()
        pid_file = base / "orphan.pid"
        helper = (
            "import subprocess, sys\n"
            "from pathlib import Path\n"
            "from forgel import test_wrapper\n"
            "marker, temp_root, workspace, pid_file = sys.argv[1:5]\n"
            "env = {'PATH': %r, 'HOME': %r, 'TMPDIR': %r,\n"
            "       test_wrapper.RUN_MARKER_ENV: marker}\n"
            "child = subprocess.Popen(\n"
            "    [sys.executable, '-c', 'import time; time.sleep(300)'],\n"
            "    env=env,\n"
            "    start_new_session=True,\n"
            "    stdin=subprocess.DEVNULL,\n"
            "    stdout=subprocess.DEVNULL,\n"
            "    stderr=subprocess.DEVNULL,\n"
            ")\n"
            "Path(pid_file).write_text(str(child.pid))\n"
            "test_wrapper.register_run(marker, temp_root, workspace)\n"
        ) % (
            os.environ.get("PATH", "/usr/bin:/bin"),
            os.environ.get("HOME", "/tmp"),
            tempfile.gettempdir(),
        )
        completed = subprocess.run(
            [
                sys.executable,
                "-c",
                helper,
                token,
                str(temp_root),
                str(workspace),
                str(pid_file),
            ],
            cwd=str(REPO_ROOT),
            env=_base_env(),
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(
            completed.returncode, 0, completed.stdout + completed.stderr
        )
        orphan = int(pid_file.read_text(encoding="utf-8"))
        record = test_wrapper.registry_dir(str(workspace)) / f"{token}.json"
        self.assertTrue(record.exists())
        self.assertTrue(_alive(orphan))
        self.addCleanup(self._kill, orphan)
        return orphan, temp_root, record

    def _kill(self, pid: int) -> None:
        try:
            os.kill(pid, signal.SIGKILL)
        except OSError:
            pass

    def _wait_process(self, process: subprocess.Popen) -> None:
        self._kill(process.pid)
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            pass

    def test_a_later_run_reaps_a_stale_home_and_its_orphaned_processes(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            workspace = self._workspace(base)
            token = "fr-stale-reap-test"
            orphan, temp_root, record = self._abandoned_run(
                workspace, base, token
            )
            result = _run_wrapper(
                workspace, [sys.executable, "-c", "print('ok')"]
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue(
                _wait_gone(orphan),
                "the orphaned process of the aborted run was not reaped",
            )
            self.assertFalse(
                temp_root.exists(),
                "the temporary home of the aborted run was not reaped",
            )
            self.assertFalse(record.exists())
            self.assertEqual(
                test_wrapper.reap_stale_runs(str(workspace)), []
            )

    def test_reaping_is_repeatable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            workspace = self._workspace(base)
            orphan, temp_root, _record = self._abandoned_run(
                workspace, base, "fr-repeat-reap-test"
            )
            first = test_wrapper.reap_stale_runs(str(workspace))
            self.assertEqual(first, ["fr-repeat-reap-test"])
            self.assertTrue(_wait_gone(orphan))
            self.assertFalse(temp_root.exists())
            second = test_wrapper.reap_stale_runs(str(workspace))
            self.assertEqual(second, [])

    def test_reaping_leaves_a_live_run_untouched(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            workspace = self._workspace(base)
            token = "fr-live-reap-test"
            temp_root = Path(
                tempfile.mkdtemp(prefix=test_wrapper.RUN_TEMP_PREFIX)
            )
            home = temp_root / "home"
            home.mkdir()
            self.addCleanup(shutil.rmtree, temp_root, True)
            live = subprocess.Popen(
                [sys.executable, "-c", "import time; time.sleep(300)"],
                env=_marked_env(token),
                start_new_session=True,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            self.addCleanup(self._wait_process, live)
            test_wrapper.register_run(
                token, temp_root, str(workspace)
            )
            self.addCleanup(
                test_wrapper.unregister_run, token, str(workspace)
            )
            self.assertEqual(
                test_wrapper.reap_stale_runs(str(workspace)), []
            )
            result = _run_wrapper(
                workspace, [sys.executable, "-c", "print('ok')"]
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue(
                _alive(live.pid),
                "reaping ended a process of a run that is still running",
            )
            self.assertTrue(
                temp_root.exists(),
                "reaping removed the temporary home of a live run",
            )
            record = (
                test_wrapper.registry_dir(str(workspace))
                / f"{token}.json"
            )
            self.assertTrue(record.exists())

    def test_a_corrupt_record_never_fails_a_run(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            workspace = self._workspace(base)
            directory = test_wrapper.registry_dir(str(workspace))
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "broken.json").write_text(
                "{not json", encoding="utf-8"
            )
            result = _run_wrapper(
                workspace, [sys.executable, "-c", "print('ok')"]
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertFalse((directory / "broken.json").exists())


if __name__ == "__main__":
    unittest.main()
