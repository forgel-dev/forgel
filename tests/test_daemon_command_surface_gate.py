"""The daemon command surface scenario's declaration and failure surface.

The scenario drives the installed engine from a real interactive terminal
session and runs the delivered client installation against it. These checks
keep that scenario in the already declared release-work set, keep it selectable
on its own, and verify that every regression the scenario must catch turns its
observed facts red.
"""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "e2e"))

import run_release_session_e2e as driver  # noqa: E402
from forgel import client_cli, entry  # noqa: E402
from forgel.environment import load_environment  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402

SCENARIO = "daemon_command_surface"
VERSION = "1.2.3-alpha.4"
ENGINE = "/installed/home/.local/share/forgel/versions/1.2.3-alpha.4-1"
BIN = "/installed/home/.local/bin/forgel"
HOST = "forgel-host"


def _outcome(data: dict, exit_code: int = 0, stderr: str = "") -> dict:
    return {
        "exit": exit_code,
        "json_ok": True,
        "data": data,
        "stdout": json.dumps(data) + "\n",
        "stderr": stderr,
    }


def _stopped() -> dict:
    return {
        "ok": True,
        "kind": "daemon",
        "text": "No daemon is running. Network access is disabled.",
        "error": "",
        "operation": "status",
        "running": False,
        "pid": 0,
        "host": "",
        "version": "",
        "engine": "",
        "network_access": False,
    }


def _running(pid: int) -> dict:
    return {
        "ok": True,
        "kind": "daemon",
        "text": (
            f"Daemon is running (pid {pid}, engine {VERSION}). "
            "Network access is disabled."
        ),
        "error": "",
        "operation": "status",
        "running": True,
        "pid": pid,
        "host": HOST,
        "version": VERSION,
        "engine": ENGINE,
        "network_access": False,
    }


def _stopped_now(pid: int) -> dict:
    return {
        "ok": True,
        "kind": "daemon",
        "text": f"Daemon stopped (pid {pid}).",
        "error": "",
        "operation": "stop",
        "running": False,
        "stopped": True,
        "pid": pid,
        "host": HOST,
        "version": VERSION,
    }


def _nothing_stop() -> dict:
    return {
        "ok": True,
        "kind": "daemon",
        "text": "No daemon is running; nothing was stopped.",
        "error": "",
        "operation": "stop",
        "running": False,
        "stopped": False,
        "pid": 0,
        "host": "",
        "version": "",
    }


def _ensure_started(pid: int) -> dict:
    return {
        "ok": True,
        "kind": "daemon",
        "text": f"Daemon started (pid {pid}).",
        "error": "",
        "running": True,
        "started": True,
        "pid": pid,
        "log": "/installed/home/.forgel/daemon.log",
    }


def _ensure_running(pid: int) -> dict:
    return {
        "ok": True,
        "kind": "daemon",
        "text": f"Daemon is already running (pid {pid}).",
        "error": "",
        "running": True,
        "started": False,
        "pid": pid,
        "log": "",
    }


def _projects() -> dict:
    return {
        "ok": True,
        "kind": "projects",
        "text": "no projects",
        "error": "",
        "session": "local",
        "projects": [],
    }


def _active() -> dict:
    return {
        "ok": True,
        "kind": "active",
        "text": "No project is active.",
        "error": "",
        "project": None,
    }


def _session() -> dict:
    return {
        "ok": True,
        "kind": "session",
        "text": "Session local has no project selected.",
        "error": "",
        "session": "local",
        "project": None,
        "questions": [],
    }


def _version() -> dict:
    return {
        "ok": True,
        "kind": "version",
        "text": VERSION,
        "error": "",
        "version": VERSION,
    }


def _failure() -> dict:
    return {
        "ok": False,
        "kind": "status",
        "text": "",
        "error": "unknown project 'missing'",
    }


def _sample_observed() -> dict:
    client_stdout = (
        f"Engine: forgel {VERSION} kept; the available {VERSION} is not "
        "newer.\n"
        f"Worker: running worker replaced on engine {VERSION}.\n"
        "Forgel Code is installed.\n"
    )
    return {
        "terminal_ok": True,
        "forgel_path": BIN,
        "installed_bin": BIN,
        "installed_version": VERSION,
        "installed_engine": ENGINE,
        "source_root": "/source/forgel",
        "hostname": HOST,
        "version": _outcome(_version()),
        "status_before": _outcome(_stopped()),
        "daemons_before": 0,
        "first": _outcome(_projects()),
        "first_pid": 4101,
        "status_after_first": _outcome(_running(4101)),
        "daemons_after_first": 1,
        "second": _outcome(_active()),
        "status_after_second": _outcome(_running(4101)),
        "daemons_after_second": 1,
        "ensure_while_running": _outcome(_ensure_running(4101)),
        "failure": _outcome(
            _failure(), exit_code=1, stderr="error: unknown project 'missing'\n"
        ),
        "recovery": _outcome(_session()),
        "status_after_recovery": _outcome(_running(4101)),
        "daemons_after_recovery": 1,
        "frozen_finished_while_stopped": False,
        "frozen": _outcome(_projects()),
        "status_after_frozen": _outcome(_running(4101)),
        "client_install": {
            "returncode": 0,
            "stdout": client_stdout,
            "stderr": "",
        },
        "client_bin_version": {
            "exit": 0,
            "stdout": "1.2.3\n",
            "stderr": "",
        },
        "client_old_pid": 4101,
        "client_new_pid": 4202,
        "client_old_alive": False,
        "client_new_alive": True,
        "status_after_client": _outcome(_running(4202)),
        "daemons_after_client": 1,
        "decoy_alive_before_stop": True,
        "stop": _outcome(_stopped_now(4202)),
        "decoy_alive_after_stop": True,
        "status_after_stop": _outcome(_stopped()),
        "stop_again": _outcome(_nothing_stop()),
        "daemons_after_stop": 0,
        "ensure": _outcome(_ensure_started(4303)),
        "ensure_pid": 4303,
        "ensure_again": _outcome(_ensure_running(4303)),
        "status_after_ensure": _outcome(_running(4303)),
        "daemons_after_ensure": 1,
        "decoy_alive_after_ensure": True,
        "final_stop": _outcome(_stopped_now(4303)),
        "decoy_alive_final": True,
        "status_after_final_stop": _outcome(_stopped()),
        "daemons_final": 0,
    }


def _fact(facts: dict[str, bool], fragment: str) -> bool:
    matches = [value for key, value in facts.items() if fragment in key]
    if len(matches) != 1:
        raise AssertionError(f"expected one fact containing {fragment!r}")
    return matches[0]


class DaemonCommandSurfaceDeclarationTest(unittest.TestCase):
    """The scenario belongs to the declared release-work set."""

    def _environment(self):
        environment = load_environment(ProjectLayout.detect(ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        return environment

    def test_the_scenario_is_declared_with_the_release_work_set(self) -> None:
        environment = self._environment()
        declared: list[str] = []
        for command in environment.commands("e2e"):
            if "run_release_session_e2e.py" in str(command):
                declared.extend(environment.scenarios(str(command)))
        self.assertIn(SCENARIO, declared)
        self.assertEqual(tuple(declared), driver.SCENARIOS)

    def test_the_scenario_adds_no_separate_declared_run(self) -> None:
        environment = self._environment()
        declaring = [
            str(command)
            for command in environment.commands("e2e")
            if SCENARIO in environment.scenarios(str(command))
        ]
        self.assertEqual(len(declaring), 1)
        self.assertIn("run_release_session_e2e.py", declaring[0])

    def test_the_scenario_is_selectable_and_runnable(self) -> None:
        self.assertTrue(callable(driver.SCENARIO_RUNNERS.get(SCENARIO)))
        self.assertEqual(
            driver.scenario_selection(
                "daemon_command_surface,confined_replan,"
                "daemon_command_surface"
            ),
            ["daemon_command_surface", "confined_replan"],
        )

    def test_the_scenario_reads_the_delivered_client_installation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "code"
            (root / "forgel_code").mkdir(parents=True)
            (root / "install.sh").write_text("", encoding="utf-8")
            with mock.patch.dict(
                "os.environ", {"FORGEL_REPO_CODE": str(root)}
            ):
                self.assertEqual(
                    driver._daemon_surface_client_root(),
                    root.resolve(),
                )


class DaemonCommandSurfaceFactsTest(unittest.TestCase):
    """Each regression the scenario must catch turns its facts red."""

    def test_the_baseline_observations_hold_every_fact(self) -> None:
        facts = driver.daemon_command_facts(_sample_observed())
        self.assertTrue(all(facts.values()), facts)

    def test_a_substitute_engine_fails_the_scenario(self) -> None:
        observed = _sample_observed()
        observed["installed_engine"] = "/source/forgel"
        observed["source_root"] = "/source/forgel"
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "real interactive terminal"))

    def test_a_missing_terminal_fails_the_scenario(self) -> None:
        observed = _sample_observed()
        observed["terminal_ok"] = False
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "real interactive terminal"))

    def test_status_starting_a_daemon_fails_the_scenario(self) -> None:
        observed = _sample_observed()
        observed["status_before"] = _outcome(_running(999))
        observed["daemons_before"] = 1
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "reporting with no daemon"))

    def test_a_first_command_that_starts_no_daemon_fails_the_scenario(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["daemons_after_first"] = 0
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "first command"))

    def test_a_wrong_reported_engine_copy_fails_the_scenario(self) -> None:
        observed = _sample_observed()
        wrong = _running(4101)
        wrong["engine"] = "/source/forgel"
        observed["status_after_first"] = _outcome(wrong)
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "first command"))

    def test_a_second_daemon_fails_the_scenario(self) -> None:
        observed = _sample_observed()
        observed["daemons_after_second"] = 2
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "later command"))

    def test_a_later_command_answered_by_another_daemon_fails(self) -> None:
        observed = _sample_observed()
        observed["status_after_second"] = _outcome(_running(4999))
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "later command"))

    def test_starting_a_second_daemon_while_one_runs_fails(self) -> None:
        observed = _sample_observed()
        observed["ensure_while_running"] = _outcome(_ensure_started(4101))
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "later command"))

    def test_a_diverging_failure_outcome_fails_the_scenario(self) -> None:
        observed = _sample_observed()
        changed = _failure()
        changed["error"] = "something else"
        observed["failure"] = _outcome(
            changed, exit_code=1, stderr="error: something else\n"
        )
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "failing command"))

    def test_a_failing_command_that_breaks_the_daemon_fails(self) -> None:
        observed = _sample_observed()
        observed["status_after_recovery"] = _outcome(_stopped())
        observed["daemons_after_recovery"] = 0
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "failing command"))

    def test_a_command_completing_outside_the_daemon_fails(self) -> None:
        observed = _sample_observed()
        observed["frozen_finished_while_stopped"] = True
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "waits for the running daemon"))

    def test_a_client_installation_failing_on_an_unsupported_operation_fails(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["client_install"] = {
            "returncode": 1,
            "stdout": "",
            "stderr": "install.sh: the engine reported an unknown operation\n",
        }
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "delivered client installation"))

    def test_a_client_installation_without_the_worker_report_fails(self) -> None:
        observed = _sample_observed()
        observed["client_install"]["stdout"] = (
            "Forgel Code is installed.\n"
        )
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "delivered client installation"))

    def test_a_client_installation_leaving_the_old_worker_alive_fails(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["client_old_alive"] = True
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "delivered client installation"))

    def test_a_client_worker_report_with_the_wrong_shape_fails(self) -> None:
        observed = _sample_observed()
        wrong = _running(4202)
        del wrong["engine"]
        observed["status_after_client"] = _outcome(wrong)
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "delivered client installation"))

    def test_stopping_not_ending_the_worker_fails_the_scenario(self) -> None:
        observed = _sample_observed()
        observed["stop"] = _outcome(_nothing_stop())
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "reporting and stopping"))

    def test_stop_ending_an_unrelated_process_fails_the_scenario(self) -> None:
        observed = _sample_observed()
        observed["decoy_alive_after_stop"] = False
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "reporting and stopping"))

    def test_a_daemon_left_after_stopping_fails_the_scenario(self) -> None:
        observed = _sample_observed()
        observed["daemons_after_stop"] = 1
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "reporting and stopping"))

    def test_ensure_not_starting_a_daemon_fails_the_scenario(self) -> None:
        observed = _sample_observed()
        observed["ensure"] = _outcome(_ensure_running(4303))
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "starting yields one daemon"))

    def test_a_daemon_left_after_the_final_stop_fails_the_scenario(
        self,
    ) -> None:
        observed = _sample_observed()
        observed["status_after_final_stop"] = _outcome(_running(4303))
        observed["daemons_final"] = 1
        facts = driver.daemon_command_facts(observed)
        self.assertFalse(_fact(facts, "starting yields one daemon"))

    def test_the_outcome_reader_requires_one_json_object(self) -> None:
        single = driver._surface_outcome(
            {"exit": 0, "stdout": '{"ok": true}\n', "stderr": ""}
        )
        self.assertTrue(single["json_ok"])
        self.assertEqual(single["data"], {"ok": True})
        extra = driver._surface_outcome(
            {"exit": 0, "stdout": '{"ok": true}\nextra\n', "stderr": ""}
        )
        self.assertFalse(extra["json_ok"])


class WorkerEngineAnswerTest(unittest.TestCase):
    """The engine names the installed copy its running worker executes."""

    def test_the_worker_engine_is_the_launcher_copy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tree = Path(tmp) / "versions" / "1.2.3-1"
            (tree / "src" / "forgel").mkdir(parents=True)
            (tree / "pyproject.toml").write_text("", encoding="utf-8")
            launcher = tree / "forgel-launcher.py"
            launcher.write_text("", encoding="utf-8")
            with mock.patch(
                "forgel.daemon._process_tokens",
                return_value=[
                    sys.executable,
                    str(launcher),
                    "daemon",
                ],
            ):
                self.assertEqual(
                    client_cli._worker_engine(4321), str(tree)
                )

    def test_the_worker_engine_falls_back_to_this_engine_copy(self) -> None:
        with mock.patch(
            "forgel.daemon._process_tokens",
            return_value=[sys.executable, "-m", "forgel", "daemon"],
        ):
            engine = client_cli._worker_engine(4321)
        self.assertEqual(Path(engine).resolve(), ROOT.resolve())

    def test_the_status_answer_names_the_running_worker_and_engine_copy(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = io.StringIO()
            with mock.patch(
                "forgel.client_cli.daemon_status",
                return_value={
                    "running": True,
                    "pid": 4321,
                    "host": "host",
                    "version": VERSION,
                },
            ), mock.patch(
                "forgel.client_cli._worker_engine", return_value=ENGINE
            ), redirect_stdout(out):
                code = entry.main(
                    [
                        "daemon",
                        "--status",
                        "--json",
                        "--home",
                        tmp,
                    ]
                )
        self.assertEqual(code, 0)
        lines = [line for line in out.getvalue().splitlines() if line.strip()]
        self.assertEqual(len(lines), 1)
        data = json.loads(lines[0])
        self.assertTrue(data["ok"])
        self.assertEqual(data["kind"], "daemon")
        self.assertEqual(data["operation"], "status")
        self.assertTrue(data["running"])
        self.assertEqual(data["pid"], 4321)
        self.assertEqual(data["version"], VERSION)
        self.assertEqual(data["engine"], ENGINE)
        self.assertEqual(data["host"], "host")

    def test_the_status_answer_for_no_worker_names_no_engine(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = io.StringIO()
            with mock.patch(
                "forgel.client_cli.daemon_status",
                return_value={
                    "running": False,
                    "pid": 0,
                    "host": "",
                    "version": "",
                },
            ), redirect_stdout(out):
                code = entry.main(
                    [
                        "daemon",
                        "--status",
                        "--json",
                        "--home",
                        tmp,
                    ]
                )
        self.assertEqual(code, 0)
        data = json.loads(out.getvalue().strip())
        self.assertFalse(data["running"])
        self.assertEqual(data["engine"], "")
        self.assertEqual(
            data["text"], "No daemon is running. Network access is disabled."
        )


if __name__ == "__main__":
    unittest.main()
