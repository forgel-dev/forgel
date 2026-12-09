"""Route files a task escalated to the task that owns them.

The completion step commits the task's own change and escalates every dirty
file it does not own. An escalated file is not a dead end: it belongs to one
task that changed it, or it needs a task of its own. The runtime decides that
immediately, before review acceptance or a controlling-agent decision, so the
same paths are not passed from task to task.

Ownership is evidence, not a guess: a task owns a path when its recorded
change set (``files_changed``) or the work it carried over names the path or a
directory containing it, an exact path is stronger evidence than a directory,
and a finished or cancelled task never owns a path. The owner takes the paths
immediately and is resumed from implementation, because the files it owns are
uncommitted and must go through its completion step. There is no hold between
tasks: routing is the decision, so it does not wait for a marker, a pause or
another task to finish, and a hold recorded against the owner earlier is
cleared with its reason kept as history. A path no task owns gets its own
task, whose specification is written from the uncommitted change.
"""

from __future__ import annotations

import subprocess
from datetime import datetime, timezone
from typing import Any, Callable, Mapping

from . import git_ops, specs, tasks
from .artifacts import write_text
from .config import Settings
from .layout import ProjectLayout
from .ledger import Ledger
from .model import ModelClient

Log = Callable[[str], None]
ClientFactory = Callable[[], "ModelClient | None"]

_TERMINAL_STATUSES = {"done", "cancelled"}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def escalated_entries(task: Mapping[str, Any]) -> list[dict[str, str]]:
    """The files a task recorded as outside its own change set."""

    result = task.get("result") or {}
    return [
        {
            "path": str(item.get("path") or "").strip(),
            "reason": str(item.get("reason") or "").strip(),
        }
        for item in (result.get("escalated") or [])
        if isinstance(item, dict) and str(item.get("path") or "").strip()
    ]


def _dirty_paths(
    layout: ProjectLayout,
    repo_id: str,
    cache: dict[str, set[str]],
) -> set[str]:
    if not repo_id:
        return set()
    if repo_id not in cache:
        repo = layout.repo_path(repo_id)
        if (repo / ".git").exists():
            cache[repo_id] = set(git_ops.status_paths(repo))
        else:
            cache[repo_id] = set()
    return cache[repo_id]


def _owns(task: Mapping[str, Any], path: str) -> bool:
    """Whether the task's recorded work covers this path.

    A recorded change set names either a file or a directory; a directory
    covers every path beneath it, with or without a trailing slash.
    """

    carry = task.get("carry_over") or {}
    result = task.get("result") or {}
    owned = list(carry.get("files") or []) + list(
        result.get("files_changed") or []
    )
    for item in owned:
        item = str(item).strip()
        if not item:
            continue
        if path == item:
            return True
        if path.startswith(item.rstrip("/") + "/"):
            return True
    return False


def _exact_ownership(task: Mapping[str, Any], path: str) -> bool:
    carry = task.get("carry_over") or {}
    result = task.get("result") or {}
    for item in list(carry.get("files") or []) + list(
        result.get("files_changed") or []
    ):
        if str(item).strip() == path:
            return True
    return False


def _owner(
    items: list[dict[str, Any]],
    source: Mapping[str, Any],
    path: str,
    repo_id: str,
) -> dict[str, Any] | None:
    """The unfinished task whose recorded work covers the path."""

    candidates: list[tuple[int, dict[str, Any]]] = []
    for index, task in enumerate(items):
        if str(task.get("id") or "") == str(source.get("id") or ""):
            continue
        if str(task.get("status") or "") in _TERMINAL_STATUSES:
            continue
        task_repo = str(task.get("repo_id") or "")
        if repo_id and task_repo and task_repo != repo_id:
            continue
        if not _owns(task, path):
            continue
        candidates.append((index, task))
    if not candidates:
        return None
    # An exact path is stronger evidence than a directory that contains it;
    # among equal evidence the most recently created task owns the path.
    return max(
        candidates,
        key=lambda pair: (
            1 if _exact_ownership(pair[1], path) else 0,
            str(pair[1].get("created_at") or ""),
            pair[0],
        ),
    )[1]


def _add_owned_paths(
    layout: ProjectLayout,
    owner: Mapping[str, Any],
    paths: list[str],
    source_id: str,
) -> dict[str, Any]:
    """Record the routed paths as the owner's carried work."""

    carry = dict(owner.get("carry_over") or {})
    files = [str(item) for item in (carry.get("files") or [])]
    for path in paths:
        if path not in files:
            files.append(path)
    from_tasks = [str(item) for item in (carry.get("from_tasks") or [])]
    if source_id not in from_tasks:
        from_tasks.append(source_id)
    carry["files"] = files
    carry["from_tasks"] = from_tasks
    return tasks.update_task(
        layout, str(owner["id"]), carry_over=carry
    )


def _release_hold(data: dict[str, Any]) -> None:
    """Clear a recorded hold, keeping its reason as history.

    Owning a path is a decision, not a blocker, so the hold no longer stops
    the task. What was recorded as the reason stays readable in the task
    record instead of disappearing with the marker.
    """

    summary = str(data.get("summary") or "").strip()
    reason = (
        summary[len("blocked:") :].strip()
        if summary.lower().startswith("blocked:")
        else ""
    )
    held_by = str(data.get("blocked_by") or "").strip()
    if not reason and not held_by:
        return
    if not reason and summary:
        # The hold is recorded by its marker; the recorded summary is what
        # says why the task waited.
        reason = summary
    history = [
        dict(item)
        for item in (data.get("hold_history") or [])
        if isinstance(item, dict)
    ]
    entry: dict[str, str] = {"at": _now(), "cleared": "ownership of routed files"}
    if reason:
        entry["reason"] = reason
    if held_by:
        entry["held_by"] = held_by
    history.append(entry)
    data["hold_history"] = history[-20:]
    data.pop("blocked_by", None)


def _resume_owner(
    layout: ProjectLayout,
    owner: Mapping[str, Any],
    paths: list[str],
    source_id: str,
    log: Log,
) -> str:
    """Hand the paths to the owner and resume it when nothing blocks it."""

    owner_id = str(owner["id"])
    owner = _add_owned_paths(layout, owner, paths, source_id)
    status = str(owner.get("status") or "")
    data = dict(owner.get("result") or {})
    # Ownership is not a question and not a blocker: the files belong to this
    # task, so it takes them now. A legacy blocked marker is cleared and its
    # reason stays as history; there is no hard hold between tasks.
    _release_hold(data)
    if status == "running":
        tasks.update_task(layout, owner_id, result=data)
        log(
            f"[escalations] task {source_id}: {', '.join(paths)} "
            f"belong to task {owner_id}, which is already running"
        )
        return "running"
    if status in _TERMINAL_STATUSES:
        return "terminal"
    if data.get("failure"):
        data["last_failure"] = data["failure"]
    data.pop("failure", None)
    data.pop("retry_after", None)
    if status == "review":
        data.pop("acceptance", None)
    data["resume_stage"] = "developer"
    data["attempts"] = 0
    data["manual_retries"] = int(data.get("manual_retries", 0)) + 1
    tasks.update_task(
        layout,
        owner_id,
        status="pending",
        started_at="",
        finished_at="",
        result=data,
    )
    tasks.unblock_for_retry(layout, owner_id)
    log(
        f"[escalations] task {source_id}: {', '.join(paths)} "
        f"handed to task {owner_id}; it resumes at implementation to "
        "commit them"
    )
    return "resumed"


def _drop_escalations(
    layout: ProjectLayout,
    task: Mapping[str, Any],
    paths: set[str],
    routed_to: Mapping[str, str],
) -> dict[str, Any]:
    """Remove the decided paths from a task's escalation list."""

    data = dict(task.get("result") or {})
    kept: list[dict[str, Any]] = []
    moved: list[str] = []
    for item in (data.get("escalated") or []):
        if not isinstance(item, dict):
            continue
        path = str(item.get("path") or "").strip()
        if path in paths:
            moved.append(path)
        else:
            kept.append(item)
    if not moved:
        return dict(task)
    data["escalated"] = kept
    routes = [
        dict(item)
        for item in (data.get("escalation_routes") or [])
        if isinstance(item, dict)
    ]
    for path in moved:
        routes.append(
            {
                "path": path,
                "to": str(routed_to.get(path) or ""),
                "at": _now(),
            }
        )
    data["escalation_routes"] = routes[-50:]
    return tasks.update_task(layout, str(task["id"]), result=data)


def _settle_source(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    layout: ProjectLayout,
    source: Mapping[str, Any],
    log: Log,
) -> bool:
    """Accept a reviewed task once nothing it escalated still blocks it."""

    task = tasks.get_task(layout, str(source["id"])) or source
    if str(task.get("status") or "") != "review":
        return False
    result = dict(task.get("result") or {})
    review = dict(result.get("review") or {})
    if str(review.get("status") or "") != "pass":
        return False
    remaining = [
        item
        for item in (result.get("escalated") or [])
        if isinstance(item, dict)
    ]
    repo_id = str(task.get("repo_id") or "")
    if remaining and repo_id:
        repo = layout.repo_path(repo_id)
        if (repo / ".git").exists():
            dirty = set(git_ops.status_paths(repo))
            remaining = [
                item
                for item in remaining
                if str(item.get("path") or "").strip() in dirty
            ]
    if remaining:
        return False
    from .task_review import accept_task, await_acceptance

    if settings.task_accept == "auto":
        accept_task(
            settings,
            ledger,
            project,
            task,
            actor="auto",
            notes="the escalated files were routed to their owner",
        )
        log(
            f"[escalations] task {task['id']}: escalated files routed; "
            "accepted"
        )
        return True
    await_acceptance(
        layout, task, "review passed; acceptance required"
    )
    return True


def _diff_for(repo: Any, paths: list[str]) -> str:
    if not paths:
        return ""
    try:
        completed = subprocess.run(
            ["git", "-C", str(repo), "diff", "--no-color", "--"]
            + paths,
            capture_output=True,
            text=True,
            timeout=30,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    return completed.stdout or ""


def _create_owner_task(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    layout: ProjectLayout,
    source: Mapping[str, Any],
    entries: list[dict[str, str]],
    client: ModelClient,
    log: Log,
) -> dict[str, Any] | None:
    """Create a task for escalated files no existing task owns."""

    repo_id = str(source.get("repo_id") or "")
    paths = [entry["path"] for entry in entries]
    title = (
        "Complete the change left by "
        + str(source.get("title") or source["id"])
    )
    request = (
        f"The task {source['id']} ("
        f"{source.get('title') or 'earlier work'}) left uncommitted "
        "changes that no other task owns. Make them a complete, reviewable "
        "change of their own, or remove the parts that are partial or "
        "harmful. The change must not stay uncommitted.\n\n"
        + "\n".join(
            f"- {entry['path']}: "
            + (entry["reason"] or "left uncommitted")
            for entry in entries
        )
    )
    try:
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
                plan_id=str(source.get("plan_id") or ""),
                repo_id=repo_id,
            ),
        )
        repo = layout.repo_path(repo_id)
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
            plan_id=str(source.get("plan_id") or ""),
            plan_goal=str(source.get("plan_goal") or ""),
            release_id=str(source.get("release_id") or ""),
            release_class=str(source.get("release_class") or ""),
            summary=str(spec.get("summary") or request),
            e2e=list(spec.get("e2e") or []),
            carry_over={
                "from_tasks": [str(source["id"])],
                "files": paths,
                "diff": _diff_for(repo, paths),
            },
            task_id=task_id,
        )
    except Exception as exc:  # noqa: BLE001 - routing must not stop the run
        log(
            f"[escalations] task {source['id']}: could not create a task "
            f"for {', '.join(paths)}: {exc}"
        )
        return None
    log(
        f"[escalations] task {source['id']}: created task {task_id} for "
        + ", ".join(paths)
    )
    return created


def route_escalated_files(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    layout: ProjectLayout,
    client: ModelClient | None = None,
    log: Log = lambda _message: None,
    client_factory: ClientFactory | None = None,
) -> list[str]:
    """Route every unresolved escalated file to its owner or its own task."""

    actions: list[str] = []
    dirty_cache: dict[str, set[str]] = {}
    seen_sources = {
        str(task.get("id") or "")
        for task in tasks.list_tasks(layout)
        if escalated_entries(task)
    }
    for source_id in sorted(seen_sources):
        items = tasks.list_tasks(layout)
        by_id = {str(item.get("id") or ""): item for item in items}
        source = by_id.get(source_id)
        if source is None:
            continue
        if str(source.get("status") or "") == "cancelled":
            continue
        entries = escalated_entries(source)
        if not entries:
            continue
        repo_id = str(source.get("repo_id") or "")
        dirty = _dirty_paths(layout, repo_id, dirty_cache)
        current = source
        # A path another task already decided is not an escalation any more.
        stale = {
            entry["path"] for entry in entries
            if entry["path"] not in dirty
        }
        if stale:
            current = _drop_escalations(
                layout, current, stale, {path: "" for path in stale}
            )
            actions.append(f"cleared:{source_id}")
            log(
                f"[escalations] task {source_id}: cleared already decided "
                + ", ".join(sorted(stale))
            )
        unresolved = [
            entry
            for entry in escalated_entries(current)
            if entry["path"] in dirty
        ]
        if not unresolved:
            if _settle_source(
                settings, ledger, project, layout, current, log
            ):
                actions.append(f"accepted:{source_id}")
            continue
        transferred: dict[str, str] = {}
        self_owned: list[str] = []
        unowned: list[dict[str, str]] = []
        # A finished or cancelled task never owns a leftover path, not even
        # the paths its own recorded change set names.
        source_open = (
            str(current.get("status") or "") not in _TERMINAL_STATUSES
        )
        for entry in unresolved:
            path = entry["path"]
            if source_open and _owns(current, path):
                self_owned.append(path)
                continue
            owner = _owner(items, source, path, repo_id)
            if owner is None:
                unowned.append(entry)
                continue
            owner_id = str(owner["id"])
            _resume_owner(
                layout, owner, [path], source_id, log
            )
            transferred[path] = owner_id
            actions.append(f"routed:{source_id}:{path}:{owner_id}")
        if self_owned:
            # The task's own uncommitted change belongs to its completion
            # step, not to another task: send it back through implementation.
            _resume_owner(
                layout,
                current,
                self_owned,
                source_id,
                log,
            )
            transferred.update(
                {path: source_id for path in self_owned}
            )
            actions.append(f"routed:{source_id}:self")
        if unowned:
            model = client
            if model is None and client_factory is not None:
                model = client_factory()
            created = None
            if model is not None:
                created = _create_owner_task(
                    settings,
                    ledger,
                    project,
                    layout,
                    current,
                    unowned,
                    model,
                    log,
                )
            if created is not None:
                created_id = str(created["id"])
                for entry in unowned:
                    transferred[entry["path"]] = created_id
                actions.append(f"created:{source_id}:{created_id}")
            else:
                log(
                    f"[escalations] task {source_id}: no task owns "
                    + ", ".join(entry["path"] for entry in unowned)
                    + "; left for a decision"
                )
        if transferred:
            current = _drop_escalations(
                layout, current, set(transferred), transferred
            )
        if _settle_source(
            settings, ledger, project, layout, current, log
        ):
            actions.append(f"accepted:{source_id}")
    return actions
