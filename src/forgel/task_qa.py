"""Independent QA for a coding task.

The coding agent runs its own final test; this pass runs the project's
environment contract again, the repository test commands and the task's
additional test command, from a clean process after the agent has committed.

The repository test commands are the project gate; the task test command is
only for tests the task adds outside that gate. The verdict is authoritative:
a green agent run with a red QA becomes a failed task, with the QA report
attached. When there is nothing to run, the verdict is ``skipped`` rather than
a false pass.

An end-to-end check that cannot run is a failure, never a pass: the real user
experience was not verified. A missing capability or a missing e2e
declaration fails the task and names what must be provided; the runtime never
accepts a skipped user-behavior e2e as a risk without an explicit owner
decision.
"""

from __future__ import annotations

import os
import shlex
import subprocess
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Sequence

from . import capabilities, command_output, test_wrapper, watchdog
from . import activity
from .artifacts import write_text
from .config import Settings
from .environment import (
    Environment,
    EnvironmentError,
    command_argv,
    command_env,
    declared_engine_version,
    load_e2e_environment,
    load_environment,
    mount_env_name,
    verify_installed_engine,
)
from .git_ops import status_paths
from .model import project_model_name
from .integration import integration_problem, integration_warning
from .layout import ProjectLayout
from .ledger import Ledger
from .program_manifest import entries
from .project_config import e2e_enabled
from .sandbox import DockerSandbox, SandboxError, docker_runner
from .tasks import attempt_number, get_task, update_task


@dataclass(frozen=True)
class TaskQAResult:
    status: str  # pass | fail | review | skipped
    runtime: str
    report: str = ""
    commands: list[dict[str, Any]] = field(default_factory=list)
    output: str = ""
    checks: list[dict[str, Any]] = field(default_factory=list)
    review_required: bool = False
    failure_kind: str = ""  # code | spec | environment | infrastructure


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _skipped_e2e(
    check: dict[str, Any], message: str, failure: str = "environment"
) -> dict[str, Any]:
    # A skipped end-to-end check is a failure, never a pass: the real user
    # experience was not verified. The kind tells the controller whether the
    # environment or the plan must provide the missing capability.
    return {
        "criterion": check.get("criterion") or "environment e2e",
        "command": check.get("command") or "",
        "exit_code": None,
        "verdict": "skipped",
        "scope": "e2e",
        "repo": check.get("repo") or "",
        "workdir": check.get("workdir") or "",
        "output": message,
        "failure": failure,
    }


DOC_SUFFIXES = {".md", ".rst", ".txt"}


def _documentation_only(task: dict[str, Any]) -> bool:
    files = [
        str(item)
        for item in ((task.get("result") or {}).get("files_changed") or [])
    ]
    if not files:
        return False
    return all(
        item.endswith(tuple(DOC_SUFFIXES)) or item.startswith("docs/")
        for item in files
    )


def _task_repo_id(
    layout: ProjectLayout, task: dict[str, Any]
) -> str:
    repo_id = str(task.get("repo_id") or "")
    if repo_id:
        return repo_id
    from .program_manifest import entries

    repos = entries(layout)
    if len(repos) == 1:
        return str(repos[0]["id"])
    return ""


def _test_modules(files: list[str]) -> list[str]:
    """Importable test modules for the test files a task changed."""

    modules: list[str] = []
    for item in files:
        path = Path(str(item))
        if path.suffix != ".py" or not path.parts:
            continue
        if path.parts[0] != "tests":
            continue
        module = ".".join(path.with_suffix("").parts)
        if module.endswith(".__init__"):
            continue
        if module not in modules:
            modules.append(module)
    return sorted(modules)


def _qa_checks(
    layout: ProjectLayout,
    environment: Environment | None,
    task: dict[str, Any],
    repo_id: str,
    include_e2e: bool = True,
    e2e_environment: Environment | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Executable checks with an explicit scope and working directory.

    Environment commands run where the e2e launch declaration lives. Task
    checks and the task test command always run in the task repository; that
    is the invariant the QA gate depends on.
    """

    executable: list[dict[str, Any]] = []
    review: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    task_root = layout.repo_path(repo_id) if repo_id else layout.root
    e2e_env = (
        e2e_environment if e2e_environment is not None else environment
    )
    env_root = e2e_env.workdir(layout) if e2e_env is not None else None
    env_repo = (
        e2e_env.repository(layout) if e2e_env is not None else ""
    )

    def add(
        label: str,
        command: str,
        scope: str,
        workdir: Path,
        repo: str,
        environment: Environment | None,
    ) -> None:
        key = (command, str(workdir))
        if key in seen:
            return
        seen.add(key)
        executable.append(
            {
                "criterion": label,
                "command": command,
                "verification": "command",
                "scope": scope,
                "repo": repo,
                "workdir": str(workdir),
                "environment": environment,
            }
        )

    if e2e_env is not None:
        root = env_root or layout.root
        if include_e2e:
            for entry in task.get("e2e") or []:
                if not isinstance(entry, dict):
                    continue
                command = str(entry.get("command") or "").strip()
                if command not in e2e_env.e2e:
                    continue
                scenarios = [
                    str(item).strip()
                    for item in (entry.get("scenarios") or [])
                    if str(item).strip()
                ]
                declared = e2e_env.scenarios(command)
                if declared:
                    scenarios = [
                        item for item in scenarios if item in declared
                    ]
                if scenarios:
                    command = (
                        "env FORGEL_E2E_SCENARIOS="
                        + ",".join(scenarios)
                        + " "
                        + command
                    )
                add(
                    "environment e2e",
                    command,
                    "e2e",
                    root,
                    env_repo,
                    e2e_env,
                )
    test_command = [str(item) for item in task.get("test_command", [])]
    if test_command:
        add(
            "task test command",
            shlex.join(test_command),
            "task",
            task_root,
            repo_id,
            environment,
        )
    else:
        # Without an explicit task command, run only the tests this task
        # changed or added. The repository-wide suite belongs to the
        # release audit, not to one task's QA.
        changed = [
            str(item)
            for item in ((task.get("result") or {}).get("files_changed") or [])
        ]
        modules = _test_modules(changed)
        if modules:
            add(
                "task tests",
                shlex.join(["python3", "-m", "unittest", *modules]),
                "task",
                task_root,
                repo_id,
                environment,
            )
    return executable, review


def _workdir(
    layout: ProjectLayout,
    environment: Environment | None,
    repo_id: str,
) -> Path:
    """Fallback directory for a check that carries no explicit workdir."""

    if repo_id:
        return layout.repo_path(repo_id)
    if environment is not None:
        return environment.workdir(layout)
    return layout.root


SAFE_ENV_KEYS = {
    "PATH",
    "HOME",
    "LANG",
    "LC_ALL",
    "TMPDIR",
    "TERM",
    "SHELL",
    "SYSTEMROOT",
    "COMSPEC",
}


def _run_local(
    layout: ProjectLayout,
    environment: Environment | None,
    repo_id: str,
    checks: Sequence[dict[str, Any]],
    diagnoser: Any | None = None,
) -> list[tuple[dict[str, Any], int, str]]:
    """Run the checks with no deadline of their own.

    A check that outlives the watchdog threshold is judged for liveness: a
    slow but live suite or e2e keeps running, and only a call that cannot
    finish by itself is stopped.
    """

    fallback = _workdir(layout, environment, repo_id)
    base_env = {
        key: os.environ[key]
        for key in SAFE_ENV_KEYS
        if key in os.environ
    }
    results: list[tuple[dict[str, Any], int, str]] = []
    for check in checks:
        command = check["command"]
        workdir = Path(str(check.get("workdir") or fallback))
        output = ""
        try:
            argv = command_argv(command)
        except Exception as exc:  # noqa: BLE001 - reported as a failure
            results.append((check, 2, f"invalid command: {exc}"))
            continue
        active = check.get("environment")
        if not isinstance(active, Environment):
            active = environment
        env = dict(base_env)
        if active is not None:
            env.update(active.env_map)
            for mount in active.mounts:
                env[mount_env_name(mount)] = str(layout.repo_path(mount))
        env = command_env(env)
        argv, env = test_wrapper.wrap_local(argv, env)
        output += f"$ {command}\n# cwd: {workdir}\n"
        code, text = watchdog.run_command(
            argv,
            cwd=workdir,
            env=env,
            context=watchdog.CallContext(
                kind="check",
                caller="QA",
                detail=f"{check.get('criterion') or 'check'}: {command}",
                cwd=str(workdir),
                repo=str(check.get("repo") or repo_id or ""),
            ),
            diagnoser=diagnoser,
            preserve=command_output.CommandOutputStore.for_layout(layout),
        )
        results.append((check, code, output + text))
    return results


def _repo_for_workdir(layout: ProjectLayout, workdir: Path) -> str:
    """The repository a working directory belongs to, or ``""``."""

    target = workdir.resolve()
    for entry in entries(layout):
        repo_id = str(entry["id"])
        if layout.repo_path(repo_id).resolve() == target:
            return repo_id
    return ""


def _run_sandbox(
    settings: Settings,
    project: dict[str, Any],
    layout: ProjectLayout,
    environment: Environment | None,
    repo_id: str,
    checks: Sequence[dict[str, Any]],
) -> tuple[list[tuple[dict[str, Any], int, str]], str]:
    sandbox = DockerSandbox(settings)
    available, detail = sandbox.available()
    if not available:
        raise SandboxError(f"sandbox unavailable: {detail}")
    fallback = _workdir(layout, environment, repo_id)
    groups: dict[tuple[Path, int], tuple[Path, Environment | None, list[dict[str, Any]]]] = {}
    for check in checks:
        workdir = Path(str(check.get("workdir") or fallback))
        active = check.get("environment")
        if not isinstance(active, Environment):
            active = environment
        key = (workdir, id(active) if active is not None else 0)
        if key not in groups:
            groups[key] = (workdir, active, [])
        groups[key][2].append(check)
    results: list[tuple[dict[str, Any], int, str]] = []
    labels: list[str] = []
    for workdir, active, group in groups.values():
        group_repo = _repo_for_workdir(layout, workdir)
        if not group_repo:
            # The sandbox mounts one repository. Do not run a project-level
            # check in the task repository: that would produce a false result.
            for check in group:
                scope = str(check.get("scope") or "task")
                results.append(
                    (
                        {
                            **check,
                            "failure": (
                                "spec" if scope == "task" else "environment"
                            ),
                        },
                        2,
                        f"$ {check['command']}\n# cwd: {workdir}\n"
                        "project-level check cannot run in the sandbox; "
                        "set environment.repo or run local QA\n",
                    )
                )
            continue
        session = sandbox.session(
            layout, active, str(project["id"]), group_repo
        )
        labels.append(session.image)
        with session:
            for check in group:
                argv = shlex.split(check["command"])
                output = f"$ {check['command']}\n# cwd: {workdir}\n"
                if not argv:
                    results.append((check, 2, output + "empty command\n"))
                    continue
                run_test = getattr(session, "run_test", None)
                try:
                    if callable(run_test):
                        code, text = run_test(argv)
                    else:
                        code, text = session.run(argv)
                except SandboxError as exc:
                    results.append(
                        (check, 1, output + f"sandbox error: {exc}")
                    )
                    continue
                results.append((check, code, output + text))
    label = (
        "docker sandbox ("
        + (", ".join(sorted(set(labels))) or "none")
        + ")"
    )
    return results, label


def _record(
    ledger: Ledger,
    layout: ProjectLayout,
    project: dict[str, Any],
    task: dict[str, Any],
    result: TaskQAResult,
    exit_code: int,
    log: Callable[[str], None],
) -> TaskQAResult:
    task_id = str(task["id"])
    path = layout.artifact(f"docs/program/agent/{task_id}.qa.md")
    report_ref = layout.control_ref(path)
    check_lines = (
        "\n".join(
            f"- {item['criterion']}: {item.get('verdict', item.get('verification', 'command'))}"
            + (
                f" (exit {item['exit_code']})"
                if item.get("exit_code") is not None
                else ""
            )
            + (
                f" [{item.get('scope') or 'task'} "
                f"{item.get('repo') or 'project'} @ {item.get('workdir') or '-'}]"
                if item.get("verdict") != "review"
                else ""
            )
            for item in result.checks
        )
        or "- none"
    )
    failure_line = (
        f"- Failure kind: `{result.failure_kind}`\n"
        if result.failure_kind
        else ""
    )
    write_text(
        path,
        f"""# Task QA: {task.get('title', task_id)}

- Task: `{task_id}`
- Project: `{project['id']}`
- Runtime: {result.runtime}
- Verdict: **{result.status.upper()}**
{failure_line}- Exit code: {exit_code}
- Finished: {_now()}

## Checks

{check_lines}

## Output

```
{result.output or 'not run'}
```
""",
    )
    stored = get_task(layout, task_id) or task
    data = dict(stored.get("result") or {})
    data["qa"] = {
        "status": result.status,
        "runtime": result.runtime,
        "report": report_ref,
        "commands": result.commands,
        "checks": result.checks,
        "review_required": result.review_required,
        "failure_kind": result.failure_kind,
    }
    status = str(stored.get("status") or task.get("status") or "done")
    if result.status == "fail":
        status = "failed"
        failing = next(
            (
                item
                for item in result.checks
                if item.get("verdict") == "fail"
            ),
            None,
        )
        if failing is not None:
            detail = (
                f"{failing.get('criterion')} "
                f"[{failing.get('scope') or 'task'} "
                f"{failing.get('repo') or 'project'} @ "
                f"{failing.get('workdir') or '-'}]"
            )
            evidence = " ".join(
                str(failing.get("output") or "").split()
            )
            if evidence:
                detail += ": " + evidence
        else:
            skipped = next(
                (
                    item
                    for item in result.checks
                    if item.get("verdict") == "skipped"
                ),
                None,
            )
            if skipped is not None:
                evidence = " ".join(
                    str(skipped.get("output") or "").split()
                )
                detail = (
                    f"{skipped.get('criterion') or 'environment e2e'} "
                    "[e2e]"
                    + (": " + evidence if evidence else "")
                )
            else:
                detail = f"exit {exit_code}"
        summary = str(data.get("summary") or "").strip()
        data["summary"] = (
            (summary + "; " if summary else "")
            + f"task QA failed: {detail}"
        )
        # The failure kind is not inferred from the exit code: a command that
        # could not start and a real failing test need different responses,
        # and only the controlling model can tell them apart from the output.
        data["failure"] = {
            "kind": result.failure_kind or "check",
            "message": f"task QA failed: {detail}",
            "retryable": None,
        }
    else:
        skipped = [
            item
            for item in result.checks
            if item.get("verdict") == "skipped"
        ]
        if skipped:
            note = str(skipped[0].get("output") or "").strip()
            note = note.splitlines()[0] if note else "e2e skipped"
            summary = str(data.get("summary") or "").strip()
            data["summary"] = (
                (summary + "; " if summary else "") + note
            )
    current = get_task(layout, task_id)
    if (
        current is not None
        and str(current.get("status") or "") in {"paused", "cancelled"}
    ):
        # The pause or cancellation wins over the stage verdict.
        update_task(layout, task_id, result=data)
    else:
        update_task(layout, task_id, status=status, result=data)
    attempt = attempt_number(task)
    ledger.append_event(
        str(project["id"]),
        "task_qa",
        status={
            "pass": "completed",
            "fail": "failed",
            "review": "review",
            "skipped": "skipped",
        }[result.status],
        idempotency_key=(
            f"{project['id']}:task_qa:{task_id}:{result.status}:"
            f"r{attempt}"
        ),
        artifact_refs=[report_ref],
        payload={
            "task": task_id,
            "status": result.status,
            "runtime": result.runtime,
            "review_required": result.review_required,
            "failure_kind": result.failure_kind,
            "rework": attempt,
        },
        generation=ledger.current_generation(str(project["id"])),
    )
    log(
        f"[qa] {project['id']}: task {task_id}: {result.status} "
        f"({result.runtime})"
        + (
            f" [{result.failure_kind}]"
            if result.failure_kind
            else ""
        )
    )
    return TaskQAResult(
        status=result.status,
        runtime=result.runtime,
        report=report_ref,
        commands=result.commands,
        output=result.output,
        checks=result.checks,
        review_required=result.review_required,
        failure_kind=result.failure_kind,
    )


def run_task_qa(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    task: dict[str, Any],
    log: Callable[[str], None] = print,
) -> TaskQAResult:
    """Run the verification checks, reporting the step as it happens."""

    layout = ProjectLayout.detect(project["workspace"])
    task_id = str(task.get("id") or "")
    title = str(task.get("title") or task_id)
    handle = activity.begin(
        layout,
        actor=activity.ACTOR_RUNTIME,
        stage="verification",
        action="run the verification checks",
        target=title,
        work="task",
        work_id=task_id,
        title=title,
    )
    try:
        result = _run_task_qa(settings, ledger, project, task, log)
    except BaseException as exc:  # noqa: BLE001 - the report is the cause
        handle.finish(activity.STATE_FAILED, str(exc) or type(exc).__name__)
        raise
    verdict = str(result.status or "")
    handle.finish(
        activity.STATE_FAILED if verdict == "fail" else activity.STATE_COMPLETED,
        f"verification {verdict}"
        + (f" ({result.runtime})" if result.runtime else ""),
    )
    return result


def _run_task_qa(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    task: dict[str, Any],
    log: Callable[[str], None] = print,
) -> TaskQAResult:
    """Run the project gate and the task's additional test command."""

    layout = ProjectLayout.detect(project["workspace"])
    task = get_task(layout, str(task["id"])) or task
    log(f"[qa] {project['id']}: task {task['id']}: running")
    repo_id = _task_repo_id(layout, task)
    result_data = dict(task.get("result") or {})
    task_files = [
        str(item) for item in (result_data.get("files_changed") or [])
    ]
    if repo_id:
        repo_path = layout.repo_path(repo_id)
        if (repo_path / ".git").exists():
            dirty = status_paths(repo_path)

            def _owned(path: str) -> bool:
                for item in task_files:
                    if item.endswith("/") and path.startswith(item):
                        return True
                    if path == item:
                        return True
                return False

            own = [item for item in dirty if _owned(item)]
            if own:
                detail = (
                    "the task repository still has the task's uncommitted "
                    "files: " + ", ".join(own)
                )
                checks = [
                    {
                        "criterion": "the task repository is committed",
                        "command": "",
                        "exit_code": 1,
                        "verdict": "fail",
                        "scope": "task",
                        "repo": repo_id,
                        "workdir": str(repo_path),
                        "output": detail,
                        "failure": "code",
                    }
                ]
                return _record(
                    ledger,
                    layout,
                    project,
                    task,
                    TaskQAResult(
                        status="fail",
                        runtime="uncommitted",
                        output=detail,
                        checks=checks,
                        failure_kind="code",
                    ),
                    1,
                    log,
                )
    if _documentation_only(task):
        return _record(
            ledger,
            layout,
            project,
            task,
            TaskQAResult(
                status="skipped",
                runtime="documentation-only",
                output=(
                    "Documentation-only change; executable checks are "
                    "skipped and the result is verified by review."
                ),
                review_required=True,
            ),
            0,
            log,
        )
    try:
        environment = load_environment(layout)
        e2e_environment = load_e2e_environment(layout)
    except Exception as exc:  # noqa: BLE001 - environment is project data
        return _record(
            ledger,
            layout,
            project,
            task,
            TaskQAResult(
                status="fail",
                runtime="environment",
                output=f"environment contract: {exc}",
                failure_kind="environment",
            ),
            2,
            log,
        )
    e2e_provider = e2e_environment if e2e_environment is not None else environment
    e2e_on = e2e_enabled(layout.control)
    task_e2e = {
        str(item.get("command") or "").strip()
        for item in (task.get("e2e") or [])
        if isinstance(item, dict)
    }
    if e2e_provider is not None:
        task_e2e &= set(e2e_provider.e2e)
    else:
        task_e2e = set()
    problem = integration_problem(layout, e2e_provider) if task_e2e else ""
    integration_skips: list[dict[str, Any]] = []
    if problem:
        # The plan carries a task that declares the e2e. Until that task
        # lands, the program e2e is recorded as skipped: the other checks
        # still decide the task instead of every task failing on the contract.
        integration_skips.append(
            _skipped_e2e(
                {
                    "criterion": "program e2e",
                    "command": "",
                    "repo": (
                        e2e_provider.repository(layout)
                        if e2e_provider is not None
                        else ""
                    ),
                },
                problem,
                failure="spec",
            )
        )
    executable, review = _qa_checks(
        layout,
        environment,
        task,
        repo_id,
        include_e2e=e2e_on,
        e2e_environment=e2e_environment,
    )
    e2e_checks = [
        item for item in executable if item.get("scope") == "e2e"
    ]
    other_checks = [
        item for item in executable if item.get("scope") != "e2e"
    ]
    if e2e_checks and e2e_provider is not None:
        try:
            if declared_engine_version(e2e_provider):
                verify_installed_engine(e2e_provider)
        except EnvironmentError as exc:
            detail = f"environment e2e: {exc}"
            return _record(
                ledger,
                layout,
                project,
                task,
                TaskQAResult(
                    status="fail",
                    runtime="environment",
                    output=detail,
                    failure_kind="environment",
                ),
                2,
                log,
            )
    deferred = (
        integration_warning(layout, e2e_provider) if task_e2e else ""
    )
    missing = (
        capabilities.unavailable(e2e_provider, layout)
        if e2e_on and task_e2e
        else []
    )
    skipped_e2e: list[dict[str, Any]] = []
    run_checks = list(executable)
    skip_message = ""
    if e2e_checks and missing:
        skip_message = capabilities.message(missing)
        skipped_e2e = [
            _skipped_e2e(item, skip_message) for item in e2e_checks
        ]
        run_checks = other_checks
    elif not e2e_checks and (deferred or missing):
        parts = []
        if missing:
            parts.append(capabilities.message(missing))
        if deferred:
            parts.append(deferred)
        skip_message = "\n".join(parts)
        workdir = str(
            e2e_provider.workdir(layout)
            if e2e_provider is not None
            else layout.root
        )
        skipped_e2e = [
            _skipped_e2e(
                {
                    "criterion": "environment e2e (deferred)",
                    "command": "",
                    "repo": (
                        e2e_provider.repository(layout)
                        if e2e_provider is not None
                        else ""
                    ),
                    "workdir": workdir,
                },
                skip_message,
            )
        ]
        run_checks = other_checks
    elif e2e_checks:
        run_checks = executable
    else:
        run_checks = other_checks
    if integration_skips:
        skipped_e2e = skipped_e2e + integration_skips
        if not skip_message:
            skip_message = problem
    if not run_checks and not review and not skipped_e2e:
        return _record(
            ledger,
            layout,
            project,
            task,
            TaskQAResult(
                status="skipped",
                runtime="none",
                output="No environment command, check or task test command.",
            ),
            0,
            log,
        )
    if skipped_e2e:
        first = skip_message.splitlines()[0] if skip_message else "e2e skipped"
        log(
            f"[qa] {project['id']}: task {task['id']}: {first}"
        )
    results: list[tuple[dict[str, Any], int, str]]
    if docker_runner(settings) is not None:
        if not repo_id:
            return _record(
                ledger,
                layout,
                project,
                task,
                TaskQAResult(
                    status="fail",
                    runtime="sandbox",
                    output="The task has no repository for the sandbox.",
                    failure_kind="spec",
                ),
                2,
                log,
            )
        try:
            results, runtime = _run_sandbox(
                settings, project, layout, environment, repo_id, run_checks
            )
        except SandboxError as exc:
            results = [
                (
                    {
                        "criterion": "sandbox",
                        "command": "",
                        "scope": "environment",
                        "repo": "",
                        "workdir": "",
                        "failure": "infrastructure",
                    },
                    1,
                    str(exc),
                )
            ]
            runtime = "sandbox"
    else:
        results = _run_local(
            layout,
            environment,
            repo_id,
            run_checks,
            diagnoser=watchdog.diagnoser_for_home(
                settings.home,
                model=project_model_name(layout.control),
                log=log,
            ),
        )
        runtime = "local"
        if e2e_provider is not None and e2e_provider.e2e:
            runtime += " + environment.yaml"
    if skipped_e2e:
        runtime += " + e2e skipped"
    if not e2e_on:
        runtime += " + e2e disabled"
    checks: list[dict[str, Any]] = []
    output = ""
    exit_code = 0
    for check, code, text in results:
        output += text
        # Keep only what the check itself recorded (a sandbox error, for
        # example). The exit code alone does not decide the cause: the
        # controlling model reads the command and its output and decides.
        failure = str(check.get("failure") or "")
        if code != 0 and not failure:
            failure = "check"
        checks.append(
            {
                "criterion": check["criterion"],
                "command": check["command"],
                "exit_code": code,
                "verdict": "pass" if code == 0 else "fail",
                "scope": check.get("scope") or "task",
                "repo": check.get("repo", repo_id),
                "workdir": check.get("workdir", ""),
                "output": text if code != 0 else "",
                "failure": failure if code != 0 else "",
            }
        )
        if code != 0 and exit_code == 0:
            exit_code = code
    for item in skipped_e2e:
        checks.append(item)
        output += (
            f"$ {item['command']}\n# cwd: {item['workdir']}\n"
            f"[skipped] {item['output']}\n"
        )
    for check in review:
        checks.append(
            {
                "criterion": check["criterion"],
                "command": "",
                "exit_code": None,
                "verdict": "review",
                "scope": "review",
                "repo": "",
                "workdir": "",
                "output": "",
                "failure": "",
            }
        )
    if exit_code != 0:
        status = "fail"
    elif skipped_e2e:
        # The real end-to-end verification did not run. The owner must
        # provide the capability or explicitly change the product scope; the
        # runtime never records a skipped user-behavior e2e as a pass.
        status = "fail"
    elif run_checks:
        status = "pass"
    elif review:
        status = "review"
    else:
        status = "review"
    if exit_code != 0:
        exit_code = exit_code or 1
    if exit_code != 0:
        failure_kind = "check"
    elif skipped_e2e:
        failure_kind = str(
            skipped_e2e[0].get("failure") or "environment"
        )
    else:
        failure_kind = ""
    return _record(
        ledger,
        layout,
        project,
        task,
        TaskQAResult(
            status=status,
            runtime=runtime,
            commands=[
                {
                    "command": item["command"],
                    "exit_code": item["exit_code"],
                    "scope": item["scope"],
                    "repo": item["repo"],
                    "workdir": item["workdir"],
                }
                for item in checks
                if item["exit_code"] is not None
            ],
            output=output,
            checks=checks,
            review_required=bool(review),
            failure_kind=failure_kind,
        ),
        exit_code,
        log,
    )
