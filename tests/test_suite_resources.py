"""The engine's unit suite keeps its open resources bounded and ends by itself.

Two properties are guarded here, each by its own check: a long sequence of
engine work keeps the number of open files and connections bounded instead of
growing with the number of executed units, and a full unittest run ends on its
own after the last test with no background work surviving it.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import textwrap
import threading
import time
import unittest
from pathlib import Path

from forgel import conversation
from forgel.config import Settings
from forgel.forwarding import DaemonRequestServer
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.projects import create_project

REPO_ROOT = Path(__file__).resolve().parents[1]

# The number of work units one long sequence executes, and the slack the
# observation allows for descriptors the process opens for its own transient
# work. Growth with the sequence is far outside this slack.
SEQUENCE_UNITS = 40
OPEN_SLACK = 8


def _open_fds() -> int:
    """How many files and connections this process holds open now."""

    for folder in ("/dev/fd", "/proc/self/fd"):
        try:
            entries = os.listdir(folder)
        except OSError:
            continue
        return max(0, len(entries) - 1)
    raise AssertionError("the platform exposes no list of open descriptors")


def _settings(home: Path) -> Settings:
    return Settings(
        home=home,
        registry_path=REPO_ROOT / "registry" / "recipes.json",
        templates_path=REPO_ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=REPO_ROOT / "jurisdiction",
        qa_runtime="local",
    )


def _work_unit(home: Path, index: int) -> None:
    """One unit of engine work: stores, worker threads and a daemon listener."""

    home.mkdir(parents=True, exist_ok=True)
    settings = _settings(home)
    ledger = Ledger(settings.db_path)
    try:
        project_id = create_project(
            settings, ledger, f"cycled {index}", "A brief.", mode="brownfield"
        )
        project = ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])

        def work(number: int) -> None:
            ledger.append_event(
                project_id,
                "work",
                idempotency_key=f"unit-{index}-{number}",
            )
            conversation.append(layout, "user", f"message-{number}")
            conversation.history(layout)

        threads = [
            threading.Thread(target=work, args=(number,))
            for number in range(3)
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(10)
            assert not thread.is_alive(), "a worker did not finish"
        conversation.append(layout, "assistant", "done")
        conversation.history(layout)
    finally:
        ledger.close()
    server = DaemonRequestServer(home, lambda _message: None)
    server.close()


class OpenResourcesStayBoundedTest(unittest.TestCase):
    def test_open_files_stay_bounded_over_a_long_sequence_of_tests(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # Warm the engine once so its own fixed handles already exist.
            _work_unit(root / "warm-up", 0)
            baseline_threads = {
                thread.ident for thread in threading.enumerate()
            }
            baseline = _open_fds()
            samples: list[int] = []
            for index in range(1, SEQUENCE_UNITS + 1):
                _work_unit(root / f"unit-{index}", index)
                samples.append(_open_fds())

        # The opened files return to their earlier level once the work ends,
        # and the level does not grow with the number of executed units.
        peak = max(samples)
        self.assertLessEqual(
            peak - baseline,
            OPEN_SLACK,
            f"open descriptors grew with the work: baseline={baseline} "
            f"samples={samples}",
        )
        self.assertLessEqual(
            samples[-1],
            baseline + OPEN_SLACK,
            f"open descriptors did not return to their earlier level: "
            f"baseline={baseline} samples={samples}",
        )
        early = max(samples[:5])
        late = max(samples[-5:])
        self.assertLessEqual(
            late,
            early + OPEN_SLACK,
            f"open descriptors kept growing as work ran: "
            f"early={early} late={late} samples={samples}",
        )

        deadline = time.monotonic() + 3.0
        leftover: list[str] = []
        while time.monotonic() < deadline:
            leftover = sorted(
                thread.name
                for thread in threading.enumerate()
                if thread.ident not in baseline_threads
            )
            if not leftover:
                break
            time.sleep(0.05)
        self.assertEqual(
            leftover, [], f"background work survived the work that ran: {leftover}"
        )


_RUNNER = """\
import json
import os
import sys
import threading
import time
import unittest

here = os.path.dirname(os.path.abspath(__file__))
suite = unittest.defaultTestLoader.discover(
    here, pattern="test_real_background.py"
)
result = unittest.TextTestRunner(stream=sys.stdout, verbosity=0).run(suite)
deadline = time.monotonic() + 5.0
leftover = []
while time.monotonic() < deadline:
    leftover = [
        thread.name
        for thread in threading.enumerate()
        if thread is not threading.current_thread()
    ]
    if not leftover:
        break
    time.sleep(0.05)
print(
    "FORGEL_RUN_REPORT "
    + json.dumps(
        {
            "ok": result.wasSuccessful(),
            "tests": result.testsRun,
            "threads": sorted(leftover),
        }
    )
)
sys.exit(0 if result.wasSuccessful() else 1)
"""

_BACKGROUND_MODULE = """\
import os
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path({repo_root!r})


class RealBackgroundWorkTest(unittest.TestCase):
    def test_engine_work_runs_and_endures_nothing_after_it(self):
        from forgel import watchdog
        from forgel.config import Settings
        from forgel.daemon import run_daemon
        from forgel.layout import ProjectLayout
        from forgel.ledger import Ledger
        from forgel.live import open_session
        from forgel.model import ScriptedModelClient
        from forgel.projects import create_project
        from forgel.watchdog import CallContext

        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            settings = Settings(
                home=home,
                registry_path=REPO_ROOT / "registry" / "recipes.json",
                templates_path=REPO_ROOT / "src" / "forgel" / "templates",
                jurisdiction_path=REPO_ROOT / "jurisdiction",
                qa_runtime="local",
            )
            ledger = Ledger(settings.db_path)
            try:
                project_id = create_project(
                    settings, ledger, "demo", "A brief.", mode="brownfield"
                )
                run_daemon(
                    settings,
                    ledger,
                    once=True,
                    log=lambda _message: None,
                    client=ScriptedModelClient([]),
                )
                project = ledger.get_project(project_id)
                assert project is not None
                ProjectLayout.detect(project["workspace"])
                session = open_session(
                    settings,
                    ledger,
                    project_id,
                    session="local",
                    client=ScriptedModelClient([]),
                    progress=False,
                )
                session.close()
                code, output = watchdog.run_command(
                    [sys.executable, "-c", "print('alive')"],
                    cwd=home,
                    env=dict(os.environ),
                    context=CallContext(
                        kind="command",
                        caller="check",
                        detail="print alive",
                        cwd=str(home),
                    ),
                    diagnoser=None,
                )
                self.assertEqual(code, 0)
                self.assertIn("alive", output)
            finally:
                ledger.close()
"""


class FullRunEndsByItselfTest(unittest.TestCase):
    def test_full_run_ends_by_itself_with_no_background_work_surviving(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "runner.py").write_text(
                textwrap.dedent(_RUNNER), encoding="utf-8"
            )
            (folder / "test_real_background.py").write_text(
                _BACKGROUND_MODULE.format(repo_root=str(REPO_ROOT)),
                encoding="utf-8",
            )
            environment = dict(os.environ)
            parts = [
                str(REPO_ROOT / "src"),
                environment.get("PYTHONPATH", ""),
            ]
            environment["PYTHONPATH"] = os.pathsep.join(
                part for part in parts if part
            )
            try:
                finished = subprocess.run(
                    [sys.executable, str(folder / "runner.py")],
                    cwd=str(REPO_ROOT),
                    env=environment,
                    capture_output=True,
                    text=True,
                    timeout=60,
                )
            except subprocess.TimeoutExpired as exc:
                self.fail(
                    "the full run did not end on its own after the last test: "
                    f"{exc.stdout!r} {exc.stderr!r}"
                )
        self.assertEqual(
            finished.returncode,
            0,
            finished.stdout + finished.stderr,
        )
        reports = [
            line
            for line in finished.stdout.splitlines()
            if line.startswith("FORGEL_RUN_REPORT ")
        ]
        self.assertTrue(
            reports,
            "the run reported no result: "
            + finished.stdout
            + finished.stderr,
        )
        report = json.loads(reports[-1].split(" ", 1)[1])
        self.assertTrue(report["ok"], finished.stdout + finished.stderr)
        self.assertGreaterEqual(report["tests"], 1)
        self.assertEqual(
            report["threads"],
            [],
            "background work survived the run: "
            + ", ".join(report["threads"]),
        )


if __name__ == "__main__":
    unittest.main()
