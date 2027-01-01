#!/usr/bin/env python3
"""Cross-repository end-to-end gate: the Forgel daemon and Forgel Code.

``environment.yaml`` runs this after the self-hosting smoke. The engine is the
real engine of this repository; the client is the real client of the sibling
``code`` repository, installed together with the project's real client library
from the ``sdk`` repository into the run's own isolated environment. Both
repositories are located through ``FORGEL_REPO_CODE`` and ``FORGEL_REPO_SDK``
(set from the environment contract's ``mounts``; ``/code`` and ``/sdk`` inside
the sandbox).

The scenario proves the client's operations against a real running daemon of
this repository through that library over the daemon API: ``projects`` sees the
project, ``use`` selects it, ``status`` and ``session`` report it and ``say``
reaches the daemon and returns its answer. The client reaches the daemon as a
same-machine client with nothing configured for access, and its first operation
starts exactly one local daemon through the engine's own direct life-cycle
operation. Every invocation of the engine executable made on behalf of the
client is recorded and judged: only the local daemon's life cycle and the
engine's own version report are permitted, so a client operation falling back
to the engine command line turns the gate red. The run's own inspections of
engine state are kept apart from the client's recorded invocations. A scripted
model answers; no network, Docker or provider model is used.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from forgel.artifacts import write_text  # noqa: E402
from forgel.config import Settings  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from forgel.ledger import Ledger  # noqa: E402
from forgel.program_manifest import set_entries  # noqa: E402
from forgel.project_config import render_project_config  # noqa: E402
from forgel.projects import create_project  # noqa: E402
from client_path import (  # noqa: E402
    access_keys_in,
    daemon_pids,
    install_client,
    inspection_values,
    judge_engine_invocations,
    one_local_daemon_served,
    read_calls,
    write_engine_wrapper,
)
from gate_report import add, tail  # noqa: E402
from run_resources import keep_run_marker  # noqa: E402
import scenario_progress  # noqa: E402

BRIEF = "A tiny local fixture used to test the engine and the client together."
ANSWER = "Integration answer."
MAIN_ENTRY = {
    "id": "main",
    "role": "application",
    "provider": "local",
    "url": "",
    "depends_on": [],
}


class GateError(RuntimeError):
    """The client-engine scenario could not be driven."""


def _client_root() -> Path:
    raw = os.environ.get("FORGEL_REPO_CODE", "").strip()
    root = Path(raw).expanduser() if raw else ROOT.parent / "code"
    root = root.resolve()
    if not (root / "forgel_code").is_dir():
        raise GateError(
            "the Forgel Code repository is not available; set "
            f"FORGEL_REPO_CODE or place it at {ROOT.parent / 'code'}"
        )
    return root


def _sdk_root() -> Path:
    raw = os.environ.get("FORGEL_REPO_SDK", "").strip()
    root = Path(raw).expanduser() if raw else ROOT.parent / "sdk"
    root = root.resolve()
    if not (root / "sdk" / "__init__.py").is_file():
        raise GateError(
            "the real client library repository is not available; set "
            f"FORGEL_REPO_SDK or place it at {ROOT.parent / 'sdk'}"
        )
    return root


def _run_client(
    launcher: Path,
    wrapper: Path,
    env: dict[str, str],
    *args: str,
) -> tuple[int, dict[str, object] | None, str]:
    completed = subprocess.run(
        [
            str(launcher),
            "--engine",
            str(wrapper),
            *args,
            "--json",
        ],
        cwd=str(launcher.parent),
        env=env,
        capture_output=True,
        text=True,
        timeout=180,
        check=False,
    )
    payload: dict[str, object] | None = None
    if completed.stdout.strip():
        try:
            value = json.loads(completed.stdout)
        except json.JSONDecodeError:
            value = None
        if isinstance(value, dict):
            payload = value
    return completed.returncode, payload, (
        completed.stdout + completed.stderr
    )[-4000:]


def _engine_status(
    engine: Path, values: dict[str, str]
) -> dict[str, object]:
    """The run's own inspection of the daemon's recorded state."""

    try:
        completed = subprocess.run(
            [str(engine), "daemon", "--status", "--json"],
            env=inspection_values(values),
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        if completed.returncode != 0:
            return {}
        payload = json.loads(completed.stdout)
    except (OSError, subprocess.SubprocessError, json.JSONDecodeError):
        return {}
    return payload if isinstance(payload, dict) else {}


def run_gate(checks: list[tuple[str, bool, str]]) -> None:
    client_root = _client_root()
    sdk_root = _sdk_root()
    home = Path(tempfile.mkdtemp(prefix="forgel-client-e2e-"))
    engine: Path | None = None
    env: dict[str, str] | None = None
    try:
        try:
            installation = install_client(home, client_root, sdk_root)
        except Exception as exc:  # noqa: BLE001 - provisioning failure is red
            add(
                checks,
                "provisioning: the installed client and the real client library "
                "are built from the project's repositories in the run's own "
                "environment",
                False,
                "expected the real client repository %s and the real client "
                "library repository %s to install offline into the run's own "
                "environment; provisioning failed: %s: %s"
                % (
                    client_root,
                    sdk_root,
                    type(exc).__name__,
                    exc,
                ),
            )
            raise
        launcher = installation.launcher
        add(
            checks,
            "provisioning: the installed client and the real client library "
            "are built from the project's repositories in the run's own "
            "environment",
            launcher.exists()
            and bool(installation.sdk_version)
            and bool(installation.client_version)
            and Path(installation.sdk_file).resolve().is_relative_to(
                home.resolve()
            )
            and Path(installation.client_file).resolve().is_relative_to(
                home.resolve()
            )
            and str(sdk_root.resolve()) in installation.sdk_source
            and str(client_root.resolve()) in installation.client_source,
            "the client %s reports %s and came from %s; the library %s "
            "reports %s and came from %s; both live inside the run's own "
            "environment %s"
            % (
                launcher,
                installation.version,
                installation.client_source,
                installation.sdk_file,
                installation.sdk_version,
                installation.sdk_source,
                installation.venv,
            ),
        )
        settings = Settings(
            home=home,
            registry_path=ROOT / "registry" / "recipes.json",
            templates_path=ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=ROOT / "jurisdiction",
            qa_runtime="local",
            sandbox="local",
            # The provider's pause is in effect; every answer of this run is
            # supplied from outside the product, so no step may be held.
            peak_policy="off_peak",
        )
        ledger = Ledger(settings.db_path)
        try:
            project_id = create_project(
                settings,
                ledger,
                "client e2e",
                BRIEF,
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            if project is None:
                raise GateError("the project is missing from the ledger")
            layout = ProjectLayout.detect(project["workspace"])
            set_entries(layout, [MAIN_ENTRY])
            repo = layout.repo_path("main")
            repo.mkdir(parents=True, exist_ok=True)
            (repo / "README.md").write_text("fixture\n", encoding="utf-8")
            write_text(
                layout.control / "forgel.toml",
                render_project_config("client e2e"),
            )
        finally:
            ledger.close()

        (home / "model-script.json").write_text(
            json.dumps(
                {
                    "responses": [
                        json.dumps(
                            {"kind": "answer", "reply": ANSWER}
                        )
                    ]
                }
            ),
            encoding="utf-8",
        )
        engine = write_engine_wrapper(home, ROOT)
        calls_log = home / "client-calls.log"
        client_home = home / "client-home"
        env = {
            key: value
            for key, value in os.environ.items()
            if not key.startswith(("FORGEL_", "GITHUB_"))
            and key not in {"PYTHONPATH", "PYTHONHOME", "VIRTUAL_ENV"}
        }
        env.update(
            {
                "FORGEL_MODEL_MODE": "script",
                "FORGEL_HOME": str(home),
                "FORGEL_ENGINE": str(engine),
                "FORGEL_CODE_HOME": str(client_home),
                "HOME": str(home / "user"),
                "FORGEL_PEAK_POLICY": "off_peak",
                "FORGEL_PEAK_HOURS": "0-24",
                "PYTHONIOENCODING": "utf-8",
            }
        )
        keep_run_marker(env)
        Path(env["HOME"]).mkdir(parents=True, exist_ok=True)
        client_env = dict(env, FORGEL_E2E_CALLS_LOG=str(calls_log))
        before_daemon = daemon_pids(home)
        before_status = _engine_status(engine, env)

        code, payload, output = _run_client(
            launcher, engine, client_env, "projects"
        )
        result = (payload or {}).get("result")
        projects = (
            result.get("projects", [])
            if isinstance(result, dict)
            else []
        )
        add(
            checks,
            "the client reads the project list through the daemon API",
            code == 0
            and isinstance(payload, dict)
            and payload.get("ok") is True
            and any(
                item.get("id") == project_id
                for item in projects
                if isinstance(item, dict)
            ),
            output,
        )

        code, payload, output = _run_client(
            launcher, engine, client_env, "use", project_id
        )
        result = (payload or {}).get("result")
        selected_project = (
            result.get("project") if isinstance(result, dict) else None
        )
        add(
            checks,
            "the client selects the project",
            code == 0
            and isinstance(payload, dict)
            and payload.get("ok") is True
            and payload.get("project") == project_id
            and isinstance(selected_project, dict)
            and selected_project.get("id") == project_id,
            output,
        )

        code, payload, output = _run_client(
            launcher, engine, client_env, "status"
        )
        result = (payload or {}).get("result")
        project_view = (
            result.get("project") if isinstance(result, dict) else None
        )
        add(
            checks,
            "status carries the selected project",
            code == 0
            and isinstance(payload, dict)
            and payload.get("ok") is True
            and payload.get("project") == project_id
            and isinstance(project_view, dict)
            and project_view.get("id") == project_id,
            output,
        )

        code, payload, output = _run_client(
            launcher, engine, client_env, "session"
        )
        result = (payload or {}).get("result")
        selected = (
            result.get("project") if isinstance(result, dict) else None
        )
        add(
            checks,
            "the daemon session points to the project",
            code == 0
            and isinstance(payload, dict)
            and payload.get("ok") is True
            and isinstance(selected, dict)
            and selected.get("id") == project_id,
            output,
        )

        code, payload, output = _run_client(
            launcher, engine, client_env, "say", "hello", "integration"
        )
        result = (payload or {}).get("result")
        text = str(result.get("text") or "") if isinstance(result, dict) else ""
        add(
            checks,
            "say reaches the daemon through the daemon API and returns its "
            "answer",
            code == 0
            and isinstance(payload, dict)
            and payload.get("ok") is True
            and payload.get("project") == project_id
            and ANSWER in text,
            output,
        )

        entries_before = len(read_calls(calls_log))
        status_after = _engine_status(engine, client_env)
        entries_after = len(read_calls(calls_log))
        after_daemon = daemon_pids(home)
        verdict = judge_engine_invocations(read_calls(calls_log))
        add(
            checks,
            "the client used the engine executable only for the local daemon's "
            "life cycle and the engine's own version report",
            verdict.ok,
            "expected only the local daemon's life cycle (starting it, "
            "stopping it and reporting its state) and the engine's own version "
            "report; recorded engine invocations: %s; forbidden: %s"
            % (
                "; ".join(verdict.invocations) or "none",
                "; ".join(verdict.forbidden) or "none",
            ),
        )
        add(
            checks,
            "the client's first operation started exactly one local daemon "
            "through the engine's own life-cycle operation and that daemon "
            "served the whole run",
            one_local_daemon_served(
                before_daemon, verdict, status_after, after_daemon
            ),
            "expected no daemon before the client's first operation and exactly "
            "one local daemon afterwards, started by the client itself; daemon "
            "before: %s; daemon after: %s; started pids: %s; engine status: %s; "
            "lifecycle results: %s"
            % (
                before_daemon or "none",
                after_daemon or "none",
                list(verdict.started_pids) or "none",
                status_after or before_status or "no status",
                verdict.ensures or "none",
            ),
        )
        add(
            checks,
            "same-machine access: the client reached the daemon with nothing "
            "configured for access",
            not access_keys_in(client_env)
            and (home / "daemon.endpoint").is_file()
            and (home / "daemon.token").is_file(),
            "expected no address or token supplied by the run and the daemon's "
            "automatic same-machine access files present; configured access "
            "variables: %s; daemon endpoint present: %s; daemon token present: "
            "%s"
            % (
                access_keys_in(client_env) or "none",
                (home / "daemon.endpoint").is_file(),
                (home / "daemon.token").is_file(),
            ),
        )
        add(
            checks,
            "the run's own inspection of engine state is kept apart from the "
            "client's recorded invocations",
            entries_after == entries_before,
            "expected the run's own daemon status inspection taken between two "
            "records of the client's invocations not to add a record; the "
            "client's recorded invocations went from %d to %d"
            % (entries_before, entries_after),
        )
    finally:
        if engine is not None and env is not None:
            subprocess.run(
                [str(engine), "daemon", "--stop", "--json"],
                env=inspection_values(env),
                capture_output=True,
                text=True,
                timeout=60,
                check=False,
            )
        shutil.rmtree(home, ignore_errors=True)


def main() -> int:
    checks: list[tuple[str, bool, str]] = []
    failure = ""
    test = f"{Path(__file__).name}::client"
    scenario_progress.start(test)
    try:
        run_gate(checks)
    except Exception as exc:  # noqa: BLE001 - report the failure, never crash
        failure = f"{type(exc).__name__}: {exc}"
    scenario_progress.finish(
        test,
        not failure and bool(checks) and all(ok for _n, ok, _d in checks),
    )
    print("=== CLIENT E2E ===")
    for name, ok, detail in checks:
        suffix = f" [{detail}]" if detail else ""
        print(f"{'PASS' if ok else 'FAIL'} {name}{suffix}")
    if failure:
        print(f"FAIL driver crashed: {failure}")
        return 1
    failed = [name for name, ok, _detail in checks if not ok]
    if not checks:
        print("FAIL no gate was evaluated")
        return 1
    if failed:
        print("FAIL client e2e is red: " + ", ".join(failed))
        return 1
    print("PASS client e2e is green")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
