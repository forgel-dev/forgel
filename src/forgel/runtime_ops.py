"""Runtime operations the project agent may start or restart directly.

The runtime owns a pipeline: a coding agent, QA, review, the release audit and
publication. Review is the last stage of a task. The project agent is the
control plane, so it gets the same operations and decides their order from the
conversation and the project state. Each operation validates its own
preconditions and reports what it did; none of them asks the user a question.
"""

from __future__ import annotations

from typing import Any, Callable, Mapping

from . import preemption, specs, tasks
from .artifacts import write_text
from .config import Settings
from .control_flow import RUNTIME_OPERATIONS
from .daemon import (
    _run_task,
    handle_failure,
    project_work_running,
    run_once,
)
from .layout import ProjectLayout
from .ledger import Ledger
from .model import ModelClient
from .release_train import (
    STOPPED_RELEASE_STATUS,
    TERMINAL_RELEASE_STATUSES,
    audit_release,
    cancel_empty_release,
    finalize_release,
    list_releases,
    load_release,
    release_task_ids,
    release_tasks,
    resume_release,
    save_release,
    stop_release,
)
from .task_qa import run_task_qa
from .task_review import process_task_result, rerun_review
from .tasks import get_task

Log = Callable[[str], None]

OPERATIONS = RUNTIME_OPERATIONS

# Operations that run a project's own pipeline work. A request served beside
# the daemon's worker threads never starts them for another project whose
# worker is working on it at the same time.
WORK_RUNNING_OPERATIONS = frozenset(
    {
        "task_finalize",
        "task_process",
        "task_qa",
        "task_review",
        "release_audit",
        "release_finalize",
        "release_replan",
    }
)


def _task(
    layout: ProjectLayout, task_id: str
) -> dict[str, Any]:
    """Resolve a task reference through the shared task selector."""

    value = str(task_id or "").strip()
    task = tasks.resolve_task(layout, value)
    if task is None:
        raise ValueError(
            f"task reference {value!r} matches no task"
            if value
            else "there is no task"
        )
    return task


def _workable(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> None:
    """Refuse work on a cancelled task: the document is not accepted."""

    if str(task.get("status") or "") == "cancelled" or specs.cancelled(
        layout, task
    ):
        raise ValueError(
            f"task {task['id']} is cancelled; its requirements document "
            "is not accepted for work"
        )


def _requested_changes(args: Mapping[str, Any]) -> str:
    return str(
        args.get("changes")
        or args.get("requirement")
        or args.get("clarification")
        or args.get("issue")
        or args.get("notes")
        or ""
    ).strip()


def _current_spec(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> str:
    ref = str(task.get("spec") or "").strip() or specs.spec_path(
        str(task.get("id") or "")
    )
    try:
        text = layout.artifact(ref).read_text(encoding="utf-8").strip()
    except OSError:
        text = ""
    if text:
        return text
    parts: list[str] = []
    for title, key in (
        ("Requirements", "requirements"),
        ("Acceptance", "acceptance"),
    ):
        values = [
            str(item).strip()
            for item in task.get(key) or []
            if str(item).strip()
        ]
        if values:
            parts.append(
                title + ":\n" + "\n".join(f"- {item}" for item in values)
            )
    return "\n\n".join(parts)


def _release(
    layout: ProjectLayout, release_id: str
) -> dict[str, Any]:
    release_id = str(release_id or "").strip()
    if release_id:
        release = load_release(layout, release_id)
        if release is None:
            raise ValueError(f"unknown release {release_id!r}")
        return release
    releases = list_releases(layout)
    if not releases:
        raise ValueError("there is no release")
    return releases[-1]


def _current_release(layout: ProjectLayout) -> dict[str, Any]:
    """The open release work is in progress on.

    A finished or stopped release is not the current release. The release
    whose work has started is the one in progress, even when the project also
    holds a queued release; with nothing started, the open release the owner
    would change is the latest one.
    """

    from . import selection as release_selection

    for release in (
        release_selection.active_release(layout),
        release_selection.current_release(layout),
    ):
        if release is None:
            continue
        status = str(release.get("status") or "")
        if status in TERMINAL_RELEASE_STATUSES:
            continue
        if status == STOPPED_RELEASE_STATUS:
            continue
        return release
    raise ValueError("there is no current release")


def _rewrite_specification(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    layout: ProjectLayout,
    task: Mapping[str, Any],
    client: ModelClient,
    log: Log,
    requested_changes: str,
    restart: bool,
    run: bool = True,
    replace_requirements: bool = False,
) -> str:
    """Rewrite requirements through the shared writer, then apply the operation."""

    task_id = str(task["id"])
    repo_id = str(task.get("repo_id") or "").strip()
    intent = {
        "title": task.get("title") or task_id,
        "summary": task.get("summary") or task.get("title") or task_id,
        "repo_id": repo_id,
    }
    goal = str(task.get("plan_goal") or task.get("title") or "—")
    notes = ""
    request = str(task.get("request") or "").strip()
    if request:
        try:
            notes = layout.artifact(request).read_text(encoding="utf-8")
        except OSError:
            notes = ""
    operation = "restart" if restart else "respec"
    activity = "rewriting spec" if restart else "rewriting requirements"
    log(f"[{operation}] {project['id']}: task {task_id}: {activity}")
    spec = specs.write_task_spec(
        settings,
        layout,
        goal,
        notes,
        intent,
        client,
        log=log,
        requested_changes=requested_changes,
        current_spec=_current_spec(layout, task),
        replace_requirements=replace_requirements,
    )
    ref = specs.spec_path(task_id)
    write_text(
        layout.artifact(ref),
        specs.render_spec(
            spec,
            task_id,
            str(task.get("plan_id") or ""),
            repo_id,
        ),
    )
    if restart:
        tasks.restart_task(layout, task_id)
    tasks.update_task(
        layout,
        task_id,
        spec=ref,
        requirements=list(spec.get("requirements") or []),
        acceptance=list(spec.get("acceptance") or []),
        work_packages=list(spec.get("work_packages") or []),
        constraints=list(spec.get("constraints") or []),
        external_dependencies=list(
            spec.get("external_dependencies") or []
        ),
    )
    commit_title = "Restart spec" if restart else "Rewrite requirements"
    tasks.commit_task(layout, task_id, f"{commit_title} {task_id}")
    payload = {
        "task": task_id,
        "requirements": list(spec.get("requirements") or []),
    }
    if not restart:
        payload["changes"] = requested_changes
    ledger.append_event(
        str(project["id"]),
        f"task_{operation}",
        status="completed",
        payload=payload,
        artifact_refs=[ref],
        generation=ledger.current_generation(str(project["id"])),
    )
    if not restart:
        stored = tasks.get_task(layout, task_id) or task
        previous = str(stored.get("status") or "")
        if previous in {"done", "review", "failed", "blocked"}:
            data = dict(stored.get("result") or {})
            if data.get("failure"):
                data["last_failure"] = data["failure"]
            data.pop("failure", None)
            data.pop("retry_after", None)
            data.pop("resume_stage", None)
            tasks.update_task(
                layout,
                task_id,
                status="pending",
                started_at="",
                finished_at="",
                result=data,
            )
            tasks.commit_task(
                layout, task_id, f"Queue {task_id} for its new requirements"
            )
            status_line = (
                "The task stays queued with the new requirements and is "
                "worked and judged against them."
            )
        elif previous == "paused":
            status_line = (
                "The task stays paused with the new requirements; it is "
                "worked against them when it is resumed."
            )
        elif previous == "running":
            status_line = (
                "The task continues from the step it reached under the new "
                "requirements."
            )
        else:
            status_line = (
                "The task stays queued with the new requirements and is "
                "worked and judged against them."
            )
        listed = "\n".join(
            f"- {item}" for item in (spec.get("requirements") or [])
        )
        answer = (
            f"Task {task_id}: requirements replaced; the former "
            "requirements no longer govern it. " + status_line
        )
        if listed:
            answer += "\nRequirements now:\n" + listed
        log(
            f"[respec] {project['id']}: task {task_id}: requirements "
            "replaced"
        )
        return answer
    log(
        f"[restart] {project['id']}: task {task_id}: specification "
        "rewritten; task restarted"
    )
    stored = tasks.get_task(layout, task_id)
    if (
        run
        and stored is not None
        and not (preemption.serving_request() and project_work_running())
    ):
        # While a daemon cycle drives the projects, the task stays queued for
        # its own worker instead of running a second time beside it.
        _run_task(
            settings,
            ledger,
            dict(project),
            layout,
            stored,
            client,
            log,
        )
    finished = tasks.get_task(layout, task_id) or stored
    status = (
        str(finished.get("status") or "unknown")
        if finished is not None
        else "unknown"
    )
    return f"Task {task_id}: restarted; status {status}."


def run_operation(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    operation: str,
    args: Mapping[str, Any] | None = None,
    client: ModelClient | None = None,
    log: Log = lambda _message: None,
) -> str:
    """Run one runtime operation by name and return what it did."""

    args = dict(args or {})
    layout = ProjectLayout.detect(str(project["workspace"]))
    name = str(operation or "").strip()
    if name not in OPERATIONS:
        raise ValueError(
            f"unknown runtime operation {name!r}; "
            f"expected one of {', '.join(OPERATIONS)}"
        )
    if name in WORK_RUNNING_OPERATIONS and preemption.serving_request():
        from .daemon import project_worker_elsewhere

        if project_worker_elsewhere(str(project["id"])):
            raise ValueError(
                f"project {project['id']} is being worked on by its own "
                f"worker right now; {name} did not start"
            )

    if name == "drive":
        if preemption.serving_request() and project_work_running():
            # The cycle driving the projects already advances them; starting
            # work here would run a project a second time beside its worker.
            return (
                "The runtime is already advancing the projects in their "
                "workers."
            )
        processed = run_once(settings, ledger, log=log)
        if not processed:
            return "The runtime had nothing runnable."
        return "The runtime advanced: " + ", ".join(processed) + "."

    if name == "task_finalize":
        task = _task(layout, str(args.get("task_id") or ""))
        _workable(layout, task)
        if client is None:
            raise ValueError(
                "no model is configured for the completion finalizer"
            )
        from .coding_agent import CodingAgent

        note = str(
            args.get("note") or args.get("reason") or ""
        ).strip()
        stage = tasks.task_stage(task)
        original_status = str(task.get("status") or "")
        result = CodingAgent(settings, ledger, client).finalize(
            dict(project), dict(task), log, note=note
        )
        stored = tasks.get_task(layout, str(task["id"])) or task
        data = dict(stored.get("result") or {})
        if data.get("failure"):
            data["last_failure"] = data["failure"]
        data.pop("failure", None)
        data["files_changed"] = list(result.get("committed") or [])
        data["escalated"] = list(result.get("escalated") or [])
        data["finalized"] = {
            "commit": result.get("commit") or "",
            "committed": list(result.get("committed") or []),
            "reverted": list(result.get("reverted") or []),
            "ignored": list(result.get("ignored") or []),
        }
        if result.get("escalated"):
            # Files the finalizer left for the planner: the controller decides
            # whether they become their own task or go back to the finalizer.
            tasks.update_task(layout, str(task["id"]), result=data)
            return str(result.get("summary") or "")
        if original_status == "done":
            tasks.update_task(layout, str(task["id"]), result=data)
            return (
                str(result.get("summary") or "")
                + f" Task {task['id']} stays done."
            )
        data["resume_stage"] = (
            stage if stage in {"qa", "review"} else "qa"
        )
        tasks.update_task(
            layout,
            str(task["id"]),
            status="pending",
            started_at="",
            finished_at="",
            result=data,
        )
        return (
            str(result.get("summary") or "")
            + f" Task {task['id']} continues at {data['resume_stage']}."
        )

    if name == "task_pause":
        task = _task(layout, str(args.get("task_id") or ""))
        _workable(layout, task)
        reason = str(
            args.get("reason") or args.get("notes") or ""
        ).strip()
        paused = tasks.pause_task(layout, str(task["id"]), reason)
        return (
            f"Task {paused['id']} is paused"
            + (f": {reason}" if reason else ".")
        )

    if name == "task_handover":
        import subprocess

        from . import git_ops
        from .program_manifest import entries

        source: dict[str, Any] | None = None
        reference = str(args.get("task_id") or "").strip()
        if reference:
            source = _task(layout, reference)
            _workable(layout, source)
        title = str(args.get("title") or "").strip()
        request = str(
            args.get("request")
            or args.get("goal")
            or args.get("description")
            or ""
        ).strip()
        if not title or not request:
            raise ValueError(
                "task_handover needs a title and a request"
            )
        repo_id = str(
            args.get("repo_id")
            or (source or {}).get("repo_id")
            or ""
        ).strip()
        known = [str(item["id"]) for item in entries(layout)]
        if not repo_id and len(known) == 1:
            repo_id = known[0]
        if repo_id not in known:
            raise ValueError(
                f"unknown repository {repo_id!r}; expected one of "
                + ", ".join(known)
            )
        if client is None:
            raise ValueError(
                "no model is configured for the requirements writer"
            )
        pause_source = bool(args.get("pause"))
        if (
            source is not None
            and str(source.get("status") or "") == "failed"
        ):
            # A handover is the outcome of a failure: hold the source now.
            # Leaving it failed makes the failure handler ask the controller
            # again and can create a second, duplicate handover task.
            pause_source = True
        if (
            source is not None
            and pause_source
            and str(source.get("status") or "") == "done"
        ):
            raise ValueError(
                "a finished task cannot be paused; hand the files over "
                "without pausing it"
            )
        raw_paths = args.get("paths") or []
        if isinstance(raw_paths, str):
            raw_paths = [raw_paths]
        paths = [
            str(item).strip()
            for item in raw_paths
            if str(item).strip()
        ]
        repo = layout.repo_path(repo_id)
        diffs: list[str] = []
        if paths:
            dirty = set(git_ops.status_paths(repo))
            missing = [item for item in paths if item not in dirty]
            if missing:
                raise ValueError(
                    "not uncommitted files of the task: "
                    + ", ".join(missing)
                )
            for path in paths:
                try:
                    completed = subprocess.run(
                        ["git", "-C", str(repo), "diff", "--no-color",
                         "--", path],
                        capture_output=True, text=True, errors="replace",
                        timeout=30,
                    )
                    diffs.append(completed.stdout)
                except (OSError, subprocess.SubprocessError):
                    pass
        spec = specs.write_task_spec(
            settings,
            layout,
            request,
            "",
            {
                "title": title,
                "summary": request,
                "repo_id": repo_id,
            },
            client,
            log,
        )
        task_id = tasks.new_task_id(title)
        spec_ref = f"docs/program/specs/{task_id}.md"
        write_text(
            layout.artifact(spec_ref),
            specs.render_spec(
                spec,
                task_id,
                plan_id=str((source or {}).get("plan_id") or ""),
                repo_id=repo_id,
            ),
        )
        created = tasks.create_task(
            layout,
            title,
            list(spec.get("requirements") or []),
            list(spec.get("acceptance") or []),
            constraints=list(spec.get("constraints") or []),
            work_packages=list(spec.get("work_packages") or []),
            repo_id=repo_id,
            spec=spec_ref,
            assumptions=list(spec.get("assumptions") or []),
            plan_id=str((source or {}).get("plan_id") or ""),
            plan_goal=str((source or {}).get("plan_goal") or ""),
            release_id=str((source or {}).get("release_id") or ""),
            release_class=str(
                (source or {}).get("release_class") or ""
            ),
            summary=str(spec.get("summary") or request),
            e2e=list(spec.get("e2e") or []),
            carry_over={
                "from_tasks": [str(source["id"])] if source else [],
                "files": paths,
                "diff": "\n\n".join(item for item in diffs if item),
            },
            task_id=task_id,
        )
        if source is not None and paths:
            source_data = dict(source.get("result") or {})
            handed = set(paths)
            remaining = [
                item
                for item in (source_data.get("escalated") or [])
                if isinstance(item, dict)
                and str(item.get("path") or "") not in handed
            ]
            source_data["escalated"] = remaining
            if (
                not remaining
                and str(source.get("status") or "") == "review"
            ):
                # The escalated files now belong to the new task; the source
                # goes through review again.
                source_data["resume_stage"] = "review"
                tasks.update_task(
                    layout,
                    str(source["id"]),
                    status="pending",
                    started_at="",
                    finished_at="",
                    result=source_data,
                )
            else:
                tasks.update_task(
                    layout, str(source["id"]), result=source_data
                )
        if source is not None and pause_source:
            tasks.pause_task(
                layout,
                str(source["id"]),
                f"handed over its work to task {task_id}",
            )
        if source is not None:
            escalation = layout.artifact(
                f"docs/program/escalations/{source['id']}.md"
            )
            if escalation.is_file():
                try:
                    write_text(
                        escalation,
                        escalation.read_text(encoding="utf-8")
                        + f"\n- Handed over to task `{task_id}`.\n",
                    )
                except OSError:
                    pass
        return (
            f"Task {created['id']} is queued with its requirements "
            f"document; {len(paths)} uncommitted file(s) were handed over."
            + (
                f" Task {source['id']} is paused until it lands."
                if source is not None and pause_source
                else ""
            )
        )

    if name == "task_cancel":
        task = _task(layout, str(args.get("task_id") or ""))
        task_id = str(task["id"])
        notes = str(
            args.get("notes") or args.get("reason") or ""
        ).strip()
        cancelled = tasks.cancel_task(layout, task_id, notes=notes)
        marked = specs.mark_cancelled(layout, cancelled)
        answer = (
            f"Task {task_id} is cancelled and is not accepted for work "
            "again."
        )
        if marked:
            answer += " Its requirements document is marked at the top."
        release_id = cancel_empty_release(layout, task_id)
        if release_id:
            answer += (
                f" Release {release_id} had no tasks left and is cancelled."
            )
        answer += (
            " Commits it already made stay in the tree for the release "
            "audit."
        )
        return answer

    if name == "task_retry":
        task = _task(layout, str(args.get("task_id") or ""))
        _workable(layout, task)
        task_id = str(task["id"])
        tasks.retry_task(layout, task_id)
        return f"Task {task_id} is queued again."

    if name == "task_rework":
        task = _task(layout, str(args.get("task_id") or ""))
        _workable(layout, task)
        feedback = args.get("feedback")
        if isinstance(feedback, str):
            feedback = [feedback]
        if not isinstance(feedback, list):
            feedback = []
        findings = [str(item).strip() for item in feedback if str(item).strip()]
        changes = _requested_changes(args)
        if changes and changes not in findings:
            findings.append(changes)
        task_id = str(task["id"])
        tasks.rework_task(layout, task_id, findings)
        return (
            f"Task {task_id} is back to implementation with "
            f"{len(findings)} finding(s); its specification is unchanged."
        )

    if name == "task_restart":
        task = _task(layout, str(args.get("task_id") or ""))
        _workable(layout, task)
        if client is None:
            raise ValueError(
                "no model is configured to rewrite the specification"
            )
        return _rewrite_specification(
            settings,
            ledger,
            project,
            layout,
            task,
            client,
            log,
            requested_changes=_requested_changes(args),
            restart=True,
            replace_requirements=bool(args.get("replace")),
        )

    if name == "task_respec":
        task = _task(layout, str(args.get("task_id") or ""))
        _workable(layout, task)
        if client is None:
            raise ValueError(
                "no model is configured to rewrite the specification"
            )
        changes = _requested_changes(args)
        if not changes:
            raise ValueError(
                "task_respec needs the requested requirement changes"
            )
        return _rewrite_specification(
            settings,
            ledger,
            project,
            layout,
            task,
            client,
            log,
            changes,
            restart=False,
            replace_requirements=(
                True
                if args.get("replace") is None
                else bool(args.get("replace"))
            ),
        )

    if name == "release_replan":
        return _release_replan(
            settings, ledger, project, layout, args, client, log
        )

    if name == "release_stop":
        release = _release(layout, str(args.get("release_id") or ""))
        release_id = str(release["id"])
        stopped = stop_release(
            layout,
            release_id,
            reason=str(
                args.get("reason") or args.get("notes") or ""
            ).strip(),
            task_id=str(args.get("task_id") or "").strip(),
        )
        task_id = str(stopped.get("stopped_at_task") or "").strip()
        answer = (
            f"Release {release_id} is stopped; no further task of it "
            "starts work."
        )
        stopped_task = get_task(layout, task_id) if task_id else None
        if stopped_task is not None:
            answer += (
                f" It stopped at task {task_id} — "
                f"{stopped_task.get('title') or 'untitled'}."
            )
        else:
            answer += " No task of it was in progress."
        answer += (
            " The iteration that was running is allowed to finish with its "
            "result kept, and it stays stopped until you resume it."
        )
        return answer

    if name == "release_resume":
        release = _release(layout, str(args.get("release_id") or ""))
        resume_release(layout, str(release["id"]))
        return f"Release {release['id']} is running again."

    if name in {"task_process", "task_qa", "task_review"}:
        task = _task(layout, str(args.get("task_id") or ""))
        _workable(layout, task)
        task_id = str(task["id"])
        if name == "task_qa":
            qa = run_task_qa(settings, ledger, dict(project), task, log)
            return f"Task {task_id}: QA {qa.status}."
        if name == "task_review":
            if client is None:
                raise ValueError("no model is configured for the reviewer")
            note = str(
                args.get("note") or args.get("feedback") or ""
            ).strip()
            if str(task.get("status") or "") == "review":
                updated = rerun_review(
                    settings,
                    ledger,
                    dict(project),
                    task_id,
                    client,
                    log,
                    note=note,
                )
                return (
                    f"Task {task_id}: QA and review re-ran; "
                    f"status {updated.get('status') or 'unknown'}."
                )
            # A failed or blocked task can be reviewed too: run the same
            # post-agent pipeline and let the controller see the outcome.
            process_task_result(
                settings,
                ledger,
                dict(project),
                task,
                client,
                log,
                review_note=note,
            )
            stored = get_task(layout, task_id) or task
            return (
                f"Task {task_id}: QA and review ran; "
                f"status {stored.get('status') or 'unknown'}."
            )
        process_task_result(
            settings, ledger, dict(project), task, client, log
        )
        stored = get_task(layout, task_id) or task
        if stored.get("status") == "failed":
            handle_failure(
                settings,
                ledger,
                dict(project),
                layout,
                task_id,
                client,
                log,
            )
            stored = get_task(layout, task_id) or stored
        return (
            f"Task {task_id}: the post-agent pipeline ran; "
            f"status {stored.get('status') or 'unknown'}."
        )

    release = _release(layout, str(args.get("release_id") or ""))
    release_id = str(release["id"])
    if name == "release_audit":
        if client is None:
            raise ValueError("no model is configured for the release audit")
        items = release_tasks(layout, release_id)
        passed = audit_release(
            settings,
            layout,
            dict(project),
            release,
            items,
            client,
            log,
            ledger=ledger,
        )
        updated = load_release(layout, release_id) or release
        audit = dict(updated.get("audit") or {})
        verdict = str(audit.get("verdict") or "unknown")
        round_number = audit.get("rounds") or 0
        if passed:
            return (
                f"Release {release_id}: audit passed; "
                f"round {round_number}."
            )
        return (
            f"Release {release_id}: audit {verdict}; "
            f"round {round_number}."
        )
    updated = finalize_release(
        settings,
        layout,
        dict(project),
        release,
        log,
        client=client,
        ledger=ledger,
    )
    return (
        f"Release {release_id}: {updated.get('status') or 'unknown'}."
    )


def _release_replan(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    layout: ProjectLayout,
    args: Mapping[str, Any],
    client: ModelClient | None,
    log: Log,
) -> str:
    """Re-plan a release, carrying a partially done task into the new plan."""

    import subprocess

    from .planner import plan_project

    release_id = str(args.get("release_id") or "").strip()
    release = (
        _release(layout, release_id)
        if release_id
        else _current_release(layout)
    )
    if str(release.get("status") or "") in {"released", "tagged"}:
        raise ValueError("the release is already published")
    # The tasks that carry this release id are the source of truth; a stale
    # or empty bookkeeping list must not make a replan duplicate work.
    old_ids = release_task_ids(layout, release)
    old_tasks = [get_task(layout, item) for item in old_ids]
    old_tasks = [task for task in old_tasks if task is not None]
    carry_files: list[str] = []
    specs: list[str] = []
    states: list[str] = []
    diffs: list[str] = []
    completed_ids: list[str] = []
    superseded_ids: list[str] = []
    for task in old_tasks:
        result = dict(task.get("result") or {})
        repo_id = str(task.get("repo_id") or "")
        repo = layout.repo_path(repo_id) if repo_id else None
        files = [
            str(item)
            for item in (result.get("files_changed") or [])
            if str(item).strip()
        ]
        diff = ""
        if repo is not None and (repo / ".git").exists():
            try:
                status = subprocess.run(
                    ["git", "-C", str(repo), "status", "--porcelain",
                     "--untracked-files=all"],
                    capture_output=True, text=True, errors="replace",
                    timeout=30,
                )
                dirty = [
                    line[3:].strip().strip('"')
                    for line in status.stdout.splitlines()
                    if len(line) > 3
                ]
                files = sorted({*files, *dirty})
                if files:
                    diff_run = subprocess.run(
                        ["git", "-C", str(repo), "diff", "--no-color",
                         "--", *files],
                        capture_output=True, text=True, errors="replace",
                        timeout=30,
                    )
                    diff = diff_run.stdout
            except (OSError, subprocess.SubprocessError):
                pass
        spec_ref = str(task.get("spec") or "")
        try:
            spec_text = layout.artifact(spec_ref).read_text(
                encoding="utf-8"
            ) if spec_ref else ""
        except OSError:
            spec_text = ""
        state_path = layout.artifact(
            f"docs/program/agent/{task['id']}.state.md"
        )
        try:
            state_text = state_path.read_text(encoding="utf-8")
        except OSError:
            state_text = ""
        carry_files.extend(item for item in files if item not in carry_files)
        specs.append(spec_text)
        states.append(state_text)
        diffs.append(diff)
        if str(task.get("status") or "") == "done":
            # Completed work survives a replan: it stays completed and stays
            # in the release instead of disappearing from the new order.
            completed_ids.append(str(task["id"]))
            continue
        # Nothing is changed before the new plan exists: a replan that cannot
        # be produced leaves the running work exactly as it was.
        superseded_ids.append(str(task["id"]))
    added = _requested_changes(args)
    base_goal = str(
        release.get("request") or release.get("title") or ""
    ).strip()
    goal = base_goal
    if added:
        goal = (
            f"{base_goal}\n\nRequirements added to this release during the "
            f"replan:\n{added}"
            if base_goal
            else added
        )
    from .planner import PlanningError

    try:
        planned = plan_project(
            settings,
            ledger,
            dict(project),
            goal,
            client=client,
            release_id=str(release["id"]),
            release_class=str(release.get("release_class") or "minor"),
            product_intent=(
                "Replan of the existing release (binding): the release keeps "
                "its previous scope and the owner's added requirements below "
                "are part of its scope. Every added requirement must be "
                "delivered by this plan's tasks within this one release; no "
                "separate plan or release is created for them.\n"
                "Owner added: " + added
                if added
                else ""
            ),
            log=log,
            confined=True,
        )
    except PlanningError as exc:
        raise PlanningError(
            f"Release {release['id']}: no plan was produced and the release "
            f"was not changed: {exc}"
        ) from exc
    if getattr(planned, "paused", False):
        question = ""
        entries = getattr(planned, "questions", []) or []
        if entries and isinstance(entries[0], Mapping):
            question = str(entries[0].get("question") or "").strip()
        log(
            f"[release] {release['id']}: replan paused waiting for the owner"
            + (f": {question}" if question else "")
        )
        return (
            f"Release {release['id']}: the replan is paused waiting for the "
            "owner's answer"
            + (f": {question}" if question else "")
            + ". No plan was produced and the release was not changed."
        )
    request_path = ""
    try:
        from .agent import ProjectAgent

        request_path = ProjectAgent(
            settings, ledger, client
        ).refresh_request(layout, dict(project), "local", log)
    except Exception as exc:  # noqa: BLE001 - the refresh is best effort
        log(f"[release] request refresh failed: {exc}")
    for task_id in superseded_ids:
        # Only a successful plan replaces the old work. The records of the
        # superseded tasks say by what they were replaced.
        task = get_task(layout, task_id)
        if task is None:
            continue
        tasks.update_task(
            layout,
            task_id,
            status="cancelled",
            result={
                **dict(task.get("result") or {}),
                "summary": "superseded by release replan",
                "superseded_by": "release_replan",
            },
        )
    if getattr(planned, "blocked", False):
        # A plan note is not a hold on the release. The planner wrote the
        # tasks; they run, and the controlling agent decides from the real
        # attempt instead of waiting behind a marker.
        release = load_release(layout, str(release["id"])) or release
        notes = "; ".join(
            str(item) for item in (getattr(planned, "blockers", None) or [])
            if str(item).strip()
        )
        release["plan_notes"] = notes or "the plan needs rework"
        save_release(layout, release)
        log(
            f"[release] {release['id']}: plan notes (not a hold): "
            f"{release['plan_notes']}"
        )
    if request_path:
        # The refreshed request is the input to this plan: link the two so
        # the owner can refer to the request later and find its plan.
        try:
            from .agent import mark_request

            mark_request(
                layout, request_path, "Planned", plan=planned.plan_id
            )
            log(
                f"[release] request {request_path} linked to "
                f"plan {planned.plan_id}"
            )
        except Exception as exc:  # noqa: BLE001 - the link is best effort
            log(f"[release] request link failed: {exc}")
    new_tasks = [dict(item) for item in planned.tasks]
    new_ids: list[str] = []
    for item in new_tasks:
        task_id = str(
            item.get("id") or item.get("task_id") or ""
        ).strip()
        if task_id:
            new_ids.append(task_id)
    carry_over = {
        "from_tasks": old_ids,
        "spec": "\n\n".join(item for item in specs if item),
        "state": "\n\n".join(item for item in states if item),
        "files": carry_files,
        "diff": "\n\n".join(item for item in diffs if item),
    }
    if new_ids:
        old_repos = {
            str(task.get("repo_id") or "") for task in old_tasks
        }
        target = next(
            (
                str(item.get("id") or item.get("task_id"))
                for item in new_tasks
                if str(item.get("repo_id") or "") in old_repos
                and (item.get("id") or item.get("task_id"))
            ),
            new_ids[0],
        )
        tasks.update_task(layout, target, carry_over=carry_over)
    release = load_release(layout, str(release["id"])) or release
    for task_id in completed_ids:
        # A completed task belongs to the release the replan produced: it
        # keeps its result and its completed state.
        tasks.update_task(layout, task_id, plan_id=planned.plan_id)
    if added:
        scope = dict(release.get("scope") or {})
        scoped_release = dict(scope.get("release") or {})
        if scoped_release.get("title") or scoped_release.get("functionality"):
            functionality = str(
                scoped_release.get("functionality") or ""
            ).strip()
            if added not in functionality:
                scoped_release["functionality"] = (
                    f"{functionality}; {added}" if functionality else added
                )
            scope["release"] = scoped_release
            release["scope"] = scope
    release["plan_id"] = planned.plan_id
    release["status"] = "planned"
    release["detail"] = "replanned"
    superseded = [
        str(item) for item in (release.get("superseded_tasks") or [])
    ]
    for task_id in superseded_ids:
        if task_id not in superseded:
            superseded.append(task_id)
    release["superseded_tasks"] = superseded
    carried = [
        str(item) for item in (release.get("carried_tasks") or [])
    ]
    release["carried_tasks"] = list(
        dict.fromkeys([*carried, *completed_ids])
    )
    ordered_ids = release_task_ids(layout, release)
    for task_id in [*new_ids, *completed_ids]:
        if task_id and task_id not in ordered_ids:
            ordered_ids.append(task_id)
    release["tasks"] = ordered_ids
    release["audit"] = {
        "rounds": 0,
        "verdict": "",
        "summary": "",
        "report": "",
        "task_ids": new_ids,
    }
    save_release(layout, release)
    order = []
    for index, task_id in enumerate(release["tasks"], 1):
        item = get_task(layout, task_id)
        title = str((item or {}).get("title") or "untitled")
        order.append(f"{index}. {task_id} — {title}")
    answer = f"Release {release['id']} replanned"
    if added:
        answer += f" with the added requirement: {added}"
    answer += "."
    if order:
        answer += "\nTasks in the new order:\n" + "\n".join(order)
    if completed_ids:
        answer += "\nCompleted tasks kept: " + ", ".join(completed_ids) + "."
    if superseded_ids:
        answer += (
            "\nTasks recorded as replaced by this plan: "
            + ", ".join(superseded_ids)
            + "."
        )
    answer += f"\nCarry-over: {len(carry_files)} file(s)."
    return answer
