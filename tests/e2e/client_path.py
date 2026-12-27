"""The installed client, its real library and the engine-executable boundary.

The client end-to-end gates provision the real ``code`` client repository
together with the project's real SDK repository in their own isolated
environment, drive the installed client against a real running daemon of this
repository, and judge every invocation of the engine executable the client
makes. Only the local daemon's life cycle and the engine's own version report
may use the engine executable; every client operation goes through the daemon
API by way of the installed library.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping, Sequence
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[2]
INSTALL_TIMEOUT = 900.0
CALLS_LOG_KEY = "FORGEL_E2E_CALLS_LOG"

VERSION_REPORT = "version-report"
DAEMON_LIFECYCLE = "daemon-lifecycle"
FORBIDDEN = "client-operation"

# The environment variables that configure an address or a token for access.
# A same-machine client needs none of them.
ACCESS_KEYS = frozenset(
    {
        "FORGEL_CODE_REMOTE",
        "FORGEL_CODE_TOKEN",
        "FORGEL_DAEMON_ADDRESS",
        "FORGEL_DAEMON_TOKEN",
        "FORGEL_REMOTE",
        "FORGEL_TOKEN",
    }
)


class ClientInstallError(RuntimeError):
    """The real client or the real client library could not be provisioned."""


def _tail(text: str, limit: int = 1200) -> str:
    return " ".join(str(text).split())[-limit:]


@dataclass(frozen=True)
class Installation:
    """The installed client and the real library it runs on."""

    launcher: Path
    version: str
    client_version: str
    client_file: str
    client_source: str
    sdk_version: str
    sdk_file: str
    sdk_source: str
    client_root: Path
    sdk_root: Path
    venv: Path


def _direct_url(distribution: Any) -> str:
    try:
        text = distribution.read_text("direct_url.json")
    except (OSError, AttributeError):
        return ""
    if not text:
        return ""
    try:
        payload = json.loads(text)
    except (TypeError, ValueError):
        return ""
    if not isinstance(payload, dict):
        return ""
    return str(payload.get("url") or "")


def _install_report(venv: Path) -> dict[str, Any]:
    """What the venv really holds, read by its own interpreter."""

    script = (
        "import importlib.metadata, json, sdk, forgel_code\n"
        "def dist(name):\n"
        "    item = importlib.metadata.distribution(name)\n"
        "    direct = ''\n"
        "    try:\n"
        "        text = item.read_text('direct_url.json')\n"
        "    except Exception:\n"
        "        text = ''\n"
        "    if text:\n"
        "        try:\n"
        "            direct = str(json.loads(text).get('url') or '')\n"
        "        except Exception:\n"
        "            direct = ''\n"
        "    return {'version': item.version, 'source': direct}\n"
        "sdk_dist = dist('sdk')\n"
        "client_dist = dist('forgel-code')\n"
        "print(json.dumps({\n"
        "    'sdk': {\n"
        "        'version': str(getattr(sdk, '__version__', '') or ''),\n"
        "        'file': str(getattr(sdk, '__file__', '') or ''),\n"
        "        'distribution_version': sdk_dist['version'],\n"
        "        'source': sdk_dist['source'],\n"
        "    },\n"
        "    'client': {\n"
        "        'version': str(getattr(forgel_code, '__version__', '') or ''),\n"
        "        'file': str(getattr(forgel_code, '__file__', '') or ''),\n"
        "        'distribution_version': client_dist['version'],\n"
        "        'source': client_dist['source'],\n"
        "    },\n"
        "}))\n"
    )
    python = venv / "bin" / "python"
    completed = subprocess.run(
        [str(python), "-c", script],
        cwd=str(venv),
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
        env={
            key: value
            for key, value in os.environ.items()
            if key not in {"PYTHONPATH", "PYTHONHOME"}
        },
    )
    if completed.returncode != 0:
        return {}
    lines = [
        line
        for line in completed.stdout.splitlines()
        if line.strip().startswith("{")
    ]
    if not lines:
        return {}
    try:
        payload = json.loads(lines[-1])
    except json.JSONDecodeError:
        return {}
    return payload if isinstance(payload, dict) else {}


def _source_path(source: str) -> Path | None:
    if not source:
        return None
    parsed = urlparse(source)
    if parsed.scheme == "file":
        return Path(unquote(parsed.path)).resolve()
    if not parsed.scheme:
        return Path(source).expanduser().resolve()
    return None


def verify_installation(
    report: Mapping[str, Any],
    venv: Path,
    client_root: Path,
    sdk_root: Path,
) -> str:
    """Why the installed client or library is not the real provisioned one."""

    if not isinstance(report, Mapping) or not report:
        return "the installed client and library did not report what they hold"
    venv_resolved = venv.resolve()
    sdk = report.get("sdk")
    client = report.get("client")
    if not isinstance(sdk, Mapping) or not isinstance(client, Mapping):
        return "the installed client and library did not report what they hold"
    sdk_file_raw = str(sdk.get("file") or "")
    sdk_file = Path(sdk_file_raw).resolve() if sdk_file_raw else None
    if sdk_file is None or not sdk_file.is_file():
        return (
            "the real client library is absent from the run's environment: "
            f"the installed library reported {sdk_file_raw or 'no file'}"
        )
    if not sdk_file.is_relative_to(venv_resolved):
        return (
            "the client library in the run's environment does not come from "
            f"the run's environment: {sdk_file}"
        )
    if not str(sdk.get("version") or ""):
        return "the installed client library reported no version"
    sdk_source = _source_path(str(sdk.get("source") or ""))
    if sdk_source != sdk_root.resolve():
        return (
            "the installed client library does not come from the SDK "
            f"repository: expected {sdk_root.resolve()}, observed "
            f"{str(sdk.get('source') or 'no source')}"
        )
    client_file_raw = str(client.get("file") or "")
    client_file = Path(client_file_raw).resolve() if client_file_raw else None
    if client_file is None or not client_file.is_file():
        return (
            "the installed client is absent from the run's environment: "
            f"it reported {client_file_raw or 'no file'}"
        )
    if not client_file.is_relative_to(venv_resolved):
        return (
            "the client in the run's environment does not come from the "
            f"run's environment: {client_file}"
        )
    client_source = _source_path(str(client.get("source") or ""))
    if client_source != client_root.resolve():
        return (
            "the installed client does not come from the client repository: "
            f"expected {client_root.resolve()}, observed "
            f"{str(client.get('source') or 'no source')}"
        )
    return ""


def install_client(
    home: Path,
    client_root: Path,
    sdk_root: Path,
) -> Installation:
    """Install the real client and its real library offline, then verify both."""

    if not (client_root / "forgel_code").is_dir():
        raise ClientInstallError(
            "the Forgel Code repository is not available at "
            f"{client_root}"
        )
    if not (sdk_root / "sdk" / "__init__.py").is_file():
        raise ClientInstallError(
            "the real client library repository is not available at "
            f"{sdk_root}"
        )
    venv = home / "client"
    created = subprocess.run(
        [sys.executable, "-m", "venv", str(venv)],
        capture_output=True,
        text=True,
        timeout=INSTALL_TIMEOUT,
        check=False,
    )
    if created.returncode != 0 or not (venv / "bin" / "pip").exists():
        raise ClientInstallError(
            "the run's isolated environment could not be created: "
            + _tail(created.stdout + created.stderr)
        )
    pip = str(venv / "bin" / "pip")
    for label, source in (
        ("client library", sdk_root),
        ("client", client_root),
    ):
        completed = subprocess.run(
            [
                pip,
                "install",
                "--no-index",
                "--no-build-isolation",
                "--disable-pip-version-check",
                str(source),
            ],
            capture_output=True,
            text=True,
            timeout=INSTALL_TIMEOUT,
            check=False,
        )
        if completed.returncode != 0:
            raise ClientInstallError(
                f"the real {label} could not be installed from {source}: "
                + _tail(completed.stdout + completed.stderr)
            )
    report = _install_report(venv)
    problem = verify_installation(report, venv, client_root, sdk_root)
    if problem:
        raise ClientInstallError(problem)
    launcher = venv / "bin" / "forgel-code"
    if not launcher.exists():
        raise ClientInstallError(
            f"the installed client launcher is missing at {launcher}"
        )
    client = report.get("client") or {}
    sdk = report.get("sdk") or {}
    version = subprocess.run(
        [str(launcher), "--version"],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    if version.returncode != 0 or not version.stdout.strip():
        raise ClientInstallError(
            "the installed client did not report its version: "
            + _tail(version.stdout + version.stderr)
        )
    return Installation(
        launcher=launcher,
        version=" ".join(version.stdout.split()),
        client_version=str(client.get("version") or ""),
        client_file=str(client.get("file") or ""),
        client_source=str(client.get("source") or ""),
        sdk_version=str(sdk.get("version") or ""),
        sdk_file=str(sdk.get("file") or ""),
        sdk_source=str(sdk.get("source") or ""),
        client_root=client_root,
        sdk_root=sdk_root,
        venv=venv,
    )


WRAPPER_CODE = """#!/usr/bin/env python3
\"\"\"The engine executable as the client invokes it, recording each call.\"\"\"

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[0]
ENGINE_ROOT = Path({engine_root!r})
HOME = Path({home!r})
CALLS = os.environ.get({calls_key!r}, "").strip()


def record(entry):
    if not CALLS:
        return
    try:
        with open(CALLS, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\\n")
    except OSError:
        pass


def lifecycle(argv):
    if not argv:
        return False
    command = argv[0]
    rest = []
    index = 1
    while index < len(argv):
        token = argv[index]
        if token == "--home":
            index += 2
            continue
        if token.startswith("--home="):
            index += 1
            continue
        rest.append(token)
        index += 1
    if command == "version":
        return all(item == "--json" for item in rest)
    if command == "daemon":
        actions = [
            item
            for item in rest
            if item in {{"--ensure", "--stop", "--status"}}
        ]
        return (
            len(actions) == 1
            and all(
                item in {{"--json", "--ensure", "--stop", "--status"}}
                for item in rest
            )
        )
    return False


def main():
    argv = list(sys.argv[1:])
    args = list(argv)
    if "--home" not in args and not any(
        item.startswith("--home=") for item in args
    ):
        args.extend(["--home", str(HOME)])
    command = [sys.executable, "-m", "forgel", *args]
    environment = dict(os.environ)
    existing = [
        item
        for item in environment.get("PYTHONPATH", "").split(os.pathsep)
        if item
    ]
    source = str(ENGINE_ROOT / "src")
    environment["PYTHONPATH"] = os.pathsep.join(
        [source, *[item for item in existing if item != source]]
    )
    environment["FORGEL_HOME"] = str(HOME)
    if lifecycle(argv):
        completed = subprocess.run(command, env=environment, capture_output=True, text=True)
        record(
            {{
                "argv": argv,
                "exit": completed.returncode,
                "stdout": completed.stdout,
                "stderr": completed.stderr,
            }}
        )
        sys.stdout.write(completed.stdout)
        sys.stderr.write(completed.stderr)
        return completed.returncode
    completed = subprocess.run(command, env=environment)
    record(
        {{
            "argv": argv,
            "exit": completed.returncode,
            "stdout": "",
            "stderr": "",
        }}
    )
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
"""


def write_engine_wrapper(home: Path, engine_root: Path = ROOT) -> Path:
    """Write the logged engine executable the client is pointed at."""

    script = home / "forgel_engine_wrapper.py"
    script.write_text(
        WRAPPER_CODE.format(
            engine_root=str(engine_root),
            home=str(home),
            calls_key=CALLS_LOG_KEY,
        ),
        encoding="utf-8",
    )
    launcher = home / "forgel"
    launcher.write_text(
        "#!/bin/sh\n"
        f"exec {shlex.quote(sys.executable)} {shlex.quote(str(script))} \"$@\"\n",
        encoding="utf-8",
    )
    launcher.chmod(0o755)
    return launcher


def scenario_calls_log(values: Mapping[str, str]) -> Path | None:
    raw = str(values.get(CALLS_LOG_KEY, "")).strip()
    return Path(raw) if raw else None


def inspection_values(values: Mapping[str, str]) -> dict[str, str]:
    """The run's own inspection environment, carrying no scenario call log."""

    return {
        key: value
        for key, value in values.items()
        if key != CALLS_LOG_KEY
    }


def access_keys_in(values: Mapping[str, str]) -> list[str]:
    """The access-configuration variables present in a client environment."""

    return sorted(key for key in values if key in ACCESS_KEYS)


def _command_tokens(argv: Sequence[str]) -> tuple[str, list[str]]:
    tokens = [str(item) for item in argv]
    index = 0
    while index < len(tokens):
        token = tokens[index]
        if token == "--home":
            index += 2
            continue
        if token.startswith("--home="):
            index += 1
            continue
        if token.startswith("-"):
            index += 1
            continue
        command = token
        rest: list[str] = []
        index += 1
        while index < len(tokens):
            current = tokens[index]
            if current == "--home":
                index += 2
                continue
            if current.startswith("--home="):
                index += 1
                continue
            rest.append(current)
            index += 1
        return command, rest
    return "", []


def invocation_kind(argv: Sequence[str]) -> str:
    """What one recorded engine invocation is: lifecycle, version or other."""

    command, rest = _command_tokens(argv)
    if command == "version":
        if all(item == "--json" for item in rest):
            return VERSION_REPORT
        return FORBIDDEN
    if command == "daemon":
        actions = [
            item
            for item in rest
            if item in {"--ensure", "--stop", "--status"}
        ]
        if len(actions) == 1 and all(
            item in {"--json", "--ensure", "--stop", "--status"}
            for item in rest
        ):
            return DAEMON_LIFECYCLE
        return FORBIDDEN
    return FORBIDDEN


def format_argv(argv: Sequence[str]) -> str:
    return " ".join(shlex.quote(str(item)) for item in argv)


def read_calls(path: Path | None) -> list[dict[str, Any]]:
    """Read the recorded invocations, keeping any unreadable line visible."""

    if path is None or not path.exists():
        return []
    entries: list[dict[str, Any]] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        return [
            {
                "argv": ["<unreadable-call-log>", str(exc)],
                "exit": 1,
                "stdout": "",
                "stderr": "",
            }
        ]
    for line in lines:
        if not line.strip():
            continue
        try:
            payload = json.loads(line)
        except json.JSONDecodeError:
            entries.append(
                {
                    "argv": ["<malformed-call-record>", line],
                    "exit": 1,
                    "stdout": "",
                    "stderr": "",
                }
            )
            continue
        if not isinstance(payload, dict):
            entries.append(
                {
                    "argv": ["<malformed-call-record>", line],
                    "exit": 1,
                    "stdout": "",
                    "stderr": "",
                }
            )
            continue
        entries.append(payload)
    return entries


def _daemon_action(argv: Sequence[str]) -> str:
    command, rest = _command_tokens(argv)
    if command != "daemon":
        return ""
    for action in ("--ensure", "--stop", "--status"):
        if action in rest:
            return action
    return ""


def _ensure_outcome(entry: Mapping[str, Any]) -> dict[str, Any]:
    stdout = str(entry.get("stdout") or "")
    payload: dict[str, Any] = {}
    for line in stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            parsed = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(parsed, dict) and (
            "pid" in parsed or "started" in parsed
        ):
            payload = parsed
    pid = 0
    started: bool | None = None
    running: bool | None = None
    if payload:
        try:
            pid = int(payload.get("pid") or 0)
        except (TypeError, ValueError):
            pid = 0
        started = (
            bool(payload.get("started"))
            if "started" in payload
            else None
        )
        running = (
            bool(payload.get("running"))
            if "running" in payload
            else None
        )
    else:
        match = re.search(r"pid\s+(\d+)", stdout)
        if match:
            pid = int(match.group(1))
            running = True
    return {
        "pid": pid,
        "started": started,
        "running": running,
        "parsed": bool(payload) or pid > 0,
        "exit": int(entry.get("exit") or 0),
    }


@dataclass(frozen=True)
class InvocationVerdict:
    """The judgement of one client's recorded engine invocations."""

    invocations: tuple[str, ...]
    kinds: tuple[str, ...]
    forbidden: tuple[str, ...]
    ensures: tuple[dict[str, Any], ...]
    started_pids: tuple[int, ...]

    @property
    def ok(self) -> bool:
        return bool(self.invocations) and not self.forbidden


def judge_engine_invocations(
    entries: Sequence[Mapping[str, Any]],
) -> InvocationVerdict:
    invocations: list[str] = []
    kinds: list[str] = []
    forbidden: list[str] = []
    ensures: list[dict[str, Any]] = []
    started_pids: list[int] = []
    for entry in entries:
        argv = entry.get("argv")
        argv_list = list(argv) if isinstance(argv, (list, tuple)) else [str(argv)]
        text = format_argv(argv_list)
        kind = invocation_kind(argv_list)
        invocations.append(text)
        kinds.append(kind)
        if kind == FORBIDDEN:
            forbidden.append(text)
        if kind == DAEMON_LIFECYCLE and _daemon_action(argv_list) == "--ensure":
            outcome = _ensure_outcome(entry)
            ensures.append(outcome)
            if outcome.get("started") is True and int(outcome.get("pid") or 0) > 0:
                started_pids.append(int(outcome["pid"]))
    return InvocationVerdict(
        invocations=tuple(invocations),
        kinds=tuple(kinds),
        forbidden=tuple(forbidden),
        ensures=tuple(ensures),
        started_pids=tuple(started_pids),
    )


def one_local_daemon_served(
    before_pids: Sequence[int],
    verdict: InvocationVerdict,
    status: Mapping[str, Any],
    after_pids: Sequence[int],
) -> bool:
    """Whether one daemon the client started itself served the whole run."""

    if before_pids:
        return False
    if not verdict.ensures:
        return False
    if any(not item.get("parsed") for item in verdict.ensures):
        return False
    if len(verdict.started_pids) != 1:
        return False
    pid = int(verdict.started_pids[0])
    if pid <= 0:
        return False
    if any(
        int(item.get("pid") or 0) not in (0, pid)
        for item in verdict.ensures
    ):
        return False
    if not bool(status.get("running")):
        return False
    if int(status.get("pid") or 0) != pid:
        return False
    if list(after_pids) != [pid]:
        return False
    return True


def daemon_pids(home: Path) -> list[int]:
    """Live daemon processes serving one engine home."""

    try:
        completed = subprocess.run(
            ["ps", "-axo", "pid=,stat=,command="],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return []
    marker = str(home)
    pids: list[int] = []
    for line in completed.stdout.splitlines():
        parts = line.strip().split(None, 2)
        if len(parts) < 3:
            continue
        try:
            pid = int(parts[0])
        except ValueError:
            continue
        if parts[1].startswith("Z"):
            continue
        command = parts[2]
        tokens = command.split()
        if "daemon" not in tokens:
            continue
        if any(
            token in {"--status", "--stop", "--ensure"} for token in tokens
        ):
            continue
        if marker in command:
            pids.append(pid)
    return pids
