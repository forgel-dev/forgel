"""The daemon single command surface: forwarding, lifecycle and parity.

Operations invoked from the command line outside the exempt categories are
handed to the engine daemon and carried out inside its main loop; the invoking
process only relays the daemon's outcome. Daemon lifecycle control, version
and identity reporting, read-only reporting and long-lived interactive or
server surfaces stay direct. The
recorded baseline in ``tests/fixtures/daemon_command_baseline.json`` holds the
outcome each operation produced when it was processed directly, before the
invoking side stopped carrying operations out itself; every probe's forwarded
outcome is compared with it field by field.
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import re
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from unittest import mock

from forgel import (
    cli,
    client,
    daemon as daemon_module,
    daemon_api,
    daemon_http,
    entry,
    forwarding,
)
from forgel.config import Settings
from forgel.daemon import run_daemon
from forgel.forwarding import DaemonRequestServer
from forgel.ledger import Ledger
from forgel.projects import create_project
from tests import http_support

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"
BASELINE_PATH = (
    Path(__file__).resolve().parent
    / "fixtures"
    / "daemon_command_baseline.json"
)
ENVELOPE_KEYS = {"ok", "kind", "text", "error"}

# Operations that stay direct: daemon lifecycle control, the version report,
# the read-only cost report and the long-lived interactive or server surfaces.
DIRECT_OPERATIONS = frozenset(
    {"daemon", "version", "cost", "chat", "serve", "live"}
)


@dataclass(frozen=True)
class Probe:
    id: str
    operation: str
    argv: tuple[str, ...]
    stdin: str = ""
    subdir: str = ""
    env: tuple[tuple[str, str], ...] = field(default_factory=tuple)


def _probes() -> list[Probe]:
    return [
        # Lifecycle operations stay direct and never start a daemon.
        Probe("daemon-status-json", "daemon", ("daemon", "--status", "--json", "--home", "{home}")),
        Probe("daemon-status-human", "daemon", ("daemon", "--status", "--home", "{home}")),
        Probe("daemon-stop-json", "daemon", ("daemon", "--stop", "--json", "--home", "{home}")),
        Probe("daemon-stop-human", "daemon", ("daemon", "--stop", "--home", "{home}")),
        Probe("version-json", "version", ("version", "--json")),
        Probe("version-human", "version", ("version",)),
        Probe("cost-failure", "cost", ("cost", "missing-project", "--home", "{home}")),
        Probe("chat-missing-project", "chat", ("chat", "--project", "missing-project", "--home", "{home}")),
        Probe("serve-missing-project", "serve", ("serve", "missing-project", "--home", "{home}")),
        Probe("live-missing-json", "live", ("live", "--project", "missing-project", "--json", "--home", "{home}")),
        Probe("live-missing-human", "live", ("live", "--project", "missing-project", "--home", "{home}")),
        # Forwarded operations: read-only outcomes and documented failures.
        Probe("active-json", "active", ("active", "--json", "--home", "{home}")),
        Probe("active-human", "active", ("active", "--home", "{home}")),
        Probe("projects-json", "projects", ("projects", "--json", "--home", "{home}")),
        Probe("projects-human", "projects", ("projects", "--home", "{home}")),
        Probe("session-json", "session", ("session", "--json", "--home", "{home}")),
        Probe("session-human", "session", ("session", "--home", "{home}")),
        Probe("history-json", "history", ("history", "--json", "--home", "{home}")),
        Probe("history-human", "history", ("history", "--home", "{home}")),
        Probe("project-for-json", "project-for", ("project-for", "{cwd}", "--json", "--home", "{home}")),
        Probe("project-for-human", "project-for", ("project-for", "{cwd}", "--home", "{home}")),
        Probe("list-project", "list", ("list", "--home", "{home}")),
        Probe("config-project", "config", ("config", "{project}", "--home", "{home}")),
        Probe("context-project", "context", ("context", "{project}", "--home", "{home}")),
        Probe("proposals-project", "proposals", ("proposals", "{project}", "--home", "{home}")),
        Probe("repo-list-project", "repo", ("repo", "list", "{project}", "--home", "{home}")),
        Probe("tasks-json", "tasks", ("tasks", "--project", "{project}", "--json", "--home", "{home}")),
        Probe("tasks-human", "tasks", ("tasks", "--project", "{project}", "--home", "{home}")),
        Probe("task-list-project", "task", ("task", "list", "{project}", "--home", "{home}")),
        Probe("questions-json", "questions", ("questions", "--project", "{project}", "--json", "--home", "{home}")),
        Probe("questions-human", "questions", ("questions", "--project", "{project}", "--home", "{home}")),
        Probe("status-json", "status", ("status", "--project", "{project}", "--json", "--home", "{home}")),
        Probe("status-human", "status", ("status", "{project}", "--home", "{home}")),
        Probe("plan-status-json", "plan", ("plan", "--project", "{project}", "--status", "--json", "--home", "{home}")),
        Probe("plan-status-human", "plan", ("plan", "{project}", "--status", "--home", "{home}")),
        Probe("use-failure-json", "use", ("use", "missing-project", "--json", "--home", "{home}")),
        Probe("use-failure-human", "use", ("use", "missing-project", "--home", "{home}")),
        Probe("say-failure-json", "say", ("say", "--project", "missing-project", "--text", "hello", "--json", "--home", "{home}")),
        Probe("say-failure-human", "say", ("say", "--project", "missing-project", "--text", "hello", "--home", "{home}")),
        Probe("answer-failure-json", "answer", ("answer", "--project", "missing-project", "--question", "q1", "--option", "a", "--json", "--home", "{home}")),
        Probe("answer-failure-human", "answer", ("answer", "--project", "missing-project", "--question", "q1", "--option", "a", "--home", "{home}")),
        Probe("task-failure-json", "task", ("task", "retry", "--task", "nope", "--project", "missing-project", "--json", "--home", "{home}")),
        Probe("task-failure-human", "task", ("task", "list", "missing-project", "--home", "{home}")),
        Probe("tasks-failure-json", "tasks", ("tasks", "--project", "missing-project", "--json", "--home", "{home}")),
        Probe("questions-failure-json", "questions", ("questions", "--project", "missing-project", "--json", "--home", "{home}")),
        Probe("status-failure-json", "status", ("status", "missing-project", "--json", "--home", "{home}")),
        Probe("status-failure-human", "status", ("status", "missing-project", "--home", "{home}")),
        Probe("plan-failure-json", "plan", ("plan", "--project", "missing-project", "--status", "--json", "--home", "{home}")),
        Probe("run-missing-project", "run", ("run", "missing-project", "--home", "{home}")),
        Probe("sync-missing-project", "sync", ("sync", "missing-project", "--home", "{home}")),
        Probe("reconcile-missing-project", "reconcile", ("reconcile", "missing-project", "--decision", "accept", "--home", "{home}")),
        Probe("config-missing-project", "config", ("config", "missing-project", "--home", "{home}")),
        Probe("e2e-missing-project", "e2e", ("e2e", "missing-project", "off", "--home", "{home}")),
        Probe("context-missing-project", "context", ("context", "missing-project", "--home", "{home}")),
        Probe("complexity-missing-project", "complexity", ("complexity", "missing-project", "--home", "{home}")),
        Probe("propose-missing-project", "propose", ("propose", "missing-project", "--kind", "patch", "--title", "A change", "--home", "{home}")),
        Probe("proposals-missing-project", "proposals", ("proposals", "missing-project", "--home", "{home}")),
        Probe("approve-missing-project", "approve", ("approve", "missing-project", "--actor", "probe", "--home", "{home}")),
        Probe("reject-missing-project", "reject", ("reject", "missing-project", "--actor", "probe", "--home", "{home}")),
        Probe("control-missing-project", "control", ("control", "extract", "missing-project", "--home", "{home}")),
        Probe("release-missing-project", "release", ("release", "missing-project", "--home", "{home}")),
        Probe("github-missing-project", "github", ("github", "status", "missing-project", "--home", "{home}")),
        Probe("repo-missing-project", "repo", ("repo", "list", "missing-project", "--home", "{home}")),
        Probe("adopt-failure", "adopt", ("adopt", "https://user:secret@example.com/repo.git", "--home", "{home}")),
        Probe("deploy-failure", "deploy", ("deploy", "status", "--file", "missing-deploy.env")),
        Probe("doctor", "doctor", ("doctor", "--home", "{home}"), env=(("PATH", ""),)),
        Probe("secret-list", "secret", ("secret", "list", "--home", "{home}")),
        Probe("token-list", "token", ("token", "list", "--home", "{home}")),
        Probe("setup", "setup", ("setup",), subdir="setup"),
        Probe("scenario-empty", "scenario", ("scenario", "--home", "{home}")),
        Probe("init-failure", "init", ("init", "bad/name", "--brief", "A brief.", "--home", "{home}")),
        # Successful mutations come last so earlier probes see one fixture;
        # resuming the daemon is last so its background work never races a
        # probe that reads the project.
        Probe("pause-json", "pause", ("pause", "--json", "--home", "{home}")),
        Probe("pause-human", "pause", ("pause", "--home", "{home}")),
        Probe("use-success-json", "use", ("use", "{project}", "--json", "--home", "{home}")),
        Probe("use-success-human", "use", ("use", "{project}", "--home", "{home}")),
        Probe("init-success", "init", ("init", "probe", "--brief", "A probe project.", "--home", "{home}")),
        Probe("resume-json", "resume", ("resume", "--json", "--home", "{home}")),
        Probe("resume-human", "resume", ("resume", "--home", "{home}")),
    ]


PROBES = _probes()


def _settings(home: Path) -> Settings:
    return Settings(
        home=home,
        registry_path=REPO_ROOT / "registry" / "recipes.json",
        templates_path=REPO_ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=REPO_ROOT / "jurisdiction",
        qa_runtime="local",
    )


def _fixture(root: Path) -> tuple[Path, Path, Path]:
    home = root / "home"
    work = root / "work"
    userhome = root / "userhome"
    for path in (home, work, userhome):
        path.mkdir(parents=True, exist_ok=True)
    settings = _settings(home)
    ledger = Ledger(settings.db_path)
    try:
        create_project(settings, ledger, "demo", "A demo project.")
    finally:
        ledger.close()
    return home, work, userhome


def _base_env(home: Path, userhome: Path) -> dict[str, str]:
    return {
        "PATH": os.environ.get("PATH", ""),
        "HOME": str(userhome),
        "PYTHONPATH": str(SRC_ROOT),
        "FORGEL_HOME": str(home),
        "FORGEL_SANDBOX": "local",
        "FORGEL_PEAK_POLICY": "always",
        "FORGEL_PRODUCT_AGENT": "0",
        "FORGEL_TOKENIZER": "heuristic",
        "FORGEL_MODEL_API_KEY": "",
        "FORGEL_DAEMON_CONNECT": "15",
        "FORGEL_DAEMON_STOP": "10",
        "TMPDIR": tempfile.gettempdir(),
    }


def _project_id(home: Path) -> str:
    ledger = Ledger(home / "ledger.sqlite3")
    try:
        projects = ledger.list_projects()
    finally:
        ledger.close()
    assert projects, "the probe fixture holds a project"
    return str(projects[0]["id"])


def _argv(probe: Probe, home: Path, work: Path, project: str) -> tuple[list[str], Path]:
    cwd = work / probe.subdir if probe.subdir else work
    cwd.mkdir(parents=True, exist_ok=True)
    values = {
        "home": str(home),
        "project": project,
        "cwd": str(cwd),
        "work": str(work),
    }
    return [token.format(**values) for token in probe.argv], cwd


ISO_TIME = re.compile(
    r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?\+00:00"
)
TASK_ID = re.compile(r"\b\d{14}_[A-Za-z0-9._-]+")
PROJECT_ID = re.compile(r"\b(demo|probe)-[0-9a-f]{8}\b")
ENGINE_VERSION = re.compile(r"\b\d+\.\d+\.\d+(?:-alpha\.\d+)?\b")


def _normalize(
    value: str,
    root: Path,
    home: Path,
    work: Path,
    project: str,
) -> str:
    pairs: list[tuple[str, str]] = []
    for path, token in (
        (home, "<home>"),
        (work, "<work>"),
        (root, "<root>"),
        (REPO_ROOT, "<repo>"),
    ):
        pairs.append((str(path), token))
        try:
            pairs.append((str(path.resolve()), token))
        except OSError:
            pass
    for old, new in sorted(pairs, key=lambda item: len(item[0]), reverse=True):
        if old and old != "/":
            value = value.replace(old, new)
    if project:
        value = value.replace(project, "<project>")
    value = ISO_TIME.sub("<time>", value)
    value = TASK_ID.sub("<task>", value)
    value = PROJECT_ID.sub(lambda match: match.group(1) + "-<id>", value)
    value = ENGINE_VERSION.sub("<version>", value)
    return value


def _run_direct(
    probe: Probe,
    root: Path,
    home: Path,
    work: Path,
    userhome: Path,
    project: str,
) -> dict[str, Any]:
    argv, cwd = _argv(probe, home, work, project)
    env = {**_base_env(home, userhome), **dict(probe.env)}
    out, err = io.StringIO(), io.StringIO()
    old_cwd = os.getcwd()
    with mock.patch.dict(os.environ, env, clear=True):
        with mock.patch("sys.stdin", io.StringIO(probe.stdin)):
            with redirect_stdout(out), redirect_stderr(err):
                os.chdir(cwd)
                try:
                    try:
                        code = int(entry.execute(argv))
                    except SystemExit as exc:
                        value = exc.code
                        if value is None:
                            code = 0
                        elif isinstance(value, int):
                            code = value
                        else:
                            print(str(value), file=sys.stderr)
                            code = 1
                finally:
                    os.chdir(old_cwd)
    return {
        "exit": code,
        "stdout": _normalize(out.getvalue(), root, home, work, project),
        "stderr": _normalize(err.getvalue(), root, home, work, project),
    }


def _run_cli(
    probe: Probe,
    root: Path,
    home: Path,
    work: Path,
    userhome: Path,
    project: str,
) -> dict[str, Any]:
    argv, cwd = _argv(probe, home, work, project)
    env = {**_base_env(home, userhome), **dict(probe.env)}
    completed = subprocess.run(
        [sys.executable, "-m", "forgel", *argv],
        cwd=str(cwd),
        env=env,
        input=probe.stdin,
        capture_output=True,
        text=True,
        timeout=120,
    )
    return {
        "exit": completed.returncode,
        "stdout": _normalize(completed.stdout, root, home, work, project),
        "stderr": _normalize(completed.stderr, root, home, work, project),
    }


def _snapshot(mode: str, root: Path) -> dict[str, dict[str, Any]]:
    from forgel.control import set_paused

    home, work, userhome = _fixture(root)
    set_paused(home, True)
    project = _project_id(home)
    outcomes: dict[str, dict[str, Any]] = {}
    runner = _run_direct if mode == "direct" else _run_cli
    try:
        for probe in PROBES:
            outcomes[probe.id] = runner(
                probe, root, home, work, userhome, project
            )
    finally:
        _stop_daemon(home, userhome)
    return outcomes


def _cli_process(
    home: Path,
    userhome: Path,
    argv: list[str],
    cwd: Path,
    timeout: float = 120,
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "forgel", *argv],
        cwd=str(cwd),
        env=_base_env(home, userhome),
        input="",
        capture_output=True,
        text=True,
        timeout=timeout,
    )


def _execute_direct(
    argv: list[str],
    home: Path,
    userhome: Path,
    work: Path,
) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    old_cwd = os.getcwd()
    env = _base_env(home, userhome)
    with mock.patch.dict(os.environ, env, clear=True):
        with mock.patch("sys.stdin", io.StringIO("")):
            with redirect_stdout(out), redirect_stderr(err):
                os.chdir(work)
                try:
                    code = int(entry.execute(argv))
                finally:
                    os.chdir(old_cwd)
    return code, out.getvalue(), err.getvalue()


def _tree_state(root: Path) -> dict[str, str]:
    state: dict[str, str] = {}
    if not root.exists():
        return state
    for path in sorted(root.rglob("*")):
        relative = str(path.relative_to(root))
        if path.is_dir():
            state[relative + "/"] = ""
        elif path.is_file():
            state[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
    return state


def _stop_daemon(home: Path, userhome: Path) -> None:
    env = {
        **_base_env(home, userhome),
    }
    try:
        subprocess.run(
            [
                sys.executable,
                "-m",
                "forgel",
                "daemon",
                "--stop",
                "--home",
                str(home),
            ],
            env=env,
            capture_output=True,
            text=True,
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        pass


def record_baseline(path: Path = BASELINE_PATH) -> dict[str, Any]:
    """Record the direct-processing outcome of every probe as the baseline."""

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        outcomes = _snapshot("direct", root)
    data = {
        "task": "20261218143701_process-every-engine-command-inside-the-",
        "description": (
            "Recorded outcome of the previous direct processing path for every "
            "engine operation, before the invoking side stopped carrying "
            "operations out itself."
        ),
        "method": (
            "Each probe was carried out directly by the engine process "
            "(entry.execute, the body of the previous direct entry path) in a "
            "fresh fixture home; home, work, repository, project ids and "
            "timestamps are normalized to placeholders."
        ),
        "comparison": (
            "Every probe's forwarded outcome (exit status, stdout, stderr) is "
            "compared field by field with the direct-processing outcome "
            "recorded here and must be equal."
        ),
        "operations": sorted({probe.operation for probe in PROBES}),
        "probe_operations": {
            probe.id: probe.operation for probe in PROBES
        },
        "operation_coverage": {
            operation: sorted(
                probe.id
                for probe in PROBES
                if probe.operation == operation
            )
            for operation in sorted({probe.operation for probe in PROBES})
        },
        "outcome_comparison": {
            operation: "forwarded outcome equals this direct-processing baseline"
            for operation in sorted({probe.operation for probe in PROBES})
        },
        "probes": outcomes,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return data


def _request_frame(
    argv: list[str],
    env: dict[str, str],
    cwd: Path,
) -> dict[str, Any]:
    return daemon_api.request_from_argv(
        argv,
        cwd=str(cwd),
        env=dict(env),
        surface="json" if "--json" in argv else "text",
        stdin={"present": False, "isatty": False, "answerable": True},
    )


def _open_request(
    location: Path,
    argv: list[str],
    env: dict[str, str],
    cwd: Path,
) -> socket.socket:
    frame = _request_frame(argv, env, cwd)
    return http_support.open_operation(location, frame, timeout=30)


def _read_reply(connection: socket.socket) -> tuple[int, str, str]:
    out: list[str] = []
    err: list[str] = []
    code: int | None = None
    connection.settimeout(30)
    try:
        reader = daemon_http.HttpResponseReader(connection)
        if reader.status != 200:
            reader.read_body()
            return (1, "", "")
        while True:
            line = reader.read_line()
            if line is None:
                break
            if not line.strip():
                continue
            frame = json.loads(line.decode("utf-8"))
            if not isinstance(frame, dict):
                break
            if frame.get("type") == "output":
                target = err if frame.get("stream") == "stderr" else out
                target.append(str(frame.get("data") or ""))
            elif frame.get("type") == "result":
                code = int(frame.get("exit_code") or 0)
                break
    finally:
        connection.close()
    return (0 if code is None else code, "".join(out), "".join(err))


def _parsed_command(argv: list[str]) -> dict[str, Any]:
    """Parse one command line into the arguments it names."""

    if daemon_api.client_operation(argv):
        args = client.build_parser().parse_args(list(argv))
        flag = str(getattr(args, "project_flag", "") or "")
        positional = str(getattr(args, "project_id", "") or "")
        args.project_id = flag or positional
        args.project_flag = ""
        data = vars(args)
        data.pop("func", None)
        return data
    data = vars(cli.build_parser().parse_args(list(argv)))
    data.pop("func", None)
    return data


def _start_loop_server(
    home: Path,
) -> tuple[DaemonRequestServer, threading.Thread, threading.Event]:
    server = DaemonRequestServer(home, lambda _message: None)
    stop = threading.Event()

    def loop() -> None:
        while not stop.is_set():
            server.serve_pending()
            server.wait(0.02)

    thread = threading.Thread(target=loop, name="forgel-test-loop", daemon=True)
    thread.start()
    return server, thread, stop


class ForwardingProtocolTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir(parents=True)
        self.work = self.root / "work"
        self.work.mkdir()

    def _valid_argv_for_every_operation(self) -> dict[str, list[str]]:
        """One parse-valid command line per forwarded operation."""

        values = {
            "home": str(self.home),
            "project": "demo-project",
            "cwd": str(self.work),
            "work": str(self.work),
        }
        by_operation: dict[str, list[str]] = {}
        for probe in PROBES:
            if probe.operation in by_operation:
                continue
            argv = [token.format(**values) for token in probe.argv]
            if probe.operation in DIRECT_OPERATIONS:
                by_operation[probe.operation] = argv
                continue
            if forwarding.should_forward(argv):
                by_operation[probe.operation] = argv
        return by_operation

    def test_every_non_lifecycle_operation_runs_inside_the_daemon_loop(
        self,
    ) -> None:
        operations = set(cli._operation_names(cli.build_parser()))
        table = self._valid_argv_for_every_operation()
        self.assertEqual(set(table), operations)
        server, thread, stop = _start_loop_server(self.home)
        self.addCleanup(stop.set)
        self.addCleanup(server.close)
        loop_ident = thread.ident
        calls: list[tuple[int, list[str]]] = []

        def execute(argv: list[str]) -> int:
            calls.append((threading.get_ident(), list(argv)))
            print("out:" + argv[0])
            sys.stderr.write("err:" + argv[0] + "\n")
            return 7

        with mock.patch.dict(os.environ, {"FORGEL_HOME": str(self.home)}):
            with mock.patch("forgel.entry.execute", side_effect=execute):
                for operation in sorted(operations):
                    argv = table[operation]
                    if operation in DIRECT_OPERATIONS:
                        self.assertFalse(
                            forwarding.should_forward(argv), operation
                        )
                        continue
                    self.assertTrue(
                        forwarding.should_forward(argv), (operation, argv)
                    )
                    out, err = io.StringIO(), io.StringIO()
                    with redirect_stdout(out), redirect_stderr(err):
                        code = forwarding.forward(argv)
                    self.assertEqual(code, 7, (operation, out.getvalue()))
                    self.assertEqual(
                        out.getvalue(), "out:" + operation + "\n", operation
                    )
                    self.assertEqual(
                        err.getvalue(), "err:" + operation + "\n", operation
                    )
                    ident, served = calls[-1]
                    self.assertEqual(served[0], operation, (operation, served))
                    self.assertEqual(
                        _parsed_command(served),
                        _parsed_command(argv),
                        (operation, served, argv),
                    )
                    self.assertEqual(ident, loop_ident, operation)
                    self.assertNotEqual(
                        ident, threading.get_ident(), operation
                    )
        self.assertEqual(len(calls), len(operations) - len(DIRECT_OPERATIONS))

    def test_forwarded_operations_are_taken_one_after_another_in_order(
        self,
    ) -> None:
        server, _thread, stop = _start_loop_server(self.home)
        self.addCleanup(stop.set)
        self.addCleanup(server.close)
        started = threading.Event()
        release = threading.Event()
        events: list[str] = []

        def execute(argv: list[str]) -> int:
            tag = argv[0]
            events.append("start:" + tag)
            if tag == "projects":
                started.set()
                release.wait(10)
            events.append("end:" + tag)
            print("done:" + tag)
            return 0

        env = dict(os.environ)
        with mock.patch("forgel.entry.execute", side_effect=execute):
            first = _open_request(
                self.home,
                ["projects", "--json", "--home", str(self.home)],
                env,
                self.work,
            )
            self.assertTrue(started.wait(10))
            second = _open_request(
                self.home,
                ["active", "--json", "--home", str(self.home)],
                env,
                self.work,
            )
            time.sleep(0.2)
            self.assertEqual(events, ["start:projects"])
            release.set()
            first_reply = _read_reply(first)
            second_reply = _read_reply(second)
        self.assertEqual(
            events,
            [
                "start:projects",
                "end:projects",
                "start:active",
                "end:active",
            ],
        )
        self.assertEqual(first_reply, (0, "done:projects\n", ""))
        self.assertEqual(second_reply, (0, "done:active\n", ""))

    def test_a_request_deferred_during_a_message_keeps_acceptance_order(
        self,
    ) -> None:
        server = DaemonRequestServer(self.home, lambda _message: None)
        self.addCleanup(server.close)
        env = dict(os.environ)
        opened = [
            _open_request(
                self.home,
                [name, "--json", "--home", str(self.home)],
                env,
                self.work,
            )
            for name in ("projects", "active", "history")
        ]
        for connection in opened:
            self.addCleanup(connection.close)
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            with server._incoming_condition:
                if len(server._incoming) >= len(opened):
                    break
            time.sleep(0.02)
        served: list[str] = []

        def execute(
            _connection: Any,
            _reader: Any,
            request: dict[str, Any],
        ) -> bool:
            operation = str(request.get("operation") or "")
            served.append(operation)
            if operation == "projects":
                held = server.take_pending_request()
                assert held is not None
                server.defer_request(*held)
            return False

        with mock.patch.object(
            server, "_execute_request", side_effect=execute
        ):
            server.serve_pending()
        self.assertEqual(served, ["projects", "active", "history"])

    def test_close_closes_connections_queued_for_another_message(
        self,
    ) -> None:
        server = DaemonRequestServer(self.home, lambda _message: None)
        frame = _request_frame(
            ["projects", "--json", "--home", str(self.home)],
            dict(os.environ),
            self.work,
        )
        client = http_support.open_operation(self.home, frame, timeout=10)
        self.addCleanup(client.close)
        deadline = time.monotonic() + 10
        item: Any = None
        while time.monotonic() < deadline:
            item = server.take_pending_request()
            if item is not None:
                break
            time.sleep(0.02)
        self.assertIsNotNone(item)
        server.defer_request(*item)
        server.close()
        try:
            reader = daemon_http.HttpResponseReader(client)
            self.assertIsNone(reader.read_line())
        except (OSError, TimeoutError, ConnectionError, ValueError):
            pass

    def test_concurrent_take_deferred_returns_each_request_once(self) -> None:
        server = DaemonRequestServer(self.home, lambda _message: None)
        self.addCleanup(server.close)

        class WidenedQueue:
            """A queue whose emptiness check yields the thread."""

            def __init__(self) -> None:
                self._items: list[Any] = []
                self._lock = threading.Lock()

            def append(self, item: Any) -> None:
                with self._lock:
                    self._items.append(item)

            def popleft(self) -> Any:
                with self._lock:
                    return self._items.pop(0)

            def pop(self, index: int = 0) -> Any:
                with self._lock:
                    return self._items.pop(index)

            def clear(self) -> None:
                with self._lock:
                    self._items.clear()

            def __iter__(self) -> Any:
                with self._lock:
                    return iter(list(self._items))

            def __len__(self) -> int:
                with self._lock:
                    return len(self._items)

            def __bool__(self) -> bool:
                with self._lock:
                    present = bool(self._items)
                if present:
                    time.sleep(0.05)
                return present

        server._deferred = WidenedQueue()
        items = [
            (mock.Mock(), mock.Mock(), {"operation": "projects"}),
            (mock.Mock(), mock.Mock(), {"operation": "active"}),
        ]
        for item in items:
            server.defer_request(*item)
        count = 8
        start = threading.Barrier(count)
        taken: list[Any] = []
        failures: list[BaseException] = []

        def take() -> None:
            try:
                start.wait(10)
                taken.append(server.take_deferred())
            except BaseException as exc:  # noqa: BLE001 - reported below
                failures.append(exc)

        workers = [
            threading.Thread(target=take, daemon=True)
            for _index in range(count)
        ]
        for worker in workers:
            worker.start()
        for worker in workers:
            worker.join(10)
        self.assertEqual(failures, [])
        self.assertEqual(len(taken), count)
        got = [entry for entry in taken if entry is not None]
        self.assertEqual(
            sorted(item[2]["operation"] for item in got),
            ["active", "projects"],
        )

    def test_concurrent_defer_and_take_keep_every_request(self) -> None:
        server = DaemonRequestServer(self.home, lambda _message: None)
        self.addCleanup(server.close)
        producers = 4
        per_producer = 100
        total = producers * per_producer
        consumers = 4
        start = threading.Barrier(producers + consumers)
        stop = threading.Event()
        taken: list[dict[str, Any]] = []
        taken_lock = threading.Lock()
        failures: list[BaseException] = []

        def produce() -> None:
            try:
                start.wait(10)
                for index in range(per_producer):
                    server.defer_request(
                        mock.Mock(),
                        mock.Mock(),
                        {"operation": "projects", "index": index},
                    )
            except BaseException as exc:  # noqa: BLE001 - reported below
                failures.append(exc)

        def consume() -> None:
            try:
                start.wait(10)
                while True:
                    with taken_lock:
                        if len(taken) >= total:
                            return
                    item = server.take_deferred()
                    if item is not None:
                        with taken_lock:
                            taken.append(item[2])
                    elif stop.is_set():
                        return
                    else:
                        time.sleep(0.001)
            except BaseException as exc:  # noqa: BLE001 - reported below
                failures.append(exc)

        workers = [
            threading.Thread(target=produce, daemon=True)
            for _index in range(producers)
        ] + [
            threading.Thread(target=consume, daemon=True)
            for _index in range(consumers)
        ]
        for worker in workers:
            worker.start()
        for worker in workers:
            worker.join(10)
        stop.set()
        for worker in workers:
            worker.join(10)
        self.assertEqual(failures, [])
        self.assertEqual(len(taken), total)
        self.assertTrue(
            all(worker.is_alive() is False for worker in workers)
        )
        self.assertEqual(
            sorted(entry["index"] for entry in taken),
            sorted(
                index
                for index in range(per_producer)
                for _index in range(producers)
            ),
        )

    def test_the_daemon_loop_serves_between_iterations_and_not_during_one(
        self,
    ) -> None:
        settings = _settings(self.home)
        state = {"cycles": 0}
        stop_flag = threading.Event()
        started = threading.Event()
        release = threading.Event()
        calls: list[str] = []

        def run_once(
            _settings: Settings,
            _ledger: Ledger,
            _log: Any,
            _client: Any = None,
        ) -> list[Any]:
            if stop_flag.is_set():
                raise daemon_module._DaemonStopped()
            state["cycles"] += 1
            return []

        def execute(argv: list[str]) -> int:
            tag = argv[0]
            calls.append("start:" + tag)
            if tag == "projects":
                started.set()
                release.wait(10)
            calls.append("end:" + tag)
            print("handled:" + tag)
            return 0

        def daemon_thread() -> None:
            ledger = Ledger(settings.db_path)
            try:
                run_daemon(
                    settings,
                    ledger,
                    interval=0.05,
                    log=lambda _m: None,
                )
            finally:
                ledger.close()

        env = dict(os.environ)
        with mock.patch("forgel.daemon.run_once", side_effect=run_once):
            with mock.patch("forgel.entry.execute", side_effect=execute):
                loop = threading.Thread(
                    target=daemon_thread,
                    name="forgel-daemon-thread",
                    daemon=True,
                )
                loop.start()
                first: socket.socket | None = None
                second: socket.socket | None = None
                try:
                    deadline = time.monotonic() + 15
                    while time.monotonic() < deadline:
                        if (
                            forwarding.endpoint_record_path(self.home).exists()
                            and state["cycles"] >= 1
                        ):
                            break
                        time.sleep(0.02)
                    self.assertGreaterEqual(state["cycles"], 1)
                    first = _open_request(
                        forwarding.endpoint_record_path(self.home),
                        ["projects", "--json", "--home", str(self.home)],
                        env,
                        self.work,
                    )
                    self.assertTrue(started.wait(10))
                    cycles_while_serving = state["cycles"]
                    second = _open_request(
                        forwarding.endpoint_record_path(self.home),
                        ["active", "--json", "--home", str(self.home)],
                        env,
                        self.work,
                    )
                    time.sleep(0.3)
                    self.assertEqual(state["cycles"], cycles_while_serving)
                    self.assertEqual(calls, ["start:projects"])
                    release.set()
                    first_reply = _read_reply(first)
                    first = None
                    second_reply = _read_reply(second)
                    second = None
                    deadline = time.monotonic() + 10
                    while (
                        state["cycles"] <= cycles_while_serving
                        and time.monotonic() < deadline
                    ):
                        time.sleep(0.02)
                    self.assertGreater(state["cycles"], cycles_while_serving)
                    self.assertEqual(
                        calls,
                        [
                            "start:projects",
                            "end:projects",
                            "start:active",
                            "end:active",
                        ],
                    )
                    self.assertEqual(
                        first_reply, (0, "handled:projects\n", "")
                    )
                    self.assertEqual(
                        second_reply, (0, "handled:active\n", "")
                    )
                finally:
                    release.set()
                    stop_flag.set()
                    for connection in (first, second):
                        if connection is not None:
                            connection.close()
                    loop.join(15)
        self.assertFalse(loop.is_alive())

    def test_relayed_output_reaches_the_caller_while_the_operation_runs(
        self,
    ) -> None:
        server, _thread, stop = _start_loop_server(self.home)
        self.addCleanup(stop.set)
        self.addCleanup(server.close)
        release = threading.Event()
        started = threading.Event()

        def execute(_argv: list[str]) -> int:
            print("first")
            started.set()
            release.wait(10)
            print("second")
            return 0

        class Relay:
            def __init__(self) -> None:
                self.parts: list[str] = []
                self.written = threading.Event()
                self.flushed = threading.Event()

            def write(self, data: str) -> int:
                self.parts.append(data)
                self.written.set()
                return len(data)

            def flush(self) -> None:
                self.flushed.set()

        relay = Relay()
        result: list[int] = []
        env = dict(os.environ)
        with mock.patch.dict(os.environ, {"FORGEL_HOME": str(self.home)}):
            with mock.patch("forgel.entry.execute", side_effect=execute):
                with mock.patch("sys.stdout", relay):
                    caller = threading.Thread(
                        target=lambda: result.append(
                            forwarding.forward(
                                [
                                    "projects",
                                    "--json",
                                    "--home",
                                    str(self.home),
                                ]
                            )
                        ),
                        name="forgel-caller",
                        daemon=True,
                    )
                    caller.start()
                    try:
                        self.assertTrue(started.wait(10))
                        self.assertTrue(relay.written.wait(10))
                        self.assertTrue(
                            relay.flushed.wait(10),
                            "relayed output stayed buffered while the "
                            "operation waited",
                        )
                        self.assertIn("first", "".join(relay.parts))
                        self.assertTrue(caller.is_alive())
                    finally:
                        release.set()
                    caller.join(10)
        self.assertFalse(caller.is_alive())
        self.assertEqual(result, [0])
        self.assertEqual("".join(relay.parts), "first\nsecond\n")

    def test_forwarded_requests_are_served_between_background_steps(
        self,
    ) -> None:
        settings = _settings(self.home)
        background_started = threading.Event()
        background_resumed = threading.Event()
        allow_checkpoint = threading.Event()
        stop_flag = threading.Event()
        calls: list[tuple[str, int]] = []

        def run_once(
            _settings: Settings,
            _ledger: Ledger,
            _log: Any,
            _client: Any = None,
        ) -> list[Any]:
            if stop_flag.is_set():
                raise daemon_module._DaemonStopped()
            calls.append(("background:start", threading.get_ident()))
            background_started.set()
            allow_checkpoint.wait(10)
            from forgel import preemption

            preemption.checkpoint()
            calls.append(("background:resume", threading.get_ident()))
            background_resumed.set()
            return []

        def execute(argv: list[str]) -> int:
            calls.append(("request:" + argv[0], threading.get_ident()))
            print("handled:" + argv[0])
            return 0

        def daemon_thread() -> None:
            ledger = Ledger(settings.db_path)
            try:
                run_daemon(
                    settings,
                    ledger,
                    interval=0.05,
                    log=lambda _m: None,
                )
            finally:
                ledger.close()

        env = dict(os.environ)
        with mock.patch("forgel.daemon.run_once", side_effect=run_once):
            with mock.patch("forgel.entry.execute", side_effect=execute):
                loop = threading.Thread(
                    target=daemon_thread,
                    name="forgel-daemon-thread",
                    daemon=True,
                )
                loop.start()
                first: socket.socket | None = None
                second: socket.socket | None = None
                try:
                    self.assertTrue(background_started.wait(15))
                    path = forwarding.endpoint_record_path(self.home)
                    deadline = time.monotonic() + 10
                    while not path.exists() and time.monotonic() < deadline:
                        time.sleep(0.02)
                    self.assertTrue(path.exists())
                    first = _open_request(
                        path,
                        ["projects", "--json", "--home", str(self.home)],
                        env,
                        self.work,
                    )
                    second = _open_request(
                        path,
                        ["active", "--json", "--home", str(self.home)],
                        env,
                        self.work,
                    )
                    allow_checkpoint.set()
                    first_reply = _read_reply(first)
                    first = None
                    second_reply = _read_reply(second)
                    second = None
                    self.assertTrue(background_resumed.wait(10))
                    self.assertEqual(
                        calls,
                        [
                            ("background:start", loop.ident),
                            ("request:projects", loop.ident),
                            ("request:active", loop.ident),
                            ("background:resume", loop.ident),
                        ],
                    )
                    self.assertEqual(
                        first_reply, (0, "handled:projects\n", "")
                    )
                    self.assertEqual(
                        second_reply, (0, "handled:active\n", "")
                    )
                    self.assertNotEqual(loop.ident, threading.get_ident())
                finally:
                    allow_checkpoint.set()
                    stop_flag.set()
                    for connection in (first, second):
                        if connection is not None:
                            connection.close()
                    loop.join(15)
        self.assertFalse(loop.is_alive())

    def test_concurrent_forwarded_operations_leave_sequential_state(
        self,
    ) -> None:
        from forgel.control import is_paused

        home, work, userhome = _fixture(self.root / "concurrent")
        project = _project_id(home)
        self.addCleanup(_stop_daemon, home, userhome)
        ensured = _cli_process(
            home,
            userhome,
            ["daemon", "--ensure", "--json", "--home", str(home)],
            work,
        )
        self.assertEqual(ensured.returncode, 0, ensured.stderr)
        ops = [
            ["use", project, "--json", "--home", str(home)],
            ["pause", "--json", "--home", str(home)],
            ["projects", "--json", "--home", str(home)],
            ["active", "--json", "--home", str(home)],
        ]
        processes = [
            subprocess.Popen(
                [sys.executable, "-m", "forgel", *argv],
                cwd=str(work),
                env=_base_env(home, userhome),
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            for argv in ops
        ]
        for process in processes:
            out, err = process.communicate(timeout=60)
            self.assertEqual(process.returncode, 0, err)
            payload = json.loads(out.strip().splitlines()[-1])
            self.assertTrue(payload["ok"], payload)

        other_root = self.root / "sequential"
        other_home, other_work, other_userhome = _fixture(other_root)
        other_project = _project_id(other_home)
        for argv in (
            ["use", other_project, "--json", "--home", str(other_home)],
            ["pause", "--json", "--home", str(other_home)],
            ["projects", "--json", "--home", str(other_home)],
            ["active", "--json", "--home", str(other_home)],
        ):
            code, out, err = _execute_direct(
                argv, other_home, other_userhome, other_work
            )
            self.assertEqual(code, 0, (out, err))

        def state_of(
            target_home: Path, target_project: str
        ) -> tuple[bool, bool, list[str]]:
            ledger = Ledger(target_home / "ledger.sqlite3")
            try:
                selected = ledger.get_session(0) or ""
                projects = sorted(
                    str(
                        Path(item["workspace"]).relative_to(target_home)
                    ).replace(target_project, "<project>")
                    for item in ledger.list_projects()
                )
            finally:
                ledger.close()
            return selected == target_project, is_paused(target_home), projects

        self.assertEqual(
            state_of(home, project), state_of(other_home, other_project)
        )

    def test_lifecycle_operations_stay_direct_and_never_start_a_daemon(
        self,
    ) -> None:
        for argv in (
            ["daemon", "--status"],
            ["daemon", "--stop"],
            ["daemon", "--ensure"],
            ["daemon", "--home", str(self.home)],
        ):
            self.assertFalse(forwarding.should_forward(argv), argv)
        threads: list[int] = []
        real_execute = entry.execute

        def recording(argv: list[str]) -> int:
            threads.append(threading.get_ident())
            return real_execute(argv)

        for argv in (
            ["daemon", "--status", "--json", "--home", str(self.home)],
            ["daemon", "--stop", "--json", "--home", str(self.home)],
        ):
            out = io.StringIO()
            with mock.patch("forgel.entry.execute", side_effect=recording):
                with redirect_stdout(out):
                    code = entry.main(argv)
            self.assertEqual(code, 0, out.getvalue())
            payload = json.loads(out.getvalue().strip())
            self.assertTrue(payload["ok"], payload)
            self.assertEqual(threads[-1], threading.get_ident())
        ledger = Ledger(self.home / "ledger.sqlite3")
        try:
            self.assertIsNone(ledger.daemon_lock_owner())
        finally:
            ledger.close()
        self.assertFalse(forwarding.endpoint_record_path(self.home).exists())
        self.assertFalse((self.home / "daemon.sock").exists())
        self.assertFalse((self.home / "daemon.log").exists())


class ForwardingEntryTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)

    def _cli(
        self,
        home: Path,
        userhome: Path,
        argv: list[str],
        timeout: float = 120,
    ) -> subprocess.CompletedProcess[str]:
        return _cli_process(home, userhome, argv, self.root, timeout)

    def _status(self, home: Path, userhome: Path) -> dict[str, Any]:
        completed = self._cli(
            home, userhome, ["daemon", "--status", "--json"]
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        return json.loads(completed.stdout.strip())

    def test_an_operation_with_no_daemon_starts_one_and_completes_through_it(
        self,
    ) -> None:
        home, work, userhome = _fixture(self.root / "auto-start")
        self.assertFalse(self._status(home, userhome)["running"])
        self.assertFalse((home / "daemon.log").exists())
        self.addCleanup(_stop_daemon, home, userhome)

        completed = self._cli(
            home, userhome, ["projects", "--json", "--home", str(home)]
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        payload = json.loads(completed.stdout.strip())
        self.assertTrue(payload["ok"], payload)

        status = self._status(home, userhome)
        self.assertTrue(status["running"], status)
        pid = int(status["pid"])
        self.assertGreater(pid, 0)
        self.assertTrue(forwarding.endpoint_record_path(home).exists())

        # The operation is served by the running daemon: freezing it holds the
        # next invocation until it is resumed.
        os.kill(pid, signal.SIGSTOP)
        try:
            handle = subprocess.Popen(
                [
                    sys.executable,
                    "-m",
                    "forgel",
                    "active",
                    "--json",
                    "--home",
                    str(home),
                ],
                cwd=str(work),
                env=_base_env(home, userhome),
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            time.sleep(1.5)
            self.assertIsNone(
                handle.poll(), "a forwarded command finished beside the daemon"
            )
        finally:
            os.kill(pid, signal.SIGCONT)
        out, err = handle.communicate(timeout=60)
        self.assertEqual(handle.returncode, 0, err)
        self.assertTrue(json.loads(out.strip())["ok"])

    def test_an_operation_with_an_existing_daemon_is_served_by_it(self) -> None:
        home, work, userhome = _fixture(self.root / "existing")
        self.addCleanup(_stop_daemon, home, userhome)
        ensured = self._cli(
            home, userhome, ["daemon", "--ensure", "--json", "--home", str(home)]
        )
        self.assertEqual(ensured.returncode, 0, ensured.stderr)
        pid = int(json.loads(ensured.stdout)["pid"])

        completed = self._cli(
            home, userhome, ["session", "--json", "--home", str(home)]
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        payload = json.loads(completed.stdout.strip())
        self.assertTrue(payload["ok"], payload)
        self.assertEqual(self._status(home, userhome)["pid"], pid)

    def test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine(
        self,
    ) -> None:
        home, work, userhome = _fixture(self.root / "relative-path")
        self.addCleanup(_stop_daemon, home, userhome)
        relative = os.path.relpath(SRC_ROOT, work.resolve())
        completed = subprocess.run(
            [
                sys.executable,
                "-m",
                "forgel",
                "projects",
                "--json",
                "--home",
                str(home),
            ],
            cwd=str(work),
            env={
                **_base_env(home, userhome),
                "PYTHONPATH": relative,
            },
            input="",
            capture_output=True,
            text=True,
            timeout=120,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        payload = json.loads(completed.stdout.strip())
        self.assertTrue(payload["ok"], payload)
        self.assertTrue(self._status(home, userhome)["running"])

    def test_the_version_report_stays_direct_and_leaves_no_daemon(self) -> None:
        empty_home = self.root / "version-home"
        work = self.root / "version-work"
        userhome = self.root / "version-userhome"
        for path in (empty_home, work, userhome):
            path.mkdir(parents=True, exist_ok=True)
        baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
        before = _tree_state(empty_home)
        completed = subprocess.run(
            [
                sys.executable,
                "-m",
                "forgel",
                "version",
                "--json",
                "--home",
                str(empty_home),
            ],
            cwd=str(work),
            env=_base_env(empty_home, userhome),
            input="",
            capture_output=True,
            text=True,
            timeout=120,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(
            {
                "exit": completed.returncode,
                "stdout": _normalize(
                    completed.stdout, self.root, empty_home, work, ""
                ),
                "stderr": _normalize(
                    completed.stderr, self.root, empty_home, work, ""
                ),
            },
            baseline["probes"]["version-json"],
        )
        self.assertEqual(_tree_state(empty_home), before)
        self.assertEqual(before, {})
        self.assertFalse(forwarding.endpoint_record_path(empty_home).exists())
        self.assertFalse((empty_home / "daemon.log").exists())

    def test_the_read_only_report_stays_direct_and_leaves_state_unchanged(
        self,
    ) -> None:
        home, work, userhome = _fixture(self.root / "read-only")
        self.addCleanup(_stop_daemon, home, userhome)
        project = _project_id(home)
        before_home = _tree_state(home)
        before_work = _tree_state(work)
        completed = self._cli(
            home, userhome, ["cost", project, "--home", str(home)]
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("Cost report for", completed.stdout)
        self.assertEqual(completed.stderr, "")
        self.assertEqual(_tree_state(home), before_home)
        self.assertEqual(_tree_state(work), before_work)
        self.assertFalse(forwarding.endpoint_record_path(home).exists())
        self.assertFalse((home / "daemon.log").exists())
        ledger = Ledger(home / "ledger.sqlite3")
        try:
            self.assertIsNone(ledger.daemon_lock_owner())
        finally:
            ledger.close()

    def test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen(
        self,
    ) -> None:
        home, work, userhome = _fixture(self.root / "frozen-exempt")
        self.addCleanup(_stop_daemon, home, userhome)
        ensured = self._cli(
            home,
            userhome,
            ["daemon", "--ensure", "--json", "--home", str(home)],
        )
        self.assertEqual(ensured.returncode, 0, ensured.stderr)
        pid = int(json.loads(ensured.stdout)["pid"])
        project = _project_id(home)
        env = {
            **_base_env(home, userhome),
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_PEAK_POLICY": "always",
        }
        runs = (
            (["version", "--json", "--home", str(home)], ""),
            (["cost", project, "--home", str(home)], ""),
            (["live", "--home", str(home)], ""),
            (["serve", "missing-project", "--home", str(home)], ""),
        )
        os.kill(pid, signal.SIGSTOP)
        try:
            for argv, stdin in runs:
                completed = subprocess.run(
                    [sys.executable, "-m", "forgel", *argv],
                    cwd=str(work),
                    env=env,
                    input=stdin,
                    capture_output=True,
                    text=True,
                    timeout=20,
                )
                if argv[0] == "version":
                    self.assertEqual(completed.returncode, 0, completed.stderr)
                    self.assertTrue(
                        json.loads(completed.stdout.strip())["ok"]
                    )
                elif argv[0] == "cost":
                    self.assertEqual(completed.returncode, 0, completed.stderr)
                    self.assertIn("Cost report for", completed.stdout)
                elif argv[0] == "live":
                    self.assertEqual(completed.returncode, 0, completed.stderr)
                    events = [
                        json.loads(line)
                        for line in completed.stdout.splitlines()
                        if line.strip()
                    ]
                    self.assertTrue(events, completed.stdout)
                else:
                    self.assertNotEqual(completed.returncode, 0, argv)
        finally:
            os.kill(pid, signal.SIGCONT)

    def test_lifecycle_commands_with_no_daemon_start_nothing(self) -> None:
        home, work, userhome = _fixture(self.root / "lifecycle")
        for argv in (
            ["daemon", "--status", "--json", "--home", str(home)],
            ["daemon", "--stop", "--json", "--home", str(home)],
        ):
            completed = _cli_process(home, userhome, argv, work)
            self.assertEqual(completed.returncode, 0, completed.stderr)
            payload = json.loads(completed.stdout.strip())
            self.assertTrue(payload["ok"], payload)
            self.assertFalse(payload["running"], payload)
        ledger = Ledger(home / "ledger.sqlite3")
        try:
            self.assertIsNone(ledger.daemon_lock_owner())
        finally:
            ledger.close()
        self.assertFalse((home / "daemon.log").exists())
        self.assertFalse(forwarding.endpoint_record_path(home).exists())

    def test_unreachable_or_unstartable_daemon_reports_a_stated_failure(
        self,
    ) -> None:
        home, work, userhome = _fixture(self.root / "unreachable")
        ledger = Ledger(home / "ledger.sqlite3")
        host = socket.gethostname()
        try:
            self.assertTrue(
                ledger.acquire_daemon_lock(os.getpid(), host, 600.0, "probe")
            )
        finally:
            ledger.close()
        self.addCleanup(self._release_lock, home, os.getpid(), host)
        completed = self._cli(
            home, userhome, ["projects", "--json", "--home", str(home)]
        )
        self.assertNotEqual(completed.returncode, 0)
        lines = [line for line in completed.stdout.splitlines() if line.strip()]
        self.assertEqual(len(lines), 1, completed.stdout)
        payload = json.loads(lines[0])
        self.assertFalse(payload["ok"])
        self.assertEqual(payload["kind"], "projects")
        self.assertIn("not answering", payload["error"])
        self.assertIn("error:", completed.stderr)

        blocked = self.root / "blocked-home"
        blocked.write_text("not a directory\n", encoding="utf-8")
        failed = self._cli(
            blocked, userhome, ["projects", "--json", "--home", str(blocked)]
        )
        self.assertNotEqual(failed.returncode, 0)
        lines = [line for line in failed.stdout.splitlines() if line.strip()]
        self.assertEqual(len(lines), 1, failed.stdout)
        payload = json.loads(lines[0])
        self.assertFalse(payload["ok"])
        self.assertTrue(payload["error"])
        self.assertIn("error:", failed.stderr)

    def _release_lock(self, home: Path, pid: int, host: str) -> None:
        ledger = Ledger(home / "ledger.sqlite3")
        try:
            ledger.release_daemon_lock(pid, host)
        finally:
            ledger.close()

    def test_a_forwarded_request_needing_no_answer_does_not_wait_for_input(
        self,
    ) -> None:
        from forgel.layout import ProjectLayout
        from forgel.program_manifest import set_entries

        home, work, userhome = _fixture(self.root / "no-input")
        self.addCleanup(_stop_daemon, home, userhome)
        project = _project_id(home)
        ledger = Ledger(home / "ledger.sqlite3")
        try:
            stored = ledger.get_project(project)
        finally:
            ledger.close()
        assert stored is not None
        layout = ProjectLayout.detect(stored["workspace"])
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
        (repo / "README.md").write_text("# app\n", encoding="utf-8")
        response = json.dumps(
            {
                "kind": "file_changes",
                "reply": "Change the readme.",
                "repo_id": "main",
                "files": [{"path": "README.md", "content": "# app\n\nchanged\n"}],
            }
        )
        argv = [
            "say",
            "--project",
            project,
            "--text",
            "hello",
            "--json",
            "--home",
            str(home),
        ]
        env = {
            **_base_env(home, userhome),
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_PEAK_POLICY": "always",
        }

        def model_script() -> None:
            (home / "model-script.json").write_text(
                json.dumps({"responses": [response]}), encoding="utf-8"
            )

        model_script()
        direct_out, direct_err = io.StringIO(), io.StringIO()
        old_cwd = os.getcwd()
        with mock.patch.dict(os.environ, env, clear=True):
            with open(os.devnull, encoding="utf-8") as no_input:
                with mock.patch("sys.stdin", no_input):
                    with redirect_stdout(direct_out), redirect_stderr(
                        direct_err
                    ):
                        os.chdir(work)
                        try:
                            direct_code = entry.execute(argv)
                        finally:
                            os.chdir(old_cwd)
        model_script()
        completed = subprocess.run(
            [sys.executable, "-m", "forgel", *argv],
            cwd=str(work),
            env=env,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        self.assertEqual(completed.returncode, direct_code)
        self.assertEqual(
            _normalize(completed.stdout, self.root, home, work, project),
            _normalize(direct_out.getvalue(), self.root, home, work, project),
        )
        self.assertEqual(
            _normalize(completed.stderr, self.root, home, work, project),
            _normalize(direct_err.getvalue(), self.root, home, work, project),
        )
        lines = [line for line in completed.stdout.splitlines() if line.strip()]
        self.assertEqual(len(lines), 1, completed.stdout)
        payload = json.loads(lines[0])
        self.assertEqual(payload["kind"], "answer")
        self.assertNotIn("proposal", payload)

    def test_a_failure_inside_the_daemon_is_handed_back_unchanged(self) -> None:
        home, work, userhome = _fixture(self.root / "failure")
        self.addCleanup(_stop_daemon, home, userhome)
        project = _project_id(home)
        argv = ["status", "--project", "missing-project", "--json", "--home", str(home)]
        direct_out, direct_err = io.StringIO(), io.StringIO()
        old_cwd = os.getcwd()
        env = _base_env(home, userhome)
        with mock.patch.dict(os.environ, env, clear=True):
            with mock.patch("sys.stdin", io.StringIO("")):
                with redirect_stdout(direct_out), redirect_stderr(direct_err):
                    os.chdir(work)
                    try:
                        direct_code = entry.execute(argv)
                    finally:
                        os.chdir(old_cwd)
        completed = self._cli(home, userhome, argv)
        self.assertNotEqual(direct_code, 0)
        self.assertEqual(completed.returncode, direct_code)
        self.assertEqual(
            _normalize(completed.stdout, self.root, home, work, project),
            _normalize(direct_out.getvalue(), self.root, home, work, project),
        )
        self.assertEqual(
            _normalize(completed.stderr, self.root, home, work, project),
            _normalize(direct_err.getvalue(), self.root, home, work, project),
        )
        payload = json.loads(completed.stdout.strip())
        self.assertFalse(payload["ok"])
        self.assertEqual(payload["kind"], "status")
        self.assertIn("unknown project", payload["error"])

    def test_every_operation_matches_the_recorded_direct_baseline(self) -> None:
        baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
        operations = set(cli._operation_names(cli.build_parser()))
        self.assertEqual(set(baseline["operations"]), operations)
        recorded = baseline["probes"]
        self.assertEqual(
            {probe.id for probe in PROBES}, set(recorded)
        )
        self.assertEqual(
            {probe.operation for probe in PROBES}, operations
        )
        self.assertEqual(
            baseline["probe_operations"],
            {probe.id: probe.operation for probe in PROBES},
        )
        self.assertEqual(
            set(baseline["outcome_comparison"]), operations
        )
        for operation in operations:
            self.assertTrue(
                baseline["operation_coverage"][operation], operation
            )
        client_operations = (
            client.CLIENT_COMMANDS | client.JSON_COMMANDS
        ) - {"daemon"}
        for surface in ("json", "human"):
            for operation in client_operations:
                self.assertTrue(
                    any(
                        probe.operation == operation
                        and probe.id.endswith("-" + surface)
                        for probe in PROBES
                    ),
                    (operation, surface),
                )

        direct_root = self.root / "direct"
        direct = _snapshot("direct", direct_root)
        forwarded_root = self.root / "forwarded"
        forwarded = _snapshot("forwarded", forwarded_root)
        for probe in PROBES:
            self.assertEqual(
                direct[probe.id],
                recorded[probe.id],
                f"direct {probe.id}: {direct[probe.id]}",
            )
            self.assertEqual(
                forwarded[probe.id],
                recorded[probe.id],
                f"forwarded {probe.id}: {forwarded[probe.id]}",
            )

    def test_a_broken_local_environment_fails_the_same_way_through_the_daemon(
        self,
    ) -> None:
        home, work, userhome = _fixture(self.root / "local-env")
        project = _project_id(home)
        self.addCleanup(_stop_daemon, home, userhome)
        (work / ".env.local").write_text(
            "this is not a key value pair\n", encoding="utf-8"
        )
        probe = Probe(
            "local-env-failure",
            "projects",
            ("projects", "--json", "--home", "{home}"),
        )
        direct = _run_direct(probe, self.root, home, work, userhome, project)
        forwarded = _run_cli(
            probe, self.root, home, work, userhome, project
        )
        self.assertEqual(forwarded, direct)
        self.assertEqual(forwarded["exit"], 1)
        self.assertEqual(forwarded["stdout"], "")
        self.assertIn("expected KEY=VALUE", forwarded["stderr"])

    def test_forwarded_outcome_carries_the_daemon_envelope_unchanged(
        self,
    ) -> None:
        baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
        for probe_id in (
            "projects-json",
            "active-json",
            "status-failure-json",
            "say-failure-json",
        ):
            payload = json.loads(baseline["probes"][probe_id]["stdout"])
            self.assertTrue(
                ENVELOPE_KEYS.issubset(payload.keys()), (probe_id, payload)
            )


if __name__ == "__main__":
    unittest.main()
